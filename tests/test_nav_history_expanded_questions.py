"""Development question inventory completeness; NOT a holdout or AI accuracy test."""
import json
from pathlib import Path

from scripts.nav_history.build_expanded_matrix import CASES, DOMAINS
from src.nav_history.evidence_sufficiency import assess_historical_evidence

QUESTIONS = Path(__file__).parent / "fixtures/nav_history_expanded_questions.json"


def inventory():
    content = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    return content, content["questions"]


def test_all_40_matrix_capabilities_and_8_unsupported_questions_are_present():
    content, rows = inventory()
    assert len(rows) == 48
    actual = {x["case_key"] for x in rows if x["source_scope"] == "synthetic_history"}
    expected = {scenario.key for scenario in CASES}
    assert actual == expected
    unsupported = [q for q in rows if q["source_scope"] == "unanswerable_or_unverified"]
    assert len(unsupported) == 8
    assert all(q["reasoning_mode"] == "abstention" for q in unsupported)
    assert not content["model_answers"]
    assert not content["independent_reviewer_verdicts"]
    assert "not_independent" in content["purpose"]


def test_identifiers_and_languages_allow_bilingual_answer_evaluation():
    _, rows = inventory()
    assert len({x["question_id"] for x in rows}) == len(rows)
    assert len({x["question"] for x in rows}) == len(rows)
    assert {x["language"] for x in rows} == {"en", "id"}
    assert all(q["cohort"] == "development" for q in rows)
    assert set(DOMAINS) == {
        "Sales", "Purchase", "Inventory", "Warehouse",
        "Transfer", "Finance", "Manufacturing", "Custom",
    }


def test_unverified_source_cannot_be_promoted_by_question_expectations():
    _, rows = inventory()
    for item in rows:
        query = {
            "status": "success",
            "source_hits": [],
            "results": [],
            "truncated": False,
            "source_discovery": {"candidate_scope": "no_searchable_terms"},
        }
        verdict = assess_historical_evidence(query)
        assert verdict["status"] == "UNKNOWN"
        assert not verdict["sufficient_for_business_outcome"]
        assert verdict["recovery_needed"]
        assert item["expected_runtime_conclusion"] == "unknown"
