"""Check bundled course materials offline, using the same parsers as GpuPT."""

import csv
import hashlib
import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from gpupt.benchmark import load_cases
from gpupt.evidence import SlideIndex
from gpupt.materials import SLIDE_COUNT, combine_notes


ROOT = Path(__file__).resolve().parents[1] / "resources"
KB = ROOT / "knowledge"
EVAL = ROOT / "evaluation"
TRAIN = ROOT / "training"
DATASETS = {"exam": 171, "dev": 412, "holdout": 50, "tune": 48}


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def rows(path):
    with path.open(encoding="utf-8-sig") as stream:
        return [json.loads(line) for line in stream]


class CourseDataTests(unittest.TestCase):
    def test_checksums(self):
        for manifest in (KB / "sha256.txt", EVAL / "SHA256SUMS", TRAIN / "SHA256SUMS"):
            lines = manifest.read_text(encoding="utf-8").splitlines()
            self.assertTrue(lines)
            for line in lines:
                expected, name = line.split("  ", 1)
                path = manifest.parent / name
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected, name)

    def test_lecture_alignment(self):
        index = read(KB / "slides_index.json")
        self.assertEqual(len(index), SLIDE_COUNT)
        records = zip(index, rows(KB / "slides_structured.jsonl"), rows(KB / "slides_ocr.jsonl"),
                      rows(KB / "slide_boxes.jsonl"), strict=True)
        for n, (meta, slide, ocr, boxes) in enumerate(records, 1):
            sid = f"slide_{n:04d}"
            for item in (meta, slide, ocr, boxes):
                self.assertEqual(item["slide_id"], sid)
            self.assertEqual(meta["file"], f"slides/{sid}.png")
            self.assertEqual(slide["pdf_page"], (n + 1) // 2)
            self.assertEqual(slide["half"], "top" if n % 2 else "bottom")
            self.assertEqual(slide["text"], ocr["text"])
            self.assertEqual(len(boxes["boxes"]), ocr["n_boxes"])
        self.assertEqual(len(SlideIndex(KB / "slides_structured.jsonl").docs), 1305)

    def test_notes_and_sources(self):
        ids = {r["slide_id"] for r in read(KB / "slides_index.json")}
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "course.jsonl"
            self.assertEqual(combine_notes(target, KB), 6215)
            with self.assertRaisesRegex(ValueError, "already exists"):
                combine_notes(target, KB)
            combined = rows(target)
        offset = 0
        for name, n in (("clean", 1182), ("astra_core", 324), ("confusions", 139),
                        ("book", 4546), ("official", 24)):
            notes = rows(KB / (name + ".jsonl"))
            self.assertEqual(len(notes), n)
            self.assertEqual(combined[offset:offset + n], notes)
            offset += n
            self.assertTrue(all(r["sources"] for r in notes))
            if name in ("clean", "astra_core"):
                self.assertTrue(all(set(r["sources"]) <= ids for r in notes))
            if name == "book":
                self.assertEqual(sorted(Counter(r["title"] for r in notes).values()), [878, 3668])
                self.assertTrue(all(r["location"] and r["fragments"] for r in notes))

    def test_contrast_cards(self):
        path = KB / "confusions.jsonl"
        stats = read(ROOT / "experiments/knowledge/teacher_stats.json")
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), stats["sha"])
        parents = {r["slide_id"]: r["sources"] for r in rows(KB / "astra_core.jsonl")}
        cards = rows(path)
        self.assertEqual(len(cards), stats["selected"])
        for card in cards:
            self.assertTrue(card["accepted"])
            self.assertEqual(card["model"], stats["model"])
            self.assertEqual(card["sources"], parents[card["parent"]])

    def test_evaluation_files(self):
        for split, count in DATASETS.items():
            base = EVAL / f"{split}{count}"
            cases = load_cases(base / "benchmark.jsonl")
            self.assertEqual(len(cases), count)
            labels = read(base / "answers.json")
            self.assertEqual({uid: gold for uid, (_, gold) in cases.items()}, labels)
            questions = rows(base / "questions.jsonl")
            self.assertTrue(all(set(q) == {"uid", "kind", "q"} for q in questions))
            self.assertEqual([dict(q, gold=labels[q["uid"]]) for q in questions],
                             rows(base / "benchmark.jsonl"))

    def test_training_relationships(self):
        sets = {}
        for folder, count in (("V9_EN-500", 500), ("V10-500", 500),
                              ("V10R-500", 500), ("V10R-Think100", 100)):
            cases = load_cases(TRAIN / folder / "benchmark.jsonl")
            self.assertEqual(len(cases), count)
            sets[folder] = cases
        for item in rows(TRAIN / "V10R-500/master.jsonl"):
            self.assertIn(item["parent"], sets["V10-500"])
        for subset in (sets["V10R-Think100"], load_cases(EVAL / "tune48/benchmark.jsonl")):
            for uid, (q, gold) in subset.items():
                original, answer = sets["V10R-500"][uid]
                self.assertEqual((q.tagged, gold), (original.tagged, answer))

    def test_experiment_scores(self):
        tables = list((ROOT / "experiments").glob("*/*.csv"))
        self.assertTrue(tables)
        for table in tables:
            with self.subTest(table=table):
                if table.name == "mixed_astra_replay.csv":
                    continue  # Derived replay with no separate score summary.
                with table.open(encoding="utf-8-sig", newline="") as src:
                    predictions = list(csv.DictReader(src))
                if table.name == "paired.csv":
                    report = read(table.parent / "summary.json")
                    scores = report.get("modes", report)
                    split = "exam"
                else:
                    report = read(table.with_suffix(".json"))
                    split, scores = report["split"], report["metrics"]
                labels = read(EVAL / f"{split}{DATASETS[split]}" / "answers.json")
                self.assertEqual(len(predictions), len(labels))
                self.assertEqual({r["uid"]: r["gold"] for r in predictions}, labels)
                for mode, result in scores.items():
                    hits = sum(row[mode] == labels[row["uid"]] for row in predictions)
                    self.assertEqual(hits, result["correct"], mode)
