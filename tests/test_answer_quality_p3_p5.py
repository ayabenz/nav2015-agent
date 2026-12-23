"""P3-P5 focused domain-independent static evidence contracts.

Fixtures mimic the published tool schema but contain invented identifiers.
No business expected answers are inferred from test fixture source.
"""
from nav_ai.answer_quality_cfg_reasoning import analyze_static_cfg
from nav_ai.answer_quality_evidence_fusion import fuse_evidence


def _cfg(target="Table 81231.CheckRecord"):
    return {"status": "answered", "result": {
        "target": target,
        "evidence": {"source_file": "table/Table81231.txt",
                     "source_citation": "archive!/table/Table81231.txt:10-40"},
        "control_flow": {"runtime_evaluated": False, "nodes": [{
            "type": "block", "children": [
                {"type": "statement", "source": 'Entry.SETRANGE("Record ID",Code);',
                 "line_start": 11},
                {"type": "if", "condition": "NOT Entry.ISEMPTY",
                 "true_branch": {"type": "block", "children": [
                     {"type": "statement", "source": "ERROR(Text001);",
                      "line_start": 13},
                     {"type": "statement", "source": 'Balance := Outstanding;',
                      "line_start": 14},
                 ]},
                 "false_branch": {"type": "statement",
                                  "source": "EXIT(FALSE);", "line_start": 16}},
            ]}]},
        "assignment_flow_analysis": {
            "analysis": "path_sensitive_static_assignment_flow",
            "final_path_count": 2,
            "limitations": ["External CALL effects unresolved"],
        },
    }}


def test_cfg_causal_guard_and_symbolic_assignment_without_runtime_claim():
    result = analyze_static_cfg(_cfg(), expected_target="Table81231.CheckRecord",
                                source_sha256="a" * 64)
    assert result["status"] == "static_observations"
    assert result["source_sha256"] == "a" * 64
    effects = result["events"]
    assert {e["operation"] for e in effects} == {"ERROR", "EXIT", "ASSIGN"}
    assert next(e for e in effects if e["operation"] == "ERROR")[
        "path_predicates"] == [{"condition": "NOT Entry.ISEMPTY",
                               "required_branch": True}]
    assignment = next(e for e in effects if e["operation"] == "ASSIGN")
    assert assignment["assignment"]["target"] == "Balance"
    assert assignment["assignment"]["expression"] == "Outstanding"
    assert result["path_analysis"]["final_path_count"] == 2
    assert not result["branch_feasibility_verified"]
    assert not result["transitive_VAR_verified"]
    assert not result["semantic_verified"]


def test_cfg_rejects_target_or_runtime_mismatch_and_invalid_budget():
    assert analyze_static_cfg(_cfg(), expected_target="Report 9000")[
        "status"] == "unresolved"
    runtime = _cfg()
    runtime["result"]["control_flow"]["runtime_evaluated"] = True
    assert analyze_static_cfg(runtime)["reason"] == "unexpected_runtime_claim"
    try:
        analyze_static_cfg(_cfg(), max_events=-1)
    except ValueError:
        pass
    else:
        assert False, "negative event limit not rejected"


def test_hybrid_fusion_requires_sha_match_between_symbol_and_reader():
    ranked = {"candidates": [{"target": "Table 81231",
                               "symbol": "CheckRecord",
                               "source_sha256": "a" * 64}],
              "total_ranked": 1}
    reads = [{"candidate": {"target": "Table 81231"},
              "reader": {"status": "success",
                         "result": {"source_sha256": "b" * 64,
                                    "source_file": "table/Table81231.txt"}}}]
    result = fuse_evidence(ranked=ranked, source_reads=reads,
                           dependency={"blocked": []}, cfg=[], max_items=10)
    assert result["original_source_provenance_checked"] == 0
    assert "source_sha_mismatch_or_missing" in result["unresolved_proof_gaps"]
    assert result["objects"][0]["source_provenance_consistent"] is False
    reads[0]["reader"]["result"]["source_sha256"] = "a" * 64
    consistent = fuse_evidence(ranked=ranked, source_reads=reads,
                               dependency={"blocked": []}, cfg=[], max_items=10)
    assert consistent["original_source_provenance_checked"] == 1
    assert not consistent["semantic_answer_verified"]


