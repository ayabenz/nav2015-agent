"""Original Native candidate index completeness: catalog is not all evidence."""
import hashlib
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest

from src.nav_history.native_candidate_inventory import verify_native_candidate_catalog


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class NativeCatalogSourceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source_commit = "1" * 40
        (self.root / "candidates").mkdir()
        (self.root / "structural").mkdir()
        self.catalog = self.root / "catalog.sqlite"
        self.files = []
        with sqlite3.connect(self.catalog) as db:
            db.execute("CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)")
            db.executemany("INSERT INTO metadata VALUES(?,?)", [
                ("schema_version", "1"),
                ("candidate_count", "2"),
                ("inventory_count", "2"),
                ("source_sha", json.dumps(self.source_commit)),
            ])
            db.execute("CREATE TABLE candidates("
                       "candidate_id TEXT PRIMARY KEY,source_sha TEXT,"
                       "detail_path TEXT,detail_sha256 TEXT,detail_bytes INTEGER,"
                       "extra_path TEXT,extra_sha256 TEXT,status TEXT)")
            for index in (1, 2):
                path = self.root / "candidates" / (str(index) + ".sqlite")
                with sqlite3.connect(path) as candidate:
                    candidate.execute("CREATE TABLE evidence (source TEXT)")
                    candidate.execute("INSERT INTO evidence VALUES (?)",
                                      (self.source_commit,))
                self.files.append(path)
                extra = self.root / "structural" / (str(index) + ".json")
                extra.write_text(json.dumps({"index": index}))
                db.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?)",
                           ("Object " + str(index), self.source_commit,
                            str(path.relative_to(self.root)), checksum(path),
                            path.stat().st_size,
                            str(extra.relative_to(self.root)), checksum(extra),
                            "generated"))

    def verify(self, expected=None):
        return verify_native_candidate_catalog(
            self.catalog, self.root,
            self.source_commit if expected is None else expected,
        )

    def test_all_candidate_sqlites_and_structural_records_verified(self):
        manifest = self.verify()
        self.assertEqual(manifest["candidate_count"], 2)
        self.assertEqual(manifest["per_candidate_sqlite_verified"], 2)
        self.assertEqual(manifest["structural_extras_verified"], 2)
        self.assertTrue(manifest["source_commit_relation_verified"])
        self.assertFalse(manifest["activation_authorized"])

    def test_source_commit_must_match_current_generation(self):
        with self.assertRaisesRegex(ValueError, "different source commit"):
            self.verify("2" * 40)

    def test_missing_or_corrupted_candidate_must_invalidate_entire_catalog(self):
        self.files[0].write_bytes(b"corrupt")
        with self.assertRaisesRegex(ValueError, "checksum mismatch"):
            self.verify()

    def test_missing_structural_attachment_invalidates_catalog(self):
        (self.root / "structural/2.json").unlink()
        with self.assertRaises(FileNotFoundError):
            self.verify()

    def test_wrong_candidate_count_rejected_even_when_catalog_sha_exists(self):
        with sqlite3.connect(self.catalog) as db:
            db.execute("UPDATE metadata SET value='3' WHERE key='candidate_count'")
        with self.assertRaisesRegex(ValueError, "Incomplete or ambiguous"):
            self.verify()


if __name__ == "__main__":
    unittest.main()
