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
        self.assertNotIn('IF CONFIRM(Text50000,FALSE,lVar_Changes,Rec.COUNT) THEN\n', action)

    def test_cancel_guard_uses_distinct_global_header(self):
        s = self.source['codeunit/Codeunit50000.txt']
        cancel = s.split('PROCEDURE FBCancel@1', 1)[1].split('    END;', 1)[0]
        self.assertIn('IF SalesShptHeader."Delivery Status" = TableSSH."Delivery Status"::"Feedback Cancel" THEN', cancel)
        self.assertNotIn('SalesShptHeader := RecSSH;', cancel)

    def test_batch_page_is_distinct_source(self):
        s = self.source["page/Page50168.txt"]
        self.assertIn("OBJECT Page 50168 Feedback Batch", s)
        self.assertIn("Feedback=FILTER(No)", s)


if __name__ == "__main__":
    unittest.main()
