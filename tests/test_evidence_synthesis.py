"""Evidence synthesis must answer the requested fact type, not list NAV object titles."""
from nav_ai.evidence_synthesis import synthesize_evidence


def test_enumeration_never_promotes_excluded_literal_to_active_membership():
    reasoning = {
        "plan": {"question_type": "enumeration"},
        "candidate_values": [
            {"value": "SITE-02", "polarity": "unclassified",
             "citation": "datascrip.zip!/table/Table14.txt:77"},
            {"value": "<>SITE-03", "polarity": "exclusion",
             "citation": "datascrip.zip!/codeunit/Codeunit80.txt:102"},
        ],
        "missing_proof": ["live_configuration_or_transaction_records"],
    }
    response = synthesize_evidence(reasoning)
    assert response["status"] == "partial_supported"
    assert len(response["claims"]) == 2
    assert response["claims"][0]["entity_membership_confirmed"] is False
    assert response["claims"][1]["proof_kind"] == "excluded_by_source_predicate"
    assert response["full_answer_verified"] is False
    assert "bukan daftar entitas" in response["intro"]


def test_potential_causal_change_remains_source_static():
    result = synthesize_evidence({
        "plan": {"question_type": "reverse_cause"},
        "facts": [{"citation": "datascrip.zip!/table/Table36.txt:33",
                   "source_statement": "IF Status = Status::Blocked THEN",
                   "observation": {"kind": "condition"}}],
        "missing_proof": ["feasible_control_flow"],
    })
    assert result["claims"][0]["proof_kind"] == "static_source_statement"
    assert result["runtime_verified"] is False
    assert result["full_answer_verified"] is False


def test_no_cited_facts_results_in_insufficient_evidence():
    result = synthesize_evidence({"plan": {"question_type": "enumeration"},
                                  "facts": [], "candidate_values": []})
    assert result["status"] == "insufficient_evidence"
    assert result["source_citations_present"] is False


def test_which_conditions_enumerates_rules_not_constant_values():
    from nav_ai.reasoning_evidence import plan_intent
    plan = plan_intent("Apa saja kondisi yang memblokir dokumen pembelian?")
    assert plan["question_type"] == "enumeration"
    assert plan["enumeration_target"] == "rules"
    quality = {"rules": [{
        "kind": "validation_or_error",
        "source_path": "codeunit/Codeunit87.txt",
        "procedure": "VerifyPurchaseStatus",
        "source_line": 7, "statement": "PurchaseHeader.TESTFIELD(Status);",
        "citations": ["datascrip.zip!/codeunit/Codeunit87.txt:7"],
        "guard": None,
        "question_alignment": {"topic_grounded": True, "original_term_matches": ["pembelian"]}
    }]}
    answer = synthesize_evidence(
        {"plan": plan, "facts": [], "candidate_values": [], "missing_proof": []},
        relevance=quality,
    )
    assert answer["status"] == "partial_supported"
    assert answer["claims"][0]["kind"] == "validation_or_error"
    assert "kondisi atau validasi" in answer["intro"]
    assert answer["full_answer_verified"] is False


def test_code_enumeration_still_uses_literals_not_conditions():
    from nav_ai.reasoning_evidence import plan_intent
    assert plan_intent("Daftar kode lokasi")["enumeration_target"] == "values"
