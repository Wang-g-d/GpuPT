"""Headless tests for the image intake and explicit submission boundary."""

from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from gpupt import gui


class DesktopTests(unittest.TestCase):
    def test_desktop_device_defaults_and_explicit_overrides(self):
        for cpu, layers, mode, profile, expected in (
            (False, None, None, None, ("retry", "original", 4)),
            (True, None, None, None, ("whole", "fast", 1)),
            (False, 0, None, None, ("whole", "fast", 1)),
            (True, None, "retry", "quality", ("retry", "quality", 1)),
            (False, None, "grounded", "balanced", ("grounded", "balanced", 4)),
        ):
            args = SimpleNamespace(cpu=cpu, gpu_layers=layers, mode=mode, profile=profile,
                                   server="unused", slots=None, ctx=6144, threads=6)
            gui.desktop_defaults(args)
            self.assertEqual((args.mode, args.profile, args.slots), expected)

    def test_retry_status_explains_fallback_or_change(self):
        result = dict(mode="retry", calls=5, seconds=2, grounded_answer="AB", answer="ABC",
                      retry={"valid": True})
        self.assertIn("初答为 AB", gui.result_text(result))
        result.update(answer="AB", retry={"valid": False})
        self.assertIn("保留初答", gui.result_text(result))

    def test_coordinate_mapping(self):
        size = (1600, 800)
        view = gui.fit(size, (400, 500))
        self.assertEqual(view, (0, 150, 400, 200))
        self.assertEqual(
            gui.crop_box((300, 300), (40, 170), size, view), (160, 80, 1200, 600)
        )
        self.assertEqual(
            gui.crop_box((-15, -2), (900, 500), size, view), (0, 0, 1600, 800)
        )
        for end in [(100, 130), (10, 205)]:
            with self.assertRaises(ValueError):
                gui.crop_box((10, 5), end, size, view)

    def test_camera_released_even_on_failure(self):
        camera = Mock()
        camera.read.return_value = False, None
        fake_cv = Mock()
        fake_cv.VideoCapture.return_value = camera
        with patch.dict("sys.modules", {"cv2": fake_cv, "PIL": Mock()}):
            with self.assertRaises(RuntimeError):
                gui.capture(2)
        fake_cv.VideoCapture.assert_called_once_with(2)
        camera.release.assert_called_once_with()

    def test_recognition_is_a_draft(self):
        desk = gui.Desk.__new__(gui.Desk)
        desk.status, desk.editor, desk.replace_text, desk.run = (Mock() for _ in range(4))
        desk.draw = Mock()
        lines = [SimpleNamespace(score=0.8, box=(10, 20, 160, 40)), SimpleNamespace(score=0.91)]
        draft = SimpleNamespace(text="Stem\nA. a\nB. b\nC. c", kind=None, warnings=["核对 *"], lines=lines)
        desk.recognized(draft)
        desk.replace_text.assert_called_once_with(draft.text, None, ["核对 *"])
        self.assertEqual(desk.low_boxes, [(10, 20, 160, 40)])
        desk.run.assert_not_called()
        desk.kind = Mock()
        desk.kind.get.return_value = "请选择"
        desk.editor.get.return_value = draft.text
        desk.solve()
        desk.run.assert_not_called()
        desk.kind.get.return_value = "单选"
        desk.runtime, desk.profile, desk.mode, desk.invalidate = (Mock() for _ in range(4))
        desk.profile.get.return_value = "fast"
        desk.mode.get.return_value = "whole"
        desk.editor.get.return_value = "Corrected\nA. a\nB. b\nC. c"
        desk.solve()
        desk.run.assert_called_once()
        question, mode = desk.run.call_args.args[-2:]
        self.assertEqual(mode, "whole")
        self.assertEqual(question.kind, "single")
        self.assertEqual(question.bare, desk.editor.get.return_value)

    def test_uncertainty_remains_visible(self):
        result = dict(mode="review", calls=5, seconds=3, forced=1, needs_review=True)
        text = gui.result_text(result)
        self.assertIn("待人工复核", text)
        self.assertIn("强制收尾 1 次", text)
