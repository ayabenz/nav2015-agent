"""Focused P1-P4 BPR-to-MCP answer quality acceptance, no Hardened rebuild."""
import unittest
from pathlib import Path
from unittest.mock import patch

from nav_ai.business_process_orchestrator import orchestrate_business_process
from nav_ai.bpr_native_evidence import correlate
from nav_ai.reconstruction_search import ranked_sections_for_query

ROOT = str(Path(__file__).resolve().parents[1] / "reports/datascrip/business_process")
QUESTIONS = {
    "sales_order": "jelaskan alur posting order di datascrip",
    "purchase_order": "purchase order posting",
    "warehouse": "warehouse operations",
    "sales_return": "sales return posting",
    "p2b": "p2b",
    "purchase_return": "purchase return",
    "general_journal": "general journal posting",
    "cross_cutting": "cross cutting process",
}


class BprMcpAnswerQualityTests(unittest.TestCase):
    def test_p1_p4_eight_processes_use_current_verified_bpr_without_trace(self):
        for process, query in QUESTIONS.items():
            with self.subTest(process=process):
                result = orchestrate_business_process(query, ROOT, inspect_source=False,
                                                       max_steps=6)
                self.assertEqual(result["status"], "success", result)
                self.assertIn("datascrip:bpr:" + process,
                              result["response_index"]["canonical_artifact_ids"])
                self.assertTrue(result["steps"])
                self.assertFalse(result["runtime_verified"])
                self.assertFalse(result["trace_executed"])
                self.assertEqual(result["source_reads"], 0)
                self.assertIn("native_candidate_evidence", result)
                self.assertIn("native_candidate_evidence",
                              result["evidence_consumption"])
                self.assertFalse(result["native_candidate_evidence"]["runtime_verified"])

    def test_p3_specific_section_is_selected_with_original_line_reference(self):
        generic = [{"heading": "## Posting", "body": "Posting general",
                    "line_start": 2},
                   {"heading": "## Date validation", "body": "Codeunit80 CheckPostingDate",
                    "line_start": 42},
                   {"heading": "## Other", "body": "No matching terms",
                    "line_start": 70}]
        self.assertEqual(ranked_sections_for_query("posting order", generic), generic)
        ranked = ranked_sections_for_query("CheckPostingDate", generic)
        self.assertEqual(ranked[0]["line_start"], 42)
        self.assertEqual(len(ranked), 3)

    def test_p2_native_search_with_verified_details_and_lineage(self):
        source, fingerprint, zip_sha = "a" * 40, "b" * 64, "c" * 64
        report = {"source_sha": source, "analysis_fingerprint": fingerprint,
                  "sections": [{"object_references": ["Codeunit 80"]}]}
        hit = {"candidate_id": "Codeunit80", "section": "condition_cache",
               "ordinal": 3, "name": "Post", "source_sha": source,
               "analysis_fingerprint": fingerprint, "candidate_zip_sha256": zip_sha}
        detail = {"status": "ok", "source_sha": source,
                  "analysis_fingerprint": fingerprint, "candidate_zip_sha256": zip_sha,
                  "evidence_sha256": "d" * 64, "detail_sha256": "e" * 64,
                  "payload_chunk": "validated static condition", "complete": True,
                  "next_offset": None}
        with patch("nav_ai.bpr_native_evidence.native_search",
                   return_value={"status": "ok", "results": [hit]}) as search, \
             patch("nav_ai.bpr_native_evidence.native_evidence",
                   return_value=detail) as evidence:
            result = correlate("Codeunit80 posting", [report])
        self.assertEqual(result["status"], "correlated", result)
        self.assertEqual(result["matches"][0]["excerpt"],
                         "validated static condition")
        self.assertEqual(result["matches"][0]["evidence_sha256"], "d" * 64)
        self.assertEqual(result["next_tool"], "read_native_candidate_evidence_by_ordinal")
        self.assertFalse(result["runtime_verified"])
        search.assert_called()
        evidence.assert_called_once()

    def test_p2_real_native_sqlite_catalog_and_candidate_digest(self):
        import hashlib
        import os
        import sqlite3
        import tempfile
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "candidates").mkdir()
            detail_path = root / "candidates/Codeunit80.sqlite"
            payload = '{"node":"Codeunit80.Post","condition":"Ready"}'
            with sqlite3.connect(detail_path) as db:
                db.execute("CREATE TABLE fields(pos INTEGER PRIMARY KEY,name TEXT,kind TEXT)")
                db.execute("CREATE TABLE members(field_pos INTEGER,pos INTEGER,name TEXT,payload TEXT)")
                db.execute("INSERT INTO fields VALUES(0,'procedures','array')")
                db.execute("INSERT INTO members VALUES(0,0,NULL,?)", (payload,))
                db.execute("PRAGMA user_version=1")
            digest = hashlib.sha256(detail_path.read_bytes()).hexdigest()
            source, analysis, zip_sha = "a" * 40, "b" * 64, "c" * 64
            with sqlite3.connect(root / "catalog.sqlite") as db:
                db.execute("CREATE TABLE candidates(candidate_id TEXT,detail_path TEXT,detail_sha256 TEXT,detail_bytes INTEGER,source_sha TEXT,analysis_fingerprint TEXT,zip_sha256 TEXT,kind TEXT,status TEXT)")
                db.execute("CREATE TABLE symbols(id INTEGER PRIMARY KEY,candidate_id TEXT,section TEXT,ordinal INTEGER,name TEXT,context TEXT)")
                db.execute("CREATE VIRTUAL TABLE symbols_fts USING fts5(name,context,section,content='symbols',content_rowid='id')")
                db.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?,?)",
                           ("Codeunit80", "candidates/Codeunit80.sqlite", digest,
                            detail_path.stat().st_size, source, analysis, zip_sha,
                            "codeunit", "completed"))
                db.execute("INSERT INTO symbols VALUES(1,'Codeunit80','procedures',0,'Codeunit80.Post','Codeunit80 posting')")
                db.execute("INSERT INTO symbols_fts(rowid,name,context,section) VALUES(1,'Codeunit80.Post','Codeunit80 posting','procedures')")
            report = {"source_sha": source, "analysis_fingerprint": analysis,
                      "sections": [{"object_references": ["Codeunit 80"]}]}
            with patch.dict(os.environ, {"NAV_CANDIDATE_CATALOG_DIR": str(root)}):
                response = correlate("Codeunit80", [report])
            self.assertEqual(response["status"], "correlated", response)
            self.assertEqual(response["matches"][0]["detail_sha256"], digest)
            self.assertIn("Codeunit80.Post", response["matches"][0]["excerpt"])
            self.assertEqual(response["matches"][0]["evidence_sha256"],
                             hashlib.sha256(payload.encode()).hexdigest())
            self.assertFalse(response["runtime_verified"])

    def test_p2_mixed_source_catalog_evidence_is_rejected(self):
        report = {"source_sha": "a" * 40, "analysis_fingerprint": "b" * 64,
                  "sections": [{"object_references": ["Codeunit 80"]}]}
        hit = {"candidate_id": "Codeunit80", "section": "field_lineage",
               "ordinal": 1, "source_sha": "0" * 40,
               "analysis_fingerprint": "b" * 64}
        with patch("nav_ai.bpr_native_evidence.native_search",
                   return_value={"status": "ok", "results": [hit]}), \
             patch("nav_ai.bpr_native_evidence.native_evidence") as evidence:
            result = correlate("Codeunit80", [report])
        self.assertEqual(result["status"], "incompatible_generation")
        self.assertEqual(result["matches"], [])
        evidence.assert_not_called()

    def test_p2_invalid_native_record_fails_closed(self):
        source, fingerprint, zip_sha = "a" * 40, "b" * 64, "c" * 64
        report = {"source_sha": source, "analysis_fingerprint": fingerprint,
                  "sections": [{"object_references": ["Codeunit 80"]}]}
        hit = {"candidate_id": "Codeunit80", "section": "condition_cache",
               "ordinal": 1, "source_sha": source,
               "analysis_fingerprint": fingerprint, "candidate_zip_sha256": zip_sha}
        with patch("nav_ai.bpr_native_evidence.native_search",
                   return_value={"status": "ok", "results": [hit]}), \
             patch("nav_ai.bpr_native_evidence.native_evidence",
                   return_value={"status": "digest_mismatch"}):
            result = correlate("Codeunit80", [report])
        self.assertEqual(result["matches"], [])
        self.assertEqual(result["status"], "incompatible_generation")

    def test_optional_native_catalog_absence_never_triggers_trace(self):
        report = {"source_sha": "a" * 40, "analysis_fingerprint": "b" * 64,
                  "sections": [{"object_references": ["Codeunit 80"]}]}
        with patch("nav_ai.bpr_native_evidence.native_search",
                   return_value={"status": "unavailable", "results": []}):
            result = correlate("posting order", [report])
        self.assertEqual(result["status"], "unavailable")
        self.assertEqual(result["matches"], [])
        self.assertFalse(result["runtime_verified"])


if __name__ == "__main__":
    unittest.main()
