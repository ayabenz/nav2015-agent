"""P0/P4: original Datascrip unseen question bank cannot score without independent gold.

No question-to-object/procedure mapping is allowed in MCP. This test checks
only the frozen evaluation inventory and provenance gate, not business answers.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import pytest

from nav_ai.independent_explanation_evaluation import (
    evaluate_independent_explanations, gold_fingerprint)


BANK = Path("reports/datascrip/aq/REAL_NAV_UNSEEN_QUESTIONS_20261231.json")


def load():
    return json.loads(BANK.read_text(encoding="utf-8"))


def test_p0_40_original_nav_questions_are_unseen_independent_review_pending():
    bank = load()
    assert len(bank) == 40
    assert len({row["question_id"] for row in bank}) == 40
    assert set(Counter(x["domain"] for x in bank).values()) == {5}
    assert set(row["domain"] for row in bank) == {
        "Sales", "Purchase", "Inventory", "Warehouse", "Transfer",
        "Finance", "Manufacturing", "Custom",
    }
    for row in bank:
        assert row["question"] and len(row["question"]) >= 40
        assert row["independent_expected_answer_status"] == "NOT_YET_REVIEWED"
        assert not any(k in row for k in ("object_id", "procedure", "gold_answer"))
    assert BANK.stat().st_size < 20_000


def test_p4_cannot_score_unreviewed_original_source_question_bank():
    raw = load()
    # Importantly these questions cannot become an accepted holdout merely
    # because they exist and have a digest. Independent expected answers are
    # absent and the scorer must reject them instead of awarding zero/one.
    with pytest.raises(ValueError):
        evaluate_independent_explanations(
            raw, [], gold_digest=gold_fingerprint(raw),
            candidate_commit="a" * 40, cohort="untouched_holdout")


@pytest.mark.parametrize("invalid_kind,verdict", [
    ("variable_origin", "appropriate_abstention"),
    ("abstention", "correct"),
])
def test_p4_independent_verdict_type_must_match_source_obligation(
    invalid_kind, verdict,
):
    gold = [{
        "question_id": "fresh", "expected_answer_independent": True,
        "source_reviewed_independently": True,
        "gold_generated_from_candidate": False,
        "obligations": [{"id": "fact", "kind": invalid_kind}],
    }]
    reviews = [{
        "question_id": "fresh", "obligation_id": "fact",
        "verdict": verdict, "independent_reviewer": True,
        "candidate_created_review": False,
    }]
    with pytest.raises(ValueError):
        evaluate_independent_explanations(
            gold, reviews, gold_digest=gold_fingerprint(gold),
            candidate_commit="b" * 40, cohort="untouched_holdout",
            min_questions=1)


def test_p4_abstention_review_remains_valid_as_appropriate_abstention():
    gold = [{
        "question_id": "unknown", "expected_answer_independent": True,
        "source_reviewed_independently": True,
        "gold_generated_from_candidate": False,
        "obligations": [{"id": "no_source", "kind": "abstention"}],
    }]
    reviews = [{
        "question_id": "unknown", "obligation_id": "no_source",
        "verdict": "appropriate_abstention", "independent_reviewer": True,
        "candidate_created_review": False,
    }]
    result = evaluate_independent_explanations(
        gold, reviews, gold_digest=gold_fingerprint(gold),
        candidate_commit="b" * 40, cohort="untouched_holdout",
        min_questions=1)
    assert result["abstention_accuracy"] == 1
    assert result["untouched_acceptance_eligible"] is False
    assert result["answer_quality_accepted"] is False
