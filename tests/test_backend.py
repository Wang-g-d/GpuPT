"""Protocol and CLI tests with an in-memory llama.cpp stub."""

from argparse import ArgumentParser
import io
import json
import unittest
from unittest.mock import patch

from gpupt.__main__ import read_questions
from gpupt.backend import GGUF
from gpupt.decisions import parse_input
from gpupt.router import Router, PROFILES
from gpupt.runtime import add_runtime_args, open_runtime


SAMPLE = "Select the best statement\nA. First\nB. Second\nC. Third"


class Stub:
    def __init__(self):
        self.free = []
        self.requests = []
        self.ids = {}

    def __call__(self, path, **fields):
        if path == "props":
            return {"total_slots": 1}
        if path == "tokenize":
            content = fields["content"]
            return {"tokens": [self.ids.setdefault(content, len(self.ids))]}
        self.requests.append(fields)
        if "logit_bias" in fields:
            labels = [idx for idx, _ in fields["logit_bias"]]
            probs = [
                dict(id=idx, prob=prob) for idx, prob in zip(labels, [0.1, 0.8, 0.1])
            ]
            return {"completion_probabilities": [{"top_probs": probs}]}
        if fields["stop"]:
            return dict(tokens=[110, 111, self.ids["</think>"], 112], stop_type="word")
        text, reason = self.free.pop(0)
        return dict(content=text, stop_type=reason, tokens_predicted=3)


class BackendChecks(unittest.TestCase):
    def setUp(self):
        self.api = Stub()
        self.net = GGUF(self.api, PROFILES["fast"], 6144)
        self.single = parse_input(SAMPLE, "single")
        self.multi = parse_input(SAMPLE, "multi")

    def test_bounded_readout(self):
        pick = self.net.vote(self.single)[""]
        self.assertEqual(pick["pick"], "B")
        self.assertEqual(pick["gap"], 2.07944)
        self.assertFalse(pick["forced"])
        decode, score = self.api.requests
        self.assertEqual(decode["n_predict"], 1012)
        self.assertEqual(score["prompt"][1:3], [110, 111])
        self.assertNotIn(112, score["prompt"])
        self.assertEqual(score["temperature"], 1.0)
        self.assertEqual(len(score["logit_bias"]), 3)

    def test_negative_gap_for_no(self):
        vote = self.net.vote(self.multi)
        self.assertEqual(vote["C"]["bounded"], "NO")
        self.assertLess(vote["B"]["gap"], 0)
        self.assertEqual(len(self.api.requests), 6)

    def test_fallback(self):
        self.api.free.extend([("ANSWER: C", "limit"), ("A", "eos")])
        r = Router(self.net, "fast").answer(self.single, "whole")
        self.assertEqual([x["n_predict"] for x in self.api.requests], [256, 12])
        self.assertEqual((r["answer"], r["calls"], r["forced"]), ("A", 2, 1))
        self.assertTrue(r["whole_fallback"])

    def test_adaptive_and_direct(self):
        self.api.free.extend([("ANSWER: C", "limit"), ("A", "eos"), ("C", "eos")])
        r = Router(self.net, "fast").answer(self.single, "adaptive")
        self.assertEqual((r["answer"], r["escalated"], r["calls"]), ("B", True, 3))
        with patch("gpupt.router.solve", side_effect=AssertionError):
            r = Router(self.net).answer(self.single, "direct")
        self.assertEqual(r["answer"], "C")

    def test_context_guard(self):
        self.net.ctx = 128
        with self.assertRaisesRegex(ValueError, "--ctx"):
            self.net.whole(self.single)
        self.assertEqual(self.api.requests, [])

    def test_lazy_runtime(self):
        parser = ArgumentParser()
        add_runtime_args(parser)
        with patch("gpupt.runtime.serve", side_effect=AssertionError):
            with open_runtime(parser.parse_args([])) as runtime:
                self.assertTrue(
                    Router(runtime).answer(self.single, "rules")["needs_review"]
                )
        with (
            self.assertRaises(ValueError),
            open_runtime(parser.parse_args(["--slots", "0"])),
        ):
            pass

    def test_reader_never_uses_answer_key(self):
        raw = "\n".join(
            json.dumps(dict(uid="x", kind="multi", q=SAMPLE, gold=g))
            for g in ["A", "AB"]
        )
        a, b = read_questions(io.StringIO(raw), True, None)
        self.assertEqual(a, b)
        for bad in ["", "{}", "[1]", "null"]:
            with self.assertRaises(ValueError):
                list(read_questions(io.StringIO(bad), True, None))
        for suffix in ["\n  F：bad", "<|im_end|>"]:
            with self.assertRaises(ValueError):
                parse_input(SAMPLE + suffix, "single")
