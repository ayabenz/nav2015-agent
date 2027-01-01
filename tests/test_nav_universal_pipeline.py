"""Independent fixture-based tests for universal incremental pipeline plans."""
import io
import zipfile
import sqlite3
import tempfile
import unittest
from pathlib import Path

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.incremental_pipeline import make_impact_manifest, verify_impact_manifest
def archive(body):
    target = io.BytesIO()
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("objects.txt", body.encode("cp1252"))
    return target.getvalue()


def source(object_id, expression="ERROR('No');"):
    return (f"OBJECT Codeunit {object_id} Unit {object_id}\n{{\n"
            "OBJECT-PROPERTIES\n{\n Date=01/01/26;\n Time=12:00:00;\n"
            " Modified=Yes;\n Version List=TEST;\n}\n"
            f"CODE\n{{\n PROCEDURE Run();\n BEGIN\n {expression}\n END;\n}}\n}}\n")



class UniversalPipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.path = root / "history.sqlite"
        self.old_graph = root / "old-graph.sqlite"
        self.new_graph = root / "new-graph.sqlite"
        self.a = "a" * 40
        self.b = "b" * 40
        self.fp = "f" * 64
        with sqlite3.connect(self.path) as db:
            init_db(db)
            ingest_snapshot(db, self.a, None, "blob-a",
                            archive(source(1) + source(2)),
                            "2026-12-31", "test", "initial")
            ingest_snapshot(db, self.b, self.a, "blob-b",
                            archive(source(1) + source(2, expression="ERROR('Updated');")),
                            "2027-01-01", "test", "update")
        for path, edges in ((self.old_graph, [("Codeunit1", "Codeunit2")]),
                            (self.new_graph, [("Codeunit1", "Codeunit2")])):
            with sqlite3.connect(path) as db:
                db.execute("CREATE TABLE edges(src_object TEXT,dst_object TEXT)")
                db.executemany("INSERT INTO edges VALUES(?,?)", edges)

    def plan(self, before=None, after=None, prior=True, current=True, **kwargs):
        return make_impact_manifest(
            self.path, before or self.a, after or self.b,
            self.old_graph if prior else None,
            self.new_graph if current else None,
            kwargs.get("analyzer_fingerprint", self.fp),
            kwargs.get("previous_analyzer_fingerprint", self.fp),
        )

    def test_source_unchanged_skips_producer_but_keeps_integrity_gates(self):
        result = self.plan(before=self.b, after=self.b, prior=False, current=False)
        self.assertEqual(result["source_changes"], [])
        self.assertFalse(result["requires_full_analysis"])
        for stage in result["stages"].values():
            self.assertTrue(stage["safe_to_skip_producer"])
            self.assertTrue(stage["must_verify_artifact_sha"])
            self.assertTrue(stage["requires_validation"])
        self.assertEqual(
            verify_impact_manifest(result, self.path), result
        )

    def test_graph_closure_includes_caller(self):
        plan = self.plan()
        self.assertEqual(plan["stages"]["global_analysis"]["mode"], "selective_candidate")
        self.assertEqual(
            set(plan["stages"]["global_analysis"]["affected_objects"]),
            {"codeunit1", "codeunit2"},
        )
        self.assertFalse(plan["runtime_verified"])

    def test_missing_graph_fails_closed(self):
        plan = self.plan(prior=False)
        self.assertTrue(plan["requires_full_analysis"])
        self.assertEqual(plan["stages"]["extended_validation"]["mode"], "revalidate_all")
        self.assertFalse(plan["stages"]["nav_test"]["safe_to_skip_producer"])

    def test_analyzer_changed_invalidates_source_reuse(self):
        plan = self.plan(before=self.b, after=self.b, analyzer_fingerprint="1" * 64)
        self.assertTrue(plan["requires_full_analysis"])
        for stage in plan["stages"].values():
            self.assertEqual(stage["mode"], "revalidate_all")

    def test_tampered_manifest_is_rejected(self):
        plan = self.plan()
        plan["stages"]["global_analysis"]["safe_to_skip_producer"] = True
        with self.assertRaisesRegex(ValueError, "differs"):
            verify_impact_manifest(plan, self.path, self.old_graph, self.new_graph)

    def test_snapshot_reverse_ancestry_rejected(self):
        with self.assertRaisesRegex(ValueError, "ancestor"):
            self.plan(before=self.b, after=self.a)

    def test_corrupted_source_mapping_rejected(self):
        with sqlite3.connect(self.path) as db:
            db.execute("DELETE FROM snapshot_objects WHERE commit_sha=?", (self.b,))
        with self.assertRaisesRegex(ValueError, "incomplete"):
            self.plan()


if __name__ == "__main__":
    unittest.main()
