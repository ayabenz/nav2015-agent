"""Focused hermetic tests of the NAV holdout's blind-seal trust boundary."""
from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path

import pytest

from scripts.workflows.run_aq_holdout_evaluation import (
    verify_sealed_blind_gold, verify_independent_review_receipt,
    acceptance_cohort, verify_review_seal, verify_not_spent_questions,
)


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args],
                                   stderr=subprocess.DEVNULL).decode().strip()


def setup_repo(tmp_path: Path) -> tuple[Path, str, str]:
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q")
    git(root, "config", "user.email", "test@example.invalid")
    git(root, "config", "user.name", "Holdout Test")
    (root / "engine.py").write_text("print('engine')\n")
    git(root, "add", ".")
    git(root, "commit", "-qm", "engine baseline")
    engine = git(root, "rev-parse", "HEAD")
    (root / "gold.jsonl").write_text('{"case_id":"1","gold":"A"}\n')
    git(root, "add", ".")
    git(root, "commit", "-qm", "blind gold")
    seal = git(root, "rev-parse", "HEAD")
    (root / "observed.jsonl").write_text('{"case_id":"1","answer":"B"}\n')
    git(root, "add", ".")
    git(root, "commit", "-qm", "answers")
    return root, engine, seal


def audit(root: Path, engine: str, seal: str) -> dict:
    return verify_sealed_blind_gold(
        root, seal_commit=seal, gold_relative_path="gold.jsonl",
        observed_relative_path="observed.jsonl", engine_commit=engine)


def test_sealed_gold_precedes_answers_and_is_unchanged(tmp_path):
    root, engine, seal = setup_repo(tmp_path)
    result = audit(root, engine, seal)
    assert result["observations_absent_at_seal"]
    assert result["gold_unchanged_since_seal"]


def test_rewriting_gold_after_seeing_answers_invalidates_holdout(tmp_path):
    root, engine, seal = setup_repo(tmp_path)
    (root / "gold.jsonl").write_text('{"case_id":"1","gold":"B"}\n')
    with pytest.raises(ValueError, match="changed after"):
        audit(root, engine, seal)


def test_gold_cannot_be_sealed_after_answers(tmp_path):
    root, engine, _ = setup_repo(tmp_path)
    after_answers = git(root, "rev-parse", "HEAD")
    with pytest.raises(ValueError, match="already existed"):
        audit(root, engine, after_answers)


def test_review_receipt_and_answer_hash_cannot_be_mutated(tmp_path):
    reviews = tmp_path / "reviews.jsonl"
    receipt = tmp_path / "reviews.sha256"
    reviews.write_text('{"case_id":"1","observation_sha256":"unchanged"}\n')
    receipt.write_text(hashlib.sha256(reviews.read_bytes()).hexdigest() + "\n")
    assert verify_independent_review_receipt(reviews, receipt) == receipt.read_text().strip()
    reviews.write_text('{"case_id":"1","observation_sha256":"rewritten"}\n')
    with pytest.raises(ValueError, match="does not match"):
        verify_independent_review_receipt(reviews, receipt)


def test_missing_review_or_receipt_fails_closed(tmp_path):
    with pytest.raises(ValueError, match="required"):
        verify_independent_review_receipt(tmp_path / "missing.jsonl",
                                          tmp_path / "missing.sha256")

def test_untouched_cohort_requires_explicit_safe_identity(tmp_path):
    assert acceptance_cohort(tmp_path, "20261230-fresh-independent").name == "20261230-fresh-independent"
    for name in ("20261229", "../previous", "20261230-../../escape", "older-test", ""):
        with pytest.raises(ValueError, match="Explicit"):
            acceptance_cohort(tmp_path, name)


def review_repo(tmp_path):
    root, engine, gold_seal = setup_repo(tmp_path)
    answer_seal = git(root, "rev-parse", "HEAD")
    reviews = root / "reviews.jsonl"
    reviews.write_text('{"case_id":"1","observation_sha256":"verified"}\n')
    (root / "reviews.sha256").write_text(
        hashlib.sha256(reviews.read_bytes()).hexdigest() + "\n")
    git(root, "add", ".")
    git(root, "commit", "-qm", "independent review seal")
    review_commit = git(root, "rev-parse", "HEAD")
    return root, gold_seal, answer_seal, review_commit


def review_audit(root, gold, answer, review):
    return verify_review_seal(
        root, gold_commit=gold, answer_commit=answer,
        review_commit=review, observed_path="observed.jsonl",
        reviews_path="reviews.jsonl", digest_path="reviews.sha256")


def test_sealed_independent_reviews_are_after_unchanged_answers(tmp_path):
    root, gold, answers, review = review_repo(tmp_path)
    result = review_audit(root, gold, answers, review)
    assert result["observations_unchanged"]
    assert result["reviews_unchanged"]


def test_mutated_answers_and_reviews_are_never_scored(tmp_path):
    root, gold, answers, review = review_repo(tmp_path)
    (root / "observed.jsonl").write_text('{"case_id":"1","answer":"changed"}\n')
    with pytest.raises(ValueError, match="Observations"):
        review_audit(root, gold, answers, review)
    git(root, "checkout", "--", "observed.jsonl")
    (root / "reviews.jsonl").write_text('{"case_id":"1","observation_sha256":"changed"}\n')
    with pytest.raises(ValueError, match="modified"):
        review_audit(root, gold, answers, review)


def test_review_seal_must_follow_answers_and_not_preexist(tmp_path):
    root, gold, answers, review = review_repo(tmp_path)
    with pytest.raises(ValueError, match="commit order"):
        review_audit(root, gold, review, answers)
    with pytest.raises(ValueError, match="commit order"):
        review_audit(root, answers, gold, review)


def test_review_digest_cannot_be_rewritten_after_seal(tmp_path):
    root, gold, answers, review = review_repo(tmp_path)
    (root / "reviews.sha256").write_text("0" * 64 + "\n")
    with pytest.raises(ValueError, match="modified"):
        review_audit(root, gold, answers, review)

def test_fresh_holdout_rejects_earlier_question_with_unicode_punctuation(tmp_path):
    folder = tmp_path / "reports/datascrip/aq/holdout"
    folder.mkdir(parents=True)
    (folder / "previous-diagnostics.jsonl").write_text(
        '{"question":"WHEN does a source value change?"}' + chr(10),
        encoding="utf-8")
    with pytest.raises(ValueError, match="already spent"):
        verify_not_spent_questions(
            tmp_path, [{"case_id":"new-1",
                        "question":"When does a source value change"}])
    outcome = verify_not_spent_questions(
        tmp_path, [{"case_id":"new-2",
                    "question":"Which independent branch prevents posting?"}])
    assert outcome["reused_historical_questions"] == 0
    assert outcome["spent_questions_count"] == 1


def test_fresh_holdout_requires_historical_registry(tmp_path):
    with pytest.raises(ValueError, match="unavailable"):
        verify_not_spent_questions(
            tmp_path, [{"case_id":"new", "question":"New unseen source case?"}])
