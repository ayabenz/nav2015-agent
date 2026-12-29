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
from collections.abc import Mapping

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
             source_sha: str, gold_sha256: str | None = None,
             independent_reviews: list[dict] | None = None,
             review_sha256: str | None = None,
             original_source_bytes: dict[str, bytes] | None = None,
             source_generation_sha256: str | None = None) -> dict:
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
    # A model returning "verified_claim_ids" cannot independently certify
    # semantic truth. Only a separately pinned reviewer assessment of the
    # exact answer payload can generate an independent semantic score.
    independent_details = []
    independent_accuracy = None
    independent_causal_accuracy = None
    independent_completeness_accuracy = None
    if independent_reviews is not None:
        canonical_reviews = json.dumps(
            sorted(independent_reviews, key=lambda row: row.get("case_id", "")),
            ensure_ascii=False, sort_keys=True)
        actual_review_hash = hashlib.sha256(canonical_reviews.encode("utf-8")).hexdigest()
        if actual_review_hash != review_sha256:
            raise ValueError("independent review digest mismatch")
        review_by_id = {}
        for review in independent_reviews:
            case_id = review.get("case_id")
            if case_id in review_by_id:
                raise ValueError("duplicate independent review")
            review_by_id[case_id] = review
        for case in selected:
            candidate = observed.get(case["case_id"])
            review = review_by_id.get(case["case_id"])
            if candidate is None or review is None:
                independent_details.append({"case_id": case["case_id"],
                                            "correct": False, "status": "not_reviewed"})
                continue
            answer_digest = hashlib.sha256(json.dumps(
                candidate, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
            if review.get("observation_sha256") != answer_digest:
                raise ValueError("review does not match immutable observation")
            source_proofs = review.get("source_proofs")
            verified = set(review.get("verified_claim_ids", []))
            expected = set(case["expected_claims"])
            asserted = set(candidate.get("asserted_claim_ids", []))
            generator_id = case.get("answer_generator_id")
            reviewer_id = review.get("reviewer_id")
            reviewer_identity_valid = (
                isinstance(generator_id, str) and bool(generator_id)
                and isinstance(reviewer_id, str) and bool(reviewer_id)
                and reviewer_id != generator_id
                and review.get("review_method") == "independent_original_source_review")
            proof_ids = {p.get("claim_id") for p in source_proofs
                         if isinstance(p, Mapping) and isinstance(p.get("claim_id"), str)}
            positive_proofs_valid = (
                isinstance(source_proofs, list)
                and reviewer_identity_valid
                and expected.issubset(proof_ids)
                and not (proof_ids - expected)
                and all(isinstance(proof, Mapping)
                        and isinstance(proof.get("source_sha256"), str)
                        and re.fullmatch(r"[0-9a-f]{64}", proof["source_sha256"])
                        and isinstance(proof.get("source_file"), str)
                        and bool(proof.get("source_file"))
                        and isinstance(proof.get("source_citation"), str)
                        and bool(proof.get("source_citation"))
                        and proof.get("status") == "independently_reviewed"
                        for proof in source_proofs))
            negative_abstention_valid = (
                reviewer_identity_valid
                and not expected and isinstance(source_proofs, list) and not source_proofs
                and isinstance(review.get("abstention_basis"), str)
                and bool(review.get("abstention_basis", "").strip()))
            evidence_attested = (positive_proofs_valid if expected
                                 else negative_abstention_valid)
            unsupported = asserted - verified
            correct = bool(evidence_attested and verified == expected
                           and not unsupported
                           and review.get("abstention_correct") is True
                           and review.get("semantic_alignment_verified") is True)
            causal_required = bool(set(case.get("expected_intents", []))
                                   & {"reverse_reasoning", "forward_reasoning",
                                      "impact", "data_lineage"})
            causal_correct = (
                review.get("causal_reasoning_verified") is True
                if causal_required else True)
            completeness_correct = review.get("answer_completeness_verified") is True
            independent_details.append({
                "case_id": case["case_id"], "correct": correct,
                "causal_required": causal_required,
                "causal_correct": correct and causal_correct,
                "completeness_correct": correct and completeness_correct,
                "unsupported_claim_count": len(unsupported),
                "claim_level_source_proof_coverage": evidence_attested,
                "reviewer_identity_valid": reviewer_identity_valid,
                "reviewer_id": reviewer_id,
                "status": "independently_attested" if evidence_attested else "insufficient_review",
            })
        independent_accuracy = sum(x["correct"] for x in independent_details) / len(selected)
        causal_cases = [x for x in independent_details if x.get("causal_required")]
        independent_causal_accuracy = (
            sum(x.get("causal_correct", False) for x in causal_cases) / len(causal_cases)
            if causal_cases else None)
        independent_completeness_accuracy = (
            sum(x.get("completeness_correct", False) for x in independent_details)
            / len(selected))
    # Independent reviewer attestation alone cannot certify that citation
    # hashes/line spans exist in the actual immutable original NAV source.
    source_audit = None
    if independent_reviews is not None and original_source_bytes is not None:
        from .answer_quality_private_source_audit import audit_original_source_proofs
        source_audit = audit_original_source_proofs(
            independent_reviews, original_source_bytes,
            expected_claim_ids_by_case={
                case["case_id"]: set(case["expected_claims"]) for case in selected},
            expected_cases={case["case_id"] for case in selected})
    source_bytes_verified = bool(
        source_audit and source_audit["all_source_proofs_verified"])
    n = len(details)
    # A single well-constructed example is not generalization evidence.
    # Real NAV acceptance demands enough unseen and cross-domain questions.
    # Regression/development results remain useful diagnostics, not acceptance.
    holdout_domains = {
        c.get("domain") for c in selected if isinstance(c.get("domain"), str)
        and c["domain"].strip()
    }
    unanswerable_cases = sum(bool(c.get("expected_abstain")) for c in selected)
    causal_case_count = sum(bool(set(c.get("expected_intents", []))
        & {"reverse_reasoning", "forward_reasoning", "impact", "data_lineage"})
        for c in selected)
    holdout_portfolio_complete = (
        split == "holdout" and n >= 20 and len(holdout_domains) >= 8
        and unanswerable_cases >= 2 and causal_case_count >= 4)
    acceptance_blockers = []
    if not holdout_portfolio_complete:
        acceptance_blockers.append(
            "holdout_requires_20_cases_8_domains_2_unanswerable_4_causal")
    if not source_bytes_verified:
        acceptance_blockers.append(
            "claim_level_original_source_bytes_or_abstention_scope_not_verified")
    if independent_accuracy is None or independent_accuracy < 0.90:
        acceptance_blockers.append("independent_semantic_accuracy_below_90_percent")
    independently_unsupported = (
        sum(row.get("unsupported_claim_count", 0) for row in independent_details)
        if independent_reviews is not None else None)
    if independently_unsupported is None or independently_unsupported > 0:
        acceptance_blockers.append("independent_unsupported_claims_present_or_unreviewed")
    if any(not row.get("reviewer_identity_valid") for row in independent_details):
        acceptance_blockers.append("independent_reviewer_identity_missing_or_not_distinct")
    if (not isinstance(source_generation_sha256, str)
            or not re.fullmatch(r"[0-9a-f]{64}", source_generation_sha256)):
        acceptance_blockers.append("source_knowledge_generation_not_pinned")
    if split == "holdout" and not re.fullmatch(r"[0-9a-f]{40}", source_sha):
        acceptance_blockers.append("executed_commit_not_pinned")
    if (independent_completeness_accuracy is None
            or independent_completeness_accuracy < 0.90):
        acceptance_blockers.append("independent_answer_completeness_below_90_percent")
    if (independent_causal_accuracy is not None
            and independent_causal_accuracy < 0.90):
        acceptance_blockers.append("independent_causal_correctness_below_90_percent")
    if split == "holdout" and not any(
            x.get("causal_required") for x in independent_details):
        acceptance_blockers.append("no_causal_questions_in_holdout")
    if independent_reviews is not None and source_generation_sha256:
        for review in independent_reviews:
            if review.get("source_generation_sha256") != source_generation_sha256:
                acceptance_blockers.append("review_source_generation_mismatch")
                break
    return {
        "split": split, "source_sha": source_sha, "gold_sha256": actual_gold_hash,
        "case_count": n, "observed_count": sum(x["status"] == "scored" for x in details),
        "intent_accuracy": sum(x["intent_correct"] for x in details) / n,
        "semantic_accuracy": sum(x["semantic_correct"] for x in details) / n,
        "abstention_accuracy": sum(x["abstention_correct"] for x in details) / n,
        "unsupported_claim_count": sum(x["unsupported_claims"] for x in details),
        "independent_unsupported_claim_count": independently_unsupported,
        "unanswerable_cases": unanswerable_cases,
        "causal_cases": causal_case_count,
        "self_reported_semantic_proxy_only": True,
        "independent_semantic_accuracy": independent_accuracy,
        "independent_causal_accuracy": independent_causal_accuracy,
        "independent_completeness_accuracy": independent_completeness_accuracy,
        "source_generation_sha256": source_generation_sha256,
        "independent_review_status": ("not_provided" if independent_reviews is None
                                      else "attested_not_runtime_verified"),
        "independent_details": independent_details,
        "independent_source_byte_audit": source_audit,
        "source_bytes_verified": source_bytes_verified,
        "holdout_domains": sorted(holdout_domains),
        "holdout_portfolio_complete": holdout_portfolio_complete,
        "acceptance_blockers": acceptance_blockers,
        "accepted": not acceptance_blockers,
        "details": details,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gold", required=True)
    parser.add_argument("--observed", required=True)
    parser.add_argument("--split", choices=SPLITS, required=True)
    parser.add_argument("--source-sha", required=True)
    parser.add_argument("--source-generation-sha256", default=None)
    parser.add_argument("--gold-sha256", default=None)
    parser.add_argument("--independent-reviews", default=None)
    parser.add_argument("--review-sha256", default=None)
    parser.add_argument("--original-source-root", default=None)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()
    reviews = (_load_jsonl(args.independent_reviews)
               if args.independent_reviews else None)
    original_sources = None
    if args.original_source_root:
        root = Path(args.original_source_root).resolve(strict=True)
        original_sources = {}
        for review in reviews or []:
            for proof in review.get("source_proofs", []):
                source_file = proof.get("source_file")
                if not isinstance(source_file, str) or not source_file:
                    continue
                candidate = (root / source_file).resolve(strict=True)
                if not candidate.is_relative_to(root):
                    raise ValueError("source outside private immutable mount")
                original_sources[source_file] = candidate.read_bytes()
    report = evaluate(_load_jsonl(args.gold), _load_jsonl(args.observed),
                      split=args.split, source_sha=args.source_sha,
                      gold_sha256=args.gold_sha256,
                      independent_reviews=reviews,
                      review_sha256=args.review_sha256,
                      original_source_bytes=original_sources,
                      source_generation_sha256=args.source_generation_sha256)
    payload = json.dumps(report, ensure_ascii=False, indent=2)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    if not report["accepted"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
