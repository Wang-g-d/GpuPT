import unittest

from gpupt.mapping import bank_profile, launch, mixed_warps, solve, tile_input


def quiz(stem, *options):
    return stem + "".join(f"\n{key}. {text}" for key, text in zip("ABCDE", options))


class GeometryTests(unittest.TestCase):
    def test_last_block(self):
        g = launch(33, 17, 16, 8)
        self.assertEqual((g["blocks"], g["valid_last"], g["invalid_last"]), (9, 1, 127))
        self.assertEqual(launch(32, 24, 16, 8)["invalid_last"], 0)
        self.assertEqual(mixed_warps(16, 8, 10, 5), 3)
        self.assertEqual(mixed_warps(32, 8, 32, 5), 0)
        self.assertEqual(mixed_warps(7, 1, 7, 1), 0)
        with self.assertRaises(ValueError):
            launch(10, 0, 2, 4)

    def test_tile_and_bank_shapes(self):
        self.assertEqual(tile_input((6, 7), (3, 3), 2, 2), (15, 17))
        self.assertEqual(tile_input((7,), (5,)), (11,))
        self.assertEqual(bank_profile([0] * 32), (1, 1))
        self.assertEqual(bank_profile(range(0, 32 * 32, 32)), (1, 32))
        self.assertEqual(bank_profile(range(0, 32 * 33, 33)), (32, 1))

    def test_parameter_variants(self):
        stem = "For a tiled 1D convolution, output tile width is 96 and mask width is 9. What is the input tile width?"
        self.assertEqual(solve(quiz(stem, 104, 109, 121))["answer"], "A")
        self.assertEqual(
            solve(quiz(stem.replace("96", "128"), 135, 144, 136))["answer"], "C"
        )
        self.assertEqual(
            solve(quiz("卷积输出块宽为8，卷积核宽为3，输入块宽？", 10, 11, 12))[
                "answer"
            ],
            "A",
        )
        self.assertEqual(
            solve(
                quiz(
                    "Width 33, height 17. Block size 16x8. How many valid threads in the last block?",
                    3,
                    1,
                    127,
                )
            )["answer"],
            "B",
        )
        self.assertEqual(
            solve(
                quiz(
                    "Shared memory has 16 banks with 32-bit words. 16 lanes read indices 4 × lane. What is the conflict degree?",
                    "2-way",
                    "4-way",
                    "8-way",
                )
            )["answer"],
            "B",
        )

    def test_banks_multiple(self):
        stem = "Shared float tiles use 16 banks selected by element index modulo 16. 16 threads read adjacent rows of a fixed column. Which row spacing puts each thread in a different bank?"
        q = quiz(stem, "17 elements", "18 elements", "19 elements")
        self.assertEqual(solve("[Select all that apply.] " + q)["answer"], "AC")
        self.assertIsNone(solve("[Select one.] " + q))

    def test_abstain(self):
        self.assertIsNone(solve("Which block is larger?"))
        self.assertIsNone(
            solve(quiz("How many valid threads are in the last block?", 12, 16))
        )
        q = "1D convolution with output tile width 50 and mask width 3. What is the input tile width?"
        for options in [
            (51, 53),
            (52, 52),
            (52, "A or B"),
            ("x()", "52"),
            ("52", "3/0"),
            ("26+25=52", 50),
        ]:
            self.assertIsNone(solve(quiz(q, *options)))
        self.assertIsNone(
            solve(
                quiz(
                    "1D convolution, length 20. How many complete windows with no padding?",
                    16,
                    18,
                )
            )
        )

    def test_unit_stride(self):
        stem = """[Select all that apply.] Which arrays have coalesced access? Within a warp x is continuous and the row index is fixed. Same-address broadcast does not count as consecutive elements.
        __global__ void k(float* x, float* y, float* z, int stride) {
            int r=blockIdx.y*blockDim.y+threadIdx.y;
            int col=blockIdx.x*blockDim.x+threadIdx.x;
            z[r*stride+col] = x[r*stride+3]+y[2*col];
        }"""
        opts = ["x[r*stride+3]", "y[2*col]", "z[r*stride+col]", "neither"]
        self.assertEqual(solve(quiz(stem, *opts))["answer"], "C")
        self.assertEqual(
            solve(
                quiz(stem.replace("2*col", "col"), opts[0], "y[col]", opts[2], opts[3])
            )["answer"],
            "BC",
        )
        self.assertIsNone(
            solve(
                quiz(
                    stem.replace("2*col", "stride*col"),
                    opts[0],
                    "y[stride*col]",
                    opts[2],
                    opts[3],
                )
            )
        )
        self.assertIsNone(solve(quiz(stem.replace("z[r", "col+=2; z[r"), *opts)))

    def test_grid_threads(self):
        s = "The vector length is 999, each thread calculates one output element, block size is 256 threads. Launch a minimum number of blocks. How many threads will be in the grid?"
        self.assertEqual(solve(quiz(s, 999, 1024, 768))["answer"], "B")
        self.assertEqual(
            solve(quiz(s.replace("999", "513"), 999, 1024, 768))["answer"], "C"
        )

    def test_units_and_axes(self):
        s = "2D convolution, 8x8 output tile, 3x3 mask. What is the input tile width?"
        self.assertEqual(solve(quiz(s, 10, 100, 8))["answer"], "A")
        self.assertIsNone(solve(quiz(s.replace("8x8", "8x6"), 10, 80, 8)))
        s = s.replace(
            "What is the input tile width", "How many elements are in each input tile"
        )
        self.assertEqual(solve(quiz(s, 10, 100, 8))["answer"], "B")
        t = "A block stores two 16x16 float tiles with no padding and no double buffering. How much shared memory is required?"
        self.assertEqual(solve(quiz(t, "512 B", "1024 B", "2048 B"))["answer"], "C")
        self.assertIsNone(solve(quiz(t, "2 KiB", "2048 KiB", "4 KiB")))
        self.assertIsNone(
            solve(quiz(t.replace("How much", "How many elements of"), 512, 1024, 2048))
        )


if __name__ == "__main__":
    unittest.main()
