"""Unseen generic NAV procedure inventory + native condition recovery.

All object identities are invented and not part of business-answer mappings.
"""
from nav_ai.answer_quality_procedure_inventory import rank_audited_procedures


def _audit():
    return {"status": "success", "result": {
        "target": "Codeunit 92111",
        "source": {"file": "datascrip.zip!/codeunit/Codeunit92111.txt",
                   "sha256": "a" * 64},
        "procedures": [
            {"name": "ShowOptions", "line_start": 10, "line_end": 20},
            {"name": "CheckBudgetLimit", "line_start": 41, "line_end": 51},
            {"name": "PostQueue", "line_start": 60, "line_end": 80},
        ]}}


def test_unseen_audit_inventory_recovers_unlinked_procedure_identity():
    ranked = rank_audited_procedures(
        "Mengapa perubahan budget ditolak?", "Codeunit 92111", _audit(),
        intents=["reverse_reasoning"], limit=2)
    assert ranked["status"] == "indexed_candidates"
    assert ranked["total_procedures"] == 3
    assert ranked["procedures"][0]["target"] == "Codeunit 92111.CheckBudgetLimit"
    assert ranked["procedures"][0]["semantic_verified"] is False
    assert ranked["procedures"][0]["runtime_verified"] is False
    assert ranked["truncated"] is True


def test_audited_inventory_refuses_wrong_target_and_missing_source():
    assert rank_audited_procedures(
        "Why did validation fail?", "Codeunit 92112", _audit())[
        "reason"] == "audit_target_mismatch"
    empty = _audit()
    empty["result"].pop("source")
    assert rank_audited_procedures(
        "What failed?", "Codeunit 92111", empty)[
        "reason"] == "missing_original_audit_source"


def test_orchestrator_uses_audited_procedures_when_call_frontier_empty(monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []

    def fake_call(tool, args):
        calls.append((tool, args))
        if tool == "search_nav_source_symbols":
            return {"status": "answered", "result": {"evidence": [{
                "kind": "object", "object_type": "Codeunit", "object_id": 92111,
                "name": "Finance Voucher Matrix",
                "object_name": "Finance Voucher Matrix",
                "source_file": "codeunit/Codeunit92111.txt",
                "source_sha256": "a" * 64, "line": 1}]}}
        if tool == "find_nav_direct_callees":
            return {"status": "answered", "result": {
                "status": "answered", "target": args["target"], "evidence": []}}
        if tool == "inspect_nav_object_structure":
            return _audit()
        if tool == "read_nav_object_cal_source":
            return {"status": "success", "result": {
                "target": args["target"],
                "source_file": "datascrip.zip!/codeunit/Codeunit92111.txt",
                "source_sha256": "a" * 64, "source": "1: Codeunit sample"}}
        if tool == "analyze_nav_procedure_conditions":
            return {"status": "answered", "result": {
                "status": "answered", "target": args["target"],
                "evidence": {
                    "source_file": "codeunit/Codeunit92111.txt",
                    "control_flow": {"runtime_evaluated": False,
                                     "nodes": [{"type": "if",
                                         "condition": "BudgetBlocked",
                                         "true_branch": {"type": "statement",
                                             "line_start": 44,
                                             "source": "ERROR(Text004);"}}]}}}}
        if tool == "read_nav_procedure_cal_source":
            return {"status": "success", "result": {
                "target": args["target"],
                "source_file": "datascrip.zip!/codeunit/Codeunit92111.txt",
                "source_sha256": "a" * 64,
                "source": "43: IF BudgetBlocked THEN\n44:   ERROR(Text004);"}}
        return {"status": "unresolved", "result": {}}

    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(business_process_orchestrator, "retrieve_business_evidence",
                        lambda *a, **k: {"status": "unresolved",
                        "evidence": [], "ambiguous": False, "related_paths": []})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *a, **k: {"status": "unavailable"})
    response = business_process_orchestrator.orchestrate_business_process(
        "Mengapa Finance Voucher Matrix menolak validasi?",
        max_steps=8, max_source_reads=2)
    assert ("inspect_nav_object_structure", {"company": "datascrip",
        "target": "Codeunit 92111", "data_dir": "data"}) in calls
    assert ("analyze_nav_procedure_conditions", {"company": "datascrip",
        "target": "Codeunit 92111.CheckBudgetLimit", "data_dir": "data"}) in calls
    assert response["reasoning_frontier"]["status"] == "audited_procedure_candidates"
    assert response["procedure_source_reads"][0]["source_lines_verified"] == 1
    findings = response["conditional_source_findings"]["findings"]
    assert findings and findings[0]["condition"] == "(BudgetBlocked)"
    assert findings[0]["source_citation"]
    assert response["answer_contract"]["answer_semantically_verified"] is False


def test_missing_native_cfg_does_not_consume_procedure_read_budget(monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []
    def fake_call(tool, args):
        calls.append(tool)
        if tool == "search_nav_source_symbols":
            return {"status": "answered", "result": {"evidence": [{
                "kind": "procedure", "object_type": "Codeunit", "object_id": 92111,
                "name": "CheckBudgetLimit", "object_name": "Finance Voucher Matrix",
                "source_file": "codeunit/Codeunit92111.txt",
                "source_sha256": "a" * 64}]}}
        if tool == "analyze_nav_procedure_conditions":
            return {"status": "unresolved", "result": None}
        if tool == "read_nav_object_cal_source":
            return {"status": "success", "result": {
                "source_file": "datascrip.zip!/codeunit/Codeunit92111.txt",
                "source_sha256": "a" * 64}}
        return {"status": "unresolved", "result": {}}
    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(business_process_orchestrator, "retrieve_business_evidence",
                        lambda *a, **k: {"status": "unresolved", "evidence": [],
                        "ambiguous": False, "related_paths": []})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *a, **k: {"status": "unavailable"})
    result = business_process_orchestrator.orchestrate_business_process(
        "Mengapa Finance Voucher Matrix gagal?", max_steps=6,
        max_source_reads=2)
    assert "analyze_nav_procedure_conditions" in calls
    assert "read_nav_procedure_cal_source" not in calls
    assert result["procedure_source_reads"] == []
    assert result["cfg_reasoning"][0]["status"] == "unresolved"
    assert result["answer_contract"]["answer_semantically_verified"] is False


def test_generic_validation_verb_inflection_prioritizes_causal_procedure():
    audit = {"result": {
        "target": "Table 94410",
        "source": {"file": "datascrip.zip!/table/Table94410.txt", "sha256": "e" * 64},
        "procedures": [
            {"name": "GetLedgerDimensionID", "line_start": 19},
            {"name": "CheckBlockedLedger", "line_start": 200},
            {"name": "PostAndModify", "line_start": 300},
        ]}}
    reverse = rank_audited_procedures(
        "Mengapa pemeriksaan dimensi ditolak?", "Table 94410",
        audit, intents=["reverse_reasoning"])
    assert reverse["procedures"][0]["target"] == "Table 94410.CheckBlockedLedger"
    impact = rank_audited_procedures(
        "Apa dampak pengubahan transaksi?", "Table 94410",
        audit, intents=["forward_reasoning"])
    assert impact["procedures"][0]["target"] == "Table 94410.PostAndModify"
    assert all(not item["semantic_verified"] for item in reverse["procedures"])
