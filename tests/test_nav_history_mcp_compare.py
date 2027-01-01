"""Independent synthetic two-snapshot MCP historical comparison regression."""
import io
import os
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.mcp_compare import compare_historical_versions
from src.nav_history.mcp_readonly import (
    history_status, read_historical_source, search_history,
)

def _archive(source: str) -> bytes:
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w") as z:
        z.writestr("objects.txt", source)
    return output.getvalue()

def _source(object_id: int, expression: str) -> str:
    return (f"OBJECT Codeunit {object_id} Unit {object_id}\n"
            "{\nCODE\n{\n PROCEDURE Process();\n BEGIN\n"
            f" {expression}\n END;\n}}\n}}\n")

class HistoricalVersionComparisonTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "history.sqlite"
        self.before, self.after = "a" * 40, "b" * 40
        self.first = _source(734, "MESSAGE('old');")
        self.second = _source(734, "ERROR('new');")
        with sqlite3.connect(self.path) as db:
            init_db(db)
            ingest_snapshot(db, self.before, None, "blob-a",
                            _archive(self.first), "2026-01-01", "tester", "baseline")
            ingest_snapshot(db, self.after, self.before, "blob-b",
                            _archive(self.second), "2026-02-01", "tester", "change")
        patch = mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(self.path)})
        patch.start()
        self.addCleanup(patch.stop)

    def test_two_versions_source_verified_and_static_only(self):
        result = compare_historical_versions(self.before, self.after, "Codeunit734")
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["change_kind"], "modified")
        self.assertEqual(result["procedure_changes"]["code_token_modified"], ["procedure:process"])
        self.assertEqual(result["control_and_dataflow"]["analyzed"], 1)
        self.assertFalse(result["runtime_verified"])
        self.assertFalse(result["deployment_verified"])
        for commit in (self.before, self.after):
            response = read_historical_source(commit, "Codeunit734")
            self.assertEqual(response["status"], "success")
        self.assertEqual(history_status()["indexed_snapshots"], 2)
        self.assertIn("Codeunit734", [x["object_key"] for x in search_history(object_key="Codeunit734")["results"]])

    def test_identical_and_reversed_snapshots(self):
        same = compare_historical_versions(self.before, self.before, "Codeunit734")
        self.assertEqual(same["change_kind"], "unchanged")
        self.assertFalse(same["procedure_changes"]["modified"])
        reverse = compare_historical_versions(self.after, self.before, "Codeunit734")
        self.assertEqual(reverse["change_kind"], "modified")

    def test_missing_commit_and_object_are_not_fabricated(self):
        self.assertEqual(compare_historical_versions("c" * 40, self.after, "Codeunit734")["error"]["code"],
                         "NAV_HISTORY_SNAPSHOT_NOT_FOUND")
        self.assertEqual(compare_historical_versions(self.before, self.after, "Codeunit123")["error"]["code"],
                         "NAV_HISTORY_OBJECT_NOT_FOUND")
        self.assertEqual(compare_historical_versions(self.before, self.after, "Codeunit734; DROP TABLE snapshots")["error"]["code"],
                         "NAV_HISTORY_ARGUMENT")

    def test_removed_object_and_storage_deduplication(self):
        empty = "OBJECT Codeunit 735 Other\n{\nCODE\n{\n}\n}\n"
        with sqlite3.connect(self.path) as db:
            ingest_snapshot(db, "c" * 40, self.after, "blob-c", _archive(empty),
                            "2026-03-01", "tester", "removed")
            total = db.execute("SELECT COUNT(*) FROM object_versions").fetchone()[0]
            self.assertEqual(total, 3)
        result = compare_historical_versions(self.after, "c" * 40, "Codeunit734")
        self.assertEqual(result["change_kind"], "removed")
        self.assertEqual(result["procedure_changes"]["removed"], ["procedure:process"])

    def test_integrity_error_blocks_false_comparison(self):
        with sqlite3.connect(self.path) as db:
            db.execute("UPDATE object_versions SET source_data=? WHERE source_data=?",
                       (b"tampered", self.first.encode()))
        result = compare_historical_versions(self.before, self.after, "Codeunit734")
        self.assertEqual(result["error"]["code"], "NAV_HISTORY_INTEGRITY_ERROR")

    def test_table_field_added_source_verified(self):
        old = ("OBJECT Table 736 Demo\n{\nFIELDS\n{\n"
               " { 1; ; Number; Code[20] }\n}\nCODE\n{\n}\n}\n")
        new = old.replace(" { 1; ; Number; Code[20] }",
                          " { 1; ; Number; Code[20] }\n { 2; ; Status; Option }")
        with sqlite3.connect(self.path) as db:
            ingest_snapshot(db, "d" * 40, self.after, "blob-d",
                            _archive(old), "2026-03-01", "tester", "table baseline")
            ingest_snapshot(db, "e" * 40, "d" * 40, "blob-e",
                            _archive(new), "2026-04-01", "tester", "field added")
        result = compare_historical_versions("d" * 40, "e" * 40, "Table736")
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["field_changes"]["added"], ["2"])
        self.assertEqual(result["procedure_changes"]["modified"], [])
        self.assertFalse(result["runtime_verified"])

    def test_comment_change_does_not_create_executable_token_delta(self):
        changed = self.second.replace(" ERROR('new');",
                                      " // documentary change\n ERROR('new');")
        with sqlite3.connect(self.path) as db:
            ingest_snapshot(db, "f" * 40, self.after, "blob-f",
                            _archive(changed), "2026-03-01", "tester", "comment edit")
        result = compare_historical_versions(self.after, "f" * 40, "Codeunit734")
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["change_kind"], "modified")
        self.assertEqual(result["procedure_changes"]["code_token_modified"], [])
        self.assertEqual(result["procedure_changes"]["non_token_modifications"],
                         ["procedure:process"])
        self.assertFalse(result["deployment_verified"])

if __name__ == "__main__":
    unittest.main()
