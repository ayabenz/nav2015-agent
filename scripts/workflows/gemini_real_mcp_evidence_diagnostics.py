#!/usr/bin/env python3
"""Source-backed staging MCP coverage diagnostics on development-only questions.

Does NOT send any original NAV source to external LLMs, create expected
answers, or claim semantic-answer accuracy. No fixed NAV object IDs.
Questions are *development probes*, never untouched holdout examples.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from gemini_real_mcp_sanitized_probe import mcp_rpc, _unwrap

QUESTIONS = [
    {"domain": "Sales", "query": "kondisi yang mencegah posting sales document"},
    {"domain": "Purchase", "query": "validasi quantity pada dokumen pembelian"},
    {"domain": "Inventory", "query": "pemeriksaan item tracking saat posting item"},
    {"domain": "Finance", "query": "pemeriksaan tanggal posting general journal"},
]


def diagnose(query, number, invoke):
    """Instrument tool outputs locally; never return source bodies or identities."""
    evidence = invoke("retrieve_nav_source_body_evidence",
                      {"company": "datascrip", "query": query,
                       "limit": 3, "max_objects": 8}, number * 10)
    body = evidence.get("result") if isinstance(evidence.get("result"), dict) else evidence
    matches = body.get("matches") or []
    coverage = body.get("index_coverage") or {}
    verified = [row for row in matches
                if row.get("source_line_independently_attested") is True]
    candidates = [row for row in matches
                  if isinstance(row.get("next_tool_arguments"), dict)
                  and isinstance(row["next_tool_arguments"].get(
                      "analyze_nav_procedure_conditions"), dict)]
    cfg_result = "not_invoked_no_procedure_identity"
    cfg_nodes = 0
    if candidates:
        args = candidates[0]["next_tool_arguments"]["analyze_nav_procedure_conditions"]
        if args.get("company") == "datascrip" and isinstance(args.get("target"), str):
            conditions = invoke("analyze_nav_procedure_conditions", args, number * 10 + 1)
            analyzed = (conditions.get("result")
                        if isinstance(conditions.get("result"), dict) else conditions)
            inner = analyzed.get("evidence") or {}
            flow = inner.get("control_flow") or {}
            nodes = flow.get("nodes") or []
            cfg_nodes = len(nodes) if isinstance(nodes, list) else 0
            cfg_result = "source_condition_nodes_present" if cfg_nodes else "no_cfg_nodes"
        else:
            cfg_result = "unsafe_or_missing_target"
    return {
        "question_number": number, "source_matches_count": len(matches),
        "attested_source_hits": len(verified),
        "procedure_candidates": len(candidates),
        "cfg_status": cfg_result, "cfg_nodes_count": cfg_nodes,
        "semantic_index_ready": coverage.get("semantic_index_status") == "ready",
        "runtime_verified": False, "answer_correctness_scored": False,
    }


def run():
    token = os.environ.get("NAV_MCP_BEARER_TOKEN")
    if not token:
        raise ValueError("Missing NAV_MCP_BEARER_TOKEN")
    url = "https://nav2015-agent-staging.up.railway.app/"
    def invoke(name, params, rid):
        result = mcp_rpc(url, token, "tools/call",
                         {"name": name, "arguments": params}, rid)
        return _unwrap(result)
    rows = [diagnose(item["query"], index, invoke)
            for index, item in enumerate(QUESTIONS, 1)]
    return {
        "status": "completed_source_coverage_diagnostics",
        "mode": "real_staging_mcp_runner_local_only",
        "questions_count": len(rows), "question_domains": [x["domain"] for x in QUESTIONS],
        "coverage": rows,
        "original_source_transferred_to_gemini": False,
        "independent_expected_answers": False,
        "semantic_accuracy_scored": False,
        "evaluation_cohort": "development_diagnostics_not_holdout",
    }


if __name__ == "__main__":
    report = run()
    path = Path(os.getenv("MCP_COVERAGE_REPORT", "mcp-source-coverage-diagnostics.json"))
    path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print("source-backed development diagnostics: "
          + json.dumps([{"number": row["question_number"],
                         "matches": row["source_matches_count"],
                         "attested": row["attested_source_hits"],
                         "cfg": row["cfg_status"]}
                        for row in report["coverage"]], sort_keys=True))
