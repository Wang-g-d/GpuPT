import unittest
from gpupt.decisions import parse_input
from gpupt.rules import solve


ONE = "1D convolution on an array of size n with a mask of size m. "
TWO = "2D convolution on a square matrix of size n x n with a square mask of size m x m. "
COND = (" With stride 1, zero padding, center alignment, mask non-flipping and "
        "same-size output. Assume m=2r+1 and n>=r.")
SKIP = "Halo cells are not treated as multiplications. How many multiplications are performed?"
COUNT = SKIP.replace("not ", "")
AVERAGE = ("Including the halo, what is the average number of times each input element "
           "is read from shared memory?")
MASK = "What is the 1D convolution mask [{}] doing?"
CHOICES = ["Repeat the value", "Shift left", "Shift right", "Taking a derivative", "Weighted mean"]


def run(stem, choices, cond=COND):
    text = stem + cond + "".join(f"\n{k}. {v}" for k,v in zip("ABCDE", choices))
    return solve(parse_input(text, "single"))["answer"]


class StencilTests(unittest.TestCase):
    def test_symbolic(self):
        self.assertEqual(run(ONE + SKIP, ["m*n", "n*m-(m^2-1)/4", "m"]), "B")
        self.assertEqual(run(TWO + SKIP, ["[n*m−r*(r+1)]²", "n²*m²", "m"]), "A")
        self.assertEqual(run(TWO + COUNT, ["(n*m)^2", "m", "n"]), "A")
        self.assertEqual(run(ONE + "What is the size of P?", ["m", "n", "n*m"]), "B")
        self.assertEqual(run(TWO + "How many halo cells are there in total?",
                             ["n*n", "m*m", "(m-1)*(2n+m-1)"]), "C")
        self.assertEqual(run(ONE + AVERAGE, ["m", "(2*n*m)/(2*n+2*m-2)", "None of above"]), "B")

    def test_count_against_enumeration(self):
        # Compare the identity to actual valid input/output index pairs, including n=r.
        for r in range(1, 8):
            for n in (r, r+1, 2*r+3):
                pairs = sum(abs(i-j) <= r for i in range(n) for j in range(n))
                self.assertEqual(pairs, n*(2*r+1)-r*(r+1))

    def test_mask_properties(self):
        for i, values in enumerate(["0 0 1 0 0", "0 0 1", "1 0 0", "-1/2 0 1/2", "1/4 1/2 1/4"]):
            self.assertEqual(run(MASK.format(values), CHOICES), "ABCDE"[i])
        for values in ("1 1 1", "0 1", "-1/0 0 1", "-1/4 1 1/4", "0 0 0 0 1"):
            self.assertFalse(run(MASK.format(values), CHOICES))

    def test_reject_ambiguous(self):
        for cond in (COND+" Stride 2.", COND.replace("stride 1", "stride 1.5"),
                     COND.replace("non-flipping", "flipped"), COND.replace("n>=r", "n<r"),
                     COND+" Circular padding.", COND+" Use dilation 2.", COND+" Only one row."):
            self.assertFalse(run(TWO + SKIP, ["m", "n", "(n*m-r*(r+1))^2"], cond))
        self.assertFalse(run(ONE + SKIP, ["n*m-r*(r+1)", "n*m-(m^2-1)/4", "n"]))
        self.assertFalse(run(ONE + COUNT, ["n*m", "n", "use Python()"]))
        self.assertFalse(run(ONE + AVERAGE, ["m", "n*m/(n+m-1)", "n*m/(m+n-1)"]))
        self.assertFalse(run(ONE + AVERAGE, ["m", "n*m*(n-r)/(n*n+n*m-n-r*n-r*m+r)", "n"]))
        self.assertFalse(run(TWO + SKIP, ["[n*m-r*(r+1))²", "n", "m"]))
        self.assertFalse(run(ONE + COUNT, ["n*m", "n", "m"], COND + " Repeat twice."))
        self.assertFalse(run(ONE + COUNT, ["n*m", "n", "m"], COND.replace("m=2r+1", "m=2r")))
