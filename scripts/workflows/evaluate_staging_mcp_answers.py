#!/usr/bin/env python3
"""Scored, evidence-aware *live staging* MCP response quality check.

This tests what the MCP returns for real NAV questions; it does not
mistake a well-formed JSON-RPC response for a good factual answer.
No NAV source, secret, or full proprietary response is put into logs.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.request
import urllib.error
from pathlib import Path

URL = "https://nav2015-agent-staging.up.railway.app/"
CASES = [
    ("sales_order", "Jelaskan urutan posting Sales Order Datascrip, Codeunit80, kondisi dan tabel terdampak."),
    ("purchase_order", "Jelaskan proses Purchase Order posting di NAV2015 termasuk pemeriksaan dan pencatatan."),
    ("warehouse", "Bagaimana alur Warehouse Shipment posting, termasuk hubungan ke Sales Order?"),
    ("sales_return", "Bagaimana Sales Return Order diposting dan kondisi yang membatasi jalurnya?"),
    ("p2b", "Bagaimana alur proses P2B Datascrip dan relasi kode NAV yang dapat dibuktikan?"),
]
BPR = "datascrip:bpr:"

# Contract fixtures are independent of response readiness; they test whether
# each answer actually correlates to the expected NAV object family.
EXPECTED_ROOTS = {
    "sales_order": ("Codeunit80",),
    "purchase_order": ("Codeunit90",),
    "warehouse": ("Codeunit80", "Page42"),
    "sales_return": ("Codeunit80",),
    "p2b": ("Codeunit50100",),
}


def normalized_root(value):
    """Compare NAV object identifiers without confusing Codeunit 8 and 80."""
    import re
    match = re.match(r"(?i)^\\s*(codeunit|page|table|report|xmlport|query)\\s*(\\d+)\\b",
                     str(value))
    return match.group(1).title() + match.group(2) if match else ""


def audit_structural_evidence(case, response):
    """Independently check root identity and citation contract, not claim truth."""
    graph = (response.get("evidence_consumption") or {}).get("dependency_graph") or {}
    roots = set(filter(None, (normalized_root(r) for r in graph.get("roots", []))))
    expected = set(EXPECTED_ROOTS[case])
    citations = response.get("claim_citations") or []
    malformed = sum(
        not isinstance(item, dict)
        or item.get("verification_scope") != "excerpt_token_only"
        or item.get("semantic_verified") is not False
        or item.get("runtime_verified") is not False
        or not item.get("source_path")
        or not isinstance(item.get("source_line_start"), int)
        or not isinstance(item.get("source_line_end"), int)
        or item["source_line_start"] < 1
        or item["source_line_end"] < item["source_line_start"]
        for item in citations
    )
    provenance = graph.get("provenance") or {}
    return {
        "expected_roots": sorted(expected),
        "observed_roots": sorted(roots),
        "root_identity_matches": expected.issubset(roots),
        "graph_source_verified": provenance.get("graph_source_verified") is True,
        "claim_citations_checked": len(citations),
        "malformed_or_overclaimed_citations": malformed,
        "citation_contract_valid": malformed == 0,
        "structural_evidence_pass": (expected.issubset(roots)
            and provenance.get("graph_source_verified") is True and malformed == 0),
        "semantic_claims_independently_verified": 0,
        "semantic_accuracy_status": "not_measured",
    }




def request(token, method, payload=None, *, health=False):
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if health:
        headers["x-nav-mcp-health-check"] = "1"
    if payload is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(URL, method=method, headers=headers,
                                 data=json.dumps(payload).encode() if payload is not None else None)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, json.loads(resp.read(15_000_000))
    except urllib.error.HTTPError as exc:
        raw = exc.read(2048)
        try:
            data = json.loads(raw)
        except (ValueError, UnicodeDecodeError):
            data = {"error": "http_" + str(exc.code)}
        return exc.code, data


def tool(token, name, arguments, request_id):
    body = {"jsonrpc": "2.0", "id": request_id, "method": "tools/call",
            "params": {"name": name, "arguments": arguments}}
    started = time.monotonic()
    status, response = request(token, "POST", body)
    ms = round((time.monotonic() - started) * 1000)
    if status != 200 or response.get("error") or response.get("result", {}).get("isError"):
        return {"error": "tool_failed", "http_status": status, "latency_ms": ms}
    output = response["result"]
    data = output.get("structuredContent")
    if data is None:
        data = json.loads(output["content"][0]["text"])
    return {"data": data, "latency_ms": ms}


def main():
    secret = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
    if len(secret) < 24:
        raise RuntimeError("missing staging auth; refusing unauthenticated quality check")
    status, _ = request(None, "GET", health=True)
    if status != 401:
        raise RuntimeError("anonymous staging endpoint must return HTTP 401")
    status, health = request(secret, "GET", health=True)
    if status != 200:
        raise RuntimeError("staging is not ready, status=" + str(status))
    assert health.get("status") == "ok", "bad health"
    context_call = tool(secret, "get_datascrip_context", {}, 9)
    context = context_call.get("data") or {}
    availability = context.get("availability") or {}
    report = {
        "endpoint": URL, "authentication": {"anonymous_http": 401, "authenticated_http": 200},
        "knowledge_generation": health.get("knowledge_generation"),
        "deployed_commit": health.get("commit_sha"),
        "source_availability": availability,
        "indexed_objects": (context.get("readiness") or {}).get("indexed_objects"),
        "cases": [], "native_catalog": {}, "limitations": [],
    }
    if not all(availability.get(key) is True for key in
               ("source_archive", "dependency_graph", "symbol_index")):
        raise RuntimeError("source/graph/symbol index missing in Railway staging")
    request_id = 10
    for name, question in CASES:
        request_id += 1
        orchestration = tool(secret, "orchestrate_business_process",
                             {"query": question, "inspect_source": True,
                              "max_steps": 8, "max_source_reads": 2}, request_id)
        request_id += 1
        retrieval = tool(secret, "retrieve_business_evidence",
                         {"query": question, "limit": 3, "max_chars": 2400}, request_id)
        request_id += 1
        artifact = tool(secret, "get_reconstruction_artifact",
                        {"artifact_id": BPR + name, "max_chars": 1600}, request_id)
        oa = orchestration.get("data") or {}
        rt = retrieval.get("data") or {}
        ar = artifact.get("data") or {}
        contract = oa.get("answer_contract") or {}
        gate = oa.get("answer_gate") or {}
        evidence = rt.get("evidence") or []
        critical_claims = (oa.get("coverage") or {}).get("claims_semantically_verified", 0)
        row = {
            "id": name, "question": question,
            "orchestrate_ms": orchestration["latency_ms"],
            "retrieve_ms": retrieval["latency_ms"],
            "bpr_ms": artifact["latency_ms"],
            "orchestrate_status": oa.get("status", "error"),
            "orchestrate_ready": contract.get("ready", False),
            "process_coverage_complete": contract.get("complete_process_coverage", False),
            "mandatory_unmet": contract.get("mandatory_unmet", []),
            "unresolved_reasons": gate.get("unresolved_reasons", []),
            "semantic_verified_claims": critical_claims,
            "evidence_count": len(evidence),
            "source_line_verified": bool(
                (oa.get("evidence_source_status") or {}).get("source_objects", {}).get("consumed")
                or any(step.get("evidence_coverage", {}).get("source_spans_verified", 0) > 0
                       for step in oa.get("steps", []))),
            "source_spans_verified": sum(
                step.get("evidence_coverage", {}).get("source_spans_verified", 0)
                for step in oa.get("steps", [])),
            "bpr_status": ar.get("status", "error"),
            "bpr_producer": ar.get("producer_run_id"),
            "bpr_content_present": bool(ar.get("content")),
            "runtime_verified": bool(contract.get("runtime_verified", False)),
            "missing": [k for k, v in
                        (("orchestration", oa), ("retrieval", rt), ("artifact", ar)) if not v],
        }
        row["independent_structural_audit"] = audit_structural_evidence(name, oa)
        # This is a deterministic *tool evidence readiness score*, not a
        # model-generated answer or a human-reviewed semantic accuracy score.
        row["evidence_readiness_score_100"] = (
            20 * (row["orchestrate_status"] == "success") +
            20 * (row["bpr_status"] == "success" and row["bpr_content_present"]) +
            20 * (row["evidence_count"] > 0) +
            20 * bool(row["source_line_verified"] or row["semantic_verified_claims"] > 0) +
            20 * bool(row["orchestrate_ready"])
        )
        if name == "warehouse":
            fallback = oa.get("graph_fallback") or {}
            print("WAREHOUSE_GRAPH_FALLBACK",
                  json.dumps({"status":fallback.get("status"),
                              "reason":fallback.get("reason"),
                              "roots":[{"root":p.get("root"),
                                        "visited_count":p.get("visited_count"),
                                        "usage_count":len(p.get("table_usage",[]))}
                                       for p in fallback.get("processes",[])][:6],
                              "verified_phase_sources":[
                                  {"phase":step.get("phase"),
                                   "objects":[p.get("object") for p in step.get("source_pointers",[])
                                              if p.get("source_line_verified")][:4]}
                                  for step in oa.get("steps",[])][:8]},
                             separators=(",",":"),sort_keys=True),flush=True)
            diag = contract.get("graph_correlation_diagnostics") or {}
            print("WAREHOUSE_SELECTED_PHASES",
                  [step.get("phase") for step in oa.get("steps", [])][:8],
                  flush=True)
            print("WAREHOUSE_GRAPH_DIAGNOSTICS",
                  json.dumps({key:diag.get(key) for key in (
                      "provenance_status", "indexed_process_count", "indexed_roots",
                      "canonical_objects", "indexed_node_objects",
                      "matching_root_objects", "unmatched_canonical_objects")},
                  separators=(",",":"),sort_keys=True),flush=True)
        report["cases"].append(row)
        print("QUALITY_CASE", name, "score", row["evidence_readiness_score_100"],
              "ready", row["orchestrate_ready"], "bpr", row["bpr_status"],
              "evidence", row["evidence_count"], "semantics", row["semantic_verified_claims"],
              "unmet", [(item.get("source"),item.get("status")) for item in row["mandatory_unmet"]],
              "reasons", row["unresolved_reasons"][:4], flush=True)
    for query in ("Codeunit80", "Codeunit90", "Page668"):
        request_id += 1
        result = tool(secret, "search_native_candidate_catalog",
                      {"query": query, "limit": 3}, request_id)
        data = result.get("data") or {}
        report["native_catalog"][query] = {"status": data.get("status", "error"),
                                            "matches": len(data.get("results", [])),
                                            "latency_ms": result["latency_ms"]}
    scores = [row["evidence_readiness_score_100"] for row in report["cases"]]
    report["average_evidence_readiness_score_100"] = sum(scores) / len(scores)
    report["all_cases_answer_ready"] = all(row["orchestrate_ready"] for row in report["cases"])
    report["structural_evidence_pass_count"] = sum(r["independent_structural_audit"]["structural_evidence_pass"] for r in report["cases"])
    report["semantic_accuracy_status"] = "not_measured"
    report["semantic_accuracy_score"] = None
    report["note"] = ("Readiness score measures evidence availability, not linguistic answer accuracy. "
                      "BPR artifacts are static; runtime and call-path proof require independent checks.")
    Path("mcp-staging-answer-quality.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("QUALITY_SUMMARY", report["average_evidence_readiness_score_100"],
          "all_ready", report["all_cases_answer_ready"], flush=True)
    if report["structural_evidence_pass_count"] != len(CASES):
        raise RuntimeError("structural root, graph provenance, or citation contract regression")
    # Fail only for access/security and clearly missing native evidence;
    # partial answers are reported rather than falsely made PASS.
    if any(r["bpr_status"] != "success" for r in report["cases"]):
        raise RuntimeError("at least one BPR report unavailable in staging")


if __name__ == "__main__":
    main()
