"""Stage 17.1 scoring is fail-closed and requires captured answers."""
import pytest
import hashlib
from scripts.stage17_answer_baseline import WEIGHTS, score_case, score_corpus, capture_answer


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
    case["generation"] = "generation-sha"
    case["source_commit"] = "source-sha"
    case["actual_answer_sha256"] = hashlib.sha256(case["actual_answer"].encode()).hexdigest()
    case["critical_unsupported_claims"] = 0
    case["actual_answer_origin"] = "native_user_visible"
    report = score_corpus([case])
    assert report["mean_score"] == 100
    assert report["acceptance"] == "baseline_scored"


def test_invalid_review_and_missing_answer_fail_closed():
    case = {"question": "Q", "review": {name: {"score": maximum, "reason": "checked"}
                                       for name, maximum in WEIGHTS.items()}}
    with pytest.raises(ValueError, match="actual answer"):
        score_case(case)
    case["actual_answer"] = "answer"
    case["generation"] = "generation-sha"
    case["source_commit"] = "source-sha"
    case["actual_answer_sha256"] = hashlib.sha256(b"answer").hexdigest()
    case["critical_unsupported_claims"] = 0
    case["review"]["intent_match"]["score"] = 21
    with pytest.raises(ValueError, match="invalid intent_match"):
        score_case(case)


def test_scored_baseline_requires_pinned_answer_digest():
    case = {"question": "Apa fungsi Codeunit 80?", "generation": "generation-sha",
            "source_commit": "source-sha", "actual_answer": "A",
            "review": {name: {"score": maximum, "reason": "reviewed"}
                       for name, maximum in WEIGHTS.items()}}
    with pytest.raises(ValueError, match="SHA256"):
        score_case(case)
    case["actual_answer_sha256"] = hashlib.sha256(b"A").hexdigest()
    case["critical_unsupported_claims"] = 0
    assert score_case(case)["status"] == "scored"
    case["actual_answer"] = "B"
    with pytest.raises(ValueError, match="SHA256"):
        score_case(case)


def test_critical_unsupported_claims_prevent_quality_acceptance():
    case = {"question": "Q", "generation": "g", "source_commit": "s",
            "actual_answer": "answer",
            "actual_answer_sha256": hashlib.sha256(b"answer").hexdigest(),
            "review": {name: {"score": maximum, "reason": "verified against source"}
                       for name, maximum in WEIGHTS.items()}}
    with pytest.raises(ValueError, match="critical unsupported claims"):
        score_case(case)
    case["critical_unsupported_claims"] = 1
    report = score_corpus([case])
    assert report["mean_score"] == 100
    assert report["quality_target_met"] is False
    case["critical_unsupported_claims"] = 0
    case["actual_answer_origin"] = "native_user_visible"
    assert score_corpus([case])["quality_target_met"] is True


def test_capture_actual_answer_preserves_digest_and_never_auto_scores():
    case = {"question": "Q", "generation": "g", "source_commit": "s",
            "actual_answer": None, "review": {}}
    captured = capture_answer(case, "A source-backed answer", origin="native_user_visible")
    assert captured["actual_answer_sha256"] == hashlib.sha256(b"A source-backed answer").hexdigest()
    assert captured["actual_answer_origin"] == "native_user_visible"
    assert score_case(captured)["status"] == "unscored"
    with pytest.raises(ValueError, match="overwrite"):
        capture_answer(captured, "replacement", origin="native_user_visible")
    with pytest.raises(ValueError, match="origin"):
        capture_answer(case, "answer", origin="unknown")


def test_evaluation_generated_answer_cannot_pass_native_acceptance():
    case = {"question": "Q", "generation": "g", "source_commit": "s",
            "actual_answer": "A", "actual_answer_sha256": hashlib.sha256(b"A").hexdigest(),
            "actual_answer_origin": "evaluation_generated", "critical_unsupported_claims": 0,
            "review": {name: {"score": maximum, "reason": "checked"}
                       for name, maximum in WEIGHTS.items()}}
    report = score_corpus([case])
    assert report["scored_count"] == 1
    assert report["quality_target_met"] is False


