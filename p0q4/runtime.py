"""One lazy, loopback-only llama-server per run. No global daemon or remote endpoint."""

import json
import os
from pathlib import Path
import secrets
import shutil
import socket
import subprocess
import tempfile
import time
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler
from urllib.error import HTTPError
from contextlib import contextmanager, ExitStack

from .backend import GGUF
from .fetch import DEFAULT_MODEL
from .router import PROFILES


def find_server():
    if value := os.environ.get("P0Q4_SERVER"):
        return Path(value)
    name = "llama-server.exe" if os.name == "nt" else "llama-server"
    candidate = Path("runtime") / name
    if candidate.is_file():
        return candidate
    found = shutil.which(name)
    return Path(found) if found else None


def add_runtime_args(parser):
    group = parser.add_argument_group("llama.cpp")
    group.add_argument(
        "--model",
        type=Path,
        default=Path(os.environ.get("P0Q4_MODEL") or DEFAULT_MODEL),
        help="Qwen3.5-4B GGUF file",
    )
    group.add_argument(
        "--server",
        type=Path,
        default=find_server(),
        help="Path to the llama-server executable",
    )
    group.add_argument(
        "--slots", type=int, default=4, help="Parallel option slots (default 4)"
    )
    group.add_argument(
        "--ctx", type=int, default=6144, help="Context tokens per slot (default 6144)"
    )
    group.add_argument(
        "--gpu-layers", type=int, default=99, help="Offloaded layers, 0 for CPU"
    )
    group.add_argument("--threads", type=int, default=6, help="CPU worker threads")


class LocalOnly(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class Client:
    def __init__(self, port, key):
        self.base = f"http://127.0.0.1:{port}/"
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + key,
        }

    def __call__(self, path, **fields):
        req = Request(
            self.base + path,
            json.dumps(fields).encode() if fields else None,
            self.headers,
        )
        try:
            with build_opener(ProxyHandler({}), LocalOnly()).open(
                req, timeout=1 if path == "health" else 900
            ) as r:
                return json.load(r)
        except HTTPError as exc:
            if path == "health":
                exc.close()
                raise
            with exc:
                detail = exc.read(300).decode("utf-8", "replace")
            raise RuntimeError(
                f"llama-server {path} HTTP {exc.code}: {detail}"
            ) from None


@contextmanager
def serve(args):
    if not args.server or not args.server.is_file():
        raise FileNotFoundError(
            "llama-server missing. Set --server or see README for runtime setup."
        )
    if not args.model.is_file():
        raise FileNotFoundError(
            f"Missing {args.model}. Run python -m p0q4.fetch or set --model."
        )
    binary = args.server.resolve()
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    key = secrets.token_urlsafe(32)
    api = Client(port, key)
    cmd = [
        str(binary),
        "-m",
        str(args.model.resolve()),
        "--host",
        "127.0.0.1",
        "--port",
        str(port),
        "--api-key",
        key,
        "--offline",
        "--no-webui",
        "--no-mmproj",
        "-ngl",
        str(args.gpu_layers),
        "-np",
        str(args.slots),
        "-c",
        str(args.ctx * args.slots),
        "-fa",
        "on",
        "-b",
        "512",
        "-ub",
        "256",
        "--fit",
        "off",
        "--cache-ram",
        "0",
        "-t",
        str(args.threads),
    ]
    env = os.environ.copy()
    if os.name != "nt":
        env["LD_LIBRARY_PATH"] = os.pathsep.join(
            filter(None, [str(binary.parent), env.get("LD_LIBRARY_PATH")])
        )
    with tempfile.TemporaryFile() as log:
        proc = subprocess.Popen(
            cmd,
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
            env=env,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0,
        )
        try:
            deadline = time.monotonic() + 180
            while time.monotonic() < deadline:
                if proc.poll() is not None:
                    log.seek(max(0, log.seek(0, 2) - 1600))
                    msg = log.read().decode("utf-8", "replace").replace(key, "***")
                    raise RuntimeError(
                        f"llama-server exited with {proc.returncode}\n{msg}"
                    )
                try:
                    if api("health").get("status") == "ok":
                        break
                except OSError:
                    pass
                time.sleep(0.1)
            else:
                raise TimeoutError("llama-server startup timed out")
            yield api
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()


class Runtime:
    def __init__(self, args, stack):
        self.args = args
        self.stack = stack
        self.api = None
        self.backends = {}

    def for_profile(self, profile):
        if self.api is None:
            self.api = self.stack.enter_context(serve(self.args))
        if profile not in self.backends:
            net = GGUF(self.api, PROFILES[profile], self.args.ctx)
            if net.slots != self.args.slots:
                raise RuntimeError("llama-server slot count differs from --slots")
            self.backends[profile] = net
        return self.backends[profile]


@contextmanager
def open_runtime(args):
    if min(args.slots, args.ctx, args.threads) < 1 or args.gpu_layers < 0:
        raise ValueError(
            "Slots, context and threads must be positive. GPU layers must be nonnegative."
        )
    with ExitStack() as stack:
        yield Runtime(args, stack)
