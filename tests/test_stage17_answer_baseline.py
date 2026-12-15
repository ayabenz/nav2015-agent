"""Stage 17.1 scoring is fail-closed and requires captured answers."""
import pytest
from scripts.stage17_answer_baseline import WEIGHTS, score_case, score_corpus


def test_unreviewed_tool_success_never_becomes_quality_score():
    report = score_corpus([{"question": "Apa fungsi Codeunit 80?",
                            "tool_status": "success", "answer_gate": {"ready": True},
                            "generation": "g1"}])
    assert report["mean_score"] is None
    assert report["acceptance"] == "incomplete"
    assert report["cases"][0]["total"] is None


def test_reviewed_actual_answer_scored_on_100_point_rubric():
    case = {"question": "Apa fungsi Codeunit 80?", "actual_answer": "Source-backed answer",
            "review": {name: {"score": maximum, "reason": "independently checked"}
                       for name, maximum in WEIGHTS.items()}}
    report = score_corpus([case])
    assert report["mean_score"] == 100
    assert report["acceptance"] == "baseline_scored"


def test_invalid_review_and_missing_answer_fail_closed():
    case = {"question": "Q", "review": {name: {"score": maximum, "reason": "checked"}
                                       for name, maximum in WEIGHTS.items()}}
    with pytest.raises(ValueError, match="actual answer"):
        score_case(case)
    case["actual_answer"] = "answer"
    case["review"]["intent_match"]["score"] = 21
    with pytest.raises(ValueError, match="invalid intent_match"):
        score_case(case)
