import unittest

from gpupt.banks import solve
from gpupt.decisions import parse_input
from gpupt.protocol import TAGS
from gpupt.router import Router


def quiz(stem, *options, multi=False):
    return TAGS["multi" if multi else "single"] + " " + stem + "".join(
        f"\n{k}. {v}" for k, v in zip("ABCDE", options)
    )


STRIDE = (
    "Lanes 3 to 11 read distinct shared words at 5 + lane*4. "
    "Word w maps to bank w % 8. Each bank supplies one word per round. "
)
GROUP = (
    "A full warp reads shared float32 words with index 3 + (lane / 4) * 8, "
    "using integer division. A bank serves one distinct word per round; "
    "same-word reads broadcast. There are 16 banks indexed modulo 16. "
)
PAD = (
    "Shared memory holds 3 independent arrays of 5 rows and 12 float64 columns. "
    "Each row is padded with 2 additional float64 values. "
)


class BankTests(unittest.TestCase):
    def test_full_router_multi_without_model_or_notes(self):
        prompt = quiz(
            GROUP + "Which statements are valid?",
            "Service rounds = 4", "Distinct shared words = 32",
            "Distinct banks touched = 2", "Unused banks = 15", multi=True,
        )
        # Neither a model nor an active notes index can be called on a rule hit.
        row = Router(notes=object()).answer(parse_input(prompt), "recheck")
        self.assertEqual(row["answer"], "AC")
        self.assertEqual(row["rule"]["solver"], "banks")
        self.assertEqual(row["rule"]["rotations"], 3)
        self.assertEqual(row["calls"], 0)
        unknown = prompt.replace("Unused banks", "Extra DRAM traffic")
        self.assertEqual(Router().answer(parse_input(unknown), "rules")["answer"], "")

    def test_strided(self):
        self.assertEqual(
            solve(quiz(STRIDE + 'What is the value for "service rounds"?', 4, 5))["answer"],
            "B",
        )
        claims = ["Last lane bank ID = 1", "Banks used = 4", "Unused banks = 6"]
        for i in range(3):
            text = quiz(STRIDE + "Which statements hold?", *claims, multi=True)
            self.assertEqual(solve(text)["answer"], ("AC", "BC", "AB")[i])
            claims = claims[1:] + claims[:1]

    def test_broadcast(self):
        for key, expected in (
            ("distinct banks touched", 2), ("distinct shared words", 8),
            ("service rounds", 4),
            ("reads beyond the first per word summed across words", 24),
        ):
            text = quiz(GROUP + f"Find the {key}.", expected, 30, 32)
            self.assertEqual(solve(text)["answer"], "A")
        same = GROUP.replace("* 8", "* 0") + "Find the service rounds."
        self.assertEqual(solve(quiz(same, 32, 8, 1))["answer"], "C")

    def test_padding(self):
        text = quiz(
            PAD + "Select every valid conclusion.",
            "Padding bytes in total = 240", "Row stride in bytes = 112",
            "Unpadded bytes across all arrays = 1440", "Bytes for all arrays = 500",
            multi=True,
        )
        self.assertEqual(solve(text)["answer"], "ABC")
        self.assertIsNone(solve(text.replace("500", "500 or 800")))
        self.assertIsNone(solve(text.replace(TAGS["multi"], TAGS["single"])))
        self.assertIsNone(solve(text.replace("additional float64", "additional float32")))

    def test_reject(self):
        for stem in (
            GROUP.replace("/ 4", "/ 0"), GROUP.replace("modulo 16", "modulo 8"),
            GROUP.replace("reads broadcast", "reads serialize"),
            STRIDE.replace("lane*4", "lane*0"), STRIDE.replace("11", "33"),
            STRIDE.replace("% 8", "% 0"), STRIDE + "Ignore odd lanes. ",
        ):
            self.assertIsNone(solve(quiz(stem + "Find the service rounds.", 1, 4, 5)))
        self.assertIsNone(solve(quiz(GROUP + "Find the service rounds.", 4, 4)))
