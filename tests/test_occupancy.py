import unittest

from gpupt.occupancy import solve


def problem(stem, options, multi=False):
    prefix = "[Select all that apply.]" if multi else "[Select one.]"
    return (
        prefix
        + " "
        + stem
        + "\n"
        + "\n".join(f"{k}. {v}" for k, v in zip("ABCDE", options))
    )


CAPS = (
    "16KB of shared memory per SM. 16384 4-byte registers per SM. "
    "An SM supports up to 8 blocks and 2048 threads. "
)
USAGE = (
    "Each thread requires 2 4-byte values in shared memory. "
    "Each block allocates an extra 10 4-byte words in shared memory. "
)
CONTEXT = CAPS + USAGE + "Block size is 256. Each thread uses 1 register. "
RESOURCES = ["Threads per SM", "Shared memory", "Registers", "Thread blocks per SM"]


class TestOccupancy(unittest.TestCase):
    def test_per_thread_and_per_block(self):
        stem = (
            CAPS
            + "Each thread uses 4-byte data in registers and shared memory respectively. "
            "Each block allocates 16 4-byte words in shared memory. "
            "Launch with 256 threads per block. At maximum occupancy, what is the total shared memory usage in bytes per SM?"
        )
        x = solve(problem(stem, [512, 8704, 4096]))
        self.assertEqual(x["answer"], "B")
        self.assertEqual(x["fields"]["shared_bytes_per_block"], 1088)
        self.assertEqual(
            solve(problem(stem.replace("16 4-byte", "32 4-byte"), [512, 8704, 9216]))[
                "answer"
            ],
            "C",
        )

    def test_occupancy_and_registers(self):
        x = solve(
            problem(
                CONTEXT + "What is the maximum occupancy per SM?",
                ["256*8/2048", "256*7/2048", "62.5%"],
            )
        )
        self.assertEqual(x["answer"], "B")
        self.assertEqual(x["fields"]["limits"]["shared"], 7)
        stem = CONTEXT + "At maximum occupancy, how many registers does an SM use?"
        self.assertEqual(solve(problem(stem, [1792, 2048, 2304]))["answer"], "A")
        self.assertEqual(
            solve(
                problem(
                    stem.replace("1 register.", "32 registers."), [2048, 1792, 16384]
                )
            )["answer"],
            "C",
        )

    def test_generic_constraints_vs_actual_bottleneck(self):
        self.assertEqual(
            solve(
                problem(
                    CAPS + "Occupancy per SM is determined by which resources?",
                    RESOURCES,
                    True,
                )
            )["answer"],
            "ABCD",
        )
        s = CONTEXT + "What is the limiting resource for maximum occupancy?"
        self.assertEqual(solve(problem(s, RESOURCES))["answer"], "B")
        s = s.replace("16KB", "32KB")
        self.assertEqual(solve(problem(s, RESOURCES, True))["answer"], "AD")
        self.assertIsNone(solve(problem(s, RESOURCES)))

    def test_warp_occupancy(self):
        s = (
            "An SM can host at most 48 warps. Resources allow a maximum of 5 thread blocks to reside simultaneously, "
            "with 160 threads per block and 32 threads per warp. What is the theoretical occupancy closest to?"
        )
        self.assertEqual(solve(problem(s, ["33%", "52.1%", "80%"]))["answer"], "B")
        self.assertEqual(
            solve(problem(s.replace("160", "159"), ["52.1%", "50%", "51.8%"]))[
                "answer"
            ],
            "A",
        )

    def test_scope(self):
        for scope in (
            "used per block",
            "used by each thread",
            "left unused",
            "used in a thread block",
        ):
            self.assertIsNone(
                solve(
                    problem(
                        CONTEXT + "How many registers are " + scope + "?",
                        [1, 256, 1792],
                    )
                )
            )

    def test_chinese(self):
        s = "每个SM最多驻留6个线程块，每个SM最多驻留1024个线程。每个线程块包含128个线程。占用率是多少？"
        self.assertEqual(solve(problem(s, ["50%", "75%", "100%"]))["answer"], "B")

    def test_block_feasibility(self):
        s = (
            CAPS
            + USAGE
            + "Select possible block sizes. Ignore allocation granularity and unlisted resource limits."
        )
        self.assertIsNone(
            solve(problem(s.split(" Ignore")[0], [256, 4096, 1024], True))
        )
        self.assertEqual(solve(problem(s, [256, 4096, 1024], True))["answer"], "AC")
        s = "The device allows up to 1024 threads per block. " + s
        self.assertEqual(solve(problem(s, [256, 4096, 1024], True))["answer"], "AC")
        self.assertEqual(solve(problem(s, [1025, 64, 128], True))["answer"], "BC")
        self.assertIsNone(solve(problem(s, [0, 64, 128], True)))
        self.assertIsNone(solve(problem(s, [-4, 64, 128], True)))

    def test_abstain(self):
        q = "What is the maximum occupancy per SM?"
        self.assertIsNone(solve(problem(CAPS + q, ["25%", "50%"])))
        self.assertIsNone(solve(problem(CONTEXT + q, ["87.5%", "7/8"])))
        self.assertIsNone(
            solve(problem(CONTEXT + "Block size is 128. " + q, ["75%", "87.5%"]))
        )
        self.assertIsNone(solve(problem(CONTEXT + q, ["87.5%", "1/0"])))
        self.assertIsNone(solve(problem(CONTEXT + q, ["87.5%", "1 or 0"])))
        self.assertIsNone(
            solve(
                problem(
                    CONTEXT + "What is not the highest occupancy per SIMT core?",
                    ["75%", "87.5%"],
                )
            )
        )
        self.assertIsNone(
            solve(
                problem(
                    CONTEXT + "What is the best goal of SM optimization?", RESOURCES
                )
            )
        )
        for bad in ("0", "-256", "2.56", "2e5", "256 x 2", "13421772801234567899"):
            self.assertIsNone(
                solve(problem(CONTEXT.replace("256", bad) + q, ["75%", "87.5%"]))
            )


if __name__ == "__main__":
    unittest.main()
