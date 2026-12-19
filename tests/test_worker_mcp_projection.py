"""Focused contract checks for Hardened worker MCP evidence and catalog import."""
import hashlib
import io
import json
import sqlite3
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"/"workflows"))
from native_candidate_sqlite import write_detail,field_value
from project_worker_candidate_mcp import project
from project_worker_candidate_internal import project as project_internal
from native_candidate_sqlite import write_detail_from_json
import build_candidate_catalog as catalog


class WorkerMcpContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.source=self.root/"worker"
        (self.source/"objects").mkdir(parents=True)
        self.cid="Codeunit 80"
        self.original={
            "procedures":[{"name":"Codeunit80.Post","calls":["Codeunit90.Run"]}],
            "business_flow":{"steps":[{"node":"Codeunit80.Post"}]},
            "traversal_checkpoint":{"private":"not for MCP"},
            "table_dependencies":[{"table":"Sales Header"}]}
        self.source_path=self.source/"objects"/"Codeunit_80.sqlite"
        write_detail(self.source_path,self.original)
        self.destination=self.root/"evidence"/"Codeunit_80.sqlite"

    def test_projection_lossless_and_source_immutable(self):
        original_bytes=hashlib.sha256(self.source_path.read_bytes()).hexdigest()
        receipt=project(self.source,self.cid,self.destination)
        self.assertEqual(receipt["projection_version"],2)
        with sqlite3.connect(self.destination) as db:
            self.assertEqual(db.execute("PRAGMA user_version").fetchone(),(2,))
            for field in ("procedures","business_flow","table_dependencies"):
                self.assertEqual(field_value(db,field),self.original[field])
            self.assertEqual(db.execute("SELECT COUNT(*) FROM fields WHERE name='traversal_checkpoint'").fetchone(),(0,))
        self.assertEqual(hashlib.sha256(self.source_path.read_bytes()).hexdigest(),original_bytes)
        with self.assertRaisesRegex(ValueError,"overwrite"):
            project(self.source,self.cid,self.destination)


    def test_internal_sqlite_is_full_fidelity_and_distinct_from_mcp(self):
        internal=self.root/"internal"/"Codeunit_80.sqlite"
        original_sha=hashlib.sha256(self.source_path.read_bytes()).hexdigest()
        receipt=project_internal(self.source,self.cid,internal)
        self.assertEqual(receipt["source_kind"],"native")
        self.assertEqual(receipt["sqlite_sha256"],original_sha)
        self.assertEqual(hashlib.sha256(internal.read_bytes()).hexdigest(),original_sha)
        with sqlite3.connect(internal) as db:
            self.assertEqual(field_value(db,"traversal_checkpoint"),self.original["traversal_checkpoint"])
            self.assertEqual(field_value(db,"procedures"),self.original["procedures"])
        mcp_receipt=project(self.source,self.cid,self.destination)
        self.assertNotEqual(mcp_receipt["detail_sha256"],receipt["sqlite_sha256"])
        with sqlite3.connect(self.destination) as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM fields WHERE name='traversal_checkpoint'").fetchone(),(0,))
        with self.assertRaisesRegex(ValueError,"existing artifact"):
            project_internal(self.source,self.cid,internal)

    def test_stream_native_conversion_preserves_canonical_nested_details(self):
        source=self.root/"worker"/"objects"/"Codeunit_22.json"
        detail={
            "procedure_count":2,"procedures":[
                {"name":"Codeunit22.Post","condition_analysis":{"branches":[{"a":1},{"a":2}]}},
                {"name":"Codeunit22.Run","calls":["Codeunit80.Post"]}],
            "process_summary":{"branch_effect_counts":{"record_filter":1},"tables":[{"id":36}]},
            "traversal_checkpoint":{"frontier":[{"node":"Codeunit22.Post"}],"private":"internal"},
            "optional":None,
        }
        source.write_text(json.dumps(detail),encoding="utf-8")
        native=source.with_suffix(".sqlite")
        write_detail_from_json(native,source)
        with sqlite3.connect(native) as db:
            self.assertEqual(db.execute("PRAGMA quick_check").fetchone(),("ok",))
            for key,val in detail.items():
                self.assertEqual(field_value(db,key),val,key)
        mcp=self.root/"mcp2"/"Codeunit_22.sqlite"
        project(self.source,"Codeunit 22",mcp)
        with sqlite3.connect(mcp) as db:
            self.assertEqual(field_value(db,"procedures"),detail["procedures"])
            self.assertEqual(db.execute("SELECT COUNT(*) FROM fields WHERE name='traversal_checkpoint'").fetchone(),(0,))
        with self.assertRaisesRegex(ValueError,"Existing destination"):
            write_detail_from_json(native,source)

    def test_internal_missing_call_graph_native_fails_closed(self):
        with self.assertRaisesRegex(ValueError,"Missing native internal SQLite"):
            project_internal(self.source,"Codeunit 999",self.root/"internal"/"Codeunit_999.sqlite")

    def test_aggregate_import_worker_projection_and_reject_tampering(self):
        receipt=project(self.source,self.cid,self.destination)
        manifest={
            "candidate_id":self.cid,"status":"completed",
            "mcp_projection_version":2,"mcp_analysis_kind":"call_graph",
            "mcp_trace_status":"generated","mcp_has_structural_extra":False,
            "mcp_evidence_artifact_id":2,"mcp_evidence_artifact_name":"nav-mcp-candidate-evidence-Codeunit_80",
            "mcp_evidence_sha256":receipt["detail_sha256"],"mcp_evidence_bytes":receipt["detail_bytes"],
            "zip_artifact_id":3,"zip_sha256":"a"*64,
            "source_commit_sha":"b"*40,
            "analysis_fingerprint":"c"*64,
            "global_analysis_fingerprint":"d"*64,
        }
        record={
            "result_artifact_id":3,"zip_sha256":"a"*64,
            "source_commit_sha":"b"*40,
            "legacy_analysis_fingerprint":"c"*64,
            "global_analysis_fingerprint":"d"*64,
        }
        def build_zips(manifest):
            manifest_zip=self.root/"manifest.zip"
            mcp_zip=self.root/"projection.zip"
            with zipfile.ZipFile(manifest_zip,"w") as z:
                z.writestr("candidate-manifest.json",json.dumps(manifest))
            with zipfile.ZipFile(mcp_zip,"w") as z:
                z.write(self.destination,"Codeunit_80.sqlite")
            return {1:manifest_zip,2:mcp_zip}
        rows={
            1:{"id":1,"name":"candidate-manifest-Codeunit_80"},
            2:{"id":2,"name":"nav-mcp-candidate-evidence-Codeunit_80"},
        }
        def run(artifacts,out):
            (out/"candidates").mkdir(parents=True)
            with sqlite3.connect(out/"catalog.sqlite") as db:
                db.executescript(catalog.SCHEMA)
                with patch.object(catalog,"verified_outer",side_effect=lambda row:zipfile.ZipFile(artifacts[row["id"]])):
                    return catalog.import_worker_projection(db,out,self.cid,record,rows)
        accepted=self.root/"accepted"
        size=run(build_zips(manifest),accepted)
        self.assertEqual(size,receipt["detail_bytes"])
        with sqlite3.connect(accepted/"catalog.sqlite") as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM candidates").fetchone(),(1,))
            self.assertGreater(db.execute("SELECT COUNT(*) FROM symbols").fetchone()[0],0)
        tampered=dict(manifest,mcp_evidence_sha256="0"*64)
        with self.assertRaisesRegex(ValueError,"checksum"):
            run(build_zips(tampered),self.root/"rejected")

if __name__=="__main__":
    unittest.main()
