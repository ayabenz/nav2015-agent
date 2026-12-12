"""Focused original-ZIP source identity and typed Feedback/Undo/Cancel contracts."""
import hashlib
import re
import unittest
import zipfile
from pathlib import Path

ZIP = Path(__file__).resolve().parents[1] / "data/input/datascrip/datascrip.zip"
EXPECTED_SHA = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"


class FeedbackOriginalSourceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert hashlib.sha256(ZIP.read_bytes()).hexdigest() == EXPECTED_SHA
        with zipfile.ZipFile(ZIP) as archive:
            cls.source = {
                name: archive.read(name).decode("utf-8-sig", errors="replace")
                for name in (
                    "codeunit/Codeunit50000.txt",
                    "codeunit/Codeunit50002.txt",
                    "page/Page130.txt",
                    "page/Page142.txt",
                    "page/Page50168.txt",
                )
            }

    def test_original_source_identity_and_objects(self):
        self.assertIn("OBJECT Codeunit 50000 Feedback Sales Delivery", self.source["codeunit/Codeunit50000.txt"])
        self.assertIn("OBJECT Codeunit 50002 Undo Feedback Sales Delivery", self.source["codeunit/Codeunit50002.txt"])
        self.assertIn("OBJECT Page 50168 Feedback Batch", self.source["page/Page50168.txt"])

    def test_page_130_typed_dispatch_and_receipt_date_gate(self):
        s = self.source["page/Page130.txt"]
        for witness in (
            'IF "Customer Receipt Date" = 0D THEN',
            'CODEUNIT.RUN(CODEUNIT::"Feedback Sales Delivery",Rec);',
            'CODEUNIT.RUN(CODEUNIT::"Undo Feedback Sales Delivery",Rec);',
            'CUFBCancel.FBCancel(Rec);',
            'CUFBCancel@1001 : Codeunit 50000;',
        ):
            self.assertIn(witness, s)

    def test_page_142_typed_dispatch(self):
        s = self.source["page/Page142.txt"]
        for witness in (
            'CODEUNIT.RUN(CODEUNIT::"Feedback Sales Delivery",Rec);',
            'CODEUNIT.RUN(CODEUNIT::"Undo Feedback Sales Delivery",Rec);',
            'CUFBCancel.FBCancel(Rec);',
            'CUFBCancel@1000 : Codeunit 50000;',
        ):
            self.assertIn(witness, s)

    def test_feedback_persistent_writes(self):
        s = self.source["codeunit/Codeunit50000.txt"]
        for witness in (
            'SalesShptHeader."Delivery Status" := SalesShptHeader."Delivery Status"::Feedback;',
            'SalesShptHeader.Feedback := TRUE;',
            'SalesShptLine.MODIFY;',
            'SalesLine.MODIFY;',
            'SalesShptHeader.MODIFY;',
        ):
            self.assertIn(witness, s)
        self.assertRegex(s, r'PROCEDURE FBCancel@1\(RecSSH@1000 : Record 110\);')

    def test_cancel_is_not_undo(self):
        s = self.source["codeunit/Codeunit50000.txt"]
        self.assertIn('TableSSH."Delivery Status" := RecSSH."Delivery Status"::"Feedback Cancel";', s)
        self.assertIn('TableSSH.Feedback := TRUE;', s)
        self.assertIn('TableSSH.MODIFY;', s)

    def test_undo_zeroes_feedback_and_persists_header(self):
        s = self.source["codeunit/Codeunit50002.txt"]
        for witness in (
            'SalesLine."Qty. Feedback" := 0;',
            'SalesShptLine."Qty. Feedback" := 0;',
            'SalesShptHeader.Feedback := FALSE;',
            'CLEAR(SalesShptHeader."Customer Receipt Date");',
            'SalesShptHeader.MODIFY;',
        ):
            self.assertIn(witness, s)

    def test_batch_update_ttf_calls_typed_codeunit_50000(self):
        s = self.source['page/Page50168.txt']
        for witness in ('PROCEDURE UpdateTTF', 'cuFeedbackSalesDelivery@1004 : Codeunit 50000;', 'lRec_SalesShipH.COPYFILTERS(Rec);', 'cuFeedbackSalesDelivery.RUN(lRec_SalesShipH);'):
            self.assertIn(witness, s)

    def test_batch_action_calls_update_ttf_without_active_confirm(self):
        s = self.source['page/Page50168.txt']
        action = s.split('OnAction=VAR', 1)[1].split('END;', 1)[0]
        self.assertIn('UpdateTTF;', action)
        self.assertIn('//  IF CONFIRM(Text50000', action)
        self.assertNotRegex(action, r'(?m)^\s*IF CONFIRM\(Text50000')

    def test_cancel_guard_uses_distinct_global_header(self):
        s = self.source['codeunit/Codeunit50000.txt']
        cancel = s.split('PROCEDURE FBCancel@1', 1)[1].split('    END;', 1)[0]
        self.assertIn('IF SalesShptHeader."Delivery Status" = TableSSH."Delivery Status"::"Feedback Cancel" THEN', cancel)
        self.assertNotIn('SalesShptHeader := RecSSH;', cancel)

    def test_batch_page_is_distinct_source(self):
        s = self.source["page/Page50168.txt"]
        self.assertIn("OBJECT Page 50168 Feedback Batch", s)
        self.assertIn("Feedback=FILTER(No)", s)


