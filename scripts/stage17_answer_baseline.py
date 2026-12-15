"""Stage 17.1 reproducible answer-quality baseline, never infer semantic proof from ready."""
from __future__ import annotations

import argparse
import json
import hashlib
from pathlib import Path

WEIGHTS = {"intent_match": 20, "relevant_evidence": 25,
           "claim_level_provenance": 25, "completeness_uncertainty": 20,
           "response_usefulness": 10}


def score_case(case: dict) -> dict:
    """Score an independently reviewed *actual answer* with explicit evidence.

    Scores are null when the human/LLM evaluator has not supplied a reasoned
    dimension assessment. Tool status/answer_gate.ready is NOT an answer score.
    """
    review = case.get("review", {})
    if not isinstance(review, dict):
        raise ValueError("review must be an object")
    dimensions = {}
    for key, maximum in WEIGHTS.items():
        entry = review.get(key)
        if not isinstance(entry, dict) or not isinstance(entry.get("reason"), str) or not entry["reason"].strip():
            dimensions[key] = {"score": None, "max": maximum, "reason": "not_evaluated"}
            continue
        value = entry.get("score")
        if type(value) not in (int, float) or not 0 <= value <= maximum:
            raise ValueError(f"invalid {key} score")
        dimensions[key] = {"score": value, "max": maximum, "reason": entry["reason"]}
    complete = all(item["score"] is not None for item in dimensions.values())
    if complete and (not isinstance(case.get("actual_answer"), str) or not case["actual_answer"].strip()):
        raise ValueError("cannot score without captured actual answer")
    if complete and (not isinstance(case.get("question"), str) or not case["question"].strip()):
        raise ValueError("cannot score without question")
    if complete and (not isinstance(case.get("generation"), str) or not case["generation"].strip()):
        raise ValueError("cannot score without pinned generation")
    if complete and (not isinstance(case.get("source_commit"), str) or not case["source_commit"].strip()):
        raise ValueError("cannot score without pinned source commit")
    answer_digest = (hashlib.sha256(case["actual_answer"].encode("utf-8")).hexdigest()
                     if isinstance(case.get("actual_answer"), str) and case["actual_answer"].strip() else None)
    if complete and case.get("actual_answer_sha256") != answer_digest:
        raise ValueError("cannot score without matching actual answer SHA256")
    if complete and case.get("critical_unsupported_claims") is None:
        raise ValueError("cannot score without explicit critical unsupported claims review")
    if complete and (type(case["critical_unsupported_claims"]) is not int
                     or case["critical_unsupported_claims"] < 0):
        raise ValueError("invalid critical unsupported claims count")
    return {"question": case.get("question"), "generation": case.get("generation"),
            "source_commit": case.get("source_commit"), "dimensions": dimensions,
            "total": sum(item["score"] for item in dimensions.values()) if complete else None,
            "status": "scored" if complete else "unscored",
            "tool_status": case.get("tool_status"),
            "answer_gate": case.get("answer_gate"),
            "actual_answer_captured": bool(case.get("actual_answer")),
            "actual_answer_sha256": answer_digest,
            "critical_unsupported_claims": case.get("critical_unsupported_claims"),
            "actual_answer_origin": case.get("actual_answer_origin")}


def score_corpus(cases: list[dict]) -> dict:
    if not cases:
        raise ValueError("baseline corpus must not be empty")
    results = [score_case(case) for case in cases]
    totals = [item["total"] for item in results if item["total"] is not None]
    critical = [item["critical_unsupported_claims"] for item in results
                if item["status"] == "scored"]
    native = all(item["actual_answer_origin"] == "native_user_visible" for item in results)
    complete = len(totals) == len(results)
    return {"rubric": WEIGHTS, "cases": results, "scored_count": len(totals),
            "unscored_count": len(results) - len(totals),
            "mean_score": round(sum(totals) / len(totals), 2) if totals else None,
            "acceptance": ("incomplete" if not complete else
                           "baseline_scored" if native else "evaluation_only"),
            "quality_target_met": (native and complete
                                   and sum(totals) / len(totals) >= 90
                                   and all(count == 0 for count in critical)),
            "note": "Evaluation-generated examples are scored for diagnostics only; native user-visible answers are required for quality acceptance. This is not semantic or runtime verification."}


def capture_answer(case: dict, answer: str, *, origin: str) -> dict:
    """Attach a captured final answer without inventing reviewer scores.

    Origin distinguishes a native user-visible answer from a synthetic example.
    The scorer must never treat either as an independent review.
    """
    if origin not in ("native_user_visible", "evaluation_generated"):
        raise ValueError("unknown answer origin")
    if not isinstance(answer, str) or not answer.strip():
        raise ValueError("actual answer must be nonempty")
    if case.get("actual_answer") is not None:
        raise ValueError("refusing to overwrite previously captured answer")
    return {**case, "actual_answer": answer,
            "actual_answer_origin": origin,
            "actual_answer_sha256": hashlib.sha256(answer.encode("utf-8")).hexdigest(),
            "review_status": "pending_independent_review"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("corpus", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--capture-answer", type=Path,
                        help="UTF-8 file containing the actual user-visible answer")
    parser.add_argument("--question", help="Exact corpus question to attach answer to")
    parser.add_argument("--answer-origin", choices=("native_user_visible", "evaluation_generated"))
    args = parser.parse_args()
    cases = json.loads(args.corpus.read_text(encoding="utf-8"))
    if args.capture_answer:
        if not args.question or not args.answer_origin:
            parser.error("--capture-answer requires --question and --answer-origin")
        matches = [i for i, case in enumerate(cases) if case.get("question") == args.question]
        if len(matches) != 1:
            parser.error("question must match exactly one corpus case")
        cases[matches[0]] = capture_answer(
            cases[matches[0]], args.capture_answer.read_text(encoding="utf-8"),
            origin=args.answer_origin)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(cases, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("Captured answer with digest; independent review remains pending")
        return
    report = score_corpus(cases)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"scored={report['scored_count']} unscored={report['unscored_count']} mean={report['mean_score']}")


if __name__ == "__main__":
    main()
