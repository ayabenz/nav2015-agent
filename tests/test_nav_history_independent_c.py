"""Stage C original-source evidence audit and independent answer refusal tests.

These tests are NOT actual AI semantic accuracy evaluations.
"""
import hashlib
import io
import sqlite3
import zipfile

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.independent_history_source_audit import audit_historical_model_sources
from src.nav_history.independent_history_qa import evaluate_history_answers_with_original_source
from nav_ai.independent_explanation_evaluation import gold_fingerprint


FIRST = "a"*40
SECOND = "b"*40


def _source(expr):
    return ("OBJECT Codeunit 1934 Generic\n{\n"
            "  OBJECT-PROPERTIES\n  {\n   Date=01/01/27;\n  }\n"
            "  CODE\n  {\n"
            " PROCEDURE Run();\n BEGIN\n"
            f"  Qty := {expr};\n END;\n  }}\n}}\n")


def _zip(source):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as f:
        f.writestr("Codeunit1934.txt", source)
    return data.getvalue()


def _fixture(tmp_path):
    path = tmp_path / "history.sqlite"
    old, new = _source("Header.Qty"), _source("Line.Qty")
    with sqlite3.connect(path) as db:
        init_db(db)
        ingest_snapshot(db, FIRST, None, "git-a", _zip(old),
                        "2027-01-01", "test", "old")
        ingest_snapshot(db, SECOND, FIRST, "git-b", _zip(new),
                        "2027-01-02", "test", "new")
    gold = [{"question_id": "q1", "before_commit": FIRST, "after_commit": SECOND}]
    answer = {
        "question_id": "q1", "original_source_independent_attestation": True,
        "evidence_refs": [
            {"snapshot_commit": FIRST, "object_key": "Codeunit1934",
             "source_sha256": hashlib.sha256(old.encode()).hexdigest()},
            {"snapshot_commit": SECOND, "object_key": "Codeunit1934",
             "source_sha256": hashlib.sha256(new.encode()).hexdigest()},
        ],
    }
    return path, gold, answer


def test_actual_source_bytes_and_both_snapshots_verified(tmp_path):
    path, gold, answer = _fixture(tmp_path)
    report = audit_historical_model_sources(path, gold, [answer])
    assert report["status"] == "verified"
    assert report["verified_answer_count"] == 1
    assert report["checks"][0]["source_snapshot_count"] == 2


def test_wrong_source_sha_and_snapshot_is_rejected(tmp_path):
    path, gold, answer = _fixture(tmp_path)
    answer["evidence_refs"][1]["source_sha256"] = "0"*64
    report = audit_historical_model_sources(path, gold, [answer])
    assert report["status"] == "NOT_ACCEPTED"
    assert "source_version_not_in_cited_snapshot" in report["checks"][0]["errors"]


def test_missing_prior_snapshot_cannot_back_explanation(tmp_path):
    path, gold, answer = _fixture(tmp_path)
    answer["evidence_refs"].pop(0)
    report = audit_historical_model_sources(path, gold, [answer])
    assert report["status"] == "NOT_ACCEPTED"
    assert "missing_before_or_after_snapshot_source" in report["checks"][0]["errors"]


def test_missing_question_lineage_cannot_be_self_attested(tmp_path):
    path, gold, answer = _fixture(tmp_path)
    del gold[0]["before_commit"]
    del gold[0]["after_commit"]
    report = audit_historical_model_sources(path, gold, [answer])
    assert "unsealed_comparison_snapshots" in report["checks"][0]["errors"]


def test_no_actual_model_answers_and_review_cannot_pass_even_with_real_sqlite(tmp_path):
    path, _, _ = _fixture(tmp_path)
    gold = [{"question_id": f"q{i}", "before_commit": FIRST,
             "after_commit": SECOND} for i in range(40)]
    result = evaluate_history_answers_with_original_source(
        path, gold, [], [],
        expected_gold_sha256=gold_fingerprint(gold),
        candidate_commit="c"*40,
    )
    assert result["status"] == "NOT_ACCEPTED"
    assert result["independent_original_source_audit"] == "NOT_ACCEPTED"


def test_unreviewed_correct_snapshot_citations_cannot_pass(tmp_path):
    path, gold, answer = _fixture(tmp_path)
    answer.update({"answer": "a changed expression",
                   "generated_by_model": True,
                   "gold_used_as_model_input": False,
                   "candidate_commit": "c"*40})
    result = evaluate_history_answers_with_original_source(
        path, gold, [answer], [],
        expected_gold_sha256=gold_fingerprint(gold),
        candidate_commit="c"*40,
    )
    assert result["status"] == "NOT_ACCEPTED"
