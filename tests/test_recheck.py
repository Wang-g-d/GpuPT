import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from gpupt.decisions import parse_input
from gpupt.evidence import SlideIndex
from gpupt.recheck import revise, targets, variant

class Alternative:
    budget = SimpleNamespace(whole=4096)

    def __init__(self,*answers):
        self.answers = iter(answers)

    def freeform(self,q,mode,cap):
        value = next(self.answers)
        return dict(answer=value,generated=8,forced=not value)


def pred(answer="A", forced=1):
    return dict(answer=answer, votes={l: dict(gap=5) for l in "ABC"},
                forced=forced, generated=80, calls=4, pending="", uncertain="",
                needs_review=False)


class RecheckTests(unittest.TestCase):
    def setUp(self):
        self.q = parse_input("Which memory transfers?\nA. first\nB. second\nC. third", "multi")

    def test_never_invents_an_option(self):
        output = revise(self.q,pred(),Alternative("A","C"))
        self.assertEqual(output["answer"],"A")
        self.assertEqual(output["calls"],6)
        self.assertEqual(output["generated"],96)
        self.assertEqual(output["recheck_targets"],"BC")

    def test_rotated_add(self):
        output = revise(self.q,pred(),Alternative("AC","BC"))
        self.assertEqual(output["answer"],"AC")
        self.assertEqual(output["recheck_changes"],"C")
        self.assertEqual(output["review_answer"],"A")

    def test_unresolved_or_invalid_preserves_first_pass(self):
        for alt in ["C", ""]:
            output = revise(self.q,pred(),Alternative("AB",alt))
            self.assertEqual(output["answer"],"A")
            self.assertTrue(output["needs_review"])
        self.assertEqual(targets(self.q,pred("AC",forced=0)),"")

    def test_single_and_positional_options(self):
        q = parse_input("Best result?\nA. first\nB. second\nC. all of the above","single")
        self.assertEqual(variant(q,1,[])[1],dict(A="A",B="B",C="C"))
        z = pred()
        z["votes"]={"":dict(gap=0.4)}
        self.assertEqual(revise(q,z,Alternative("B","C"))["answer"], "A")
        self.assertTrue(z["needs_review"])

    def test_lookup_does_not_return_test_questions(self):
        docs = [
            dict(slide_id="terms",text="Asynchronous memory transfers use a dedicated copy engine."),
            dict(slide_id="key",text="Answer: choose memory transfers for this problem."),
            dict(slide_id="exercise",text="Which memory transfers? This is an exercise with options listed below."),
            dict(slide_id="labeled",text="Asynchronous memory transfers use buffers.",gold="A"),
            dict(slide_id="unrelated",text="A tiled matrix multiplication example with floating point input.")
        ]
        q = parse_input("Which memory transfers are asynchronous?\nA. first\nB. second\nC. third","multi")
        docs[2]["text"] = q.bare.split("\n")[0]+" This is an exercise."
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"notes.jsonl"
            path.write_text("\n".join(json.dumps(d) for d in docs),encoding="utf8")
            index=SlideIndex(path)
            self.assertEqual([x[0] for x in index.lookup(q)],["terms"])
