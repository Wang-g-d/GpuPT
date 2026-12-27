import csv
import io
import json
import tempfile
import unittest
from contextlib import nullcontext, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from gpupt import benchmark


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.src = Path(temp.name) / "test.jsonl"
        self.out = Path(temp.name) / "run"
        self.model = Path(temp.name) / "fake.gguf"
        self.model.write_bytes(b"model")
        self.args = [
            "--input",
            str(self.src),
            "--output",
            str(self.out),
            "--profiles",
            "original",
            "--modes",
            "review",
            "--model",
            str(self.model),
            "--server",
            str(self.src.parent / "fake-server"),
        ]
        self.data = [
            dict(
                uid="s", kind="single", q="Which is even?\nA. 2\nB. 3\nC. 5", gold="A"
            ),
            dict(
                uid="m", kind="multi", q="Which are odd?\nA. 2\nB. 3\nC. 5", gold="CB"
            ),
        ]
        self.write()

    def write(self):
        self.src.write_text("\n".join(map(json.dumps, self.data)), encoding="utf-8-sig")

    def test_inputs(self):
        self.assertEqual(benchmark.load_cases(self.src)["m"][1], "BC")
        valid = self.data[0]
        for invalid in [
            {"uid": "m"},
            {"gold": "AB"},
            {"q": ""},
            {"gold": "AA"},
            {"gold": "Z"},
        ]:
            with self.subTest(invalid=invalid):
                self.data[0] = dict(valid, **invalid)
                self.write()
                with self.assertRaises(ValueError):
                    benchmark.load_cases(self.src)

    def test_interrupted_run(self):
        def answer(q, mode):
            self.assertFalse(hasattr(q, "gold"))
            self.assertEqual(mode, "review")
            if q.uid == "m" and inference.call_count == 2:
                raise RuntimeError("interruption")
            return dict(
                answer="A" if q.uid == "s" else "BC",
                seconds=1.5,
                generated=8,
                calls=1,
                needs_review=False,
                rule={"answer": ""},
                forced=0,
                escalated=False,
            )

        with (
            patch.object(
                benchmark, "open_runtime", return_value=nullcontext(object())
            ) as runtime,
            patch.object(benchmark.Router, "answer", side_effect=answer) as inference,
            redirect_stdout(io.StringIO()),
        ):
            with (
                patch("sys.stderr", io.StringIO()) as err,
                self.assertRaises(SystemExit),
            ):
                benchmark.main(self.args)
            self.assertIn("interruption", err.getvalue())
            checkpoint = self.out / "checkpoint.jsonl"
            with checkpoint.open("ab") as out:
                out.write(b'{"uid":')
            benchmark.main(self.args + ["--resume"])
            benchmark.main(self.args + ["--resume"])
            self.assertEqual(runtime.call_count, 2)
            self.assertEqual(inference.call_count, 3)
            (stats,) = rows(self.out / "summary.csv")
            self.assertEqual(
                (stats["hits"], stats["multi_hits"], stats["total_seconds"]),
                ("2", "1", "3.0"),
            )
            self.assertEqual(
                [r["uid"] for r in rows(self.out / "predictions.csv")], ["s", "m"]
            )
            for file in self.out.iterdir():
                text = file.read_text(encoding="utf-8-sig")
                self.assertNotIn("Which", text)
                self.assertNotIn("gold", text)
            self.model.write_bytes(b"other")
            with patch("sys.stderr", io.StringIO()), self.assertRaises(SystemExit):
                benchmark.main(self.args + ["--resume"])
            self.model.write_bytes(b"model")
            self.data[0]["gold"] = "B"
            self.write()
            with patch("sys.stderr", io.StringIO()), self.assertRaises(SystemExit):
                benchmark.main(self.args + ["--resume"])
            self.assertEqual(runtime.call_count, 2)

    def test_partial_multi_is_wrong(self):
        pred = dict(
            answer="B",
            seconds=0.5,
            generated=2,
            calls=1,
            needs_review=True,
            rule={"answer": ""},
            forced=0,
            escalated=False,
        )
        with (
            patch.object(benchmark, "open_runtime", return_value=nullcontext(object())),
            patch.object(benchmark.Router, "answer", return_value=pred),
            redirect_stdout(io.StringIO()),
        ):
            benchmark.main(self.args)
        (stats,) = rows(self.out / "summary.csv")
        self.assertEqual(
            (stats["multi_n"], stats["multi_hits"], stats["flagged"]), ("1", "0", "2")
        )
        self.assertEqual(stats["rule"], "0")

    def test_rules_only(self):
        self.data[0].update(
            q="An SM has a maximum of 8 blocks and 2048 threads. Each block has 192 threads. "
            "What is the highest occupancy per SM?\nA. 50%\nB. 75%\nC. 100%",
            gold="B",
        )
        self.write()
        with redirect_stdout(io.StringIO()):
            benchmark.main(
                self.args + ["--modes", "rules", "--profiles", "fast", "original"]
            )
        (stats,) = rows(self.out / "summary.csv")
        self.assertEqual(
            (stats["mode"], stats["hits"], stats["empty"]), ("rules", "1", "1")
        )
        self.assertEqual((stats["calls"], stats["rule"]), ("0", "1"))

    def test_metrics(self):
        samples = [
            dict(
                kind="multi",
                seconds=i,
                calls=1,
                tokens=9,
                rule=False,
                forced=0,
                escalated=False,
                flagged=(i == 1),
                answer="" if i == 1 else "A",
                correct=(i > 2),
            )
            for i in range(1, 11)
        ]
        result = benchmark.summarize("fast", "review", samples)
        self.assertEqual(result["p90_seconds"], 9)
        self.assertEqual(result["median_seconds"], 5.5)
        self.assertEqual(result["empty"], 1)
        self.assertEqual(result["multi_pct"], 80)
        self.assertIsNone(result["single_pct"])

    def test_archived_results(self):
        directory = Path(__file__).resolve().parents[1] / "results"
        plan = benchmark.groups(
            benchmark.PROFILES, ["direct", "whole", "route", "review", "adaptive"]
        )
        self.assertEqual(len(plan), 17)
        table = rows(directory / "summary.csv")
        self.assertEqual(len(table), 34)
        hits = {}
        for split, n in (("past", 171), ("final", 72)):
            subset = [r for r in table if r["split"] == split]
            self.assertCountEqual([(r["profile"], r["mode"]) for r in subset], plan)
            for r in subset:
                self.assertEqual(int(r["n"]), n)
                self.assertEqual(int(r["single_n"]) + int(r["multi_n"]), n)
                self.assertEqual(
                    int(r["single_hits"]) + int(r["multi_hits"]), int(r["hits"])
                )
                if split == "past":
                    hits[r["profile"], r["mode"]] = int(r["hits"])
        server = rows(directory / "replication.csv")
        self.assertCountEqual([(r["profile"], r["mode"]) for r in server], plan)
        for r in server:
            laptop = hits[r["profile"], r["mode"]]
            self.assertEqual(laptop, int(r["laptop_hits"]))
            self.assertEqual(
                laptop + int(r["fixed"]) - int(r["lost"]), int(r["server_hits"])
            )


if __name__ == "__main__":
    unittest.main()
