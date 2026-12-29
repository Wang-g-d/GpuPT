"""Synthetic, parameterized tile-load and segmented-vector questions."""

import unittest

from gpupt.tiles import max_mixed_loads, solve


def quiz(stem, *options):
    return "[Select one.] " + stem + "".join(
        f"\n{k}. {o}" for k, o in zip("ABCDE", options)
    )


class TileTests(unittest.TestCase):
    def check_rotations(self, stem, target, *others):
        choices = [target, *others]
        for i in range(len(choices)):
            q = quiz(stem, *choices)
            self.assertEqual(solve(q)["answer"], "ABCDE"[i], q)
            choices = choices[-1:] + choices[:-1]
        self.assertIsNone(solve(q.replace("one.", "all that apply.")))

    def test_exact_input_fraction(self):
        for t in (4, 8, 16, 32):
            stem = (
                f"For a tiled matrix-matrix multiplication using a {t}×{t} tile, "
                "what is the reduction of memory bandwidth usage for input matrices A and B?"
            )
            suffix = " of the original usage"
            self.check_rotations(stem, f"1/{t}" + suffix, "1/3" + suffix, "2/3" + suffix)
            self.assertIsNone(solve(quiz(stem, 1, f"1/{t}", 3)))
            self.assertIsNone(solve(quiz(stem, f"1/{t}" + suffix, f"2/{2*t}" + suffix)))
            for bad in ("except", "transposed", "padded", "using a 2x2 block"):
                self.assertIsNone(solve(quiz(stem + " " + bad, "1/3" + suffix, f"1/{t}" + suffix)))

    def test_load_divergence(self):
        for n, t, mixed in ((35, 8, 2), (48, 16, 0), (77, 16, 8), (15, 32, 15)):
            stem = (
                f"Tiled matrix multiplication uses {t} x {t} tiles for square matrices of {n}x{n}. "
                "Within each thread block, what is the maximum number of warps with control "
                "divergence due to boundary conditions when loading A tiles?"
            )
            self.check_rotations(stem, mixed, 63, 37)
            for bad in ("warp size 16", "column-major", "last block", "according to the figure"):
                self.assertIsNone(solve(quiz(stem + " " + bad, mixed, 63)))
        self.assertEqual(max_mixed_loads(1025, 32), 32)
        self.assertEqual(max_mixed_loads(1, 32), 1)
        with self.assertRaises(ValueError):
            max_mixed_loads(512, 33)

    def test_per_element(self):
        stem = (
            "Matrix multiplication on N x N matrices. Tiles of size T x T are used. T divides N. "
            "How many times is each element requested from global memory, excluding cache, "
            "if loaded once per block per round?"
        )
        self.check_rotations(stem, "N / T times", "N times", "2N times", "N*T times")
        self.assertIsNone(solve(quiz(stem.replace("T divides N", ""), "N/T", "N")))

    def test_burst_alignment(self):
        stem = (
            "Tiled single-precision matrix multiplication. Tile size is 16x16. "
            "Each row is burst-aligned, DRAM burst size of 128 bytes. "
            "How many DRAM bursts for loading one A-matrix tile?"
        )
        self.check_rotations(stem, 16, 8, 32)
        self.check_rotations(stem.replace("128", "32"), 32, 8, 16)
        self.assertIsNone(solve(quiz(stem.replace("burst-aligned", "aligned"), 16, 8)))

    def test_multiple_outputs(self):
        stem = (
            "Tiled matrix multiplication. A 16x8 thread block stages A and B tiles once. "
            "Each thread computes 3 outputs along x, K tile width is 8. "
            "For float, how many bytes of shared memory per block?"
        )
        self.check_rotations(stem, 1792, 384, 1024)
        self.check_rotations(stem.replace("float", "half"), 896, 1792, 1024)
        self.check_rotations(stem.replace("3 outputs", "2 outputs"), 1280, 1792, 256)
        for changed in ("along y", "along x with padding", "along x, double-buffered"):
            self.assertIsNone(solve(quiz(stem.replace("along x", changed), 1792, 384)))

    def test_segments(self):
        layout = (
            " Each block processes three consecutive segments, each of length blockDim.x, "
            "with the same intra-segment offset for a thread."
        )
        stem = (
            "Vector addition. How to initialize i for the first element using coalesced access?"
        ) + layout
        correct = "int i=blockIdx.x*3*blockDim.x+threadIdx.x;"
        other = "int i=3*(blockIdx.x*blockDim.x+threadIdx.x);"
        self.check_rotations(stem, correct, other, "i=blockDim.x+threadIdx.x;")
        self.assertIsNone(solve(quiz(stem.replace("three", "two"), correct, other)))
        self.assertIsNone(solve(quiz(stem, correct, "i=foo();")))

        def statement(j):
            return f"if ({j}<n) C[{j}] = A[{j}] + B[{j}];"

        question = (
            "Vector addition C=A+B, first term i=3*blockIdx.x*blockDim.x+threadIdx.x. "
            "How to handle the third term?"
        ) + layout
        third = statement("i+2*blockDim.x")
        second = statement("blockDim.x+i")
        bad = third.replace("i+2*blockDim.x<n", "i<n")
        self.check_rotations(question, third, second, bad)
        self.check_rotations(question.replace("third", "second"), second, third, bad)
        self.assertIsNone(solve(quiz(question, bad, second)))
        self.assertIsNone(solve(quiz(question.replace("3*", "4*"), third, second)))