def test_fusion_deduplicates_cfg_events_but_does_not_claim_causal_execution():
    cfg = analyze_static_cfg(_cfg(), source_sha256="c" * 64)
    output = fuse_evidence(ranked={"candidates": []}, source_reads=[],
                           dependency={"blocked": [{"tool": "analyze_nav_procedure_conditions",
                               "reason": "procedure_identity_unresolved"}]},
                           cfg=[cfg, cfg])
    assert len(output["cfg_effects"]) == 3
    assert "procedure_identity_unresolved" in output["unresolved_proof_gaps"]
    assert not output["cfg_path_feasibility_verified"]
    assert all(not e["semantic_claim_verified"] for e in output["cfg_effects"])


def test_cfg_budget_cap_does_not_assert_absence_of_effects():
    result = analyze_static_cfg(_cfg(), max_events=0)
    assert result["events"] == []
    assert result["truncated"] is True
    assert not result["semantic_verified"]


def test_end_to_end_orchestrator_exposes_source_bound_cfg_without_claims(monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []
    def fake_call(tool, args):
        calls.append((tool, args))
        if tool == "search_nav_source_symbols":
            return {"status": "answered", "result": {"evidence": [
                {"kind": "procedure", "name": "CheckStatus",
                 "object_type": "Codeunit", "object_id": 99177,
                 "object_name": "Vendor Credit Profile", "line": 130,
                 "object_line_start": 1,
                 "source_file": "codeunit/Codeunit99177.txt",
                 "source_sha256": "f" * 64}]}}
        if tool == "read_nav_object_cal_source":
            return {"status": "success", "result": {
                "source": "130: IF CreditBlocked THEN ERROR(Text000);",
                "source_file": "codeunit/Codeunit99177.txt",
                "source_sha256": "f" * 64}}
        if tool == "analyze_nav_procedure_conditions":
            return {"status": "answered", "result": {
                "target": args["target"], "evidence": {
                    "source_file": "codeunit/Codeunit99177.txt"},
                "control_flow": {"runtime_evaluated": False, "nodes": [
                    {"type": "if", "condition": "CreditBlocked",
                     "true_branch": {"type": "statement", "line_start": 130,
                                     "source": "ERROR(Text000);"}}]}}}
        return {"status": "unresolved", "result": {}}
    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(business_process_orchestrator, "retrieve_business_evidence",
                        lambda *a, **k: {"status": "unresolved", "evidence": [],
                         "ambiguous": False, "related_paths": []})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *a, **k: {"status": "unavailable"})
    output = business_process_orchestrator.orchestrate_business_process(
        "Mengapa Vendor Credit Profile gagal?",
        max_steps=6, max_source_reads=1)
    assert any(name == "analyze_nav_procedure_conditions" for name, _ in calls)
    assert output["cfg_reasoning"][0]["events"][0]["operation"] == "ERROR"
    assert output["hybrid_evidence"]["original_source_provenance_checked"] == 1
    assert output["hybrid_evidence"]["cfg_effects"][0]["event"][
        "path_predicates"][0]["condition"] == "CreditBlocked"
    assert output["answer_ready"] is False
    assert output["reasoning_plan"]["observed"]["source_spans"] == "conditional"
    assert output["reasoning_plan"]["observed"]["path_conditions"] == "conditional"
    assert output["reasoning_plan"]["complete"] is False
    assert output["hybrid_evidence"]["semantic_answer_verified"] is False
    assert output["answer_contract"]["schema_version"] == "aq-proof-v1"
    assert output["answer_contract"]["answer"] is None
    assert output["answer_contract"]["answer_semantically_verified"] is False
    assert output["answer_completeness"]["static_contract_complete"] is False
    assert output["cfg_source_identities"][0]["status"] == "source_identity_consistent"
    assert output["static_claim_verification"]["counts"]["Unknown"] >= 1
    assert output["static_claim_verification"]["counts"]["Verified"] == 0


