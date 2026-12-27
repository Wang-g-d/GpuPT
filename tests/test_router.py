import unittest
from unittest.mock import patch
from itertools import permutations
from gpupt.decisions import (
    parse_input,
    task,
    task_id,
    choose,
    outstanding,
    combine,
    canonical,
)
from gpupt.router import Router
from gpupt.rules import solve

STEM = "An SM has a maximum of 8 blocks and 2048 threads. Each block has 192 threads. What is the highest occupancy per SM?"
Q = "Which statements are correct?\nA. One\nB. Two\nC. Three\nD. Four"


class RouterChecks(unittest.TestCase):
    def test_sm_variations(self):
        for pair in (
            "a maximum of 8 blocks and 2048 threads",
            "up to 2048 threads and 8 blocks",
        ):
            for n in (128, 192, 256, 512):
                stem = STEM.replace("192", str(n)).replace(
                    "a maximum of 8 blocks and 2048 threads", pair
                )
                correct = f"{100*min(8,2048//n)*n/2048:g}%"
                for opts in permutations([correct, "27%", "47%", "63%"]):
                    text = stem + "".join(f"\n{k}. {v}" for k, v in zip("ABCD", opts))
                    x = solve(parse_input(text, "single"))
                    self.assertEqual(x["answer"], "ABCD"[opts.index(correct)])
                    self.assertEqual(x["rotations"], 3)

    def test_abstain(self):
        for stem in (
            STEM.replace("2048", "unknown"),
            STEM.replace("Each block", "Block size is 32. Each block"),
        ):
            x = solve(parse_input(stem + "\nA. 75%\nB. 25%\nC. 100%", "single"))
            self.assertEqual(x["answer"], "")

    def test_format(self):
        q = parse_input("【多选】请选择\n（A）甲\nB、乙\nC. 丙")
        self.assertEqual(q.labels, "ABC")
        self.assertEqual(canonical(q, "CA"), "AC")
        self.assertEqual(canonical(q, "AA"), "")
        self.assertEqual(canonical(q, "D"), "")
        with self.assertRaises(ValueError):
            parse_input(Q)
        with self.assertRaises(ValueError):
            parse_input("[Select one.] " + Q, "multi")
        with self.assertRaises(ValueError):
            parse_input(Q.replace("C. ", "D. "), "multi")
        with self.assertRaises(ValueError):
            parse_input(Q + "\nE. more\nF. last", "multi")

    def test_rules_do_not_load_model(self):
        with patch.object(
            Router, "backend", side_effect=AssertionError("unnecessary inference")
        ):
            q = parse_input(STEM + "\nA. 50%\nB. 75%\nC. 100%", "single")
            x = Router().answer(q)
            self.assertEqual((x["answer"], x["calls"]), ("B", 0))

    def test_rule_conflict(self):
        p = lambda a: dict(topic="mock", answer=a, fields={}, reason="test")
        q = parse_input(Q, "single")

        def pick(item, word):
            import re

            text = item.tagged if hasattr(item, "tagged") else item
            return p(re.search(r"(?m)^([A-D])\. " + word, text)[1])

        with (
            patch("gpupt.rules.course", lambda item: pick(item, "One")),
            patch("gpupt.rules.mapping.solve", lambda item: pick(item, "Two")),
        ):
            self.assertIn("conflict", solve(q)["rejected"])
        with patch("gpupt.rules.course", lambda item: p("A")):
            self.assertIn("course:rotation", solve(q)["rejected"])

    def test_disagreement(self):
        q = parse_input(Q, "multi")
        self.assertEqual(
            len(outstanding([q], {q.uid: dict(whole="A", bounded="AC")}, {}, {})), 2
        )

        def verdict(a, b):
            return {
                task_id(task(q, "C", rev)): dict(gap=v)
                for rev, v in [(False, a), (True, b)]
            }

        self.assertEqual(choose(q, "A", "AC", {})["pending"], "C")
        self.assertEqual(choose(q, "A", "AC", verdict(3, -2))["answer"], "AC")
        self.assertEqual(choose(q, "A", "AC", verdict(2, 2))["uncertain"], "C")
        self.assertEqual(choose(q, "A", "AC", verdict(0.125, -3))["answer"], "A")
        self.assertEqual(choose(q, "C", "", verdict(-3, 3))["answer"], "C")
        self.assertTrue(choose(q, "", "", {})["needs_review"])
        self.assertEqual(choose(q, "A", "A", {})["pending"], "")
        with self.assertRaises(ValueError):
            combine(q, {"A": {"bounded": "YES"}})

    def test_routes(self):
        class Dummy:
            def whole(self, q):
                return dict(answer="A", generated=7, fallback=False)

            def vote(self, q):
                if q.kind == "single":
                    return {"": dict(bounded="C", generated=6)}
                return {
                    l: dict(bounded="YES" if l in "AC" else "NO", generated=5)
                    for l in q.labels
                }

            def review(self, tasks):
                yield {
                    k: dict(gap=-2 if t["reverse"] else 2, forced=False, generated=2)
                    for k, t in tasks.items()
                }

        router = Router(Dummy())
        for kind, pred, calls in [
            ("single", "C", 1),
            ("multi", "A", 1),
            ("variable", "AC", 4),
        ]:
            z = router.answer(parse_input(Q, kind), "route")
            self.assertEqual((z["answer"], z["calls"]), (pred, calls))
        z = router.answer(parse_input(Q, "multi"), "review")
        self.assertEqual((z["answer"], z["changes"], z["calls"]), ("AC", "C", 7))

    def test_empty_route_fallback(self):
        class Empty:
            def whole(self, q):
                return dict(
                    answer="BC" if q.kind == "variable" else "",
                    generated=9,
                    fallback=True,
                )

            def vote(self, q):
                return {
                    l: dict(
                        bounded="YES" if q.kind == "multi" and l in "AD" else "NO",
                        generated=4,
                    )
                    for l in q.labels
                }

        for kind, expected in [("multi", "AD"), ("variable", "BC")]:
            x = Router(Empty()).answer(parse_input(Q, kind), "route")
            self.assertEqual(
                (x["answer"], x["calls"], x["needs_review"]), (expected, 6, False)
            )


if __name__ == "__main__":
    unittest.main()
