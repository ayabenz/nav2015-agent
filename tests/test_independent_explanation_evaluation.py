"""P11 evaluated evidence must be independently reviewed; no self-scoring."""
from __future__ import annotations
from copy import deepcopy

import pytest

from nav_ai.independent_explanation_evaluation import (
    evaluate_independent_explanations, gold_fingerprint,
)

SHA = "a" * 40
GOLD = [{
    "question_id": "q1", "expected_answer_independent": True,
    "source_reviewed_independently": True,
    "gold_generated_from_candidate": False,
    "obligations": [
        {"id": "var", "kind": "variable_origin"},
        {"id": "call", "kind": "call_explanation"},
        {"id": "effect", "kind": "conditional_effect"},
    ],
}]
REVIEWS = [
    {"question_id": "q1", "obligation_id": key, "verdict": verdict,
     "independent_reviewer": True, "candidate_created_review": False}
    for key, verdict in (("var", "correct"), ("call", "missing"),
                         ("effect", "unsupported"))
]


def score(gold=GOLD, reviews=REVIEWS, cohort="development", digest=None):
    return evaluate_independent_explanations(
        gold, reviews, gold_digest=digest or gold_fingerprint(gold),
        candidate_commit=SHA, cohort=cohort)


def test_p11_never_equates_citation_or_successful_tool_calls_to_semantic_accuracy():
    result = score()
    assert result["obligation_count"] == 3
    assert result["obligation_accuracy"] == pytest.approx(1 / 3)
    assert result["unsupported_claim_count"] == 1
    assert result["missing_obligation_count"] == 1
    assert result["answer_quality_accepted"] is False
    assert result["untouched_acceptance_eligible"] is False
    assert result["per_kind"]["call_explanation"]["accuracy"] == 0


@pytest.mark.parametrize("mutation", ["source", "self_gold", "missing", "self_review"])
def test_p11_fail_closed_on_unreviewed_gold_or_missing_judgments(mutation):
    gold, reviews = deepcopy(GOLD), deepcopy(REVIEWS)
    digest = gold_fingerprint(gold)
    if mutation == "source":
        gold[0]["source_reviewed_independently"] = False
    elif mutation == "self_gold":
        gold[0]["gold_generated_from_candidate"] = True
    elif mutation == "missing":
        reviews.pop()
    else:
        reviews[0]["candidate_created_review"] = True
    with pytest.raises(ValueError):
        score(gold, reviews, digest=digest)


def test_p11_development_question_is_not_holdout_generalization_evidence():
    result = score(cohort="untouched_holdout")
    assert result["question_count"] == 1
    assert result["untouched_acceptance_eligible"] is False
    assert result["answer_quality_accepted"] is False


def test_p11_digest_mismatch_is_rejected():
    with pytest.raises(ValueError, match="digest"):
        score(digest="b" * 64)
