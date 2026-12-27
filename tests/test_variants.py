"""Fresh parameter checks. The wording is controlled, so these are not a blind accuracy test."""

import random
import unittest
from gpupt.decisions import parse_input
from gpupt.rules import solve


class ParameterChecks(unittest.TestCase):
    def test_parameter_sweep(self):
        rng = random.Random(3858)
        seen = set()

        def check(stem, value, unit=""):
            self.assertNotIn(stem, seen)
            seen.add(stem)
            values = [value]
            while len(values) < 4:
                v = rng.randint(1, 100 if unit == "%" else max(5, 2 * value))
                if v not in values:
                    values.append(v)
            rng.shuffle(values)
            text = stem + "".join(f"\n{k}. {v:g}{unit}" for k, v in zip("ABCD", values))
            with self.subTest(question=text):
                result = solve(parse_input(text, "single"))
                self.assertEqual(result["answer"], "ABCD"[values.index(value)], result)

        # Reference answers are computed by counting, independently of the solver functions.
        for n in rng.sample(range(65, 8193), 48):
            size = rng.choice([64, 96, 128, 192, 256, 384, 512])
            full = 0
            while full < n:
                full += size
            check(
                f"The vector length is {n}, each thread calculates one output element, block size is {size} threads. "
                "Launch a minimum number of blocks. How many threads will be in the grid?",
                full,
            )
        for width in rng.sample(range(10, 150), 48):
            kernel = rng.choice([3, 5, 7, 9, 11, 15])
            covered = {i + j for i in range(width) for j in range(kernel)}
            check(
                f"For a tiled 1D convolution, output tile width is {width} and mask width is {kernel}. "
                "What is the input tile width?",
                len(covered),
            )
        for size in rng.sample(range(33, 1025), 48):
            w = rng.choice([8, 16, 32])
            n = rng.randint(2, 20)
            ids = {(b, i // w) for b in range(n) for i in range(size)}
            check(
                f"Given that a warp size is {w}, each thread block contains {size} threads, "
                f"and a grid consists of {n} such thread blocks, how many warps are formed in total?",
                len(ids),
            )
        for stride in rng.sample(range(1, 97), 48):
            b = rng.choice([8, 16, 32])
            indices = [i * stride % b for i in range(b)]
            check(
                f"Shared memory has {b} banks with 32-bit words. {b} lanes read indices {stride} × lane. "
                "What is the conflict degree?",
                max(indices.count(x) for x in set(indices)),
            )
        configs = [
            (t, b, n)
            for t in (1024, 2048)
            for b in range(3, 13)
            for n in range(64, 513, 32)
        ]
        for limit, blocks, n in rng.sample(configs, 48):
            total = 0
            for _ in range(blocks):
                if total + n <= limit:
                    total += n
            check(
                f"An SM has a maximum of {blocks} blocks and {limit} threads. Each block has {n} threads. "
                "What is the highest occupancy per SM?",
                100 * total / limit,
                "%",
            )
        self.assertEqual(len(seen), 240)
