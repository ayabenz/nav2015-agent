"""One-time untouched dependency-planning holdout.

The examples intentionally use invented NAV-like identities so these tests
validate generic orchestration, not the content of proprietary NAV source.
Move this test to regression immediately after first execution.
"""
from nav_ai.answer_quality_planner import make_plan
from nav_ai.answer_quality_dependency_executor import (
    bind_dependency_tasks, summarize_dependency_results)


def test_unseen_reverse_causality_from_discovered_procedure():
    plan = make_plan("Mengapa status dokumen tidak dapat dibatalkan?")
    ranked = {"candidates": [
        {"target": "Codeunit 62047", "symbol": "ConfirmCancellation",
         "symbol_kind": "procedure", "source_file": "codeunit/Codeunit62047.txt",
         "source_sha256": "c" * 64},
        {"target": "Page 31004", "symbol": "Document Panel",
         "symbol_kind": "object"},
    ]}
    tasks = bind_dependency_tasks(plan, ranked, max_tasks=3)
    assert tasks["tasks"][0]["tool"] == "find_nav_direct_callers"
    assert tasks["tasks"][0]["target"] == "Codeunit 62047"
    assert ("analyze_nav_procedure_conditions", "Codeunit 62047.ConfirmCancellation") in {
        (task["tool"], task["target"]) for task in tasks["tasks"]}
    summarized = summarize_dependency_results(tasks, [
        {"result": {"status": "success", "result": {"edges": []}}}
        for _ in tasks["tasks"]])
    assert all(not item["semantic_verified"]
               for item in summarized["executed"])


def test_unseen_composite_impact_without_procedure_avoids_guessing():
    plan = make_plan("Bagaimana dampak modifikasi terhadap Table 82043?")
    tasks = bind_dependency_tasks(
        plan, {"candidates": []}, max_tasks=2)
    assert any(task["target"] == "Table 82043"
               for task in tasks["tasks"])
    assert all(task["tool"] != "analyze_nav_procedure_conditions"
               for task in tasks["tasks"])
    assert all(task["origin"] == "user_explicit_object"
               for task in tasks["tasks"])
    assert any(block["reason"] in (
        "budget_exhausted", "object_identity_unresolved")
        for block in tasks["blocked"]) or len(tasks["tasks"]) <= 2


def test_unseen_table_usage_requires_table_type_not_spelling():
    plan = {"tasks": ["find_nav_table_references"], "understanding": {
        "explicit_objects": []}}
    candidate = {"candidates": [
        {"target": "Report 90117", "symbol_kind": "object",
         "symbol": "Table Usage Reconciliation"}]}
    result = bind_dependency_tasks(plan, candidate)
    assert result["tasks"] == []
    assert result["blocked"][0]["reason"] == "table_identity_unresolved"
