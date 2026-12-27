import unittest
from fractions import Fraction
from itertools import product

from gpupt import simt


def question(stem, options):
    return (
        stem + "\n" + "\n".join(chr(65 + i) + ". " + v for i, v in enumerate(options))
    )


class SimtTest(unittest.TestCase):
    def test_grid_against_exhaustive(self):
        for x, y, bx, by, w in product(
            [1, 7, 16, 19], [2, 9, 16], [2, 8], [2, 7], [4, 8, 32]
        ):
            expected = 0
            for start_x in range(0, x, bx):
                for start_y in range(0, y, by):
                    mask = [
                        start_x + i < x and start_y + j < y
                        for j in range(by)
                        for i in range(bx)
                    ]
                    for i in range(0, len(mask), w):
                        expected += 0 < sum(mask[i : i + w]) < len(mask[i : i + w])
            self.assertEqual(simt.grid_divergence(x, y, bx, by, w), expected)

    def test_uniform_predicate(self):
        stem = "A 16-thread block is divided into two 8-thread warps. Which predicate ensures no path divergence?"
        options = ["threadIdx.x < 7", "threadIdx.x < 8", "threadIdx.x % 2 == 0"]
        self.assertEqual(simt.solve(question(stem, options))["answer"], "B")
        self.assertEqual(
            simt.solve(question(stem, options[1:] + options[:1]))["answer"], "A"
        )
        self.assertIsNone(simt.solve(question(stem, options + ["launch()"])))
        self.assertIsNone(
            simt.solve(question(stem, ["lane < 9", "lane < 8", "lane < 7"]))
        )
        self.assertEqual(
            simt.solve(question(stem, ["lane < 9", "lane < 6", "lane < 7"]))["answer"],
            "A",
        )

    def test_nested(self):
        # One full eight-lane warp, four lanes in the second. The common path
        # costs two instructions and the two nested paths cost three and one.
        def utilization(mode):
            return simt.nested_utilization(12, 8, 2, 3, 1, mode)

        self.assertEqual(utilization("maximum"), Fraction(8 * 6 + 4 * 2, 8 * 6 + 8 * 2))
        self.assertEqual(utilization("minimum"), Fraction(32, 96))
        self.assertEqual(utilization("dwf_one_deep"), Fraction(32, 64))
        with self.assertRaises(ValueError):
            simt.nested_utilization(0, 8, 2, 3, 1, "minimum")
        self.assertEqual(simt.path_utilization([(8, 2), (0, 4)], 8), 1)

    def test_structured_join(self):
        stem = """[Select all that apply.] Consider a warp size of 8.
int N = 4;
__global__ void branch()
{
 int t = threadIdx.x; // PC = L
 if (t < N) // PC = M
 {
   if (t != 3) // PC = P
   {
   }
   else // PC = R
   {
   } // PC = T
 }
 else // PC = W
 {
 }
 __syncthreads(); // PC = Z
}
SIMT stack. """
        ans = simt.solve(
            question(
                stem + "Which instructions are reconvergence PC?", ["T", "M", "P", "Z"]
            )
        )
        self.assertEqual(ans["answer"], "AD")
        self.assertEqual(ans["fields"]["divergence_count"], 2)
        mask = stem + "What is active mask for instruction R?"
        self.assertEqual(
            simt.solve(question(mask, ["00000000", "00010000", "11111111"]))["answer"],
            "B",
        )
        self.assertIsNone(
            simt.solve(question(mask, ["00001000", "00010000", "11111111"]))
        )
        self.assertIsNone(
            simt.solve(
                question(mask.replace("t < N", "t < data[t]"), ["00", "01", "11"])
            )
        )

    def test_unsafe_options_and_duplicates(self):
        stem = (
            "Given that a warp size is 16, each thread block contains 17 threads, "
            "and a grid consists of 3 such thread blocks, how many warps are formed in total?"
        )
        self.assertEqual(simt.solve(question(stem, ["2", "6", "4"]))["answer"], "B")
        for unknown in ["print(2)", "2**99999999", "a / 0", "3*2", "6"]:
            self.assertIsNone(simt.solve(question(stem, ["6", unknown, "2"])))
        self.assertIsNone(simt.solve("A branch diverges. How many warps?\nA. 1\nB. 2"))

    def test_compaction_and_slices(self):
        stem = (
            "Two 8-lane warps on the same PC have 5 and 7 active threads. "
            "Assuming arbitrary reorganization, what is the minimum number of new warps?"
        )
        self.assertEqual(simt.solve(question(stem, ["1", "3", "2"]))["answer"], "C")
        stem = (
            "A 16-thread warp is partitioned into 4-thread slices. One non-empty slice per clock cycle. "
            "Active lanes are 0, 2, 8, 15. How many clock cycles?"
        )
        self.assertEqual(simt.solve(question(stem, ["3", "2", "1"]))["answer"], "A")


if __name__ == "__main__":
    unittest.main()
