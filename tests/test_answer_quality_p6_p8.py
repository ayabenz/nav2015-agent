"""P6-P8 source-level claim verification and completeness contracts."""
from nav_ai.answer_quality_claim_verifier import verify_static_claims
from nav_ai.answer_quality_contract import evaluate_completeness, build_answer_contract


def _cfg():
    event = {"kind": "effect", "operation": "ERROR", "line": 41,
             "source_file": "table/Table90311.txt", "source_sha256": "a" * 64,
             "source_line_verified": True,
             "path_predicates": [{"condition": "NOT Rec.ISEMPTY",
                                  "required_branch": True}]}
    return [{"target": "Table90311.TestAccess", "status": "static_observations",
             "events": [event]}], event


def _claim(event, scope="branch_effect", **changes):
    return {"claim_id": "source-claim-1", "scope": scope,
            "operation": event["operation"],
            "source_file": event["source_file"],
            "source_sha256": event["source_sha256"],
            "line": event["line"],
            "path_predicates": event["path_predicates"], **changes}


def test_branch_effect_is_conditional_not_verified_execution():
    cfg, event = _cfg()
    result = verify_static_claims([_claim(event)], cfg)
    assert result["claims"][0]["status"] == "Conditional"
    assert result["claims"][0]["static_structure_supported"] is True
    assert result["claims"][0]["runtime_verified"] is False
    assert result["counts"]["Verified"] == 0


def test_runtime_claim_remains_possible_even_with_matching_source():
    cfg, event = _cfg()
    result = verify_static_claims([_claim(event, scope="runtime_effect")], cfg)
    assert result["claims"][0]["status"] == "Possible"
    assert not result["semantic_answer_verified"]


def test_missing_provenance_and_unresolved_cfg_fail_closed():
    cfg, event = _cfg()
    wrong = _claim(event, source_sha256="b" * 64)
    result = verify_static_claims([wrong], cfg)
    assert result["claims"][0]["status"] == "Unknown"
    assert "exact_event_not_observed" in result["claims"][0]["reasons"]
    broken = [{**cfg[0], "status": "partial_unparsed"}]
    assert verify_static_claims([_claim(event)], broken)[
        "claims"][0]["status"] == "Unknown"


def test_unconditional_structural_source_statement_is_narrowly_verified():
    cfg, event = _cfg()
    clean = {**event, "path_predicates": []}
    result = verify_static_claims([_claim(clean, scope="source_statement")],
                                  [{**cfg[0], "events": [clean]}])
    assert result["claims"][0]["status"] == "Verified"
    assert result["claims"][0]["reasons"] == ["source_level_static_statement_only"]
    assert not result["semantic_answer_verified"]


def test_completeness_requires_all_obligations_and_enumeration_coverage():
    verification = {"status": "assessed", "claims": [
        {"claim_id": "member-predicate", "status": "Verified",
         "scope": "source_statement"}], "truncated": False}
    plan = {"requirements": ["source_spans", "search_coverage"],
            "observed": {"source_spans": "verified", "search_coverage": "verified"},
            "understanding": {"intents": ["enumeration"]}}
    incomplete = evaluate_completeness(plan, verification)
    assert incomplete["status"] == "partial"
    assert not incomplete["enumeration_coverage_verified"]
    complete = evaluate_completeness(plan, verification, enumeration_coverage={
        "membership_predicate_verified": True,
        "search_exhaustive_verified": True,
        "source_generation_pinned": True})
    assert complete["static_contract_complete"]
    assert not complete["business_answer_semantically_verified"]


def test_model_agnostic_answer_contract_never_invents_answer():
    cfg, event = _cfg()
    verification = verify_static_claims([_claim(event)], cfg)
    plan = {"understanding": {"intents": ["reverse_reasoning"]},
            "requirements": ["source_spans"],
            "observed": {"source_spans": "conditional"}}
    completeness = evaluate_completeness(plan, verification)
    response = build_answer_contract(
        "Why does validation fail?", plan, verification,
        completeness, evidence={"objects": [{"identity": "Table 90311"}]},
        source_generation="immutable-generation")
    assert response["schema_version"] == "aq-proof-v1"
    assert response["conditional_claims"][0]["status"] == "Conditional"
    assert response["answer"] is None
    assert not response["answer_semantically_verified"]
    assert response["provenance"]["generation_verified"] is False


