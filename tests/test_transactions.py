import unittest

from gpupt.transactions import sector_profile, solve


def quiz(stem, *options):
    return "[Select one.] " + stem + "".join(
        f"\n{k}. {v}" for k, v in zip("ABCDE", options)
    )


LOAD = (
    "From a 128-byte aligned base, lanes 0 through 31 read one 4-byte global "
    "word each at byte offset 4 + 4*lane. Count distinct aligned 32-byte sectors."
)
KERNEL = (
    "DRAM burst size = 128 bytes, peak bandwidth = 800 GB/s, warp size = 32. "
    "Assume a thread block size of 48 and warp size of 32, and that X is a float "
    "array in global memory. In the following CUDA kernel:\n"
    "__global__ void readX() {\n"
    "int idx = 2 * blockIdx.x * blockDim.x + threadIdx.x;\n"
    "float v = X[idx]; // one scalar\n"
    "}\nWhat maximum effective throughput can we achieve in the kernel readX?\n"
    "Assume read instructions are retained, initial addresses are aligned, "
    "adjacent warps can share bursts, and sufficient concurrency exists; "
    "calculate the ideal upper bound."
)


class TransactionTests(unittest.TestCase):
    def test_offset_and_rotation(self):
        options = [4, 5, 32, 8]
        for shift in range(4):
            order = options[shift:] + options[:shift]
            z = solve(quiz(LOAD, *order))
            self.assertEqual(z["answer"], "ABCD"[order.index(5)])
            self.assertEqual(z["fields"]["last_offset"], 128)
        self.assertEqual(
            solve(quiz(LOAD.replace("4 + ", ""), 4, 5))["answer"], "A"
        )

    def test_profiles(self):
        for width in (1, 2, 4, 8, 16):
            for stride in (0, 1, 4, 12, 32, 128):
                for first in (0, 3, 9):
                    with self.subTest(width=width, stride=stride, first=first):
                        profile = sector_profile(first, 23, width, 30, stride, 32)
                        # Independent reference based on interval intersections.
                        offsets = [30 + i * stride for i in range(first, 24)]
                        count = sum(
                            any(x < b + 32 and x + width > b for x in offsets)
                            for b in range(0, offsets[-1] + width, 32)
                        )
                        self.assertEqual(profile["sectors"], count)
                        self.assertEqual(profile["total_bytes"], count * 32)
                        self.assertEqual(
                            profile["unique_bytes"], width + min(width, stride) * (23 - first)
                        )

    def test_targets_and_descending_stride(self):
        stem = LOAD.replace("0 through 31", "5 to 9").replace("4 + 4*lane", "128 - 8*lane")
        for target, correct in (
            ("distinct sectors", "2 sectors"),
            ("total sector bytes", "64 B"),
            ("useful percentage rounded down", "31%"),
            ("unique bytes", "20 bytes"),
            ("byte offset of final active lane", "56"),
        ):
            with self.subTest(target=target):
                text = quiz(stem + f' What is the value for "{target}"?', 4, correct, 90)
                self.assertEqual(solve(text)["answer"], "B")

    def test_broadcast_and_crossing(self):
        for access, count in (("40", 1), ("30", 2), ("64*lane + 30", 64)):
            text = quiz(LOAD.replace("4 + 4*lane", access), 3, 5, count)
            self.assertEqual(solve(text)["answer"], "C")
        stem = (
            "基址按128字节对齐，lane 0 到 15 各读取一个8字节的全局内存字，"
            "字节偏移为 8 × lane。按64字节对齐的扇区统计，共访问多少个不同扇区？"
        )
        self.assertEqual(solve(quiz(stem, "1个", "2个", "4个"))["answer"], "B")

    def test_abstain(self):
        for bad in (
            LOAD.replace("128-byte", "16-byte"),
            LOAD.replace("0 through 31", "0 through 32"),
            LOAD.replace("0 through 31", "9 through 3"),
            LOAD.replace("4 + 4*lane", "4 - 4*lane"),
            LOAD.replace("4 + 4*lane", "4 + 4*lane*lane"),
            LOAD.replace("4 + 4*lane", "4 + f(lane)"),
            LOAD.replace("4 + 4*lane", "0") + " Find the useful percentage rounded down.",
            LOAD.replace("read", "do not read"),
            LOAD + " Assume the odd lanes are inactive.",
            LOAD + " How many DRAM transactions are there?",
            "See the figure. " + LOAD,
        ):
            with self.subTest(stem=bad):
                self.assertIsNone(solve(quiz(bad, 1, 4, 5, 32)))
        for options in ((5, "5 sectors"), ("5 bytes", 4), (5, "none"), (3, 4)):
            self.assertIsNone(solve(quiz(LOAD, *options)))
        self.assertIsNone(solve(quiz(LOAD, 4, 5).replace("one.", "all that apply.")))

    def test_ideal_bandwidth(self):
        # 48 × 4 useful bytes, 2 × 128 transferred. Next block is aligned.
        result = solve(quiz(KERNEL, 800, "600 GB/s", 400))
        self.assertEqual(result["answer"], "B")
        self.assertEqual(result["fields"]["transferred_bytes"], 256)
        full = KERNEL.replace("48", "64").replace("effective ", "")
        self.assertEqual(solve(quiz(full, 800, 400))["answer"], "A")
        reordered = (
            full.replace("can we achieve", "the device will obtain")
            .replace("DRAM", "DRMA")
            .replace("void ", "")
            .replace("float", "double")
            .replace("128 bytes", "256 bytes")
        )
        self.assertEqual(solve(quiz(reordered, 400, 800))["answer"], "B")
        for bad in (
            KERNEL.replace("effective ", ""),
            KERNEL.replace("2 * blockIdx", "1 * blockIdx"),
            KERNEL.replace("X[idx]", "X[2*idx]"),
            KERNEL.replace("can share", "cannot share"),
            KERNEL.replace("GB/s", "Gb/s"),
            KERNEL.replace("of 32", "of 64"),
            KERNEL.replace("aligned", "unaligned"),
            KERNEL.replace("float v", "if (idx > 10) float v"),
        ):
            with self.subTest(stem=bad):
                self.assertIsNone(solve(quiz(bad, 600, 800, 400)))
