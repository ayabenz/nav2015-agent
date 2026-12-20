#!/usr/bin/env python3
"""Live authenticated staging-only MCP BPR continuation acceptance probe.

Uses the already-proven source/BPR/catalog generation; never invokes Hardened.
Does not log private report content or bearer credentials.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

from evaluate_staging_mcp_answers import URL, request, tool


def step_ids(result):
    return [(step["artifact_id"], step["report_line_start"], step["report_line_end"])
            for step in result.get("steps", [])]


def main():
    token = os.getenv("NAV_MCP_BEARER_TOKEN", "")
    if len(token) < 24 or "nav2015-agent-staging.up.railway.app" not in URL:
        raise RuntimeError("remote staging auth / destination missing")
    anonymous, _ = request(None, "GET", health=True)
    ready, health = request(token, "GET", health=True)
    if anonymous != 401 or ready != 200 or health.get("status") != "ok":
        raise RuntimeError("staging authentication or health failed")
    query = "Jelaskan urutan posting Sales Order Datascrip, Codeunit80, kondisi dan tabel terdampak."
    args = {"query": query, "inspect_source": True,
            "max_steps": 2, "max_source_reads": 2}
    pages, visited = [], set()
    cursor = None
    request_id = 500
    for number in range(3):
        if cursor is not None:
            args["continuation_cursor"] = cursor
        request_id += 1
        result = tool(token, "orchestrate_business_process", args, request_id)
        page = result.get("data") or {}
        if result.get("error") or page.get("status") != "success":
            raise RuntimeError("remote continuation tool failed on page " + str(number + 1))
        ids = step_ids(page)
        if not ids or visited.intersection(ids):
            raise RuntimeError("empty or replayed BPR sections")
        visited.update(ids)
        continuation = page.get("continuation_cursor")
        if number < 2 and not page.get("continuation_has_more"):
            raise RuntimeError("expected more BPR sections before page 3")
        if page.get("continuation_has_more") and not continuation:
            raise RuntimeError("missing follow-up cursor")
        if number > 0 and page.get("trace_executed"):
            raise RuntimeError("continuation triggered recursive trace")
        timings = (page.get("retrieval_performance") or {}).get("source_timings_ms") or {}
        if number > 0 and not timings.get("indexed_graph_checkpoint_reused"):
            raise RuntimeError("graph checkpoint not reused across pages")
        pages.append({"page": number + 1, "sections": len(ids),
                      "latency_ms": result["latency_ms"],
                      "graph_cache_reused": bool(timings.get("indexed_graph_checkpoint_reused")),
                      "has_more": bool(page.get("continuation_has_more"))})
        cursor = continuation
    request_id += 1
    invalid = tool(token, "orchestrate_business_process",
                   {**args, "query": "Purchase Order Posting", "continuation_cursor": cursor},
                   request_id).get("data") or {}
    if invalid.get("status") != "invalid_continuation":
        raise RuntimeError("stale cursor did not fail closed")
    summary = {"status": "pass", "pages": pages, "unique_sections": len(visited),
               "stale_cursor_rejected": True, "runtime_verified": False,
               "semantic_accuracy": "not_measured",
               "knowledge_generation": health.get("knowledge_generation")}
    Path("mcp-staging-continuation.json").write_text(
        json.dumps(summary, sort_keys=True, indent=2) + "\n")
    print("MCP_STAGING_BPR_CONTINUATION_PASS",
          "pages", len(pages), "unique_sections", len(visited),
          "cache_reuse", sum(p["graph_cache_reused"] for p in pages),
          "stale_cursor_rejected", True, flush=True)


if __name__ == "__main__":
    main()
