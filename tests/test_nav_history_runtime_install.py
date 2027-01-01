"""Focused private optional NAV history runtime source-generation proof."""
from __future__ import annotations

import hashlib
import io
import json
import os
from pathlib import Path
import sqlite3
import tempfile
import unittest
import zipfile
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.runtime_install import install_history


class Stream(io.BytesIO):
    def iter_chunks(self, chunk_size=1024*1024):
        while True:
            chunk = self.read(chunk_size)
            if not chunk:
                break
            yield chunk


class Client:
    def __init__(self, manifest, content):
        self.manifest = manifest
        self.content = content
    def get_object(self, *, Bucket, Key):
        if Key == "history/active.json":
            return {"Body": Stream(json.dumps(self.manifest).encode())}
        if Key == self.manifest["database_key"]:
            return {"Body": Stream(self.content)}
        raise ValueError("Unexpected object")


class RuntimeHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        dbpath = root / "baseline.sqlite"
        stream = io.BytesIO()
        with zipfile.ZipFile(stream, "w") as z:
            z.writestr("objects/Codeunit80.txt",
                       "OBJECT Codeunit 80 Example\n{\nOBJECT-PROPERTIES\n{\nDate=01/01/26;\n}\n}")
        with sqlite3.connect(dbpath) as db:
            init_db(db)
            ingest_snapshot(db, "a"*40, None, "blob",
                            stream.getvalue(), "2026-01-01", "export", "baseline")
        self.dbbytes = dbpath.read_bytes()
        self.zipsha = hashlib.sha256(stream.getvalue()).hexdigest()
        self.manifest = {
            "schema_version": 1, "source_commit": "a"*40,
            "source_zip_sha256": self.zipsha,
            "database_key": "history/generations/"+"a"*40+"/history.sqlite",
            "database_sha256": hashlib.sha256(self.dbbytes).hexdigest(),
            "database_size": len(self.dbbytes),
        }

    def test_source_bound_history_installs_private_sqlite(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            result = install_history(Client(self.manifest, self.dbbytes),
                                     "private", Path(self.temp.name)/"runtime", self.zipsha)
            self.assertEqual(result["status"], "verified")
            installed = Path(os.environ["NAV_HISTORY_DATABASE"])
            self.assertEqual(installed.read_bytes(), self.dbbytes)

    def test_mismatched_current_source_never_activates_old_history(self):
        with mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": ""}, clear=False):
            result = install_history(Client(self.manifest, self.dbbytes),
                                     "private", Path(self.temp.name)/"runtime", "b"*64)
            self.assertEqual(result["status"], "stale_or_incompatible")
            self.assertFalse(result["active"])

    def test_corrupted_data_does_not_replace_current(self):
        root = Path(self.temp.name)/"runtime"
        dest = root/"data/history/nav_source_history.sqlite"
        dest.parent.mkdir(parents=True)
        dest.write_bytes(b"prior-good-database")
        tampered = bytearray(self.dbbytes)
        tampered[len(tampered)//2] ^= 1
        with self.assertRaisesRegex(ValueError, "checksum"):
            install_history(Client(self.manifest, bytes(tampered)),
                            "private", root, self.zipsha)
        self.assertEqual(dest.read_bytes(), b"prior-good-database")

    def test_rehashed_corrupt_original_source_is_rejected_before_activation(self):
        root = Path(self.temp.name) / "tamper"
        target = root / "data/history/nav_source_history.sqlite"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(b"existing history remains in place")
        rewritten = Path(self.temp.name) / "rewritten.sqlite"
        rewritten.write_bytes(self.dbbytes)
        with sqlite3.connect(rewritten) as db:
            db.execute("UPDATE object_versions SET source_data=?", (b"OBJECT Codeunit 80 Fabricated\\n{ }",))
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")
        forged_bytes = rewritten.read_bytes()
        forged = dict(self.manifest)
        forged["database_sha256"] = hashlib.sha256(forged_bytes).hexdigest()
        forged["database_size"] = len(forged_bytes)
        with self.assertRaisesRegex(ValueError, "original-source SHA mismatch"):
            install_history(Client(forged, forged_bytes), "private", root, self.zipsha)
        self.assertEqual(target.read_bytes(), b"existing history remains in place")

    def test_rehashed_internal_zip_lineage_mismatch_does_not_activate(self):
        root = Path(self.temp.name) / "tamper-source"
        rewritten = Path(self.temp.name) / "rewritten-source.sqlite"
        rewritten.write_bytes(self.dbbytes)
        with sqlite3.connect(rewritten) as db:
            db.execute("UPDATE snapshots SET zip_sha256=?", ("b" * 64,))
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchone()[0], "ok")
        forged_bytes = rewritten.read_bytes()
        forged = dict(self.manifest)
        forged["database_sha256"] = hashlib.sha256(forged_bytes).hexdigest()
        forged["database_size"] = len(forged_bytes)
        with self.assertRaisesRegex(ValueError, "ZIP SHA differs"):
            install_history(Client(forged, forged_bytes), "private", root, self.zipsha)
        self.assertFalse((root / "data/history/nav_source_history.sqlite").exists())

    def test_oversized_download_fails_before_activation(self):
        root = Path(self.temp.name)/"oversized-runtime"
        with self.assertRaisesRegex(ValueError, "bounded bytes"):
            install_history(Client(self.manifest, self.dbbytes+b"extra"),
                            "private", root, self.zipsha)
        self.assertFalse((root/"data/history/nav_source_history.sqlite").exists())


if __name__ == "__main__":
    unittest.main()
