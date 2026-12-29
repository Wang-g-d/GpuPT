"""Synthetic graphs and independent checks of the dominance fixed point."""

from itertools import permutations, product
import unittest

from gpupt.cfg import _dom, solve
from gpupt.decisions import parse_input
from gpupt.rules import solve as dispatch


DIAMOND = (
    "CFG entry S, only exit T. Edges S->H, H->L, H->R, L->J, R->J, J->T. "
)
LOOP = (
    "Control-flow graph: entry = S, exit = T. "
    "Edges: L->H, S->H, H->L, H->T. "
    "For postdominance consider paths reaching the exit. "
)


def quiz(stem, *options):
    return stem + "".join(f"\n{k}. {v}" for k, v in zip("ABCDE", options))


class ControlFlowTests(unittest.TestCase):
    def test_permuted_and_dispatched(self):
        for options in permutations("SHLT"):
            text = quiz(DIAMOND + "What is the immediate dominator of J?", *options)
            prediction = dispatch(parse_input(text, "single"))
            self.assertEqual(prediction["answer"], "ABCD"[options.index("H")])
            self.assertIn("cfg", prediction["sources"])
            self.assertEqual(prediction["rotations"], 3)

    def test_post_and_strict_sets(self):
        for query, choices, answer in (
            ("Find the immediate post-dominator of H.", "HLJT", "C"),
            ("Which node is the immediate dominator of T?", "RJH", "B"),
            ("Dominators of J?", ["{H,J,S}", "{H,J}", "{S,H}"], "A"),
            ("Strict postdominators of H?", ["J", "T", "T,J"], "C"),
            ("Strict dominators of S?", ["{S}", "{}", "{T}"], "B"),
            ("How many nodes have two outgoing edges?", [2, 1, 0], "B"),
        ):
            with self.subTest(query=query):
                self.assertEqual(solve(quiz(DIAMOND + query, *choices))["answer"], answer)

    def test_loops_and_edge_order(self):
        question = 'What is the value for "immediate postdominator of H"?'
        self.assertEqual(solve(quiz(LOOP + question, "H", "S", "T"))["answer"], "C")
        query = "Find the back edges (target dominates source)."
        for graph, expected in (
            (DIAMOND, []),
            (LOOP, ["L->H"]),
            (LOOP.replace("L->H", "L->H, L->L"), ["L->H", "L->L"]),
            # A cycle need not contain a dominance back edge.
            (LOOP.replace("S->H", "S->H, S->L"), []),
        ):
            result = solve(quiz(graph + query, 0, 1, 2))
            self.assertEqual(result["fields"]["matching"], expected)
            self.assertEqual(result["answer"], "ABC"[len(expected)])

    def test_chinese_and_nonletter_nodes(self):
        graph = "控制流图入口为0，唯一出口为end。边列表：0→BB2，BB2→end。"
        text = quiz(graph + "节点0的直接后支配节点是哪个节点？", "0", "end", "BB2")
        self.assertEqual(solve(text)["answer"], "C")
        self.assertEqual(
            solve(quiz(graph + "回边（目标支配源）有多少条？", 2, 0, 1))["answer"], "B"
        )

    def test_abstains_on_incomplete_or_ambiguous_inputs(self):
        query = "Find the immediate dominator of J."
        for graph in (
            "Consider the CFG in the figure. ",
            DIAMOND.replace("only exit T.", ""),
            DIAMOND.replace("S->H", "S->H, S->H"),
            DIAMOND.replace("S->H", "S->H, L->S"),
            DIAMOND.replace("S->H", "S->H, T->L"),
            DIAMOND.replace("S->H", "S->H, S->h, h->J"),
            DIAMOND.replace("R->J", "R->?"),
            DIAMOND.replace("R->J", "R->R"),
            DIAMOND.replace("R->J", "R->J, U->R"),
            DIAMOND.replace("R->J", "R->J, R->U"),
            DIAMOND + "Remove H->R first. ",
            "[Select all that apply.] " + DIAMOND,
            "[Select one or more.] " + DIAMOND,
        ):
            self.assertIsNone(solve(quiz(graph + query, "S", "H", "L")), graph)
        for invalid in (
            "Find the immediate dominator of S.",
            "Find the immediate dominator of U.",
            "Which is not the immediate dominator of J?",
            "Find the immediate dominator of J and T.",
            "Find the dominator of J.",
        ):
            self.assertIsNone(solve(quiz(DIAMOND + invalid, "H", "S", "L")))
        for options in (["H", "H", "S"], ["T", "S", "J"], ["H", "S", "H or J"]):
            self.assertIsNone(solve(quiz(DIAMOND + query, *options)))
        self.assertIsNone(solve(quiz(LOOP + "How many DFS back edges?", 0, 1, 2)))
        self.assertIsNone(solve(quiz(LOOP + "How many back edges?", 0, 1, 2)))

    def test_dominance_matches_node_removal(self):
        # All subsets of six directed edges on top of a reachable backbone.
        optional = ["SB", "SC", "AC", "BA", "CB", "AT"]
        for flags in product((False, True), repeat=len(optional)):
            edges = ["SA", "AB", "BC", "CT"] + [
                edge for edge, flag in zip(optional, flags) if flag
            ]
            for reverse, root in ((False, "S"), (True, "T")):
                paths = [e[::-1] if reverse else e for e in edges]
                nodes = set("SABCT")
                parents = {n: {a for a, b in paths if b == n} for n in nodes}
                dom = _dom(root, parents)
                for removed in nodes:
                    seen = {root} - {removed}
                    for _ in nodes:
                        seen |= {v for u, v in paths if u in seen and v != removed}
                    self.assertEqual(
                        {v for v in nodes if removed in dom[v]}, nodes - seen
                    )
