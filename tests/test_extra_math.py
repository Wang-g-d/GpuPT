"""Synthetic cases for physical transfers, effective rates and warp predicates."""
from itertools import permutations
import unittest

from gpupt.extra_math import solve
from gpupt.protocol import TAGS


def question(stem, choices, kind="single"):
    return f"{TAGS[kind]} {stem}" + "".join(
        f"\n{k}. {t}" for k, t in zip("ABCDE", choices)
    )


TILE = (
    "In a tiled 2D convolution with {n}x{n} output tiles and {m}x{m} mask, "
    "how many warps in each thread block will have control divergence?"
)
TREE = (
    "A reduction kernel has block size 256 and warp size 16. "
    "At iteration k (one-based), thread tid is active iff tid {term}. "
    "How many warps diverge in iteration {k}?"
)
SEND = (
    "If MPI_Send(v, 300, MPI_DOUBLE, 3, 7, comm) sent 2,400 payload bytes, "
    "what is the size of each element?"
)
TRAFFIC = (
    "A 1024×1024 matrix multiplication takes 1.25 ms. What is the effective bandwidth in GB/s? "
    "Compute by reading each of the two FP16 input matrices once and writing one FP32 "
    "output matrix of the same shape once, where GB = 10⁹ B."
)
BANDWIDTH = (
    "A GPU with 1.5 GHz memory clock and a 256-bit-wide memory interface. "
    "What is the peak theoretical memory bandwidth? Expressed in decimal GB/s at double data rate."
)
ROW = (
    "For a tiled double-precision matrix multiplication kernel, assume that each thread "
    "block is 24×24 and the system has a DRAM burst size of 128 bytes. "
    "How many DRAM bursts will be delivered to the processor as a result of loading one "
    "complete 24×24 B-matrix tile by a thread block (one k step)? "
    "Counting by fully loaded tiles, 24 consecutive doubles per row, row-aligned to 128 B, "
    "excluding cache reuse."
)
ACCESS = (
    "DRAM burst size = 512 bytes. A warp reads 128 bytes. "
    "How many bytes are transferred per physical DRAM access?"
)
ROOF = (
    "A kernel performs 128 floating-point operations and 8 32-bit word float memory "
    "accesses per thread. For device properties of Peak FLOPS: 2TFLOPS, "
    "Peak Memory Bandwidth: 400 GB/s, indicate this kernel is"
)


