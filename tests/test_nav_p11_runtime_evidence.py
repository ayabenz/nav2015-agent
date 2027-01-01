"""Independent physical NAV current-evidence gate regression across four roles."""
from __future__ import annotations

import hashlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from src.nav_history.runtime_evidence_gate import verify_runtime_evidence_roles

ROLES = ("native_sqlite", "semantic_index", "dependency_graph", "symbol_index")


class RuntimeEvidenceGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = "d" * 64
        self.evidence = {}
        for index, role in enumerate(ROLES):
            file = self.root / (role + ".db")
            with sqlite3.connect(file) as db:
                db.execute("CREATE TABLE evidence(identifier TEXT PRIMARY KEY, data TEXT)")
                db.execute("INSERT INTO evidence VALUES (?,?)", (role, self.source))
            self.evidence[role] = {
                "path": file.name,
                "sha256": hashlib.sha256(file.read_bytes()).hexdigest(),
                "source_zip_sha256": self.source,
            }
        semantic = self.evidence["semantic_index"]
        self.manifest = self.root / "semantic_manifest.json"
        self.manifest.write_text(json.dumps({
            "original_source_zip_sha256": self.source,
            "semantic_index_sha256": semantic["sha256"],
            "units_in_semantic_index": 2,
        }))

    def validate(self):
        return verify_runtime_evidence_roles(
            self.evidence, self.root, self.source, self.manifest.name
        )

    def test_all_sqlite_bytes_and_original_semantic_provenance_are_verified(self):
        receipt = self.validate()
        self.assertEqual(set(receipt["roles"]) - {"semantic_manifest_sha256"}, set(ROLES))
        self.assertEqual(receipt["roles"]["native_sqlite"]["sqlite_integrity"], "ok")
        self.assertFalse(receipt["activation_authorized"])
        self.assertFalse(receipt["runtime_mcp_execution_verified"])

    def test_missing_role_is_rejected_even_when_other_hashes_match(self):
        item = self.evidence.pop("symbol_index")
        with self.assertRaisesRegex(ValueError, "roles incomplete"):
            self.validate()
        self.evidence["symbol_index"] = item

    def test_changed_source_digest_or_bytes_fail_closed(self):
        with self.assertRaisesRegex(ValueError, "source or file SHA mismatch"):
            verify_runtime_evidence_roles(self.evidence, self.root, "0" * 64)
        (self.root / "native_sqlite.db").write_bytes(b"not sqlite")
        with self.assertRaisesRegex(ValueError, "not SQLite"):
            self.validate()

    def test_valid_header_with_corrupted_sqlite_rejected(self):
        file = self.root / "dependency_graph.db"
        content = file.read_bytes()[:64] + b"\x00" * 32
        file.write_bytes(content)
        self.evidence["dependency_graph"]["sha256"] = hashlib.sha256(content).hexdigest()
        with self.assertRaisesRegex(ValueError, "integrity|unreadable"):
            self.validate()

    def test_semantic_manifest_cannot_claim_other_source_or_index(self):
        manifest = json.loads(self.manifest.read_text())
        manifest["original_source_zip_sha256"] = "0" * 64
        self.manifest.write_text(json.dumps(manifest))
        with self.assertRaisesRegex(ValueError, "Semantic manifest"):
            self.validate()

    def test_relative_parent_escape_is_rejected(self):
        self.evidence["native_sqlite"]["path"] = "../other.db"
        with self.assertRaisesRegex(ValueError, "path outside evidence root"):
            self.validate()


if __name__ == "__main__":
    unittest.main()
