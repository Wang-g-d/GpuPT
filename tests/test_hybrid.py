"""Small, model-free fixtures. Retrieval must be independent of IDs and labels."""

import json
from pathlib import Path
import tempfile
import unittest

from gpupt.decisions import parse_input
from gpupt.evidence import SlideIndex
from gpupt.hybrid import HybridIndex

try:
    import numpy as np
except ImportError:
    np = None


def question(stem):
    return parse_input(stem + "\nA. alpha\nB. beta\nC. gamma", "single")


@unittest.skipIf(np is None, "Hybrid retrieval uses optional numpy")
class HybridTests(unittest.TestCase):
    def notes(self, *items):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.jsonl"
            docs = [dict(slide_id=str(i), text=t) if isinstance(t, str) else t
                    for i, t in enumerate(items)]
            path.write_text("\n".join(json.dumps(d) for d in docs), encoding="utf8")
            return SlideIndex(path)

    def test_rank_fusion_and_unmodified_query(self):
        base = self.notes(
            "Shared memory conflicts affect performance of a warp.",
            "Shared memory may be partitioned among banks by address.",
            "线程块可以使用片上高速存储器，其中的存储体冲突影响线程执行速度。",
        )
        q = question("Shared memory conflicts?")
        called = []

        def encode(text):
            called.append(text)
            return np.array([7., 0.])

        vectors = np.array([[0., 2.], [2., 1.], [3., 0.]])
        index = HybridIndex(base, vectors, encode, slide_ids=["0", "1", "2"])
        result = index.lookup(q)
        self.assertEqual(called, [q.bare])
        # First lexical hit is row 0. First semantic hit is row 2.
        # Row 1 has corroboration from both routes.
        self.assertEqual([s for s, _ in result], ["1", "2", "0"])
        self.assertEqual(len(index.lookup(q, limit=1)), 1)
        self.assertEqual(index.lookup(q, limit=0), [])
        np.testing.assert_array_equal(vectors, [[0., 2.], [2., 1.], [3., 0.]])

    def test_cross_language_and_weak_matches(self):
        base = self.notes(
            "多个线程访问共享存储器的同一个字时，读请求可由广播完成。",
            "分块计算矩阵乘法时，需要让线程块中的线程协作载入数据。",
        )
        q = question("Can shared reads be broadcast?")
        self.assertFalse(base.lookup(q))
        index = HybridIndex(base, [[1, 0], [0, 1]], lambda text: [1, 0])
        self.assertEqual([s for s, _ in index.lookup(q)], ["0"])
        weak = HybridIndex(base, [[1, 0], [0, 1]], lambda text: [-1, 0])
        self.assertEqual(weak.lookup(q), [])

    def test_code_identifier_and_excerpt(self):
        base = self.notes(
            "Copy routines in the runtime " + "overview " * 80 +
            "cudaMemcpy moves bytes between these memory regions.",
            "The cudaMemcpyAsync variant supports an asynchronous transfer.",
        )
        q = question("Which cudaMemcpy?")
        self.assertFalse(base.lookup(q))
        args = base, [[0, 1], [0, 1]], lambda text: [1, 0]
        rows = HybridIndex(*args).lookup(q)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][0], "0")
        self.assertIn("cudaMemcpy", rows[0][1])
        self.assertLessEqual(len(rows[0][1]), 360)
        self.assertNotIn("cudaMemcpy", HybridIndex(*args, focus=False).lookup(q)[0][1])

    def test_lexical_and_dense_and_name_leakage(self):
        stem = "What is the default behavior of cudaMemcpy across devices?"
        options = ["destination first", "source last", "either"]
        q = parse_input(stem + "".join(f"\n{x}. {s}" for x, s in zip("ABC", options)), "single")
        base = self.notes(
            dict(slide_id="key", text="Which cudaMemcpy transfer is valid here?", answer="A"),
            "Answer: cudaMemcpy is an API for copying between buffers.",
            stem + " Here is a detailed explanation of the topic.",
            "cudaMemcpy includes destination first and source last in this example.",
            "Correct answer = A for this example on cudaMemcpy across devices.",
            "The final answer is ABC for this cudaMemcpy problem.",
            "CUDA arrays require specific transfer routines in some cases.",
        )
        self.assertEqual(base.excluded, 2)
        index = HybridIndex(base, [[1, 0]] * 5, lambda text: [1, 0], depth=1)
        self.assertEqual([s for s, _ in index.lookup(q, 1)], ["6"])

    def test_cache_validation(self):
        base = self.notes("One long enough note concerning shared memory.",
                          "A second long enough note on storage.")
        encode = lambda text: [1, 0]
        for bad in ([[1, 2]], [[1], [0]], [[1], [float("nan")]], [[], []], [1, 2]):
            with self.assertRaises(ValueError):
                HybridIndex(base, bad, encode)
        with self.assertRaises(ValueError):
            HybridIndex(base, [[1, 0], [0, 1]], encode, slide_ids=["1", "0"])
        for v in ([0, 0], [1], [[1, 0]], [0, float("inf")]):
            index = HybridIndex(base, [[1, 0], [0, 1]], lambda text: v)
            with self.assertRaises(ValueError):
                index.lookup(question("Shared memory?"))
        duplicates = self.notes(dict(slide_id=1, text="One sufficiently long piece of slide text."),
                                dict(slide_id=1, text="Another sufficiently long piece of slide text."))
        with self.assertRaises(ValueError):
            HybridIndex(duplicates, [[1], [1]], encode)
