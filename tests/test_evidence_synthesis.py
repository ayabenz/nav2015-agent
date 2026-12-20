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