def test_symbolic_field_lineage_is_path_scoped_not_transitive_proof():
    from nav_ai.answer_quality_cfg_reasoning import symbolic_dependencies
    refs = symbolic_dependencies('Entry."Remaining Quantity" + Rate * 2')
    assert refs == ['Entry."Remaining Quantity"', "Rate"]
    assert symbolic_dependencies("'not an object field' + Rec.Amount") == ["Rec.Amount"]
    fixture = _cfg()
    fixture["result"]["control_flow"]["nodes"][0]["children"][1]["true_branch"][
        "children"][1]["source"] = 'Adjusted := Entry."Remaining Quantity" + Rate;'
    result = analyze_static_cfg(fixture)
    lineage = result["symbolic_lineage"][0]
    assert lineage["candidate_source_symbols"] == [
        'Entry."Remaining Quantity"', "Rate"]
    assert lineage["path_predicates"][0]["condition"] == "NOT Entry.ISEMPTY"
    assert not lineage["scope_and_field_resolution_verified"]
    assert not lineage["interprocedural_VAR_verified"]


def test_indexed_call_to_cfg_join_never_overstates_reachability():
    from nav_ai.answer_quality_interprocedural import compose_static_call_effects
    parsed = analyze_static_cfg(_cfg(), source_sha256="b" * 64)
    frontier = {"procedures": [
        {"target": "Table 81231.CheckRecord", "execution_verified": False},
        {"target": "Table 81231.OtherProcedure", "execution_verified": False},
    ]}
    joined = compose_static_call_effects(frontier, [parsed])
    assert joined["status"] == "static_candidates"
    assert {e["operation"] for e in joined["joined_effects"]} == {
        "ERROR", "EXIT"}
    assert all(e["status"] == "possible_static" for e in joined["joined_effects"])
    assert all(not e["caller_reachability_verified"] for e in joined["joined_effects"])
    assert all(not e["VAR_value_lineage_verified"] for e in joined["joined_effects"])
    assert joined["unresolved"] == [{"target": "Table 81231.OtherProcedure",
                                     "reason": "callee_CFG_not_available"}]
    assert compose_static_call_effects({"procedures": []}, [parsed])[
        "joined_effects"] == []


def test_unsupported_loop_cfg_is_partial_not_falsely_complete():
    sample = {"result": {"target": "Report 91171.UpdateLedger",
                         "evidence": {"source_file": "report/Report91171.txt"},
                         "control_flow": {"runtime_evaluated": False, "nodes": [
                             {"type": "while", "condition": "Journal.NEXT > 0",
                              "body": {"type": "statement", "line_start": 41,
                                       "source": "Journal.MODIFY();"}}]}}}
    result = analyze_static_cfg(sample)
    assert result["status"] == "partial_unparsed"
    assert "while" in result["unparsed_node_types"]
    assert result["static_completeness"] == "partial"
    assert result["events"] == []
    assert not result["semantic_verified"]


def test_native_explain_condition_nested_evidence_envelope():
    # Real MCP 1.1.x returns the CFG in result.evidence.control_flow,
    # not result.control_flow. Do not regress to silent "unresolved".
    nested = {"contract_version": "1.1.0", "status": "answered",
              "result": {"status": "answered",
              "target": "Table 95431.ValidateAccess",
              "evidence": {"source_file": "table/Table95431.txt",
                  "source_citation": "archive!/table/Table95431.txt:20-30",
                  "control_flow": {"runtime_evaluated": False, "nodes": [
                      {"type": "if", "condition": "NOT Allowed",
                       "true_branch": {"type": "statement",
                           "line_start": 25, "source": "ERROR(Text000);"}}]},
                  "assignment_flow_analysis": {
                      "analysis": "path_sensitive_static_assignment_flow",
                      "final_path_count": 2}}}}
    result = analyze_static_cfg(nested,
                                expected_target="Table 95431.ValidateAccess")
    assert result["status"] == "static_observations"
    assert result["events"][0]["operation"] == "ERROR"
    assert result["events"][0]["path_predicates"] == [
        {"condition": "NOT Allowed", "required_branch": True}]
    assert result["path_analysis"]["final_path_count"] == 2
    assert result["semantic_verified"] is False


