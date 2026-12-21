"""Independent generic source span and conditional causality contracts.

All object names and literals in these tests are synthetic.
"""
from nav_ai.answer_quality_cfg_reasoning import analyze_static_cfg
from nav_ai.answer_quality_source_line_audit import match_original_source_lines
from nav_ai.answer_quality_conditional_findings import synthesize_conditional_findings


def _native():
    return {"status": "answered", "result": {
        "target": "Table 91504.EnsureValid",
        "evidence": {"source_file": "table/Table91504.txt",
                     "control_flow": {"runtime_evaluated": False, "nodes": [{
                         "type": "block", "children": [
                             {"type": "statement", "line_start": 43,
                              "source": 'Line.SETRANGE("Audit Profile",Code);'},
                             {"type": "if", "condition": "NOT Line.ISEMPTY",
                              "true_branch": {"type": "statement",
                                  "line_start": 45,
                                  "source": "ERROR(Text003,CAPTION,Code);"}}]}]}}}}


def _reader(statement="45:         ERROR(Text003,CAPTION,Code);"):
    return {"status": "success", "result": {
        "target": "Table 91504.EnsureValid",
        "source_file": "dataset.zip!/table/Table91504.txt",
        "source_sha256": "f" * 64,
        "source": ('42:     BEGIN\n'
                   '43:       Line.SETRANGE("Audit Profile",Code);\n'
                   '44:       IF NOT Line.ISEMPTY THEN\n'
                   f'{statement}\n46:     END;')}}


def test_independent_original_source_lines_and_filters_match():
    cfg = analyze_static_cfg(_native(), expected_target="Table91504.EnsureValid")
    assert cfg["events"][0]["source_sha256"] is None
    assert cfg["record_filters"][0]["operation"] == "SETRANGE"
    audited = match_original_source_lines(
        cfg, _reader(), expected_target="Table 91504.EnsureValid")
    assert audited["status"] == "source_reader_matched"
    assert audited["audited_events"] == 1
    assert audited["audited_filters"] == 1
    out = synthesize_conditional_findings([audited["cfg"]])
    assert out["status"] == "source_attested_static_findings"
    item = out["findings"][0]
    assert item["status"] == "Conditional"
    assert item["condition"] == "(NOT Line.ISEMPTY)"
    assert item["operation"] == "ERROR"
    assert item["source_citation"] == "dataset.zip!/table/Table91504.txt:45-45"
    assert item["related_record_filters"][0]["operation"] == "SETRANGE"
    assert item["related_record_filters"][0]["data_flow_verified"] is False
    assert item["runtime_verified"] is False
    assert out["semantic_answer_verified"] is False


def test_tampered_source_line_and_wrong_target_cannot_be_attested():
    cfg = analyze_static_cfg(_native())
    tampered = match_original_source_lines(
        cfg, _reader("45:         EXIT(FALSE);"),
        expected_target="Table91504.EnsureValid")
    assert tampered["audited_events"] == 0
    assert synthesize_conditional_findings([tampered["cfg"]])["findings"] == []
    mismatch = match_original_source_lines(
        cfg, _reader(), expected_target="Table91505.EnsureValid")
    assert mismatch["status"] == "unresolved"


def test_unrelated_filter_not_assumed_to_cause_other_record_check():
    data = _native()
    data["result"]["evidence"]["control_flow"]["nodes"][0]["children"][0][
        "source"] = 'Other.SETRANGE("Audit Profile",Code);'
    cfg = analyze_static_cfg(data)
    reader = _reader()
    reader["result"]["source"] = reader["result"]["source"].replace(
        'Line.SETRANGE("Audit Profile",Code);',
        'Other.SETRANGE("Audit Profile",Code);')
    audited = match_original_source_lines(
        cfg, reader, expected_target="Table91504.EnsureValid")
    result = synthesize_conditional_findings([audited["cfg"]])
    assert result["findings"][0]["related_record_filters"] == []


def test_source_budget_and_missing_read_abstain():
    cfg = analyze_static_cfg(_native())
    assert synthesize_conditional_findings([cfg])["status"] == "unresolved"
    assert synthesize_conditional_findings([cfg], max_findings=0)["findings"] == []


def test_orchestration_synthesizes_guarded_source_findings_from_real_reader_shape(
        monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []

    def fake_call(tool, args):
        calls.append(tool)
        if tool == "search_nav_source_symbols":
            return {"status": "answered", "result": {"evidence": [{
                "kind": "procedure", "object_type": "Table", "object_id": 91504,
                "object_name": "Audit Matrix", "name": "EnsureValid",
                "source_file": "table/Table91504.txt",
                "source_sha256": "f" * 64, "line": 41}]}}
        if tool == "read_nav_object_cal_source":
            return {"status": "success", "result": {
                "target": "Table 91504",
                "source_file": "dataset.zip!/table/Table91504.txt",
                "source_sha256": "f" * 64,
                "source": '41: PROCEDURE EnsureValid;'}}
        if tool == "analyze_nav_procedure_conditions":
            original = _native()["result"]
            return {"status": "answered", "result": {
                **original, "target": args["target"]}}
        if tool == "read_nav_procedure_cal_source":
            return _reader()
        return {"status": "unresolved", "result": {}}

    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(business_process_orchestrator, "retrieve_business_evidence",
                        lambda *a, **k: {"status": "unresolved", "evidence": [],
                         "ambiguous": False, "related_paths": []})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *a, **k: {"status": "unavailable"})
    response = business_process_orchestrator.orchestrate_business_process(
        "Mengapa Audit Matrix menolak perubahan?",
        max_steps=8, max_source_reads=2)
    assert "read_nav_procedure_cal_source" in calls
    assert response["status"] == "partial_source_evidence"
    assert response["evidence_completeness"] == "partial"
    assert response["source_reads"] == 2
    assert response["source_read_allocation"]["procedure_slot_reserved"] is True
    assert response["source_read_allocation"]["candidate_limit"] == 0
    assert response["source_read_allocation"]["p0_original_object_audits"] == 1
    assert response["procedure_source_reads"][0]["source_lines_verified"] == 1
    findings = response["answer_contract"]["conditional_source_findings"]
    assert findings["status"] == "source_attested_static_findings"
    assert findings["findings"][0]["related_record_filters"][0][
        "record"] == "Line"
    assert response["static_claim_verification"]["counts"]["Conditional"] >= 1
    assert response["answer_contract"]["answer"] is None
    provisional = response["answer_contract"]["provisional_source_explanation"]
    assert provisional and "NOT Line.ISEMPTY" in provisional
    assert "SETRANGE" in provisional
    assert "runtime belum terbukti" in provisional
    assert response["answer_contract"]["answer_semantically_verified"] is False
    assert response["answer_gate"]["ready"] is False
