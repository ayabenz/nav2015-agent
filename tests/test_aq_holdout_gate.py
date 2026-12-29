"""Acceptance gate rejects contaminated and self-graded test data."""
from nav_ai.aq_holdout_gate import evaluate_untouched_holdout, question_digest


def case(q="When does source event occur?", *, accurate=True, unsupported=0):
    return {
        "question": q, "domain": "generic",
        "generation_sha256": "verified-generation",
        "answer_generator_id": "agent",
        "independent_gold": {
            "source_sha256": "verified-original-source",
            "expected_facts": ["independently-established-fact"]},
        "independent_adjudication": {
            "evaluator_id": "human-auditor",
            "evaluation_provenance": "separate-source-gold-receipt",
            "semantic_correct": accurate, "causal_correct": True,
            "complete": True, "evidence_sufficient": True,
            "abstention_correct": True, "unsupported_claims": unsupported},
    }


def evaluate(records, spent=frozenset()):
    return evaluate_untouched_holdout(
        records, spent_question_digests=set(spent),
        expected_generation="verified-generation", minimum_cases=20)


def test_spent_question_cannot_score_as_holdout():
    item = case()
    result = evaluate([item], spent=[question_digest(item["question"])])
    assert result["status"] == "PARTIAL_NOT_ACCEPTED"
    assert result["cases_scored"] == 0


def test_zero_unsupported_and_full_independent_review_required():
    assert evaluate([case()])["status"] == "PARTIAL_NOT_ACCEPTED"
    independent = [case(q=f"Question {i}") for i in range(20)]
    assert evaluate(independent)["status"] == "ACCEPTED"
    assert evaluate([case(unsupported=1)])["status"] == "PARTIAL_NOT_ACCEPTED"
    assert evaluate([case(accurate=False)])["status"] == "PARTIAL_NOT_ACCEPTED"


def test_self_adjudication_rejected_even_when_all_claims_pass():
    item = case()
    item["independent_adjudication"]["evaluator_id"] = "agent"
    result = evaluate([item])
    assert result["cases_scored"] == 0
    assert result["status"] == "PARTIAL_NOT_ACCEPTED"


def test_missing_gold_provenance_blocks_acceptance():
    item = case()
    item["independent_gold"]["source_sha256"] = ""
    assert evaluate([item])["status"] == "PARTIAL_NOT_ACCEPTED"


def test_duplicate_questions_cannot_inflate_accuracy():
    result = evaluate([case(), case()])
    assert result["cases_rejected"] == 1
    assert result["status"] == "PARTIAL_NOT_ACCEPTED"
