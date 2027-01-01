"""Independent retrieval expectations for generic source-history discovery.

Fixture identifies multiple domains; expected identities are authored independently
of the query ranking implementation and not derived from returned candidates.
"""
from __future__ import annotations

import io
import os
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.mcp_readonly import search_history


def _zip(*objects: str) -> bytes:
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as archive:
        for n, body in enumerate(objects):
            archive.writestr(f"source-{n}.txt", body)
    return data.getvalue()


def _codeunit(number: int, object_name: str, procedure: str, statement: str) -> str:
    return (f"OBJECT Codeunit {number} {object_name}\n{{\n"
            "CODE\n{\n"
            f" PROCEDURE {procedure}();\n BEGIN\n {statement};\n END;\n"
            "}\n}\n")


def _table(number: int, object_name: str, field_name: str, procedure: str) -> str:
    return (f"OBJECT Table {number} {object_name}\n{{\nFIELDS\n{{\n"
            f" {{ 1; ; {field_name}; Code[20] }}\n"
            "}\nCODE\n{\n"
            f" PROCEDURE {procedure}();\n BEGIN\n MESSAGE('checked');\n END;\n"
            "}\n}\n")


class HistoryDiscoveryIndependentTests(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        db_path = Path(td.name) / "history.sqlite"
        self.db_path = db_path
        purchase = _codeunit(731, "PurchaseGateway", "ValidateReceiptAllocation",
                             "MESSAGE('purchase receipt validation')")
        warehouse = _codeunit(742, "WarehouseTransferGateway", "PrepareTransferPick",
                              "MESSAGE('warehouse transfer pick')")
        finance = _table(753, "FinancialJournal", "AccountPostingGroup", "CheckLedgerEntry")
        before = _zip(purchase, warehouse, finance)
        after = _zip(purchase.replace("MESSAGE(", "ERROR("), warehouse, finance)
        with sqlite3.connect(db_path) as conn:
            init_db(conn)
            ingest_snapshot(conn, "a"*40, None, "blob-before", before, "2026-03-01",
                            "test", "baseline")
            ingest_snapshot(conn, "b"*40, "a"*40, "blob-after", after, "2026-03-02",
                            "test", "modified")
        patch = mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(db_path)})
        patch.start()
        self.addCleanup(patch.stop)

    def _hits(self, query, *, limit=20, offset=0):
        response = search_history(query=query, limit=limit, offset=offset)
        self.assertEqual(response["status"], "success", response)
        return response

    def test_unseen_named_procedure_without_object_id(self):
        result = self._hits("ValidateReceiptAllocation")
        self.assertEqual(result["source_hits"][0]["object_key"], "Codeunit731")
        self.assertIn("ValidateReceiptAllocation",
                      result["source_hits"][0]["matching_procedures"])
        self.assertEqual(result["source_discovery"]["candidate_scope"],
                         "ranked_original_source_fts")

    def test_warehouse_keyword_without_object_id(self):
        result = self._hits("WarehouseTransferGateway")
        self.assertEqual(result["source_hits"][0]["object_key"], "Codeunit742")
        self.assertFalse(result["runtime_verified"])

    def test_finance_field_discovery_without_object_id(self):
        result = self._hits("AccountPostingGroup")
        self.assertEqual(result["source_hits"][0]["object_key"], "Table753")

    def test_exact_object_identity_with_and_without_space(self):
        for name in ("Codeunit 731", "Codeunit731", "CODEUNIT731"):
            result = self._hits(name)
            self.assertEqual({h["object_key"] for h in result["source_hits"]},
                             {"Codeunit731"}, name)
            self.assertEqual(len(result["source_hits"]), 2, name)

    def test_original_source_version_identity_not_conflated(self):
        response = self._hits("ValidateReceiptAllocation")
        rows = [h for h in response["source_hits"] if h["object_key"] == "Codeunit731"]
        self.assertEqual(len(rows), 2)
        self.assertNotEqual(rows[0]["source_sha256"], rows[1]["source_sha256"])
        self.assertEqual({r["last_indexed_commit"] for r in rows},
                         {"a"*40, "b"*40})
        for row in rows:
            self.assertEqual(len(row["source_sha256"]), 64)
            self.assertEqual(row["evidence_status"],
                             "fulltext_candidate_not_semantic_proof")
            self.assertTrue(row["source_sha256_verified"])

    def test_pagination_is_explicit_and_deterministic(self):
        first = self._hits("PROCEDURE", limit=1)
        self.assertTrue(first["source_hits_truncated"])
        self.assertEqual(first["next_offset"], 1)
        second = self._hits("PROCEDURE", limit=1, offset=1)
        self.assertNotEqual(first["source_hits"][0]["source_sha256"],
                            second["source_hits"][0]["source_sha256"])

    def test_unmatched_input_and_sql_metacharacters_do_not_fabricate_evidence(self):
        self.assertEqual(self._hits("notarealprocedureever")["source_hits"], [])
        # SQL-looking input may legitimately match the word TABLE in real
        # source; it must never execute SQL or fabricate a NAV source identity.
        suspicious = self._hits("'; DROP TABLE changes; --")
        self.assertTrue(all(hit["object_key"] in {"Codeunit731", "Codeunit742", "Table753"}
                            for hit in suspicious["source_hits"]))
        with sqlite3.connect(self.db_path) as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM changes").fetchone()[0], 4)
        self.assertEqual(self._hits("AccountPostingGroup")["source_hits"][0]["object_key"],
                         "Table753")

    def test_corrupted_source_is_not_served_as_verified(self):
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT source_sha256 FROM object_versions WHERE procedures_json LIKE '%ValidateReceiptAllocation%' LIMIT 1"
            ).fetchone()
            conn.execute("UPDATE object_versions SET source_data=? WHERE source_sha256=?",
                         (b"corrupted", row[0]))
        result = search_history(query="ValidateReceiptAllocation")
        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error"]["code"], "NAV_HISTORY_READ_ERROR")

if __name__ == "__main__":
    unittest.main()
