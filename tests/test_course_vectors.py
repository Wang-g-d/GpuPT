"""Check the published vector files against their source texts without a model."""

import hashlib
import json
from pathlib import Path
import unittest

from gpupt.__main__ import read_questions
from gpupt.evidence import SlideIndex
from gpupt.vectors import INSTRUCTION, fingerprint, signature

try:
    import numpy as np
except ImportError:
    np = None


RESOURCES = Path(__file__).resolve().parents[1] / "resources"
INDICES = RESOURCES / "indices"
SLIDES = INDICES / "slides.npz"


@unittest.skipIf(np is None, "NumPy is optional")
class CourseVectorTests(unittest.TestCase):
    def assert_vectors(self, matrix, rows):
        self.assertEqual(matrix.shape, (rows, 1024))
        self.assertEqual(matrix.dtype, np.dtype("<f4"))
        self.assertTrue(np.isfinite(matrix).all())
        np.testing.assert_allclose(np.linalg.norm(matrix, axis=1), 1, atol=1e-5)

    def test_slides(self):
        base = SlideIndex(RESOURCES / "knowledge" / "slides_structured.jsonl")
        ids = [doc[0] for doc in base.docs]
        self.assertEqual(len(set(ids)), 1305)
        with np.load(SLIDES, allow_pickle=False) as data:
            self.assertEqual(data["ids"].tolist(), ids)
            self.assertEqual(data["source"].item(), signature(base))
            self.assertEqual(data["ctx"].item(), 2048)
            self.assertEqual(
                data["model"].item(),
                "06507c7b42688469c4e7298b0a1e16deff06caf291cf0a5b278c308249c3e439",
            )
            self.assert_vectors(data["vectors"], len(ids))

    def questions(self, dataset):
        path = RESOURCES / "evaluation" / dataset / "questions.jsonl"
        with path.open(encoding="utf-8-sig") as stream:
            return list(read_questions(stream, lines=True, kind=None))

    def assert_queries(self, name, questions, count):
        self.assertEqual(len(questions), count)
        self.assertEqual(len({q.uid for q in questions}), count)
        inputs = [fingerprint(SLIDES), INSTRUCTION, [q.bare for q in questions]]
        payload = json.dumps(inputs, ensure_ascii=False, sort_keys=True).encode("utf-8")
        with np.load(INDICES / name, allow_pickle=False) as data:
            self.assertEqual(set(data.files), {"key", "query"})
            self.assertEqual(data["key"].item(), hashlib.sha256(payload).hexdigest())
            self.assert_vectors(data["query"], count)

    def test_exam_queries(self):
        self.assert_queries("exam.npz", self.questions("exam171"), 171)

    def test_dev_queries(self):
        by_id = {q.uid: q for q in self.questions("dev412")}
        self.assertEqual(len(by_id), 412)
        ids = json.loads((INDICES / "dev_ids.json").read_text(encoding="utf-8"))
        self.assert_queries("dev.npz", [by_id[uid] for uid in ids], 18)
