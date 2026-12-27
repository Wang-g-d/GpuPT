"""Offline CLI tests with tiny fake HTTP responses, GGUF and ZIP files."""

import hashlib
import io
import os
import stat
import tempfile
import unittest
import zipfile
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from gpupt import fetch


MODEL = b"GGUF mock data"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def zip_bytes(files):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    return stream.getvalue()


class Response(io.BytesIO):
    def __init__(self, data, content_range=None):
        super().__init__(data)
        self.status = 206 if content_range else 200
        self.headers = {"Content-Length": str(len(data))}
        if content_range:
            self.headers["Content-Range"] = content_range


class FetchTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(tmp.name)
        model = patch.multiple(fetch, MODEL_SHA256=digest(MODEL), MODEL_SIZE=len(MODEL))
        model.start()
        self.addCleanup(model.stop)
        network = patch(
            "urllib.request.urlopen", side_effect=AssertionError("Unexpected request")
        )
        self.urlopen = network.start()
        self.addCleanup(network.stop)

    def invoke(self, *args, error=None):
        err = io.StringIO()
        with redirect_stdout(io.StringIO()), redirect_stderr(err):
            if error is None:
                fetch.main(args)
            else:
                with self.assertRaises(SystemExit) as exc:
                    fetch.main(args)
                self.assertNotEqual(exc.exception.code, 0)
                self.assertIn(error, err.getvalue())

    def test_verify_is_read_only_and_accepts_custom_path(self):
        self.invoke("--verify", error=fetch.MODEL_NAME)
        self.assertFalse(Path("models").exists())
        path = Path("local.gguf")
        path.write_bytes(MODEL)
        self.invoke("--verify", "--model", str(path))
        self.invoke("--model", str(path))
        wrong = b"X" * len(MODEL)
        path.write_bytes(wrong)
        self.invoke("--verify", "--model", str(path), error="SHA256")
        self.invoke("--model", str(path), error="SHA256")
        self.assertEqual(path.read_bytes(), wrong)
        self.urlopen.assert_not_called()

    def test_corrupt_download_is_not_published(self):
        self.urlopen.side_effect = [Response(b"X" * len(MODEL)), Response(MODEL)]
        self.invoke(error="SHA256")
        self.assertFalse(fetch.DEFAULT_MODEL.exists())
        self.invoke()
        self.assertEqual(fetch.DEFAULT_MODEL.read_bytes(), MODEL)
        self.invoke("--verify")

    def test_resume_after_interruption(self):
        first = Response(MODEL[:4])
        first.headers["Content-Length"] = str(len(MODEL))
        self.urlopen.side_effect = [
            first,
            Response(MODEL[4:], f"bytes 4-{len(MODEL)-1}/{len(MODEL)}"),
        ]
        self.invoke(error="Incomplete download")
        self.assertFalse(fetch.DEFAULT_MODEL.exists())
        self.invoke()
        request = self.urlopen.call_args.args[0]
        self.assertEqual(request.get_header("Range"), "bytes=4-")
        self.assertEqual(fetch.DEFAULT_MODEL.read_bytes(), MODEL)

    def test_bad_resume_offset_and_server_ignoring_range(self):
        first = Response(MODEL[:4])
        first.headers["Content-Length"] = str(len(MODEL))
        self.urlopen.side_effect = [
            first,
            Response(b"bad", "bytes 2-4/5"),
            Response(MODEL),
        ]
        self.invoke(error="Incomplete download")
        self.invoke(error="Bad Content-Range")
        self.invoke()
        self.assertEqual(fetch.DEFAULT_MODEL.read_bytes(), MODEL)

    def install(self, extra=None, error=None, corrupt=False):
        server = zip_bytes(
            {
                "bin/llama-server.exe": b"server",
                "bin/ggml.dll": b"ggml",
                "bin/other.exe": b"ignore",
                **(extra or {}),
            }
        )
        cuda = zip_bytes({"cudart.dll": b"cuda"})
        assets = {"server.zip": digest(server), "cuda.zip": digest(cuda)}
        self.urlopen.side_effect = [
            Response(MODEL),
            Response(server),
            Response(b"invalid" if corrupt else cuda),
        ]
        with patch.object(fetch, "WINDOWS_ASSETS", assets):
            self.invoke("--windows-cuda", error=error)
            if not error:
                self.invoke("--windows-cuda")  # Should reuse verified cached files.

    def test_windows_dependencies_and_cache(self):
        self.install()
        self.assertEqual(self.urlopen.call_count, 3)
        self.assertEqual(Path("runtime/llama-server.exe").read_bytes(), b"server")
        self.assertEqual(Path("runtime/ggml.dll").read_bytes(), b"ggml")
        self.assertEqual(Path("runtime/cudart.dll").read_bytes(), b"cuda")
        self.assertFalse(Path("runtime/other.exe").exists())

    def test_windows_cpu_uses_one_archive_and_preserves_cuda(self):
        self.install()
        cpu = zip_bytes({"bin/llama-server.exe": b"cpu", "bin/ggml.dll": b"cpu-dll"})
        name = "llama-b13409-bin-win-cpu-x64.zip"
        self.assertEqual(list(fetch.WINDOWS_CPU_ASSETS), [name])
        self.urlopen.side_effect = [Response(cpu)]
        with patch.object(fetch, "WINDOWS_CPU_ASSETS", {name: digest(cpu)}):
            self.invoke("--windows-cpu")
            self.invoke("--windows-cpu")
        request = self.urlopen.call_args.args[0]
        self.assertEqual(request.full_url, fetch.RELEASE_URL + name)
        self.assertEqual((Path("runtime/.downloads") / name).read_bytes(), cpu)
        self.assertEqual(Path("runtime/cpu/llama-server.exe").read_bytes(), b"cpu")
        self.assertEqual(Path("runtime/cpu/ggml.dll").read_bytes(), b"cpu-dll")
        self.assertEqual(Path("runtime/llama-server.exe").read_bytes(), b"server")
        self.assertEqual(Path("runtime/ggml.dll").read_bytes(), b"ggml")
        self.assertFalse(Path("runtime/cpu/cudart.dll").exists())

    def test_cpu_rejects_corrupt_zip_with_custom_model(self):
        Path("local.gguf").write_bytes(MODEL)
        self.urlopen.side_effect = [Response(b"invalid")]
        self.invoke("--windows-cpu", "--model", "local.gguf", error="SHA256")
        self.assertFalse(Path("runtime/cpu/llama-server.exe").exists())

    def test_cpu_mutually_exclusive_options(self):
        for other in ("--verify", "--windows-cuda"):
            with self.subTest(other=other):
                self.invoke("--windows-cpu", other, error="--windows-cpu")
        self.urlopen.assert_not_called()

    def test_cpu_rejects_directory_junction(self):
        # A real junction or symlink may need special privileges in Windows CI.
        Path("local.gguf").write_bytes(MODEL)
        junction = SimpleNamespace(
            st_mode=stat.S_IFDIR, st_file_attributes=stat.FILE_ATTRIBUTE_REPARSE_POINT
        )
        original = Path.lstat

        def lstat(path):
            return junction if path == Path("runtime/cpu") else original(path)

        with patch.object(Path, "lstat", lstat):
            self.invoke("--windows-cpu", "--model", "local.gguf", error="runtime link")
        self.urlopen.assert_not_called()

    def test_verify_both_archives_before_install(self):
        self.install(error="SHA256", corrupt=True)
        self.assertFalse(Path("runtime/llama-server.exe").exists())

    def test_preserve_existing_runtime_on_conflict(self):
        Path("runtime").mkdir()
        conflict = Path("runtime/cudart.dll")
        conflict.write_bytes(b"mine")
        self.install(error="SHA256")
        self.assertEqual(conflict.read_bytes(), b"mine")
        self.assertFalse(Path("runtime/llama-server.exe").exists())

    def test_reject_traversal_before_install(self):
        self.install(
            {r"subdir\..\..\outside.dll": b"malicious"}, error="Unsafe archive"
        )
        self.assertFalse(Path("outside.dll").exists())
        self.assertFalse(Path("runtime/llama-server.exe").exists())

    def test_reject_case_insensitive_name_collision(self):
        self.install({"different/GGML.dll": b"malicious"}, error="Duplicate")
        self.assertFalse(Path("runtime/llama-server.exe").exists())
