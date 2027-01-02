"""P0 source-semantic reasoning development and compatibility regressions.

Expected effects are independently specified from the before/after C/AL source.
These tests assert evidence/uncertainty, not generated natural-language answers.
"""
import unittest

from src.nav_history.historical_reasoning import summarize_historical_changes
from src.nav_history.temporal_analysis import compare_versions
from src.nav_history.procedure_diff import symbol_sections, structural_delta


def report(before, after, symbol="procedure:process"):
    structural = structural_delta(symbol_sections(before), symbol_sections(after))
    changed = sorted(set(structural["added"]) | set(structural["removed"])
                     | set(structural["code_token_modified"]))
    flow = compare_versions(before, after, changed)
    return summarize_historical_changes(structural, {}, flow,
        before_source_sha256="a" * 64, after_source_sha256="b" * 64)


def object_with_body(body):
    return ("OBJECT Codeunit 923 Example\n{\n  CODE\n  {\n"
            "    PROCEDURE Process();\n    BEGIN\n"
            + body + "\n    END;\n  }\n}\n")


class HistoricalSemanticReasoningTests(unittest.TestCase):
    def test_changed_guard_is_verified_only_as_source_change(self):
        old = object_with_body("IF Available > 0 THEN Posting.Execute();")
        new = object_with_body("IF Available >= 0 THEN Posting.Execute();")
        result = report(old, new)
        conditions = [c for c in result["claims"] if c["change_category"] == "branch_guard_changed"]
        self.assertGreaterEqual(len(conditions), 2)
        self.assertEqual({c["change_direction"] for c in conditions}, {"removed", "added"})
        self.assertEqual(
            {c["source_evidence"]["source_sha256"] for c in conditions}, {"a" * 64, "b" * 64})
        self.assertTrue(all(c["source_evidence"]["line"] is not None for c in conditions))
        self.assertTrue(all(c["runtime_effect"] == "unknown" for c in conditions))
        self.assertFalse(result["business_effect_verified"])

    def test_altered_assignment_call_and_validation_have_separate_claims(self):
        old = object_with_body("Amount := Header.Amount;\n      Gate.Apply(Amount);")
        new = object_with_body("Amount := Line.Amount;\n      Gate.TESTFIELD(Amount);")
        result = report(old, new)
        kinds = {c["change_category"] for c in result["claims"]}
        self.assertIn("value_origin_or_assignment_changed", kinds)
        self.assertIn("callsite_changed", kinds)
        self.assertIn("validation_or_side_effect_changed", kinds)
        self.assertFalse(result["runtime_execution_verified"])

    def test_comment_only_does_not_invent_executable_change(self):
        before = object_with_body("MESSAGE('no change');")
        after = before.replace("MESSAGE('no change');",
                               "// comment not executed\n      MESSAGE('no change');")
        result = report(before, after)
        self.assertEqual(result["claims"], [])
        self.assertIn("source_text_changed_without_detected_code_token_change",
                      result["unknowns"])

    def test_missing_source_and_budget_are_visible_as_unknown(self):
        result = summarize_historical_changes(
            {"added": ["procedure:new"], "removed": [], "code_token_modified": [],
             "non_token_modifications": []},
            {"added": ["4"], "removed": [], "modified": []},
            {"partial": True, "symbols": {}, "omitted": 1},
            before_source_sha256=None, after_source_sha256="d" * 64)
        self.assertTrue(result["partial"])
        self.assertIn("analysis_symbol_budget_exceeded", result["unknowns"])
        self.assertIn("object_not_present_in_both_snapshots", result["unknowns"])
        self.assertIn("procedure_structure_changed",
                      {c["change_category"] for c in result["claims"]})
        self.assertIn("table_field_declaration_changed",
                      {c["change_category"] for c in result["claims"]})
        self.assertFalse(result["active_deployment_verified"])

    def test_truncated_statement_has_no_unqualified_completeness_claim(self):
        incomplete = {"statement_deltas": {
            "removed": [], "added": [
                {"kind": "statement", "statement": "A" * 400,
                 "line": 19, "normalized_sha256": "f"*64,
                 "statement_truncated": True, "guard_context": [],
                 "guard_context_sha256": "g"*64}],
            "partial": False, "diagnostics_before": [],
            "diagnostics_after": []}}
        result = summarize_historical_changes(
            {"added": [], "removed": [], "code_token_modified": ["procedure:process"]},
            {}, {"symbols": {"procedure:process": incomplete},
                 "partial": False, "omitted": 0},
            before_source_sha256="a"*64, after_source_sha256="b"*64)
        self.assertTrue(result["partial"])
        self.assertIn("unclassified_or_truncated_source_evidence", result["unknowns"])
        self.assertTrue(result["claims"][0]["source_evidence"]["excerpt_truncated"])


if __name__ == "__main__":
    unittest.main()