def test_p9_private_source_proof_requires_actual_original_bytes():
    import hashlib
    from nav_ai.answer_quality_private_source_audit import audit_original_source_proofs

    raw = b"OBJECT Table 91317 Example\nIF NOT Rec.ISEMPTY THEN\n  ERROR(Text001);\n"
    digest = hashlib.sha256(raw).hexdigest()
    reviews = [{"case_id": "private-1", "source_proofs": [
        {"source_file": "private/table/Table91317.txt",
         "source_sha256": digest, "line_start": 2, "line_end": 3,
         "expected_statement": "ERROR(Text001);"}]}]
    result = audit_original_source_proofs(
        reviews, {"private/table/Table91317.txt": raw})
    assert result["all_source_proofs_verified"]
    assert result["audited_source_spans"][0]["source_span_present"]
    assert not result["semantic_answer_verified"]
    wrong = audit_original_source_proofs(
        reviews, {"private/table/Table91317.txt": raw + b"EDITED"})
    assert not wrong["all_source_proofs_verified"]
    assert wrong["errors"][0]["reason"] == "source_hash_mismatch"
    missing = audit_original_source_proofs(reviews, {})
    assert missing["errors"][0]["reason"] == "source_not_mounted"


def test_p9_private_source_proof_rejects_wrong_line_and_quote():
    import hashlib
    from nav_ai.answer_quality_private_source_audit import audit_original_source_proofs
    raw = b"IF TRUE THEN\n  TESTFIELD(Quantity);\n"
    digest = hashlib.sha256(raw).hexdigest()
    reviews = [{"case_id": "private-2", "source_proofs": [
        {"source_file": "private/CU.txt", "source_sha256": digest,
         "line_start": 1, "line_end": 1,
         "expected_statement": "TESTFIELD(Quantity);"}]}]
    result = audit_original_source_proofs(reviews, {"private/CU.txt": raw})
    assert result["errors"][0]["reason"] == "review_statement_not_found"


def test_p5_backward_slice_tracks_prior_assignment_without_inventing_scope():
    from nav_ai.answer_quality_data_flow import trace_symbolic_origins
    cfg = {"status": "static_observations", "target": "Codeunit91312.ValidateBatch",
           "events": [
              {"kind": "assignment", "operation": "ASSIGN", "line": 11,
               "assignment": {"target": "Initial", "expression": "Rec.Amount"},
               "path_predicates": []},
              {"kind": "assignment", "operation": "ASSIGN", "line": 14,
               "assignment": {"target": "Adjusted", "expression": "Initial"},
               "path_predicates": []},
              {"kind": "assignment", "operation": "ASSIGN", "line": 21,
               "assignment": {"target": "Final", "expression": "Adjusted"},
               "path_predicates": [{"condition": "Enabled", "required_branch": True}]},
           ]}
    result = trace_symbolic_origins(cfg, max_hops=4)
    origin = result["paths"][2]["origins"][0]
    assert origin["symbol"] == "Adjusted"
    assert origin["alternatives"][0]["line"] == 14
    assert origin["alternatives"][0]["sources"][0]["symbol"] == "Initial"
    assert origin["alternatives"][0]["sources"][0]["alternatives"][0]["line"] == 11
    assert not result["VAR_propagation_verified"]


def test_p5_backward_slice_does_not_cross_contradictory_branches():
    from nav_ai.answer_quality_data_flow import trace_symbolic_origins
    cfg = {"status": "static_observations", "events": [
        {"kind": "assignment", "operation": "ASSIGN", "line": 5,
         "assignment": {"target": "Marker", "expression": "FromFalseBranch"},
         "path_predicates": [{"condition": "Allowed", "required_branch": False}]},
        {"kind": "assignment", "operation": "ASSIGN", "line": 7,
         "assignment": {"target": "Result", "expression": "Marker"},
         "path_predicates": [{"condition": "Allowed", "required_branch": True}]},
    ]}
    result = trace_symbolic_origins(cfg)
    assert result["paths"][1]["origins"][0]["status"] == "external_or_unresolved"
    assert not result["semantic_verified"]


def test_p5_backward_slice_budget_and_unknown_cfg_are_fail_closed():
    from nav_ai.answer_quality_data_flow import trace_symbolic_origins
    assert trace_symbolic_origins({"status": "partial_unparsed"})[
        "status"] == "unresolved"
    try:
        trace_symbolic_origins({"status": "static_observations"}, max_hops=-1)
    except ValueError:
        pass
    else:
        assert False, "negative data-flow depth should be rejected"


def test_empty_or_conditional_claims_never_count_as_complete_proof():
    plan = {"requirements": ["source_spans"],
            "observed": {"source_spans": "verified"},
            "understanding": {"intents": ["object_or_source"]}}
    empty = evaluate_completeness(
        plan, {"status": "assessed", "claims": [], "truncated": False})
    assert empty["static_contract_complete"] is False
    guarded = evaluate_completeness(
        plan, {"status": "assessed",
               "claims": [{"claim_id": "conditional",
                           "scope": "branch_effect",
                           "status": "Conditional"}],
               "truncated": False})
    assert not guarded["static_contract_complete"]
    assert guarded["conditional_or_unresolved_claim_ids"] == ["conditional"]
    partial = evaluate_completeness(
        plan, {"status": "partial",
               "claims": [{"claim_id": "static", "status": "Verified"}],
               "unresolved_cfg_targets": ["Codeunit 90019"],
               "truncated": False})
    assert partial["cfg_incomplete"] is True
    assert partial["static_contract_complete"] is False