class ExtraMathTest(unittest.TestCase):
    def expect(self, stem, right, *others):
        for options in permutations((right, *others)):
            text = question(stem, options)
            result = solve(text)
            self.assertIsNotNone(result, text)
            self.assertEqual(result["answer"], "ABCDE"[options.index(right)], text)
            self.assertTrue(result["reason"])
        self.assertIsNone(solve(question(stem, (right, *others), "multi")))
        self.assertIsNone(solve(question(stem, (right, *others), "variable")))
        self.assertIsNone(solve(question(stem, (right, right, *others))))

    def test_convolution_output_guard(self):
        # Independent reference counts active linear-thread IDs by warp.
        for n, m in ((6, 3), (12, 3), (8, 1), (20, 5), (9, 5), (10, 7), (16, 3)):
            b = n + m - 1
            active = {x + b*y for x in range(n) for y in range(n)}
            mixed = 0
            for offset in range(0, b*b, 32):
                lanes = set(range(offset, min(offset + 32, b*b)))
                mixed += bool(lanes & active and lanes - active)
            self.expect(TILE.format(n=n, m=m), mixed, 67, 59)
        for text in (
            TILE.format(n=32, m=3), TILE.format(n=4, m=2),
            TILE.format(n=0, m=3), TILE.format(n=6, m=3) + " Use input boundary checks.",
            TILE.format(n=6, m=3).replace("2D", "1D"),
            TILE.format(n=6, m=3).replace("6x6", "6x9"),
            TILE.format(n=6, m=3).replace("mask", "mask and stride 2"),
        ):
            self.assertIsNone(solve(question(text, (0, 1, 2))))

    def test_reduction(self):
        step = "% (1 << k) == 0"
        half = "< (blockDim.x >> k)"
        self.expect(TREE.format(term=step, k=4), 16, 0, 8)
        self.expect(TREE.format(term=step, k=6), 4, 0, 16)
        self.expect(TREE.format(term=half, k=4), 0, 1, 4)
        self.expect(TREE.format(term=half, k=5), 1, 0, 4)
        for kernel in ("simple", "improved"):
            text = f"For the {kernel} reduction kernel, if the block size is 256 "
            text += "and warp size is 16, how many warps diverge in iteration 4?"
            self.assertIsNone(solve(question(text, (0, 1, 16))))
        for k in (0, 9, 100):
            self.assertIsNone(solve(question(TREE.format(term=step, k=k), (0, 1, 16))))

    def test_mpi(self):
        self.expect(SEND, "8 bytes", "32 B", 16)
        for bad in ("0", "-300", "0x12C", "2+3", "700"):
            self.assertIsNone(solve(question(SEND.replace("300", bad), (0, 1, 8))))
        self.assertIsNone(solve(question(SEND.replace("2,400", "24,00"), (0, 1, 8))))
        self.assertIsNone(solve(question(SEND, ("8 bits", "8 bytes", "1 B"))))

    def test_effective_bandwidth(self):
        # 8 MiB / 1.25 ms, using 10^9 bytes per GB.
        self.expect(TRAFFIC, "About 6.71 GB/s", 4, 10)
        self.expect(TRAFFIC.replace("1.25 ms", "1250 us"), "6.7108864", 7, 9)
        self.assertIsNone(solve(question(TRAFFIC, ("About 6.71", "6.7108864", 4))))
        self.assertIsNone(solve(question(TRAFFIC, ("About 6.72", 9, 4))))
        for bad in ("0 ms", "-1.25 ms", "1.25 ms or 3 ms", "1.25"):
            self.assertIsNone(solve(question(TRAFFIC.replace("1.25 ms", bad), ("About 6.71", 0, 4))))
        self.assertIsNone(solve(question(TRAFFIC.replace("GB/s", "Gb/s"), ("About 6.71", 4, 10))))

    def test_peak_and_roofline(self):
        self.expect(BANDWIDTH, "96 GB/s", "192 GB/s", 24)
        self.expect(BANDWIDTH.replace("1.5 GHz", "500 MHz"), 32, 64, 16)
        self.assertIsNone(solve(question(BANDWIDTH.replace("decimal", "binary"), (96, 48, 24))))
        self.assertIsNone(solve(question(BANDWIDTH, ("96 Gb/s", "96 GB/s", 48))))
        choices = ("memory-bound", "compute-bound", "no-bound")
        self.expect(ROOF, *choices)
        self.expect(ROOF.replace("2TFLOPS", "800 GFLOPS"), choices[1], choices[0], choices[2])
        self.assertIsNone(solve(question(ROOF.replace("400 GB/s", "500 GB/s"), choices)))

    def test_bursts(self):
        self.expect(ROW, 48, 24, 36)
        self.expect(ACCESS, "512 B", "128 bytes", 32)
        for bad in (ROW.replace("128 B", "64 B"), ROW.replace("24 consecutive", "16 consecutive"),
                    ROW.replace("row-aligned", "not aligned"), ROW + " Some rows are partial."):
            self.assertIsNone(solve(question(bad, (48, 24, 36))))
        for bad in (
            ACCESS.replace("bytes are transferred", "useful bytes are transferred"),
            ACCESS.replace("physical DRAM access", "warp"),
            ACCESS.replace("512 bytes", "512 bits"),
            ACCESS.replace("512 bytes", "512.5 bytes"),
            "DRAM burst size = 512 bytes. " + ACCESS,
            ACCESS + " Ignore the first assumption.",
        ):
            self.assertIsNone(solve(question(bad, (512, 128, 32))))
