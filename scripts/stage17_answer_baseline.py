"""Stage 17.1 reproducible answer-quality baseline, never infer semantic proof from ready."""
from __future__ import annotations

import argparse
import json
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
    if complete and not isinstance(case.get("actual_answer"), str):
        raise ValueError("cannot score without captured actual answer")
    return {"question": case.get("question"), "generation": case.get("generation"),
            "source_commit": case.get("source_commit"), "dimensions": dimensions,
            "total": sum(item["score"] for item in dimensions.values()) if complete else None,
            "status": "scored" if complete else "unscored",
            "tool_status": case.get("tool_status"),
            "answer_gate": case.get("answer_gate"),
            "actual_answer_captured": bool(case.get("actual_answer"))}


def score_corpus(cases: list[dict]) -> dict:
    if not cases:
        raise ValueError("baseline corpus must not be empty")
    results = [score_case(case) for case in cases]
    totals = [item["total"] for item in results if item["total"] is not None]
    return {"rubric": WEIGHTS, "cases": results, "scored_count": len(totals),
            "unscored_count": len(results) - len(totals),
            "mean_score": round(sum(totals) / len(totals), 2) if totals else None,
            "acceptance": "baseline_scored" if len(totals) == len(results) else "incomplete",
            "note": "This is answer-quality scoring, not semantic or runtime verification."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("corpus", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    cases = json.loads(args.corpus.read_text(encoding="utf-8"))
    report = score_corpus(cases)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"scored={report['scored_count']} unscored={report['unscored_count']} mean={report['mean_score']}")


if __name__ == "__main__":
    main()
