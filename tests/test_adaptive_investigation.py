"""Provider-neutral investigation contract and evidence-gap behavior tests."""
from __future__ import annotations

from nav_ai.investigation_contract import get_investigation_contract, guidance_for_evidence
from nav_ai import adaptive_investigation as inv


def _brief(offset=0):
    return {
        "status": "success", "source_archive_sha256": "f"*64,
        "next_offset": 2 if offset == 0 else None,
        "procedures": [{
            "path": "codeunit/Codeunit77123.txt",
            "procedure": "UnknownValidation",
            "source_member_sha256": "a"*64,
            "source_statements": [{"line": 28, "text": "IF SomeCondition THEN",
                                   "kind": "branch"}],
        }],
    }


def test_portable_contract_is_question_agnostic():
    c = get_investigation_contract()
    assert c["provider_independent"] is True
    assert c["no_question_specific_mapping"] is True
    assert "initial retrieval" in c["instructions"]
    assert "verify_claims" in c["investigation_loop"]
    assert "inspect_nav_question" in c["available_actions"]


def test_investigation_reads_source_and_returns_actionable_gap(monkeypatch):
    calls = []
    def retrieve(query, **kwargs):
        calls.append(("retrieve", query, kwargs))
        return _brief(kwargs.get("offset", 0))
    def read(path, **kwargs):
        calls.append(("read", path, kwargs))
        return {
            "status": "success", "source_member_sha256": "a"*64,
            "total_lines": 90,
            "results": [
                {"line": 25, "text": "IF ShouldValidate THEN",
                 "citation": f"datascrip.zip!/{path}:25"},
                {"line": 26, "text": "  ERROR('Unexpected');",
                 "citation": f"datascrip.zip!/{path}:26"},
            ],
        }
    monkeypatch.setattr(inv, "inspect_nav_question", retrieve)
    monkeypatch.setattr(inv, "explore_source_member", read)
    monkeypatch.setattr(inv, "walk_original_source_graph", lambda *a, **kw: {
        "status": "success", "truncated": False,
        "edges": [{"source_path": "codeunit/Codeunit77123.txt",
                   "source_line": 25, "target_path": "codeunit/Codeunit99110.txt",
                   "citation": "datascrip.zip!/codeunit/Codeunit77123.txt:25"}],
    })
    out = inv.investigate_nav_question("Why does a custom transaction fail?")
    assert [c[0] for c in calls] == ["retrieve", "read"]
    assert out["investigation"]["attempts"][-1]["action"] == "expand_original_source_graph"
    assert out["investigation"]["structural_graph_candidates"][0]["target_path"] == "codeunit/Codeunit99110.txt"
    assert out["answer_ready"] is False
    assert out["investigation"]["verified_source_reads"] == (1 + len(
        (out["investigation"]["entrypoint_discovery"] or {}).get("paths", [])))
    assert "control_flow_feasibility_unverified" in out["investigation"]["remaining_evidence_gaps"]
    assert "assignment_and_caller_lineage_unverified" in out["investigation"]["remaining_evidence_gaps"]
    assert out["investigation"]["continuation"]["next_offset"] == 2
    assert out["investigation"]["next_actions"][0]["args"]["expected_source_sha256"] == "f"*64
    assert out["investigation"]["inspected_procedures"][0]["witnesses"][1]["kind"] == "error"


def test_no_source_or_stale_generation_fails_closed(monkeypatch):
    monkeypatch.setattr(inv, "inspect_nav_question", lambda *a, **kw: {
        "status": "stale_source_generation", "actual_source_sha256": "b"*64})
    result = inv.investigate_nav_question(
        "An unseen exception", expected_source_sha256="a"*64)
    assert result["status"] == "stale_source_generation"
    assert result["answer_ready"] is False


def test_source_error_never_promoted_to_verified_business_causality(monkeypatch):
    monkeypatch.setattr(inv, "inspect_nav_question", lambda *a, **kw: _brief(offset=2))
    monkeypatch.setattr(inv, "explore_source_member", lambda *a, **kw: {
        "status": "source_sha_mismatch"})
    # Isolate the source-read failure: the real workspace entrypoint catalog
    # must not silently supply independent evidence in this negative test.
    monkeypatch.setattr(inv, "discover_entrypoint_paths", lambda *a, **kw: {
        "status": "no_entrypoint_match", "paths": []})
    out = inv.investigate_nav_question("Does the order always reject?", offset=2)
    assert out["status"] == "insufficient_evidence"
    assert out["investigation"]["verified_source_reads"] == 0
    assert "source_read_failed" in out["investigation"]["remaining_evidence_gaps"]
    assert out["complete_answer_ready"] is False


def test_legacy_orchestrator_partial_response_requests_targeted_source_read():
    evidence = {
        "complete_answer_ready": False,
        "answer_gate": {"ready": False, "unresolved_reasons": [
            "cfg_branch_feasibility_not_verified",
        ]},
        "source_rules": [
            {"source_path": "codeunit/Codeunit77911.txt", "source_line": 403,
             "source_sha256": "f"*64},
            {"source_path": "codeunit/Codeunit77911.txt", "source_line": 410,
             "source_sha256": "f"*64},
        ],
    }
    plan = guidance_for_evidence("How does the unknown custom adjustment work?", evidence)
    assert plan["status"] == "continue_investigation"
    assert plan["complete_answer_ready"] is False
    assert plan["next_actions"][0]["tool"] == "investigate_nav_question"
    read = plan["next_actions"][1]
    assert read["tool"] == "explore_nav_source"
    assert read["arguments"]["start_line"] == 395
    assert read["arguments"]["expected_sha256"] == "f"*64
    assert len(plan["next_actions"]) == 2


def test_only_verified_complete_gate_suppresses_investigation():
    incomplete = guidance_for_evidence(
        "unseen process", {"complete_answer_ready": True,
                           "answer_gate": {"ready": False}})
    assert incomplete["status"] == "continue_investigation"
    done = guidance_for_evidence(
        "unseen process", {"complete_answer_ready": True,
                           "answer_gate": {"ready": True}})
    assert done["status"] == "supported"
    assert done["next_actions"] == []
