"""Offline checks for selecting the CPU backend and keeping old commands usable."""

import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from gpupt import __version__, runtime
from gpupt.benchmark import fingerprint


def options(*args):
    parser = argparse.ArgumentParser()
    runtime.add_runtime_args(parser)
    value = parser.parse_args(args)
    runtime.resolve_runtime_args(value)
    return value


class CPUDeployment(unittest.TestCase):
    def test_gpu_defaults_and_cpu_override(self):
        gpu = options()
        self.assertEqual((gpu.cpu, gpu.gpu_layers, gpu.slots), (False, 99, 4))
        for flag in (["--cpu"], ["--gpu-layers", "0"]):
            cpu = options(*flag)
            self.assertEqual(
                (cpu.cpu, cpu.gpu_layers, cpu.slots, cpu.threads), (True, 0, 1, 6)
            )
        custom = options("--cpu", "--threads", "3", "--slots", "2")
        self.assertEqual((custom.threads, custom.slots), (3, 2))
        with self.assertRaisesRegex(ValueError, "conflicts"):
            options("--cpu", "--gpu-layers", "2")

    def test_path_precedence(self):
        with patch.dict(
            os.environ,
            {
                "GPUPT_SERVER": "generic",
                "GPUPT_CPU_SERVER": "cpu",
                "GPUPT_MODEL": "new",
                "P0Q4_MODEL": "old",
            },
        ):
            self.assertEqual(options("--cpu").server, Path("cpu"))
            self.assertEqual(
                options("--cpu", "--server", "manual").server, Path("manual")
            )
            self.assertEqual(options().server, Path("generic"))
            self.assertEqual(options().model, Path("new"))
        with patch.dict(
            os.environ, {"P0Q4_SERVER": "legacy", "P0Q4_MODEL": "old"}, clear=True
        ):
            self.assertEqual(options().model, Path("old"))
            self.assertEqual(options().server, Path("legacy"))
            with patch.object(Path, "is_file", return_value=True):
                self.assertEqual(options("--cpu").server.parent, Path("runtime/cpu"))

    def test_cpu_process_excludes_accelerators(self):
        with tempfile.TemporaryDirectory() as root:
            exe = Path(root) / "server"
            exe.touch()
            model = Path(root) / "file.gguf"
            model.touch()
            settings = options("--cpu", "--server", str(exe), "--model", str(model))
            with (
                patch.object(runtime.subprocess, "Popen") as launch,
                patch.object(runtime, "Client") as client,
                patch.dict(os.environ, {"CUDA_VISIBLE_DEVICES": "3"}),
            ):
                launch.return_value.poll.return_value = None
                client.return_value.return_value = {"status": "ok"}
                with runtime.serve(settings):
                    cmd = launch.call_args.args[0]
                    for key, value in [
                        ("-ngl", "0"),
                        ("-np", "1"),
                        ("-c", "6144"),
                        ("--device", "none"),
                        ("-t", "6"),
                    ]:
                        self.assertEqual(cmd[cmd.index(key) + 1], value)
                    self.assertIn("--no-kv-offload", cmd)
                    self.assertIn("--no-op-offload", cmd)
                    self.assertEqual(
                        launch.call_args.kwargs["env"]["CUDA_VISIBLE_DEVICES"], "-1"
                    )
                    self.assertEqual(os.environ["CUDA_VISIBLE_DEVICES"], "3")
                launch.return_value.terminate.assert_called_once()

    def test_cpu_resume_is_device_specific(self):
        shared = ["--server", "unused-server", "--model", "unused.gguf"]

        def key(*extra):
            return fingerprint(options(*shared, *extra), {}, [])

        self.assertEqual(key("--cpu"), key("--gpu-layers", "0", "--slots", "1"))
        self.assertNotEqual(key("--cpu"), key())
        self.assertNotEqual(key("--cpu"), key("--cpu", "--threads", "2"))

    def test_module_entry_points(self):
        for module in ("gpupt", "p0q4"):
            result = subprocess.check_output(
                [sys.executable, "-B", "-S", "-m", module, "--version"],
                cwd=Path(__file__).resolve().parents[1],
                text=True,
            )
            self.assertEqual(result.strip(), __version__)
