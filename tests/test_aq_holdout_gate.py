"""Acceptance gate rejects self-graded, spent, incomplete and non-answerable portfolios."""
import pytest
from nav_ai.aq_holdout_gate import evaluate_untouched_holdout, question_digest


DOMAINS = frozenset(f"domain-{i}" for i in range(8))


def case(q="When does source event occur?", *, domain="domain-0",
         answerable=True, accurate=True, unsupported=0):
    return {
        "question": q, "domain": domain,
        "generation_sha256": "verified-generation",
        "answer_generator_id": "agent",
        "model_response": "Evidence-backed answer or explicit uncertainty.",
        "answer_generation_provenance": "staging-model-output-receipt",
        "model_evidence": [{"source_file": "original/CAL.txt",
                            "source_sha256": "a" * 64, "line": 12}],
        "latency_ms": 1500,
        "independent_gold": {
            "gold_author_id": "independent-source-reviewer",
            "source_sha256": "b" * 64,
            "answerable": answerable,
            "expected_facts": (["independently-established-fact"]
                               if answerable else []),
            "unknown_reason": None if answerable else "not_provable_from_source"},
        "independent_adjudication": {
            "evaluator_id": "human-auditor",
            "evaluation_provenance": "separate-source-gold-receipt",
            "semantic_correct": accurate, "causal_correct": True,
            "complete": True, "evidence_sufficient": True,
            "abstention_correct": True, "unsupported_claims": unsupported},
    }


def portfolio():
    return [case(q=f"Question {i}", domain=f"domain-{i%8}",
                 answerable=i >= 2) for i in range(20)]


def evaluate(records, spent=frozenset(), domains=DOMAINS):
    return evaluate_untouched_holdout(
        records, spent_question_digests=set(spent),
        expected_generation="verified-generation", minimum_cases=20,
        required_domains=frozenset(domains), minimum_unanswerable_cases=2,
        maximum_p95_latency_ms=3000)


def test_spent_question_cannot_score_as_holdout():
    item = case()
    result = evaluate([item], spent=[question_digest(item["question"])])
    assert result["status"] == "PARTIAL_NOT_ACCEPTED"
    assert result["cases_scored"] == 0


def test_zero_unsupported_and_full_independent_review_required():
    assert evaluate([case()])["status"] == "PARTIAL_NOT_ACCEPTED"
    independent = portfolio()
    assert evaluate(independent)["status"] == "ACCEPTED"
    independent[3]["independent_adjudication"]["unsupported_claims"] = 1
    assert evaluate(independent)["status"] == "PARTIAL_NOT_ACCEPTED"
    independent[3]["independent_adjudication"]["unsupported_claims"] = 0
    # 18/20 is exactly the predeclared 90% semantic gate.
    for i in (4, 5):
        independent[i]["independent_adjudication"]["semantic_correct"] = False
    assert evaluate(independent)["status"] == "ACCEPTED"
    independent[6]["independent_adjudication"]["semantic_correct"] = False
    assert evaluate(independent)["status"] == "PARTIAL_NOT_ACCEPTED"


def test_unanswerable_gold_requires_explicit_unknown_reason():
    rows = portfolio()
    rows[0]["independent_gold"]["unknown_reason"] = ""
    r = evaluate(rows)
    assert r["cases_rejected"] == 1
    assert r["status"] == "PARTIAL_NOT_ACCEPTED"


def test_unknown_cases_required_to_claim_generalization():
    rows = [case(q=f"Question {i}", domain=f"domain-{i%8}")
            for i in range(20)]
    r = evaluate(rows)
    assert r["unanswerable_cases"] == 0
    assert r["status"] == "PARTIAL_NOT_ACCEPTED"


def test_eight_domain_coverage_mandatory():
    rows = portfolio()
    for row in rows:
        row["domain"] = "domain-0"
    assert evaluate(rows)["status"] == "PARTIAL_NOT_ACCEPTED"


def test_self_adjudication_rejected_even_when_all_claims_pass():
    item = portfolio()[0]
    item["independent_adjudication"]["evaluator_id"] = "agent"
    result = evaluate([item])
    assert result["cases_scored"] == 0


def test_missing_gold_provenance_blocks_acceptance():
    item = portfolio()[0]
    item["independent_gold"]["source_sha256"] = ""
    assert evaluate([item])["status"] == "PARTIAL_NOT_ACCEPTED"


def test_duplicate_questions_cannot_inflate_accuracy():
    result = evaluate([case(), case()])
    assert result["cases_rejected"] == 1
    assert result["status"] == "PARTIAL_NOT_ACCEPTED"


def test_invalid_acceptance_configuration_fails_closed():
    with pytest.raises(ValueError):
        evaluate_untouched_holdout(portfolio(), expected_generation="g",
                                   spent_question_digests=set(),
                                   required_domains=frozenset())


def test_yes_only_judge_flags_without_actual_answer_are_rejected():
    rows = portfolio()
    rows[0]["model_response"] = ""
    outcome = evaluate(rows)
    assert outcome["status"] == "PARTIAL_NOT_ACCEPTED"
    assert outcome["cases_rejected"] == 1


def test_self_authored_gold_is_not_independent():
    rows = portfolio()
    rows[0]["independent_gold"]["gold_author_id"] = "agent"
    assert evaluate(rows)["status"] == "PARTIAL_NOT_ACCEPTED"


def test_missing_original_source_evidence_blocks_positive_answer():
    rows = portfolio()
    rows[8]["model_evidence"] = []
    assert evaluate(rows)["status"] == "PARTIAL_NOT_ACCEPTED"


def test_unmeasured_performance_does_not_pass_acceptance():
    rows = portfolio()
    out = evaluate_untouched_holdout(
        rows, expected_generation="verified-generation",
        spent_question_digests=set(), minimum_cases=20,
        required_domains=DOMAINS, minimum_unanswerable_cases=2,
        maximum_p95_latency_ms=None)
    assert out["status"] == "PARTIAL_NOT_ACCEPTED"
    assert out["performance_measured"] is True
    assert out["performance_gate_passed"] is False


def test_predeclared_p95_performance_gate_blocks_slow_answers():
    rows = portfolio()
    rows[12]["latency_ms"] = 150000
    out = evaluate(rows)
    # One slow case is beyond the nearest-rank p95 of 20 eligible records.
    assert out["status"] == "ACCEPTED"
    assert out["latency_p95_ms"] == 1500
    for i in (12, 13):
        rows[i]["latency_ms"] = 150000
    assert evaluate(rows)["latency_p95_ms"] == 150000
    assert evaluate(rows)["status"] == "PARTIAL_NOT_ACCEPTED"
