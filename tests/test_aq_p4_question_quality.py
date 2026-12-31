"""P4: independent full-question quality never hidden by partial claim success."""
from __future__ import annotations

from nav_ai.independent_explanation_evaluation import (
    evaluate_independent_explanations, gold_fingerprint)


def test_one_incomplete_multihop_question_is_not_correct_even_with_majority_pass():
    gold = [
        {"question_id": "new_question_1", "expected_answer_independent": True,
         "gold_generated_from_candidate": False,
         "source_reviewed_independently": True,
         "obligations": [
             {"id": "origin", "kind": "variable_origin"},
             {"id": "parameter", "kind": "parameter_lineage"},
             {"id": "effect", "kind": "conditional_effect"}]},
        {"question_id": "new_question_2", "expected_answer_independent": True,
         "gold_generated_from_candidate": False,
         "source_reviewed_independently": True,
         "obligations": [{"id": "abstain", "kind": "abstention"}]},
    ]
    reviews = [
        {"question_id": qid, "obligation_id": obligation,
         "verdict": verdict, "independent_reviewer": True,
         "candidate_created_review": False}
        for qid, obligation, verdict in (
            ("new_question_1", "origin", "correct"),
            ("new_question_1", "parameter", "correct"),
            ("new_question_1", "effect", "unsupported"),
            ("new_question_2", "abstain", "appropriate_abstention"))
    ]
    report = evaluate_independent_explanations(
        gold, reviews, gold_digest=gold_fingerprint(gold),
        candidate_commit="b" * 40, cohort="development")
    assert report["obligation_accuracy"] == 0.75
    assert report["fully_correct_question_rate"] == 0.5
    assert report["fully_correct_question_count"] == 1
    assert report["unsupported_claim_rate"] == 0.25
    assert report["abstention_accuracy"] == 1.0
    assert report["answer_quality_accepted"] is False
    assert report["untouched_acceptance_eligible"] is False
