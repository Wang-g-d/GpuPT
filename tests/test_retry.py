"""Exercise grounded retry without model files, GPU calls or private material."""
import json
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from gpupt.decisions import parse_input
from gpupt.retry import independent, risk_of
from gpupt.router import PROFILES, Router


TEXT = "Pick a color.\nA. Red\nB. Green\nC. Blue"


def backend(profile="original", answer="C", gap=0.2, reason="eos", thought="word"):
    return SimpleNamespace(
        ctx=6144, slots=1, close=900, end=901, budget=PROFILES[profile],
        vote=Mock(return_value={"": dict(bounded="A", generated=6, gap=gap)}),
        enc=Mock(side_effect=[[100], [200]]),
        api=Mock(side_effect=[
            dict(tokens=[123, 456], stop_type=thought, tokens_predicted=2),
            dict(content=answer, stop_type=reason, tokens_predicted=3),
        ]),
    )


class RetryTests(unittest.TestCase):
    def setUp(self):
        self.single = parse_input(TEXT, "single")
        self.multi = parse_input(TEXT, "multi")

    def test_risk_signals(self):
        base = dict(answer="A", needs_review=False, forced=0, votes={"": {"gap": -1}})
        self.assertFalse(risk_of(base))
        for change in (dict(answer=""), dict(needs_review=True), dict(forced=1),
                       dict(whole="A", bounded="AC"), dict(votes={"A": {"gap": -0.9}})):
            self.assertTrue(risk_of(dict(base, **change)))

    def test_rule_and_non_risk_skip_retry(self):
        q = parse_input(
            "An SM has a maximum of 8 blocks and 2048 threads. Each block has 192 "
            "threads. What is the highest occupancy per SM?\nA. 50%\nB. 75%\nC. 100%",
            "single",
        )
        rule = Router().answer(q, "retry")
        self.assertEqual((rule["answer"], rule["calls"], rule["retry_risk"]), ("B", 0, False))
        net = backend(gap=3)
        result = Router(net).answer(self.single, "retry")
        self.assertEqual((result["answer"], result["retry"], result["calls"]), ("A", None, 1))
        net.api.assert_not_called()

    def test_risky_answer_replaced_and_counted(self):
        notes = Mock()
        notes.lookup.return_value = [("sid", "Example of a reference fragment")]
        net = backend(thought="limit")
        result = Router(net, notes=notes).answer(self.single, "retry")
        self.assertEqual((result["grounded_answer"], result["answer"]), ("A", "C"))
        self.assertEqual((result["calls"], result["generated"], result["forced"]), (2, 11, 1))
        self.assertTrue(result["retry_risk"] and result["escalated"])
        notes.lookup.assert_called_once_with(self.single)
        self.assertEqual(result["retry"]["evidence_ids"], ["sid"])
        self.assertIn("Example of a reference fragment", net.enc.call_args_list[0].args[0])
        self.assertNotIn("Example of a reference fragment", json.dumps(result))
        self.assertNotIn("tokens", result["retry"])
        first, last = (call.kwargs for call in net.api.call_args_list)
        self.assertEqual((first["id_slot"], first["temperature"], first["seed"]), (0, 0.0, 42))
        self.assertEqual((first["n_predict"], last["n_predict"]), (4096, 32))
        self.assertEqual(last["prompt"], [100, 123, 456, 200])

    def test_invalid_final_preserves_grounded(self):
        for answer, stop in [("B", "limit"), ("AB", "eos"), ("D", "eos"), ("", "eos")]:
            result = Router(backend(answer=answer, reason=stop)).answer(self.single, "retry")
            self.assertEqual(result["answer"], "A")
            self.assertTrue(result["needs_review"])
            self.assertFalse(result["retry"]["valid"])
            self.assertEqual(result["retry"]["final_limited"], stop == "limit")

    def test_context_guard(self):
        net = backend()
        net.ctx = 4129
        result = Router(net).answer(self.single, "retry")
        self.assertEqual(result["retry"]["error"], "context")
        self.assertEqual((result["answer"], result["calls"], result["generated"]), ("A", 1, 6))
        net.api.assert_not_called()

    def test_profiles_and_canonical_multi(self):
        for profile, limits in PROFILES.items():
            net = backend(profile=profile, answer="CA")
            result = independent(self.multi, net, None)
            self.assertEqual(result["answer"], "AC")
            self.assertEqual(net.api.call_args_list[0].kwargs["n_predict"], limits.bounded)
            self.assertEqual(result["evidence_ids"], [])

    def test_end_markers(self):
        for token in (900, 901):
            net = backend()
            net.api.side_effect = [
                dict(tokens=[123, token, 456], stop_type="eos", tokens_predicted=3),
                dict(content="A", stop_type="word", tokens_predicted=1),
            ]
            row = independent(self.single, net, None)
            self.assertEqual(row["forced"], token == net.end)
            self.assertEqual(net.api.call_args.kwargs["prompt"], [100, 123, 200])


if __name__ == "__main__":
    unittest.main()
