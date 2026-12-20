#!/usr/bin/env python3
"""P5 authenticated Railway staging acceptance of actual business answer generator.

Sensitive C/AL snippets stay inside private MCP responses; public CI only
records citation metadata, scores, SHA256 of rendered answers, and limitations.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

from evaluate_staging_mcp_answers import CASES, URL, request, tool


def main() -> None:
    token = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
    if len(token) < 24 or URL != "https://nav2015-agent-staging.up.railway.app/":
        raise RuntimeError("staging-only credentials and host required")
    anonymous, _ = request(None, "GET", health=True)
    ready, health = request(token, "GET", health=True)
    if anonymous != 401 or ready != 200 or health.get("status") != "ok":
        raise RuntimeError("fail-closed auth or staging health regression")
    rows = []
    for index, (name, question) in enumerate(CASES):
        result = tool(token, "generate_business_answer",
                      {"query": question, "max_pages": 3,
                       "max_steps_per_page": 8, "max_source_reads": 2,
                       "max_claims": 12}, 800 + index)
        data = result.get("data") or {}
        score = data.get("quality") or {}
        pagination = data.get("pagination") or {}
        answer = data.get("answer")
        claim_count = score.get("source_claims_verified", 0)
        status = (data.get("status") == "success"
                  and data.get("answer_ready") is True
                  and isinstance(answer, str) and len(answer) >= 120
                  and isinstance(data.get("claims"), list)
                  and claim_count >= 1
                  and score.get("source_claims_proposed") == claim_count
                  and score.get("unsupported_claims_emitted") == 0
                  and score.get("citation_integrity_score_100") == 100
                  and score.get("duplicate_sections") == 0
                  and score.get("graph_verified_pages") == score.get("pages_read")
                  and score.get("graph_correlations_observed", 0) > 0
                  and score.get("bpr_receipt_sha256_count", 0) > 0
                  and score.get("semantic_business_accuracy") == "not_measured"
                  and score.get("runtime_verified") is False
                  and score.get("process_coverage_complete") is False
                  and score.get("pages_read", 0) >= 2
                  and (score.get("verification") or {}).get("status") == "pass")
        row = {
            "case": name,
            "pass": bool(status),
            "status": data.get("status", "error"),
            "answer_sha256": (hashlib.sha256(answer.encode()).hexdigest()
                              if isinstance(answer, str) else None),
            "answer_chars": len(answer) if isinstance(answer, str) else 0,
            "claim_count": claim_count,
            "citation_integrity_score_100": score.get("citation_integrity_score_100"),
            "unsupported_claims_emitted": score.get("unsupported_claims_emitted"),
            "pages_read": score.get("pages_read"),
            "graph_verified_pages": score.get("graph_verified_pages"),
            "graph_correlations_observed": score.get("graph_correlations_observed"),
            "sections_read": score.get("sections_read"),
            "has_more": pagination.get("has_more"),
            "semantic_accuracy": score.get("semantic_business_accuracy"),
            "runtime_verified": score.get("runtime_verified"),
            "latency_ms": result.get("latency_ms"),
        }
        rows.append(row)
        print("GENERATED_ANSWER_CASE", name, "PASS" if status else "FAIL",
              "claims", claim_count, "pages", row["pages_read"],
              "citations", row["citation_integrity_score_100"],
              "latency_ms", row["latency_ms"], flush=True)
    report = {
        "scope": "verified_literal_source_statements_not_full_business_semantics",
        "cases": rows, "passed": sum(row["pass"] for row in rows),
        "total": len(CASES),
        "semantic_business_accuracy": "not_measured",
        "runtime_verified": False,
        "knowledge_generation": health.get("knowledge_generation"),
    }
    Path("mcp-staging-generated-answer-quality.json").write_text(
        json.dumps(report, sort_keys=True, indent=2) + "\n")
    print("GENERATED_ANSWER_QUALITY_SUMMARY", report["passed"], "/", report["total"],
          flush=True)
    if report["passed"] != len(CASES):
        raise RuntimeError("one or more source-backed answers failed acceptance")


if __name__ == "__main__":
    main()
