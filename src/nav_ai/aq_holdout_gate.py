"""Independent untouched-holdout gate for NAV semantic answer acceptance.

Receipts are supplied by an independent evaluator, not the answer generator.
No questions, domains, identifiers, or expected business values are hardcoded.
The gate fails closed when gold, model evidence, or evaluator provenance is absent.
"""
from __future__ import annotations

from collections import Counter
from hashlib import sha256
from math import ceil, isfinite
import re


def question_digest(question: str) -> str:
    if not isinstance(question, str) or not question.strip():
        raise ValueError("question is required")
    return sha256(" ".join(question.casefold().split()).encode("utf-8")).hexdigest()


def evaluate_untouched_holdout(
    records: list[dict],
    *,
    spent_question_digests: set[str],
    expected_generation: str,
    minimum_semantic_accuracy: float = 0.9,
    minimum_cases: int = 20,
    required_domains: frozenset[str] = frozenset(),
    minimum_unanswerable_cases: int = 2,
    maximum_p95_latency_ms: float | None = None,
) -> dict:
    if not expected_generation or minimum_cases < 20 or minimum_unanswerable_cases < 1:
        raise ValueError("generation and predeclared robust holdout size required")
    if not isinstance(required_domains, frozenset) or len(required_domains) < 8:
        raise ValueError("at least eight independently selected domains are required")
    if not 0 < minimum_semantic_accuracy <= 1:
        raise ValueError("invalid acceptance threshold")
    if maximum_p95_latency_ms is not None and (
            not isinstance(maximum_p95_latency_ms, (int, float))
            or not isfinite(maximum_p95_latency_ms)
            or maximum_p95_latency_ms <= 0):
        raise ValueError("invalid predeclared performance threshold")
    failures = []
    eligible = []
    latencies = []
    seen = set()
    domains = Counter()
    negative_cases = 0
    for i, record in enumerate(records):
        digest = question_digest(record.get("question", ""))
        if digest in seen or digest in spent_question_digests:
            failures.append({"case": i, "reason": "duplicate_or_spent_question"})
            continue
        seen.add(digest)
        if record.get("generation_sha256") != expected_generation:
            failures.append({"case": i, "reason": "generation_mismatch"})
            continue
        # A generator cannot certify its own expected answer or grade.
        gold = record.get("independent_gold")
        judge = record.get("independent_adjudication")
        if (not isinstance(gold, dict) or not isinstance(gold.get("source_sha256"), str)
                or re.fullmatch(r"[0-9a-fA-F]{64}", gold["source_sha256"]) is None
                or type(gold.get("answerable")) is not bool
                or not isinstance(gold.get("expected_facts"), list)
                or (gold["answerable"] and not gold["expected_facts"])
                or (not gold["answerable"] and
                    (gold["expected_facts"] or not gold.get("unknown_reason")))
                or not isinstance(judge, dict)
                or not judge.get("evaluator_id")
                or judge.get("evaluator_id") == record.get("answer_generator_id")
                or not record.get("answer_generator_id")
                or not judge.get("evaluation_provenance")):
            failures.append({"case": i, "reason": "independent_gold_or_judge_missing"})
            continue
        # A boolean-only evaluator receipt with no actual model response
        # cannot certify semantic correctness, even if all flags say True.
        response = record.get("model_response")
        provenance = record.get("answer_generation_provenance")
        model_evidence = record.get("model_evidence")
        gold_author = gold.get("gold_author_id")
        timing = record.get("latency_ms")
        if (not isinstance(response, str) or not response.strip()
                or not isinstance(provenance, str) or not provenance.strip()
                or not isinstance(model_evidence, list)
                or (gold["answerable"] and not model_evidence)
                or not isinstance(gold_author, str) or not gold_author.strip()
                or gold_author == record.get("answer_generator_id")
                or not isinstance(timing, (int, float))
                or type(timing) is bool or not isfinite(timing) or timing < 0
                or any(not isinstance(item, dict)
                       or not isinstance(item.get("source_sha256"), str)
                       or re.fullmatch(r"[0-9a-fA-F]{64}",
                                       item["source_sha256"]) is None
                       or not item.get("source_file")
                       or type(item.get("line")) is not int
                       or item["line"] < 1 for item in model_evidence)):
            failures.append({"case": i, "reason": "model_response_or_independent_provenance_missing"})
            continue
        required = ("semantic_correct", "causal_correct", "complete",
                    "evidence_sufficient", "abstention_correct")
        if any(type(judge.get(k)) is not bool for k in required):
            failures.append({"case": i, "reason": "missing_boolean_adjudication"})
            continue
        count = judge.get("unsupported_claims")
        if type(count) is not int or count < 0:
            failures.append({"case": i, "reason": "unsupported_claim_count_missing"})
            continue
        if not isinstance(record.get("domain"), str) or not record["domain"].strip():
            failures.append({"case": i, "reason": "domain_missing"})
            continue
        domains[record["domain"]] += 1
        negative_cases += int(not gold["answerable"])
        eligible.append(judge)
        latencies.append(float(timing))
    size = len(eligible)
    correct = sum(int(r["semantic_correct"]) for r in eligible)
    unsupported = sum(r["unsupported_claims"] for r in eligible)
    accuracy = correct / size if size else None
    sorted_latency = sorted(latencies)
    p95_latency = (
        sorted_latency[ceil(0.95 * len(sorted_latency)) - 1]
        if sorted_latency else None
    )
    performance_measured = p95_latency is not None
    performance_pass = (
        maximum_p95_latency_ms is not None and performance_measured
        and p95_latency <= maximum_p95_latency_ms
    )
    accepted = (not failures and performance_pass and size >= minimum_cases
                and negative_cases >= minimum_unanswerable_cases
                and required_domains.issubset(domains)
                and accuracy >= minimum_semantic_accuracy
                and unsupported == 0
                and all(r["causal_correct"] and r["complete"]
                        and r["evidence_sufficient"] and r["abstention_correct"]
                        for r in eligible))
    return {
        "status": "ACCEPTED" if accepted else "PARTIAL_NOT_ACCEPTED",
        "cases_scored": size, "cases_rejected": len(failures),
        "semantic_correct": correct, "semantic_accuracy": accuracy,
        "latency_p95_ms": p95_latency,
        "maximum_p95_latency_ms": maximum_p95_latency_ms,
        "performance_measured": performance_measured,
        "performance_gate_passed": performance_pass,
        "unsupported_claims": unsupported,
        "independent_case_errors": failures,
        "domain_counts": dict(sorted(domains.items())),
        "gold_is_independently_adjudicated": bool(size) and not failures,
        "minimum_semantic_accuracy": minimum_semantic_accuracy,
        "minimum_cases": minimum_cases,
        "required_domains": sorted(required_domains),
        "required_domains_covered": required_domains.issubset(domains),
        "unanswerable_cases": negative_cases,
        "minimum_unanswerable_cases": minimum_unanswerable_cases,
        "note": "Adjudication fields must come from independently established original-source gold; code checks their presence, not the evaluator's actual independence.",
    }