class FeedbackGraphCorrelationTests(unittest.TestCase):
    """Bind source-qualified Feedback edges to the exact Datascrip graph snapshot."""
    @classmethod
    def setUpClass(cls):
        import json
        cls.root = Path(__file__).resolve().parents[1]
        cls.graph_path = cls.root / "data/depgraph/datascrip/depgraph.db"
        cls.manifest_path = cls.root / "data/depgraph/datascrip/depgraph_manifest.json"
        cls.source_path = ZIP
        cls.manifest = json.loads(cls.manifest_path.read_text(encoding="utf-8"))

    def test_feedback_graph_source_and_graph_digests_match(self):
        graph_sha = hashlib.sha256(self.graph_path.read_bytes()).hexdigest()
        source_sha = hashlib.sha256(self.source_path.read_bytes()).hexdigest()
        self.assertEqual(source_sha, EXPECTED_SHA)
        self.assertEqual(self.manifest.get("schema_version"), 1)
        self.assertEqual(self.manifest.get("source_zip_sha256"), source_sha)
        self.assertEqual(self.manifest.get("graph_sha256"), graph_sha)

    def test_batch_update_ttf_has_object_qualified_graph_call_to_feedback(self):
        import sqlite3
        with sqlite3.connect(f"file:{self.graph_path.as_posix()}?mode=ro", uri=True) as db:
            procedure = db.execute(
                "SELECT node FROM procedures WHERE node = ? COLLATE NOCASE LIMIT 1",
                ("Page 50168.UpdateTTF",),
            ).fetchone()
            self.assertIsNotNone(procedure, "Page 50168.UpdateTTF missing from graph procedure index")
            calls = db.execute(
                "SELECT src,dst,kind FROM edges WHERE src = ? COLLATE NOCASE "
                "AND dst = ? COLLATE NOCASE AND kind = 'CALL'",
                ("Page 50168.UpdateTTF", "Codeunit 50000"),
            ).fetchall()
            self.assertTrue(calls, "expected typed RUN edge Page50168.UpdateTTF -> Codeunit 50000")

    def test_feedback_graph_correlates_typed_persistent_write_tables(self):
        import sqlite3
        with sqlite3.connect(f"file:{self.graph_path.as_posix()}?mode=ro", uri=True) as db:
            writes = {row[0] for row in db.execute(
                "SELECT DISTINCT table_node FROM table_usage "
                "WHERE src_object = ? COLLATE NOCASE AND usage = 'WRITE'",
                ("Codeunit 50000",),
            )}
            self.assertTrue({"Table 37", "Table 110", "Table 111"} <= writes,
                            f"missing typed Feedback write tables: {sorted(writes)}")

    def test_inspected_feedback_branches_have_no_local_commit_or_error_token(self):
        for path, span in (
            ("codeunit/Codeunit50000.txt", (16, 47)),
            ("codeunit/Codeunit50000.txt", (58, 95)),
            ("codeunit/Codeunit50002.txt", (16, 48)),
        ):
            with zipfile.ZipFile(ZIP) as archive:
                lines = archive.read(path).decode("utf-8-sig", errors="replace").splitlines()
            text = "\n".join(lines[span[0] - 1:span[1]])
            text = "\n".join(lines[span[0] - 1:span[1]])
            self.assertNotRegex(text, r"(?i)\b(?:COMMIT|ERROR)\s*(?:\(|;)",
                                f"unexpected local transaction/error token in {path}:{span[0]}-{span[1]}")


if __name__ == "__main__":
    unittest.main()
