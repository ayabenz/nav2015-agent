"""Independent Answer Quality evaluation: never score citations as truth.

Input cases and observed results are separate JSONL files keyed by case_id.
Gold cases must be authored independently from the engine's returned output.
No reference answers, identifiers or business logic are baked into this scorer.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

SPLITS = ("development", "regression", "holdout")
REQUIRED = {"case_id", "question", "split", "expected_intents",
            "expected_claims", "expected_abstain"}


def _load_jsonl(path: str) -> list[dict]:
    rows = []
    for lineno, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"{path}:{lineno}: object required")
            rows.append(value)
    return rows


def _norm(text: str) -> str:
    return " ".join(re.findall(r"\w+", text.casefold(), re.UNICODE))


def validate_cases(cases: list[dict]) -> str:
    """Fail closed on duplicate/leaked questions and incomplete independent gold."""
    ids, questions = set(), {}
    for case in cases:
        missing = REQUIRED - case.keys()
        if missing:
            raise ValueError(f"incomplete gold case: {sorted(missing)}")
        if case["split"] not in SPLITS:
            raise ValueError("unknown split")
        ident = case["case_id"]
        if not isinstance(ident, str) or not ident or ident in ids:
            raise ValueError("duplicate or invalid case_id")
        ids.add(ident)
        key = _norm(case["question"])
        if not key or key in questions:
            raise ValueError("duplicate question across evaluation splits")
        questions[key] = case["split"]
        if not isinstance(case["expected_claims"], list) or not isinstance(case["expected_intents"], list):
            raise ValueError("gold claims and intents must be arrays")
        if type(case["expected_abstain"]) is not bool:
            raise ValueError("expected_abstain must be bool")
    encoded = json.dumps(sorted(cases, key=lambda v: v["case_id"]), sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def evaluate(cases: list[dict], observations: list[dict], *, split: str,
             source_sha: str, gold_sha256: str | None = None) -> dict:
    actual_gold_hash = validate_cases(cases)
    if split not in SPLITS:
        raise ValueError("unknown split")
    if not source_sha.strip():
        raise ValueError("source commit required to prevent unversioned scores")
    if split == "holdout" and actual_gold_hash != gold_sha256:
        raise ValueError("holdout requires precommitted, exact gold digest")
    selected = [case for case in cases if case["split"] == split]
    observed = {}
    for row in observations:
        ident = row.get("case_id")
        if ident in observed:
            raise ValueError("duplicate observed case")
        observed[ident] = row
    if not selected:
        raise ValueError("empty evaluation split")
    details = []
    for case in selected:
        result = observed.get(case["case_id"])
        if result is None:
            details.append({"case_id": case["case_id"], "status": "missing_execution",
                            "intent_correct": False, "semantic_correct": False,
                            "abstention_correct": False, "unsupported_claims": 0})
            continue
        expected = set(case["expected_intents"])
        predicted = set(result.get("intents", []))
        # Claim IDs are independent gold fact identifiers. Only VERIFIED
        # claims count; output text similarity and citation count never do.
        verified = set(result.get("verified_claim_ids", []))
        expected_claims = set(case["expected_claims"])
        asserted = set(result.get("asserted_claim_ids", []))
        abstained = result.get("abstained") is True
        details.append({
            "case_id": case["case_id"],
            "status": "scored",
            "intent_correct": predicted == expected,
            "semantic_correct": verified == expected_claims and
                not (asserted - verified) and
                abstained == case["expected_abstain"],
            "abstention_correct": abstained == case["expected_abstain"],
            "unsupported_claims": len(asserted - verified),
        })
    n = len(details)
    return {
        "split": split, "source_sha": source_sha, "gold_sha256": actual_gold_hash,
        "case_count": n, "observed_count": sum(x["status"] == "scored" for x in details),
        "intent_accuracy": sum(x["intent_correct"] for x in details) / n,
        "semantic_accuracy": sum(x["semantic_correct"] for x in details) / n,
        "abstention_accuracy": sum(x["abstention_correct"] for x in details) / n,
        "unsupported_claim_count": sum(x["unsupported_claims"] for x in details),
        "accepted": all(x["semantic_correct"] for x in details),
        "details": details,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gold", required=True)
    parser.add_argument("--observed", required=True)
    parser.add_argument("--split", choices=SPLITS, required=True)
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--gold-sha256", default=None)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()
    report = evaluate(_load_jsonl(args.gold), _load_jsonl(args.observed),
                      split=args.split, source_sha=args.source_sha,
                      gold_sha256=args.gold_sha256)
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    if not report["accepted"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
