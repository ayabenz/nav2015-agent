"""Independent semantic answer gate for NAV historical source questions.

This verifier never generates expected answers, reviews its own output, or
converts a green MCP transport test into answer-quality acceptance. Inputs are
sealed third-party reviewed question obligations, actual answer transcripts,
and separately authored reviewer verdicts. No paid AI provider dependency.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import re

from nav_ai.independent_explanation_evaluation import (
    evaluate_independent_explanations, gold_fingerprint,
)

_SHA = re.compile(r"^[0-9a-f]{64}$")
_GIT = re.compile(r"^[0-9a-f]{40}$")
_MIN_QUESTIONS = 40
_MIN_CORRECT_RATE = 0.90
_MIN_ABSTENTION_ACCURACY = 0.90


def _stable_hash(items: list[dict]) -> str:
    return hashlib.sha256(
        json.dumps(items, sort_keys=True, separators=(",", ":"),
                   ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def evaluate_historical_answers(
    gold: list[dict], model_answers: list[dict],
    reviews: list[dict], *, expected_gold_sha256: str,
    candidate_commit: str, cohort: str = "untouched_holdout",
    review_attestation_hmac: str = "",
) -> dict:
    """Only independent, real model answers can ever qualify for acceptance."""
    if not isinstance(gold, list) or not isinstance(model_answers, list):
        raise ValueError("Gold and actual AI answer transcripts must be lists")
    if not isinstance(reviews, list):
        raise ValueError("External reviewer judgments required")
    if (not isinstance(expected_gold_sha256, str)
            or not _SHA.fullmatch(expected_gold_sha256)
            or gold_fingerprint(gold) != expected_gold_sha256):
        raise ValueError("Sealed independent gold inventory mismatch")
    if not isinstance(candidate_commit, str) or not _GIT.fullmatch(candidate_commit):
        raise ValueError("Exact candidate source commit required")
    question_ids = {row["question_id"] for row in gold
                    if isinstance(row, dict) and "question_id" in row}
    if len(gold) < _MIN_QUESTIONS or len(question_ids) != len(gold):
        return {"status": "NOT_ACCEPTED", "reason": "independent_question_coverage_below_40",
                "question_count": len(gold)}
    if cohort != "untouched_holdout":
        return {"status": "NOT_ACCEPTED", "reason": "evaluation_cohort_contaminated",
                "question_count": len(gold)}
    received = {}
    for answer in model_answers:
        if not isinstance(answer, dict):
            raise ValueError("Invalid AI answer transcript")
        ident = answer.get("question_id")
        if ident not in question_ids or ident in received:
            raise ValueError("Duplicate or unknown AI answer question")
        if (not isinstance(answer.get("answer"), str)
                or not answer["answer"].strip()
                or answer.get("generated_by_model") is not True
                or answer.get("gold_used_as_model_input") is not False
                or answer.get("candidate_commit") != candidate_commit):
            raise ValueError("No independently produced AI answer at pinned candidate")
        citations = answer.get("evidence_refs")
        if not isinstance(citations, list):
            raise ValueError("AI answer must declare evidence references (possibly empty)")
        for item in citations:
            if (not isinstance(item, dict)
                    or item.get("source_sha256") is not None
                    and (not isinstance(item["source_sha256"], str)
                         or not _SHA.fullmatch(item["source_sha256"]))):
                raise ValueError("Invalid evidence provenance")
        received[ident] = answer
    if set(received) != question_ids:
        return {"status": "NOT_ACCEPTED",
                "reason": "missing_actual_ai_answer_transcripts",
                "answered": len(received), "required": len(question_ids)}
    metrics = evaluate_independent_explanations(
        gold, reviews,
        gold_digest=expected_gold_sha256,
        candidate_commit=candidate_commit,
        cohort=cohort, min_questions=_MIN_QUESTIONS,
    )
    eligible = (
        metrics["untouched_acceptance_eligible"]
        and metrics["fully_correct_question_rate"] >= _MIN_CORRECT_RATE
        and metrics["unsupported_claim_count"] == 0
        and metrics["missing_obligation_count"] == 0
        and (metrics["abstention_accuracy"] is None
             or metrics["abstention_accuracy"] >= _MIN_ABSTENTION_ACCURACY)
    )
    # Even an independently reviewed answer score does not prove the model
    # saw correct real source. A separate source-backed original-version
    # attestation, generated outside the model/reviewer, is mandatory.
    independently_source_attested = all(
        a.get("original_source_independent_attestation") is True
        and a.get("attestation_generated_by_candidate") is False
        and len(a.get("evidence_refs", [])) > 0
        for a in received.values()
    )
    independent_key = os.environ.get("NAV_HISTORY_QA_REVIEW_ATTESTATION_KEY", "")
    review_receipt = {
        "gold_sha256": expected_gold_sha256,
        "candidate_commit": candidate_commit,
        "model_answers_sha256": _stable_hash(model_answers),
        "independent_reviews_sha256": _stable_hash(reviews),
        "original_source_attested": independently_source_attested,
    }
    expected_tag = hmac.new(
        independent_key.encode("utf-8"),
        json.dumps(review_receipt, sort_keys=True, separators=(",", ":")).encode("utf-8"),
        hashlib.sha256,
    ).hexdigest() if len(independent_key) >= 32 else ""
    external_attestation_valid = bool(
        expected_tag and isinstance(review_attestation_hmac, str)
        and hmac.compare_digest(expected_tag, review_attestation_hmac)
    )
    status = ("ACCEPTED" if eligible and independently_source_attested
              and external_attestation_valid else "NOT_ACCEPTED")
    return {
        "status": status,
        "reason": (
            "independent_question_answer_and_original_source_verified"
            if status == "ACCEPTED" else
            "semantic_accuracy_or_independent_source_attestation_incomplete"
        ),
        "actual_model_answer_count": len(received),
        "gold_sha256": expected_gold_sha256,
        "answer_transcript_sha256": _stable_hash(model_answers),
        "question_level_accuracy": metrics["fully_correct_question_rate"],
        "unsupported_claim_count": metrics["unsupported_claim_count"],
        "missing_obligation_count": metrics["missing_obligation_count"],
        "abstention_accuracy": metrics["abstention_accuracy"],
        "original_source_independently_attested": independently_source_attested,
        "external_review_attestation_verified": external_attestation_valid,
        "candidate_commit": candidate_commit,
    }



def evaluate_history_answers_with_original_source(
    history_database, gold: list[dict], model_answers: list[dict],
    reviews: list[dict], *, expected_gold_sha256: str,
    candidate_commit: str, review_attestation_hmac: str = "",
    cohort: str = "untouched_holdout",
) -> dict:
    """Acceptance combines a genuinely external answer review and BLOB audit.

    This API cannot create a reviewer receipt or AI answers. It rejects the
    absence of a real database, original snapshot lineage or real model traces.
    """
    from .independent_history_source_audit import audit_historical_model_sources

    result = evaluate_historical_answers(
        gold, model_answers, reviews,
        expected_gold_sha256=expected_gold_sha256,
        candidate_commit=candidate_commit, cohort=cohort,
        review_attestation_hmac=review_attestation_hmac,
    )
    if result.get("status") != "ACCEPTED":
        return {**result, "independent_original_source_audit": "NOT_ACCEPTED"}
    try:
        source = audit_historical_model_sources(
            history_database, gold, model_answers,
        )
    except (ValueError, OSError, TypeError, KeyError):
        return {**result, "status": "NOT_ACCEPTED",
                "reason": "original_source_audit_failed",
                "independent_original_source_audit": "NOT_ACCEPTED"}
    return {
        **result,
        "status": "ACCEPTED" if source["status"] == "verified" else "NOT_ACCEPTED",
        "reason": (result["reason"] if source["status"] == "verified"
                   else "independent_historical_source_citations_unverified"),
        "independent_original_source_audit": source["status"],
        "source_provenance_check_count": source["total_answer_count"],
        "source_provenance_verified_count": source["verified_answer_count"],
    }
