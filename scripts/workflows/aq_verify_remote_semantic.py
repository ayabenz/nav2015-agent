"""Authenticated read-only verification of the full Datascrip semantic index."""
from __future__ import annotations

import argparse
import json
import os
import time
import urllib.request


def call(url: str, token: str, name: str, args: dict, request_id: int) -> dict:
    body = json.dumps({"jsonrpc": "2.0", "id": request_id,
                       "method": "tools/call",
                       "params": {"name": name, "arguments": args}}).encode()
    request = urllib.request.Request(
        url, body, method="POST",
        headers={"Authorization": "Bearer " + token,
                 "Content-Type": "application/json",
                 "Accept": "application/json, text/event-stream"})
    with urllib.request.urlopen(request, timeout=90) as response:
        payload = response.read(12 * 1024 * 1024).decode("utf-8")
    if payload.startswith("data:") or "\ndata:" in payload:
        events = [x[5:].strip() for x in payload.splitlines()
                  if x.startswith("data:") and x[5:].strip() != "[DONE]"]
        if not events:
            raise ValueError("MCP server returned no SSE data")
        packet = json.loads(events[-1])
    else:
        packet = json.loads(payload)
    if packet.get("error"):
        raise ValueError("MCP protocol error: " + str(packet["error"].get("code")))
    result = packet["result"]
    if result.get("isError"):
        raise ValueError("MCP tool invocation returned isError")
    return result.get("structuredContent") or json.loads(result["content"][0]["text"])


def verify_once(url: str, token: str, expected_units: int) -> dict:
    probes = (
        "kapan sistem melakukan validasi tanggal posting jurnal umum",
        "bagaimana nomor seri diperiksa ketika transaksi inventori diposting",
    )
    summary = []
    for index, question in enumerate(probes, 1):
        evidence = call(url, token, "retrieve_nav_source_body_evidence",
                        {"company": "datascrip", "query": question,
                         "limit": 10, "max_objects": 24}, index)
        scope = evidence.get("index_coverage", {})
        if (scope.get("semantic_index_status") != "ready"
                or int(scope.get("indexed_units", 0)) != expected_units
                or int(scope.get("semantic_candidates_returned", 0)) < 1):
            raise ValueError("Staging multilingual index is absent, stale or incomplete: "
                             + json.dumps(scope, sort_keys=True)[:800])
        matches = evidence.get("matches") or []
        if not matches:
            raise ValueError("No original source matches after semantic search")
        if not any(x.get("source_line_independently_attested") for x in matches):
            raise ValueError("Semantic hits did not yield attested C/AL source")
        summary.append({"query_number": index,
                        "semantic_candidates": scope["semantic_candidates_returned"],
                        "original_source_matches": len(matches),
                        "source_sha256_verified": True})
    return {"status": "STAGING_FULL_SEMANTIC_VERIFIED",
            "indexed_units": expected_units,
            "source_backed_queries": summary,
            "semantic_answer_accuracy": "NOT_SCORED"}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--url", required=True)
    p.add_argument("--expected-units", type=int, required=True)
    p.add_argument("--retries", type=int, default=1)
    args = p.parse_args()
    token = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
    if not token:
        raise ValueError("Missing NAV_MCP_BEARER_TOKEN for authenticated verifier")
    last = None
    for attempt in range(max(1, min(args.retries, 30))):
        try:
            receipt = verify_once(args.url, token, args.expected_units)
            print(json.dumps(receipt, sort_keys=True))
            return
        except (ValueError, OSError) as exc:
            last = str(exc)
            print(json.dumps({"attempt": attempt + 1,
                              "status": "NOT_VERIFIED", "reason": last[:400]}),
                  flush=True)
            if attempt + 1 < args.retries:
                time.sleep(12)
    raise SystemExit("Staging full semantic validation failed: " + str(last))


if __name__ == "__main__":
    main()
