"""Independent expected logic-change facts across C/AL control/data-flow cases.

Each expected delta is authored from the supplied before/after source;
the test does not use the analyzer to generate its own expected answer.
"""
import unittest

from src.nav_history.logic_deltas import compare_logic_events
from src.nav_history.temporal_analysis import compare_versions


class HistoricalLogicDeltaIndependentTests(unittest.TestCase):
    def _result(self, original, changed):
        return compare_logic_events(original, changed)

    def test_if_guard_change_explains_removed_and_added_predicate(self):
        old = "BEGIN\n IF Quantity > 0 THEN\n   Stock.VALIDATE(Quantity);\nEND;"
        new = old.replace("Quantity > 0", "Quantity >= 0")
        result = self._result(old, new)
        removed = [x["statement"] for x in result["removed"] if x["kind"] == "condition"]
        added = [x["statement"] for x in result["added"] if x["kind"] == "condition"]
        self.assertEqual(removed, ["Quantity > 0"])
        self.assertEqual(added, ["Quantity >= 0"])
        self.assertFalse(result["runtime_verified"])

    def test_case_arm_change_is_not_confused_with_case_expression(self):
        old = "BEGIN\n CASE State OF\n   1: ERROR('invalid');\n   2: MESSAGE('ok');\n END;\nEND;"
        new = old.replace("   2: MESSAGE('ok');", "   3: MESSAGE('ok');")
        result = self._result(old, new)
        self.assertIn("2", [e["statement"] for e in result["removed"] if e["kind"] == "case_arm"])
        self.assertIn("3", [e["statement"] for e in result["added"] if e["kind"] == "case_arm"])
        self.assertFalse(any(e["kind"] == "case_expression" for e in result["added"]))

    def test_assignment_origin_change_is_only_symbolic(self):
        old = "BEGIN\n Amount := Header.Amount;\nEND;"
        new = old.replace("Header.Amount", "Line.Amount")
        result = self._result(old, new)
        old_assign = [e["statement"] for e in result["removed"] if e["kind"] == "assignment"]
        new_assign = [e["statement"] for e in result["added"] if e["kind"] == "assignment"]
        self.assertEqual(old_assign, ["Amount := Header.Amount;"])
        self.assertEqual(new_assign, ["Amount := Line.Amount;"])
        self.assertFalse(result["data_value_executed"])

    def test_qualified_callee_change_has_explicit_unresolved_dispatch(self):
        old = "BEGIN\n Posting.Apply(Quantity);\nEND;"
        new = "BEGIN\n Warehouse.Apply(Quantity);\nEND;"
        result = self._result(old, new)
        before = [e["statement"] for e in result["removed"] if e["kind"] == "qualified_call"]
        after = [e["statement"] for e in result["added"] if e["kind"] == "qualified_call"]
        self.assertEqual(before, ["Posting.Apply(Quantity)"])
        self.assertEqual(after, ["Warehouse.Apply(Quantity)"])
        self.assertFalse(result["dynamic_dispatch_resolved"])

    def test_validation_added_has_original_source_line(self):
        old = "BEGIN\n Amount := 10;\nEND;"
        new = "BEGIN\n Rec.TESTFIELD(PostingDate);\n Amount := 10;\nEND;"
        result = compare_logic_events(old, new, old_offset=100, new_offset=250)
        validations = [e for e in result["added"] if e["kind"] == "validation_or_effect"]
        self.assertEqual(len(validations), 1)
        self.assertIn("TESTFIELD", validations[0]["statement"])
        self.assertGreaterEqual(validations[0]["line"], 251)

    def test_comment_and_fake_literals_cannot_invent_guard_or_call(self):
        old = "BEGIN\n MESSAGE('IF Bad THEN Fake.Run()');\nEND;"
        new = "BEGIN\n // IF Bad THEN Fake.Run();\n MESSAGE('IF Bad THEN Fake.Run()');\nEND;"
        result = self._result(old, new)
        self.assertFalse([x for x in result["added"] if x["kind"] == "condition"])
        self.assertFalse([x for x in result["added"] if x["kind"] == "qualified_call"])
        self.assertEqual(result["added_total"], 0)
        self.assertEqual(result["removed_total"], 0)

    def test_removed_procedure_is_explicitly_bounded_source_delta(self):
        before = ("OBJECT Codeunit 771 Unit\n{\nCODE\n{\n"
                  " PROCEDURE Process();\n BEGIN\n IF Good THEN ERROR('stop');\n END;\n"
                  "}\n}\n")
        after = "OBJECT Codeunit 771 Unit\n{\nCODE\n{\n}\n}\n"
        result = compare_versions(before, after, ["procedure:process"], max_symbols=4)
        self.assertIn("procedure:process", result["symbols"])
        delta = result["symbols"]["procedure:process"]["statement_deltas"]
        self.assertGreater(delta["removed_total"], 0)
        self.assertEqual(delta["added_total"], 0)
        self.assertFalse(delta["runtime_verified"])

    def test_no_change_produces_no_new_logic_claim(self):
        original = "BEGIN\n IF Count < 2 THEN Ledger.MODIFY();\nEND;"
        result = self._result(original, original)
        self.assertEqual(result["added_total"], 0)
        self.assertEqual(result["removed_total"], 0)
        self.assertFalse(result["runtime_verified"])


    def test_long_changed_expression_is_not_lost_after_excerpt_truncation(self):
        prefix = "A" * 1000
        before = "BEGIN\n MESSAGE('" + prefix + "OLD');\nEND;"
        after = "BEGIN\n MESSAGE('" + prefix + "NEW');\nEND;"
        result = self._result(before, after)
        self.assertGreater(result["removed_total"], 0)
        self.assertGreater(result["added_total"], 0)
        self.assertTrue(any(e["normalized_truncated"] for e in result["added"]))

    def test_oversized_logic_block_never_claims_a_complete_no_change(self):
        before = "BEGIN\n MESSAGE('" + ("X" * 130000) + "');\nEND;"
        result = self._result(before, before)
        self.assertTrue(result["partial"])
        self.assertIn("historical_logic_block_budget_exceeded",
                      result["diagnostics_before"])

    def test_reordered_assignments_do_not_disappear_into_same_multiset(self):
        old = "BEGIN\n First := Header.Value;\n Second := First;\nEND;"
        new = "BEGIN\n Second := First;\n First := Header.Value;\nEND;"
        delta = self._result(old, new)
        self.assertGreater(delta["added_total"], 0)
        self.assertGreater(delta["removed_total"], 0)
        self.assertFalse(delta["data_value_executed"])

    def test_same_statement_moved_from_true_to_false_branch_is_detected(self):
        old = ("BEGIN\n IF IsValid THEN\n"
               "   Posting.Apply()\n ELSE\n   MESSAGE('none');\nEND;")
        new = ("BEGIN\n IF IsValid THEN\n"
               "   MESSAGE('none')\n ELSE\n   Posting.Apply();\nEND;")
        delta = self._result(old, new)
        self.assertGreater(delta["added_total"], 0)
        self.assertGreater(delta["removed_total"], 0)
        branches = [e["guard_context"] for e in delta["added"]]
        self.assertTrue(any(any("ELSE" in guard for guard in path)
                            for path in branches))
        self.assertFalse(delta["dynamic_dispatch_resolved"])

if __name__ == "__main__":
    unittest.main()
