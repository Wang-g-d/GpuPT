"""Exercise lecture installation without requesting the release assets."""

import io
import stat
import tempfile
import unittest
import zipfile
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from gpupt import materials
from tests.test_fetch import Response, digest, zip_bytes


class LectureTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name) / "lecture"
        self.slides = self.directory / "slides"
        self.entries = {"slides/slide_0001.png": b"first", "slides/slide_0002.png": b"second"}
        self.pdf = b"lecture"
        self.archive = zip_bytes(self.entries)
        assets = {
            "lecture.pdf": (digest(self.pdf), len(self.pdf)),
            "lecture-slides.zip": (digest(self.archive), len(self.archive)),
        }
        settings = patch.multiple(materials, SLIDE_COUNT=2, ASSETS=assets)
        settings.start()
        self.addCleanup(settings.stop)
        network = patch("urllib.request.urlopen", side_effect=AssertionError("Unexpected request"))
        self.urlopen = network.start()
        self.addCleanup(network.stop)

    def test_download_then_restore_missing_image_offline(self):
        self.urlopen.side_effect = [Response(self.pdf), Response(self.archive)]
        args = ["--lecture", "--directory", str(self.directory)]
        with redirect_stdout(io.StringIO()):
            materials.main(args)
            (self.slides / "slide_0001.png").unlink()
            materials.main(args)
        urls = [call.args[0].full_url for call in self.urlopen.call_args_list]
        self.assertEqual(urls, [materials.RELEASE_URL + name for name in materials.ASSETS])
        self.assertEqual((self.directory / "lecture.pdf").read_bytes(), self.pdf)
        for name, data in self.entries.items():
            self.assertEqual((self.directory / name).read_bytes(), data)

    def test_conflicting_slide_preserved_before_adding_others(self):
        self.slides.mkdir(parents=True)
        (self.directory / "lecture.pdf").write_bytes(self.pdf)
        (self.directory / "lecture-slides.zip").write_bytes(self.archive)
        conflict = self.slides / "slide_0002.png"
        conflict.write_bytes(b"edited")
        with self.assertRaisesRegex(ValueError, "Conflicting slide"):
            materials.install_lecture(self.directory)
        self.assertEqual(conflict.read_bytes(), b"edited")
        self.assertFalse((self.slides / "slide_0001.png").exists())

    def test_corrupt_cached_zip_refused(self):
        self.directory.mkdir()
        (self.directory / "lecture.pdf").write_bytes(self.pdf)
        (self.directory / "lecture-slides.zip").write_bytes(b"X" * len(self.archive))
        with self.assertRaisesRegex(ValueError, "SHA256"):
            materials.install_lecture(self.directory)
        self.assertFalse(self.slides.exists())

    def test_invalid_members_refused(self):
        self.directory.mkdir()
        link = zipfile.ZipInfo("slides/slide_0002.png")
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        for name in ("slides/../escaped.png", "slides/slide_0003.png", link):
            with self.subTest(name=name):
                payload = zip_bytes({"slides/slide_0001.png": b"first", name: b"second"})
                (self.directory / "lecture-slides.zip").write_bytes(payload)
                with self.assertRaisesRegex(ValueError, "Unexpected entries"):
                    materials._unpack(self.directory)
                self.assertFalse(self.slides.exists())
                self.assertFalse((self.directory / "escaped.png").exists())
