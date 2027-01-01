"""P5 independent source-history logical integrity and deduplicated recovery tests.

Expected facts are obtained from the independently authored ZIP snapshots, not
from the integrity verifier's response. Test cases span NAV object kinds and
tampering that SQLite's own PRAGMA integrity_check still reports as 'ok'.
"""
from __future__ import annotations

import io
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.history_integrity import verify_history_database
from src.nav_history.private_store import verify_source_database


def archive(*sources: str) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as target:
        for n, source in enumerate(sources):
            target.writestr(f"object-{n}.txt", source)
    return buffer.getvalue()


def source(kind: str, ident: int, label: str, expression="MESSAGE('old');"):
    return (
        f"OBJECT {kind} {ident} {label}\n{{\n"
        "  OBJECT-PROPERTIES\n  {\n    Date=01/01/26;\n  }\n"
        "  CODE\n  {\n"
        f"    PROCEDURE Process();\n    BEGIN\n      {expression}\n    END;\n"
        "  }\n}\n"
    )


class P5LogicalHistoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "history.sqlite"
        self.baseline, self.same, self.modified = "a"*40, "b"*40, "c"*40
        self.original = [
            source("Codeunit", 721, "Service"),
            source("Table", 722, "Ledger"),
            source("Page", 723, "Console"),
            source("Report", 724, "Output"),
        ]
        self.revised = list(self.original)
        self.revised[0] = source("Codeunit", 721, "Service", "ERROR('changed');")
        self.revised[1] = source("Table", 722, "Ledger", "MESSAGE('revised');")
        self.revised.pop(3)
        self.revised.append(source("XMLport", 725, "Exchange"))
        with sqlite3.connect(self.path) as db:
            init_db(db)
            ingest_snapshot(db, self.baseline, None, "git-a", archive(*self.original),
                            "2026-12-01", "test", "first")
            ingest_snapshot(db, self.same, self.baseline, "git-b", archive(*self.original),
                            "2026-12-02", "test", "identical source, new ZIP blob")
            ingest_snapshot(db, self.modified, self.same, "git-c", archive(*self.revised),
                            "2026-12-03", "test", "change")
        self.assertEqual(sqlite3.connect(self.path).execute(
            "PRAGMA integrity_check"
        ).fetchone()[0], "ok")

    def _mutate(self, statement, params=()):
        with sqlite3.connect(self.path) as db:
            db.execute(statement, params)
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")

    def test_multisnapshot_reuse_and_source_verification(self):
        verified = verify_history_database(self.path, expected_commit=self.modified)
        self.assertEqual(verified["snapshot_count"], 3)
        self.assertEqual(verified["latest_object_count"], 4)
        self.assertEqual(verified["unique_original_source_versions"], 7)
        self.assertEqual(verified["source_mapping_count"], 12)
        self.assertEqual(verified["change_count"], 8)  # baseline 4, same 0, changed 4
        self.assertEqual(verified["fts_version_count"], 7)
        self.assertTrue(verified["source_deduplicated"])
        self.assertTrue(verified["history_sha256_semantically_verified"])
        self.assertFalse(verified["runtime_execution_verified"])
        public = verify_source_database(self.path, self.modified)
        self.assertEqual(public["logical_integrity"]["source_commit"], self.modified)

    def test_corrupted_blob_rejected_even_when_sqlite_page_integrity_is_ok(self):
        self._mutate(
            "UPDATE object_versions SET source_data=? WHERE source_sha256=(SELECT source_sha256 FROM snapshot_objects WHERE commit_sha=? AND object_key=?)",
            (b"OBJECT Codeunit 721 Changed\n{}\n", self.modified, "Codeunit721"),
        )
        with self.assertRaisesRegex(ValueError, "original-source SHA mismatch"):
            verify_history_database(self.path)

    def test_rewritten_content_hash_rejected_by_mapping_lineage(self):
        self._mutate(
            "UPDATE object_versions SET object_id=999 WHERE source_sha256=(SELECT source_sha256 FROM snapshot_objects WHERE commit_sha=? AND object_key=?)",
            (self.modified, "Codeunit721"),
        )
        with self.assertRaisesRegex(ValueError, "object identity mismatch|FTS object identity mismatch"):
            verify_history_database(self.path)

    def test_code_fingerprint_tampering_does_not_masquerade_as_metadata_only(self):
        self._mutate(
            "UPDATE object_versions SET code_sha256=? WHERE source_sha256=(SELECT source_sha256 FROM snapshot_objects WHERE commit_sha=? AND object_key=?)",
            ("0" * 64, self.modified, "Codeunit721"),
        )
        with self.assertRaisesRegex(ValueError, "canonical executable source SHA mismatch"):
            verify_history_database(self.path)

    def test_procedure_metadata_json_corruption_is_not_accepted(self):
        self._mutate(
            "UPDATE object_versions SET procedures_json=? WHERE source_sha256=(SELECT source_sha256 FROM snapshot_objects WHERE commit_sha=? AND object_key=?)",
            ('{not valid JSON', self.modified, "Codeunit721"),
        )
        with self.assertRaisesRegex(ValueError, "invalid procedures"):
            verify_history_database(self.path)

    def test_tampered_semantic_status_cannot_claim_code_change_is_metadata_only(self):
        self._mutate(
            "UPDATE changes SET semantic_status=? WHERE commit_sha=? AND object_key=?",
            ("metadata_only", self.modified, "Codeunit721"),
        )
        with self.assertRaisesRegex(ValueError, "semantic status differs"):
            verify_history_database(self.path)

    def test_missing_fts_posting_rejected_even_when_mapping_count_is_complete(self):
        with sqlite3.connect(self.path) as db:
            rowid = db.execute("SELECT rowid FROM history_fts_sources LIMIT 1").fetchone()[0]
            # Contentless FTS supports delete-all but the ordinary metadata
            # mapping remains, so a count-only check would have missed it.
            db.execute("INSERT INTO history_source_fts(history_source_fts) VALUES('delete-all')")
        with self.assertRaisesRegex(ValueError, "FTS"):
            verify_history_database(self.path)

    def test_missing_change_journal_rejected(self):
        self._mutate(
            "DELETE FROM changes WHERE commit_sha=? AND object_key=?",
            (self.modified, "Codeunit721"),
        )
        with self.assertRaisesRegex(ValueError, "journal"):
            verify_history_database(self.path)

    def test_change_reference_tampering_rejected(self):
        self._mutate(
            "UPDATE changes SET old_sha256=? WHERE commit_sha=? AND object_key=?",
            ("d"*64, self.modified, "Codeunit721"),
        )
        with self.assertRaisesRegex(ValueError, "journal version lineage"):
            verify_history_database(self.path)

    def test_same_count_snapshot_mapping_corruption_rejected(self):
        self._mutate(
            "UPDATE snapshot_objects SET source_sha256=(SELECT source_sha256 FROM snapshot_objects WHERE commit_sha=? AND object_key=?) WHERE commit_sha=? AND object_key=?",
            (self.baseline, "Codeunit721", self.modified, "Codeunit721"),
        )
        with self.assertRaisesRegex(ValueError, "journal"):
            verify_history_database(self.path)

    def test_nonancestor_snapshot_pointer_rejected(self):
        self._mutate("UPDATE snapshots SET parent_snapshot=? WHERE commit_sha=?",
                     ("f"*40, self.modified))
        with self.assertRaisesRegex(ValueError, "parent"):
            verify_history_database(self.path)

    def test_stale_checkpoint_rejected_without_faking_recovery(self):
        self._mutate("UPDATE checkpoints SET commit_sha=? WHERE name='last_indexed'",
                     (self.baseline,))
        with self.assertRaisesRegex(ValueError, "checkpoint"):
            verify_history_database(self.path)

    def test_unmapped_orphan_change_rejected(self):
        self._mutate(
            "INSERT INTO changes VALUES(?,?,?,?,?,?,?)",
            ("f"*40, "Codeunit999", "added", None, "0"*64,
             "unverified_structural_change", "{}"),
        )
        with self.assertRaisesRegex(ValueError, "orphaned change"):
            verify_history_database(self.path)

    def test_expected_commit_mismatch_refuses_false_generation(self):
        with self.assertRaisesRegex(ValueError, "HEAD does not match"):
            verify_history_database(self.path, expected_commit=self.baseline)


if __name__ == "__main__":
    unittest.main()
