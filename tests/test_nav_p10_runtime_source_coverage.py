"""Observe actual NAV original-source reads without pretending branch completeness."""
import hashlib
import sqlite3
import tempfile
import unittest
from pathlib import Path

from src.nav_history.test_runtime_coverage import (
    observe_nav_test_source_access, readonly_trace_receipt,
)


class NavRuntimeSourceCoverageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "original-cal-source.zip"
        self.source.write_bytes(b"source fixture only")
        self.graph = self.root / "dependency.sqlite"
        with sqlite3.connect(self.graph) as db:
            db.execute("CREATE TABLE source(id INTEGER)")
            db.execute("INSERT INTO source VALUES(1)")

    def receipt(self, state):
        return readonly_trace_receipt(
            state, hashlib.sha256(b"test source").hexdigest(),
            hashlib.sha256(self.source.read_bytes()).hexdigest(),
        )

    def test_direct_source_and_sqlite_access_recorded_without_raw_source(self):
        with observe_nav_test_source_access([self.source, self.graph]) as trace:
            self.source.read_bytes()
            with sqlite3.connect(self.graph) as db:
                self.assertEqual(db.execute("SELECT COUNT(*) FROM source").fetchone()[0], 1)
        record = self.receipt(trace)
        self.assertEqual(record["schema"], "nav-test-runtime-source-observation-v1")
        self.assertEqual(len(record["observed_source_accesses"]), 2)
        self.assertFalse(record["safe_to_skip"])
        self.assertFalse(record["trace_completeness_proved"])
        self.assertNotIn(str(self.source), str(record))

    def test_absence_of_observed_access_never_authorizes_skip(self):
        with observe_nav_test_source_access([self.source]) as trace:
            self.assertEqual(7 * 8, 56)
        record = self.receipt(trace)
        self.assertEqual(record["observed_source_accesses"], [])
        self.assertFalse(record["safe_to_skip"])
        self.assertFalse(record["trace_completeness_proved"])

    def test_nested_trace_does_not_contaminate_other_test(self):
        with observe_nav_test_source_access([self.graph]) as outer:
            with observe_nav_test_source_access([self.source]) as inner:
                self.source.read_bytes()
            self.graph.read_bytes()
        self.assertEqual(len(outer["tracked_reads"]), 1)
        self.assertEqual(len(inner["tracked_reads"]), 1)
        self.assertNotEqual(outer["tracked_reads"], inner["tracked_reads"])

    def test_untracked_nonexistent_file_is_rejected(self):
        with self.assertRaises(FileNotFoundError):
            with observe_nav_test_source_access([self.root / "missing.zip"]):
                pass


if __name__ == "__main__":
    unittest.main()
