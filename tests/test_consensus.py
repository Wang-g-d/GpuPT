import unittest
from types import SimpleNamespace

from gpupt.decisions import parse_input
from gpupt.recheck import corroborate, disagreements, revise, variant
from gpupt.router import Router


TEXT = "Pick the applicable properties.\nA. alpha\nB. beta\nC. gamma\nD. delta"


class Checks:
    budget = SimpleNamespace(whole=4096)

    def __init__(self, answers):
        self.answers = iter(answers)
        self.calls = []

    def freeform(self, q, mode, cap):
        self.calls.append((q.tagged, mode, cap))
        return dict(answer=next(self.answers), forced=False, generated=4)


def result(answer="AD", bounded="ABC"):
    return dict(answer=answer, bounded=bounded, generated=10, calls=0, forced=0, needs_review=False)


class ConsensusTests(unittest.TestCase):
    def setUp(self):
        self.q = parse_input(TEXT, "multi")

    def test_requires_support_and_rechecks_omitted_and_selected(self):
        r = result()
        self.assertEqual(disagreements(self.q, r), "BCD")
        self.assertEqual(corroborate(self.q, r, ["AB", "AC"]), "ABCD")
        self.assertEqual(corroborate(self.q, r, ["AB", "AB"]), "ABD")
        self.assertEqual(corroborate(self.q, r, ["ABC", "ABC"]), "ABC")
        self.assertEqual(corroborate(self.q, result("A", "AB"), ["AC", "AC"]), "A")
        for pair in (["", "ABC"], ["Z", "ABC"], ["AB", "ABX"], [], ["AB"]):
            self.assertEqual(corroborate(self.q, r, pair), "AD")

    def test_no_work_when_votes_agree_or_type_not_explicit_multi(self):
        for q, row in [(self.q, result("AB", "AB")), (self.q, result("B","")),
                       (parse_input(TEXT, "single"), result("A","B")),
                       (parse_input(TEXT, "variable"), result())]:
            self.assertEqual(revise(q,row,object(),object(),consensus=True)["calls"], 0)

    def test_rotation_keeps_evidence_ids_and_counters(self):
        net = Checks(["ABC", "ABD"])
        notes = SimpleNamespace(lookup=lambda q: [("p2", "reference fragment")])
        r = revise(self.q, result(), net, notes, consensus=True)
        self.assertEqual(r["answer"], "ABC")
        self.assertEqual(r["evidence_ids"], ["p2"])
        self.assertEqual(r["recheck_votes"], ["ABC", "ABC"])
        self.assertEqual((r["generated"], r["calls"]), (18,2))
        self.assertTrue(all("reference fragment" in q and m=="direct" and c==24
                            for q,m,c in net.calls))

    def test_unparseable_or_truncated_answer_cannot_change_selection(self):
        r = revise(self.q, result(), Checks(["", "ABD"]), consensus=True)
        self.assertEqual(r["answer"], "AD")
        self.assertTrue(r["needs_review"])
        net = SimpleNamespace(budget=Checks.budget,
                              freeform=lambda *args: dict(answer="ABC", forced=True, generated=24))
        self.assertEqual(revise(self.q, result(), net, consensus=True)["answer"], "AD")

    def test_reference_to_option_letters_is_not_rotated(self):
        for value in ("either (A) or (B)", "neither (A) nor (B)", "both A and B"):
            q = parse_input(TEXT.replace("gamma", value), "multi")
            self.assertEqual(disagreements(q, result()), "")
            _, back = variant(q, 1, [])
            self.assertEqual(back, dict(zip(q.labels, q.labels)))

    def test_optional_reference_needs_two_matching_answers(self):
        q = parse_input("Is maximizing occupancy the optimization objective?\n"
                        "A. always\nB. never\nC. it depends", "single")
        for replies, answer in [(["B", "A"], "B"), (["B", "B"], "A")]:
            net = Checks(replies)
            r = revise(q, result("A", "A"), net, consensus=True, handbook=True)
            self.assertEqual(r["evidence_ids"], ["optimization"])
            self.assertIn("https://docs.nvidia.com", r["reference_sources"]["optimization"])
            self.assertEqual(r["answer"], answer)
            self.assertEqual(len(net.calls), 2)

    def test_never_loads_on_rule_hit(self):
        q = parse_input("CFG entry S, exit T. Edges S->H, H->T. "
                        "Immediate dominator of T?\nA. S\nB. H\nC. T", "single")
        r = Router(notes=object()).answer(q,"consensus")
        self.assertEqual((r["answer"],r["calls"]), ("B",0))

    def test_reference_ties_need_support_from_another_source(self):
        q = parse_input("What is the goal of tuning occupancy?\nA. time\nB. cost\nC. other", "single")
        notes = SimpleNamespace(lookup=lambda q: [("other-source", "more context")])
        for extra, expected in [(["B","A"],"B"), (["C","B"],"C"), (["A","C"],"A"),
                                (["C","C"],"A"), (["","B"],"A")]:
            net = Checks(["B","B"] + extra)
            r = revise(q, result("A","A"), net, notes, consensus=True, handbook=True)
            self.assertEqual(r["recheck_votes"], ["B","C"])
            self.assertEqual(r["answer"], expected)
            self.assertEqual(r["calls"], 4)
            self.assertTrue(r["needs_review"])
