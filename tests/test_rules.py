"""Dispatch, rotation and abstention checks using synthetic inputs."""

import re
import unittest
from itertools import permutations
from unittest.mock import patch

from gpupt.decisions import parse_input
from gpupt.rules import solve


STEM = (
    "An SM has a maximum of 8 blocks and 2048 threads. Each block has 192 threads. "
    "What is the highest occupancy per SM?"
)
SIMPLE = "Pick one value.\nA. One\nB. Two\nC. Three\nD. Four"


class RuleDispatchTests(unittest.TestCase):
    def test_permutations(self):
        for pair in (
            "a maximum of 8 blocks and 2048 threads",
            "up to 2048 threads and 8 blocks",
        ):
            for n in (128, 192, 256, 512):
                stem = STEM.replace("192", str(n)).replace(
                    "a maximum of 8 blocks and 2048 threads", pair
                )
                correct = f"{100 * min(8, 2048 // n) * n / 2048:g}%"
                for opts in permutations([correct, "27%", "47%", "63%"]):
                    text = stem + "".join(f"\n{k}. {v}" for k, v in zip("ABCD", opts))
                    result = solve(parse_input(text, "single"))
                    self.assertEqual(result["answer"], "ABCD"[opts.index(correct)])
                    self.assertEqual(result["rotations"], 3)

    def test_missing_or_inconsistent_resource_limits(self):
        for stem in (
            STEM.replace("2048", "unknown"),
            STEM.replace("Each block", "Block size is 32. Each block"),
        ):
            result = solve(parse_input(stem + "\nA. 75%\nB. 25%\nC. 100%", "single"))
            self.assertEqual(result["answer"], "")

    def test_course_only(self):
        text = (
            "Compare OpenCL and CUDA. Which analogy works?\n"
            "A. Workitem in OpenCL is like block in CUDA.\n"
            "B. NDRange in OpenCL is like grid in CUDA.\n"
            "C. Workgroup in OpenCL is like thread in CUDA."
        )
        result = solve(parse_input(text, "single"), original_only=True)
        self.assertEqual(result["answer"], "B")
        self.assertEqual(result["sources"], ["course"])
        for kind in ("multi", "variable"):
            self.assertEqual(
                solve(parse_input(text, kind), original_only=True)["answer"], ""
            )

    def test_mapping_extension(self):
        q = parse_input(
            "For a tiled 1D convolution, output tile width is 31 and mask width is 7. "
            "What is the input tile width?\nA. 32\nB. 37\nC. 38",
            "single",
        )
        self.assertEqual(solve(q, original_only=True)["answer"], "")
        self.assertEqual(solve(q)["answer"], "B")

    def test_unstable_position(self):
        with patch("gpupt.rules.course", return_value={"answer": "A"}):
            result = solve(parse_input(SIMPLE, "single"))
        self.assertIn("course:rotation", result["rejected"])
        self.assertEqual(result["answer"], "")

    def test_rule_conflict(self):
        def pick(text, word):
            return {"answer": re.search(r"(?m)^([A-D])\. " + word, text)[1]}

        with (
            patch("gpupt.rules.course", lambda q: pick(q.tagged, "One")),
            patch("gpupt.rules.mapping.solve", lambda text: pick(text, "Two")),
        ):
            result = solve(parse_input(SIMPLE, "single"))
        self.assertIn("conflict", result["rejected"])
        self.assertEqual(result["answer"], "")

    def test_negative_stem_bypasses_positive_only_solvers(self):
        q = parse_input(
            SIMPLE.replace("Pick one value.", "Which value is incorrect?"), "single"
        )
        with patch(
            "gpupt.rules.mapping.solve",
            side_effect=AssertionError("Unexpected dispatch"),
        ):
            self.assertEqual(solve(q)["answer"], "")

    def test_limit_and_bitmap_exception(self):
        for prefix in ("x" * 24000, "8" * 25, "1" * 33):
            result = solve(parse_input(prefix + SIMPLE, "single"))
            self.assertEqual(result, {"answer": "", "rejected": ["input_size"]})
        for width in (32, 64):
            result = solve(parse_input("0" * width + SIMPLE, "single"))
            self.assertNotIn("input_size", result["rejected"])
