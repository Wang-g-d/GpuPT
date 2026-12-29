"""OCR layout tests do not require a camera, model files or inference libraries."""

import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

from gpupt import ocr
from gpupt.decisions import parse_input


def lines(*values):
    return [
        ocr.OCRLine(value, 0.98, (0, 40 * i, 240, 40 * i + 38))
        for i, value in enumerate(values)
    ]


class OCRChecks(unittest.TestCase):
    def test_remove_neighbors_preserve_code(self):
        data = lines(
            "a header", "(D) an earlier choice", "2.Inspect the declarations",
            "and pick the matching type.", "(A)size_t", "(B)(void *）buffer", "(C)*cursor",
            "(D)(void**)&scratch", "Explanation: optional", "3. a different question",
            "A. next", "B. next", "C. next",
        )
        result = ocr.draft(data, "single")
        self.assertTrue(result.valid)
        q = parse_input(result.text, result.kind)
        self.assertEqual(q.labels, "ABCD")
        self.assertIn("B. (void *)buffer", q.bare)
        self.assertIn("D. (void**)&scratch", q.bare)
        self.assertNotIn("optional", str(result.as_dict()))
        self.assertNotIn("next", q.bare)
        self.assertNotIn("choice", q.bare)
        self.assertTrue(result.warnings)
        self.assertEqual(ocr.draft(data, "single", 3).lines[0].text, "a different question")
        with self.assertRaises(ValueError):
            ocr.draft(data, "single", "8")

    def test_type_is_explicit(self):
        for kind, tag in (("single", "【单选题】"), ("multi", "[Select all that apply.]"),
                          ("variable", "(不定项)")):
            with self.subTest(kind=kind):
                data = lines(tag + "题干", "（Ａ）甲", "B、乙", "C：丙")
                result = ocr.draft(data)
                self.assertTrue(result.valid)
                self.assertEqual(result.kind, kind)
                self.assertEqual(result.text, "题干\nA. 甲\nB. 乙\nC. 丙")
        raw = lines("How many?", "A. 1", "B. 2", "C. 3")
        self.assertFalse(ocr.draft(raw).valid)
        self.assertIsNone(ocr.draft(raw).kind)
        manual = ocr.draft(lines("[Select one.] Question?", "A. x B. y C. z"), "multi")
        self.assertTrue(manual.valid)
        self.assertEqual(manual.kind, "multi")
        self.assertTrue(manual.warnings)

    def test_no_truncation_or_code_rewrites(self):
        stem = "Shared memory " * 95 + "if (i <= N && j != 0)"
        result = ocr.draft(
            lines("第5题 " + stem, "A", "d-A", "B)", "threadldx.x", "C. P[3]", "解析：忽略"),
            "single", "5"
        )
        self.assertTrue(result.valid)
        self.assertIn(stem, result.text)
        self.assertIn("A. d-A\nB. threadldx.x\nC. P[3]", result.text)
        self.assertNotIn("解析", result.text)
        self.assertGreater(len(result.text), 800)

    def test_incomplete_labels_never_repaired(self):
        for choices in [
            ["A. x", "C. z", "D. w"],
            ["A. x", "B. y", "B. z"],
            ["A. x", "B. y", "C."],
            ["A. x", "B. y", "C. z", "D. w", "E. u", "F. v"],
        ]:
            with self.subTest(choices=choices):
                item = ocr.draft(lines("Question?", *choices), "multi")
                self.assertFalse(item.valid)
                self.assertTrue(item.warnings)
        with self.assertRaises(ValueError):
            ocr.draft([], "single")

    def test_scores_and_option_lines(self):
        data = lines("Choose the result", "A. 0.1 B. 1.2 C. 3.4")
        data[0] = ocr.OCRLine(data[0].text, 0.57, data[0].box)
        result = ocr.draft(data, "single")
        self.assertTrue(result.valid)
        self.assertIn("57%", str(result.warnings))
        self.assertIn("A. 0.1\nB. 1.2\nC. 3.4", result.text)
        self.assertEqual(result.as_dict()["lines"][0]["box"], data[0].box)

    def test_cli_json_and_unconfirmed_exit(self):
        rows = lines("What?", "(A) one", "(B) two", "(C) three")
        with patch.object(ocr.OCR, "recognize", return_value=ocr.draft(rows, "multi")), \
                redirect_stdout(io.StringIO()) as dst:
            ocr.main(["photo.png", "--json", "--kind", "multi"])
            item = json.loads(dst.getvalue())
            self.assertEqual(item["kind"], "multi")
            self.assertTrue(item["valid"])
            self.assertNotIn("gold", item)
            self.assertEqual(parse_input(item["q"], item["kind"]).labels, "ABC")
        with patch.object(ocr.OCR, "recognize", return_value=ocr.draft(rows)), \
                redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()), \
                self.assertRaises(SystemExit) as exit_status:
            ocr.main(["photo.png"])
            self.fail("Missing type should not pass the CLI")
        self.assertEqual(exit_status.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
