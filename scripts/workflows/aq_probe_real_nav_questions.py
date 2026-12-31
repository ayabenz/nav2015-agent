#!/usr/bin/env python3
"""Read-only discovery diagnostic for frozen real-Datascrip unseen questions.

This cannot score business answer quality: independently reviewed expected
answers have not been supplied. No source, object names, SHA values, or bearer
tokens are included in output. The AI remains the investigation controller.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
from statistics import median
from time import perf_counter

from aq_verify_remote_semantic import call

DEFAULT_BANK = Path(
    "reports/datascrip/aq/REAL_NAV_UNSEEN_QUESTIONS_20261231.json"
)


def read_bank(path: Path) -> tuple[list[dict], str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    domains = Counter(row["domain"] for row in data)
    if (len(data) != 40
            or len({x["question_id"] for x in data}) != 40
            or set(domains.values()) != {5} or len(domains) != 8
            or any(row.get("independent_expected_answer_status")
                   != "NOT_YET_REVIEWED" for row in data)):
        raise ValueError("Real-NAV gold bank is not an independently sealed 40Q inventory")
    fingerprint = hashlib.sha256(json.dumps(
        data, ensure_ascii=False, sort_keys=True,
        separators=(",", ":")).encode("utf-8")).hexdigest()
    return data, fingerprint


def diagnose(endpoint: str, token: str, bank: list[dict], fingerprint: str) -> dict:
    counts = Counter()
    by_domain: dict[str, Counter] = defaultdict(Counter)
    latency = []
    for index, item in enumerate(bank, 1):
        started = perf_counter()
        try:
            evidence = call(endpoint, token, "retrieve_nav_source_body_evidence", {
                "company": "datascrip",
                "query": item["question"],
                "limit": 5, "max_objects": 12,
            }, index)
            duration = (perf_counter() - started) * 1000
            latency.append(duration)
            if (evidence.get("index_coverage") or {}).get(
                "index_source_sha256_verified") is True:
                counts["index_verified_queries"] += 1
            matches = evidence.get("matches") or []
            if matches:
                by_domain[item["domain"]]["has_candidates"] += 1
                counts["queries_with_candidates"] += 1
            if any((x.get("next_tool_arguments") or {}).get(
                    "read_nav_procedure_cal_source") for x in matches):
                by_domain[item["domain"]]["procedure_handoff"] += 1
                counts["queries_with_procedure_handoff"] += 1
            if all(not x.get("causal_answer_verified")
                   and not x.get("runtime_verified") for x in matches):
                counts["no_fabricated_runtime_proof"] += 1
            if (evidence.get("source_scan") or {}).get(
                "complete_corpus_coverage") is not True:
                counts["retrieval_not_exhaustive"] += 1
            if any(x.get("source_sha256") and x.get("source_file")
                   for x in matches):
                counts["source_provenance_present"] += 1
        except (RuntimeError, OSError, TimeoutError, ValueError):
            counts["retrieval_tool_error"] += 1
            by_domain[item["domain"]]["tool_error"] += 1
    ordered = sorted(latency)
    p95 = ordered[min(len(ordered) - 1, int(.95 * len(ordered)))] if ordered else None
    return {
        "evaluation_kind": "read_only_real_original_source_discovery_diagnostic",
        "question_bank_sha256": fingerprint,
        "question_count": len(bank),
        "domain_count": len(by_domain),
        "counts": dict(counts),
        "domain_counters": {name: dict(stats) for name, stats in by_domain.items()},
        "latency_ms_median": round(median(latency), 1) if latency else None,
        "latency_ms_p95": round(p95, 1) if p95 is not None else None,
        "independently_reviewed_expected_answers": 0,
        "semantic_answer_correctness": "NOT_MEASURED",
        "evidence_recall_precision": "NOT_MEASURED_WITHOUT_REVIEWED_GOLD",
        "answer_quality_accepted": False,
        "private_source_or_object_identity_exported": False,
        "model_used_for_gold": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--output", default="aq-real-nav-retrieval-diagnostic.json")
    args = parser.parse_args()
    bearer = os.getenv("NAV_MCP_BEARER_TOKEN")
    if not bearer:
        raise ValueError("NAV_MCP_BEARER_TOKEN required")
    bank, digest = read_bank(DEFAULT_BANK)
    receipt = diagnose(args.url, bearer, bank, digest)
    Path(args.output).write_text(json.dumps(
        receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, sort_keys=True))
    if receipt["counts"].get("index_verified_queries", 0) == 0:
        raise SystemExit("Original NAV source index is not verified")


if __name__ == "__main__":
    main()