def test_mixed_or_evaluation_corpus_never_claims_native_baseline_scored():
    case = {"question": "Q", "generation": "g", "source_commit": "s",
            "actual_answer": "A", "actual_answer_sha256": hashlib.sha256(b"A").hexdigest(),
            "actual_answer_origin": "evaluation_generated", "critical_unsupported_claims": 0,
            "review": {name: {"score": maximum, "reason": "checked"}
                       for name, maximum in WEIGHTS.items()}}
    result = score_corpus([case])
    assert result["acceptance"] == "evaluation_only"
    assert result["quality_target_met"] is False
    case["actual_answer_origin"] = "native_user_visible"
    assert score_corpus([case])["acceptance"] == "baseline_scored"


def test_committed_stage17_corpus_is_reproducible_and_not_native_accepted():
    import json
    from pathlib import Path
    corpus = json.loads((Path(__file__).resolve().parents[1] /
                         "reports/stage17/answer_baseline_corpus.json").read_text(encoding="utf-8"))
    report = score_corpus(corpus)
    assert len(corpus) == 4
    assert report["scored_count"] == 1
    assert report["unscored_count"] == 3
    assert report["mean_score"] == 89
    assert report["acceptance"] == "incomplete"
    assert report["quality_target_met"] is False
    assert report["cases"][1]["actual_answer_origin"] == "evaluation_generated"


def test_native_answer_corpus_digest_and_capture_provenance():
    import json
    from pathlib import Path
    path = Path(__file__).resolve().parents[1] / "reports/stage17/native_answer_corpus.json"
    cases = json.loads(path.read_text(encoding="utf-8"))
    assert len(cases) == 4
    assert len({case["question"] for case in cases}) == 4
    for case in cases:
        assert case["actual_answer_origin"] == "native_user_visible"
        assert case["actual_answer"]
        assert hashlib.sha256(case["actual_answer"].encode("utf-8")).hexdigest() == case["actual_answer_sha256"]
        assert case["capture_provenance"]["query"] == case["question"]
        assert case["review_status"] == "pending_independent_review"
    report = score_corpus(cases)
    assert report["scored_count"] == 0
    assert report["unscored_count"] == 4
    assert report["quality_target_met"] is False


def test_sales_order_report_marks_commented_partial_tax_invoice_guard_inactive():
    from pathlib import Path
    report = (Path(__file__).resolve().parents[1] / "reports/datascrip/business_process/sales_order_stage1_evidence.md").read_text(encoding="utf-8")
    assert "codeunit/Codeunit80.txt:107-112" in report
    assert "commented out inside C/AL" in report
    assert "Inactive code; no enforced" in report
    assert "Requires `Completely Shipped = TRUE`" not in report


def test_latest_generation_answer_transcript_sha256_and_review_fail_closed():
    import json
    import hashlib
    from pathlib import Path
    corpus_path = Path(__file__).resolve().parents[1] / "reports/stage17/native_answer_corpus_generation_176d4139.json"
    cases = json.loads(corpus_path.read_text(encoding="utf-8"))
    assert len(cases) == 4
    assert len({case["question"] for case in cases}) == 4
    assert len({case["generation"] for case in cases}) == 1
    assert len({case["source_commit"] for case in cases}) == 1
    for case in cases:
        assert hashlib.sha256(case["actual_answer"].encode("utf-8")).hexdigest() == case["actual_answer_sha256"]
        assert case["actual_answer_origin"] == "native_user_visible"
        assert case["review_status"] == "pending_independent_review"
    scored = score_corpus(cases)
    assert scored["acceptance"] == "incomplete"
    assert scored["unscored_count"] == 4
    assert scored["quality_target_met"] is False


def test_corrected_sales_order_answer_excludes_inactive_partial_invoice_validation():
    from pathlib import Path
    corrected = Path("reports/stage17/STAGE17_1_CORRECTED_SALES_ORDER_ANSWER.md").read_text(encoding="utf-8")
    assert 'Codeunit82.txt:74-82' in corrected
    assert 'Codeunit80.txt:100-105' in corrected
    assert 'Codeunit80.txt:109-111' in corrected
    assert 'bukan validasi aktif' in corrected
    assert 'runtime' in corrected
