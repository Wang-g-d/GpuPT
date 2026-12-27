import csv
import tempfile
import unittest
from pathlib import Path

from gpupt import audit


RESULTS = Path(__file__).resolve().parents[1] / "results"


class AuditTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.directory = Path(tmp.name)

    def copy_with_changes(self, filename, change):
        for name in ("observations.csv", "summary.csv"):
            with (RESULTS / name).open(encoding="utf-8-sig", newline="") as src:
                rows = list(csv.reader(src))
            if name == filename:
                change(rows)
            with (self.directory / name).open("w", newline="", encoding="utf-8") as dst:
                csv.writer(dst).writerows(rows)

    def test_all_metrics(self):
        stats = audit.audit(RESULTS)
        self.assertEqual(len(stats), 34)
        self.assertEqual(stats["past", "original", "review"]["hits"], 152)
        self.assertEqual(stats["final", "original", "review"]["hits"], 63)
        self.assertEqual(stats["past", "base", "direct"]["empty"], 4)

    def test_reject_private_fields_and_text(self):
        def add_column(rows):
            rows[0].append("answer")

        def insert_text(rows):
            rows[1][0] = "identifier"

        for change in (add_column, insert_text):
            with self.subTest(change=change.__name__):
                self.copy_with_changes("observations.csv", change)
                with self.assertRaises(ValueError):
                    audit.audit(self.directory)

    def test_incomplete_or_duplicate_observations(self):
        for change in (lambda rows: rows.pop(), lambda rows: rows.append(rows[1])):
            self.copy_with_changes("observations.csv", change)
            with self.assertRaises(ValueError):
                audit.audit(self.directory)

    def test_mismatched_count(self):
        def change_tokens(rows):
            col = rows[0].index("tokens")
            rows[1][col] = str(int(rows[1][col]) + 1)

        self.copy_with_changes("observations.csv", change_tokens)
        with self.assertRaisesRegex(ValueError, "tokens"):
            audit.audit(self.directory)

    def test_missing_summary_group(self):
        self.copy_with_changes("summary.csv", lambda rows: rows.pop())
        with self.assertRaisesRegex(ValueError, "Missing"):
            audit.audit(self.directory)


if __name__ == "__main__":
    unittest.main()