def test_native_case_arms_and_default_preserve_branch_guards():
    result = analyze_static_cfg({"status": "answered", "result": {
        "status": "answered", "target": "Codeunit 92176.RouteTransaction",
        "evidence": {"source_file": "codeunit/Codeunit92176.txt",
                     "control_flow": {"runtime_evaluated": False, "nodes": [
                         {"type": "case", "expression": "Status",
                          "arms": [
                              {"labels": "Status::Open", "body": {
                                  "type": "statement", "line_start": 22,
                                  "source": "VALIDATE(Quantity);"}},
                              {"labels": "Status::Closed", "body": {
                                  "type": "statement", "line_start": 25,
                                  "source": "ERROR(Text003);"}}],
                          "default": {"type": "statement", "line_start": 27,
                                      "source": "EXIT(FALSE);"}}]}}}})
    assert result["status"] == "static_observations"
    assert not result["unparsed_node_types"]
    assert [event["operation"] for event in result["events"]] == [
        "VALIDATE", "ERROR", "EXIT"]
    assert [event["path_predicates"][0]["condition"]
            for event in result["events"]] == [
        "CASE Status OF Status::Open",
        "CASE Status OF Status::Closed",
        "CASE Status ELSE"]
    assert not result["branch_feasibility_verified"]


def test_native_loop_encoded_as_statement_is_not_silently_complete():
    cfg = {"result": {"target": "Codeunit 98131.Consume",
                      "evidence": {"source_file": "codeunit/Codeunit98131.txt"},
                      "control_flow": {"runtime_evaluated": False, "nodes": [
                          {"type": "block", "children": [
                              {"type": "statement", "line_start": 54,
                               "source": "FOR Index := 1 TO Count DO BEGIN"},
                              {"type": "statement", "line_start": 55,
                               "source": "Journal.MODIFY;"}]}]}}}
    result = analyze_static_cfg(cfg)
    assert "native_loop_statement_not_expanded" in result["unparsed_node_types"]
    assert result["static_completeness"] == "partial"
    assert result["status"] == "partial_unparsed"


def test_unseen_nav_method_syntax_without_parentheses_is_recognized():
    """NAV C/AL generally spells record mutations as Rec.MODIFY;."""
    cfg = {"result": {"target": "Codeunit 91337.Apply",
        "evidence": {"source_file": "codeunit/Codeunit91337.txt"},
        "control_flow": {"runtime_evaluated": False, "nodes": [
            {"type": "block", "children": [
                {"type": "statement", "source": "Header.MODIFY;", "line_start": 19},
                {"type": "statement", "source": "Ledger.INSERT;", "line_start": 20},
                {"type": "statement", "source": "COMMIT;", "line_start": 21},
                {"type": "statement", "source": "ERROR('MODIFY; does not execute');",
                 "line_start": 22},
                {"type": "statement", "source": "Message := 'DELETE;';", "line_start": 23},
            ]}]}}}
    result = analyze_static_cfg(cfg)
    assert [e["operation"] for e in result["events"]] == [
        "MODIFY", "INSERT", "COMMIT", "ERROR", "ASSIGN"]
    assert not result["runtime_verified"]


def test_cfg_source_hash_cannot_be_borrowed_from_other_object_or_generation():
    from nav_ai.answer_quality_evidence_fusion import resolve_cfg_source_identity
    condition = {"status": "answered", "result": {
        "target": "Table 90131.Check",
        "evidence": {"source_file": "table/Table90131.txt",
                     "control_flow": {"nodes": []}}}}
    good = [{"candidate": {"target": "Table 90131",
             "source_file": "table/Table90131.txt", "source_sha256": "c" * 64},
             "reader": {"status": "success", "result": {
                 "source_file": "table/Table90131.txt",
                 "source_sha256": "c" * 64}}}]
    assert resolve_cfg_source_identity(
        "Table 90131.Check", condition, good)["source_sha256"] == "c" * 64
    wrong = [{**good[0], "candidate": {
        **good[0]["candidate"], "source_sha256": "d" * 64}}]
    assert resolve_cfg_source_identity(
        "Table 90131.Check", condition, wrong)["source_sha256"] is None
    wrong_object = [{**good[0], "candidate": {
        **good[0]["candidate"], "target": "Table 90132"}}]
    assert resolve_cfg_source_identity(
        "Table 90131.Check", condition, wrong_object)["status"] == "unresolved"
