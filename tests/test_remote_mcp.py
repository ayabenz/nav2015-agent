#!/usr/bin/env python3
"""Smoke-test all NAV2015 Remote MCP tools and write a complete text report."""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

MCP_URL = os.environ.get(
    "MCP_URL",
    "",
)
TOKEN = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
OUTPUT = Path(os.environ.get("MCP_REPORT_PATH", "hasil_curl.txt"))

TOOLS = [
    ("describe_datascrip_source_inventory", {}),
    ("search_nav_source_symbols", {"company": "datascrip", "query": "Gen. Jnl.-Post Line"}),
    ("discover_nav_entrypoint_candidates", {"company": "datascrip", "query": "Gen. Jnl.-Post Line"}),
    ("analyze_nav_entrypoint_call_graph", {"company": "datascrip", "query": "Sales-Post", "max_depth": 1, "max_nodes": 100, "limit": 2}),
    ("lookup_nav_object_metadata", {"company": "datascrip", "target": "Gen. Jnl.-Post Line"}),
    ("lookup_nav_procedure_metadata", {"company": "datascrip", "target": "Codeunit 12.ABSMax"}),
    ("read_nav_object_cal_source", {"company": "datascrip", "target": "Codeunit 12", "start_line": 1, "end_line": 35, "max_chars": 1000}),
    ("read_nav_procedure_cal_source", {"company": "datascrip", "target": "Codeunit 12.Code"}),
    ("inspect_nav_object_structure", {"company": "datascrip", "target": "Codeunit 12"}),
    ("find_nav_direct_callers", {"company": "datascrip", "target": "Codeunit 12"}),
    ("find_nav_direct_callees", {"company": "datascrip", "target": "Codeunit 12"}),
    ("trace_nav_transitive_callers", {"company": "datascrip", "target": "Codeunit 12"}),
    ("find_nav_table_references", {"company": "datascrip", "target": "Table 17"}),
    ("analyze_nav_procedure_conditions", {"company": "datascrip", "target": "Codeunit 12.ABSMax"}),
    ("trace_nav_bounded_call_paths", {"company": "datascrip", "target": "Codeunit 12.ABSMax"}),
    ("search_nav_object_source_previews", {"company": "datascrip", "query": "Codeunit 12", "limit": 1}),
    ("inspect_nav_call_graph_checkpoint", {"company": "datascrip", "target": "Codeunit 12"}),
    ("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Codeunit 12.ABSMax", "max_depth": 1, "max_nodes": 50}),
    ("list_nav_specialist_capabilities", {}),
    ("delegate_nav_source_analysis", {"company": "datascrip", "intent": "symbol_search", "query": "Gen. Jnl.-Post Line"}),
    ("delegate_nav_issue_diagnosis", {"company": "datascrip", "issue": "Analyze the posting process and its dependencies", "target": "Codeunit 12.ABSMax"}),
    ("list_candidate_analysis_reports", {"limit": 5, "offset": 0}),
    ("read_candidate_analysis_report", {"candidate_id": "Codeunit 12"}),
]

TOOL_SCOPE = os.environ.get("MCP_TOOL_SCOPE", "all").strip().lower()
if TOOL_SCOPE == "critical":
    SELECTED_TOOLS = [item for item in TOOLS if item[0] in {"describe_datascrip_source_inventory", "search_nav_source_symbols", "trace_nav_recursive_call_graph"}]
elif TOOL_SCOPE == "stage7":
    SELECTED_TOOLS = [
        ("analyze_nav_entrypoint_call_graph", {"company": "datascrip", "query": "Sales-Post",
                                      "max_depth": 1, "max_nodes": 100, "limit": 2}),
        ("analyze_nav_entrypoint_call_graph", {"company": "datascrip", "query": "Whse.-Post Shipment",
                                      "max_depth": 1, "max_nodes": 100, "limit": 2}),
    ]
elif TOOL_SCOPE == "stage9":
    SELECTED_TOOLS = [
        ("discover_nav_entrypoint_candidates", {"company": "datascrip", "query": "Sales-Post"}),
        ("lookup_nav_object_metadata", {"company": "datascrip", "target": "Sales-Post"}),
        ("read_nav_object_cal_source", {"company": "datascrip", "target": "Sales-Post", "start_line": 1, "end_line": 35, "max_chars": 1600}),
        ("find_nav_direct_callees", {"company": "datascrip", "target": "Sales-Post"}),
        ("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Sales-Post", "max_depth": 0, "max_nodes": 5000, "timeout_seconds": 60, "reuse_checkpoint": True}),
        ("trace_nav_recursive_call_graph", {"company": "datascrip", "target": "Sales-Post", "max_depth": 0, "max_nodes": 5000, "timeout_seconds": 60, "reuse_checkpoint": True}),
        ("discover_nav_entrypoint_candidates", {"company": "datascrip", "query": "warehouse posting"}),
        ("read_nav_object_cal_source", {"company": "datascrip", "target": "Whse.-Post Shipment", "start_line": 1, "end_line": 110, "max_chars": 12000}),
        ("read_nav_object_cal_source", {"company": "datascrip", "target": "Whse.-Post Receipt", "start_line": 1, "end_line": 110, "max_chars": 12000}),
        ("find_nav_direct_callees", {"company": "datascrip", "target": "Whse.-Post Shipment"}),
        ("discover_nav_entrypoint_candidates", {"company": "datascrip", "query": "posting order gudang WMS"}),
    ]
elif TOOL_SCOPE == "all":
    SELECTED_TOOLS = TOOLS
else:
    raise ValueError("MCP_TOOL_SCOPE must be critical, stage7, stage9 or all")

lines: list[str] = []
passed = 0
failed = 0


def log(value: str = "") -> None:
    lines.append(str(value))


def parse_response(body: str, content_type: str) -> dict | None:
    """Accept normal JSON or Streamable HTTP SSE data events."""
    try:
        value = json.loads(body)
        if isinstance(value, dict) and ("result" in value or "error" in value):
            return value
    except (json.JSONDecodeError, TypeError):
        pass

    # A Streamable HTTP response may contain one or more SSE data events.
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if line.startswith("data:"):
            candidate = line[5:].strip()
            try:
                value = json.loads(candidate)
                if isinstance(value, dict) and ("result" in value or "error" in value):
                    return value
            except json.JSONDecodeError:
                continue
    return None


def request(payload: dict) -> tuple[int, str, str, dict | None]:
    encoded = json.dumps(payload).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
    }
    req = urllib.request.Request(MCP_URL, data=encoded, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=180) as response:
            status = response.status
            content_type = response.headers.get("Content-Type", "")
            body = response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        status = exc.code
        content_type = exc.headers.get("Content-Type", "") if exc.headers else ""
        body = exc.read().decode("utf-8", errors="replace")
    except Exception as exc:  # preserve failure details in report
        return 0, "", f"{type(exc).__name__}: {exc}", None

    return status, content_type, body, parse_response(body, content_type)


def wait_for_expected_deployment() -> bool:
    expected = os.environ.get("EXPECTED_DEPLOYMENT_SHA", "").strip()
    if not expected:
        log("DEPLOYMENT CHECK: skipped (EXPECTED_DEPLOYMENT_SHA is unset)")
        return True

    log("\n" + "=" * 72)
    log("WAIT FOR EXPECTED DEPLOYMENT")
    log(f"Expected commit: {expected}")
    deadline = time.monotonic() + 720
    attempt = 0
    while time.monotonic() < deadline:
        attempt += 1
        req = urllib.request.Request(
            MCP_URL,
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "x-nav-mcp-health-check": "1",
                "Accept": "application/json",
            },
            method="GET",
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as response:
                payload = json.loads(response.read().decode("utf-8"))
            deployed = payload.get("commit_sha", "")
            log(f"Deployment check {attempt}: status={payload.get('status')} commit={deployed or '(empty)'}")
            if payload.get("status") == "ok" and deployed == expected:
                log("DEPLOYMENT CHECK: PASS")
                return True
        except Exception as exc:
            log(f"Deployment check {attempt}: waiting ({type(exc).__name__}: {exc})")
        time.sleep(10)

    log("DEPLOYMENT CHECK: FAIL - expected deployment did not become ready within 12 minutes")
    return False

def main() -> int:
    global passed, failed

    log("NAV2015 REMOTE MCP SMOKE TEST")
    log(f"Date UTC : {datetime.now(timezone.utc).isoformat()}")
    log(f"Endpoint : {MCP_URL}")
    log(f"Tool scope: {TOOL_SCOPE}")
    log(f"Tools selected: {len(SELECTED_TOOLS)}")
    log(f"Tools registered expected: {len(TOOLS)}")
    log("=" * 72)

    if not MCP_URL or not TOKEN:
        log("FATAL: MCP_URL or NAV_MCP_BEARER_TOKEN is missing.")
        OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("Endpoint or authentication secret is missing; see report")
        return 2

    if not wait_for_expected_deployment():
        OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("Expected deployment was not ready; report saved.")
        return 1

    # Initialize the MCP connection.
    log("\n" + "=" * 72)
    log("MCP INITIALIZE")
    init_payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "nav2015-github-actions-smoke-test", "version": "1.0.0"},
        },
    }
    status, content_type, body, parsed = request(init_payload)
    log(f"HTTP STATUS: {status}")
    log(f"CONTENT TYPE: {content_type}")
    log("RAW RESPONSE:")
    log(body)
    if status < 200 or status >= 300 or not parsed or "result" not in parsed:
        log("INITIALIZE: FAIL")
        OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("MCP initialize failed; report saved.")
        return 1
    log("INITIALIZE: PASS")

    # Confirm tool registration; record this independently of tool-call results.
    log("\n" + "=" * 72)
    log("MCP TOOLS LIST")
    list_payload = {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
    status, content_type, body, parsed = request(list_payload)
    log(f"HTTP STATUS: {status}")
    log(f"CONTENT TYPE: {content_type}")
    log("RAW RESPONSE:")
    log(body)
    listed_tools = []
    if parsed and isinstance(parsed.get("result"), dict):
        listed_tools = parsed["result"].get("tools", [])
    log(f"REGISTERED TOOL COUNT: {len(listed_tools)}")
    expected_names = {name for name, _ in TOOLS}
    actual_names = {tool.get("name") for tool in listed_tools if isinstance(tool, dict)}
    missing_names = sorted(expected_names - actual_names)
    if status < 200 or status >= 300 or missing_names:
        log(f"TOOLS LIST: FAIL (missing required tools: {missing_names}; registered {len(listed_tools)})")
        failed += 1
    else:
        log("TOOLS LIST: PASS")
        passed += 1

    # Run every tool even if an earlier call fails.
    for index, (name, arguments) in enumerate(SELECTED_TOOLS, start=10):
        log("\n" + "=" * 72)
        log(f"TOOL: {name}")
        payload = {
            "jsonrpc": "2.0",
            "id": index,
            "method": "tools/call",
            "params": {"name": name, "arguments": arguments},
        }
        log("REQUEST:")
        log(json.dumps(payload, ensure_ascii=False, indent=2))

        status, content_type, body, parsed = request(payload)
        log(f"HTTP STATUS: {status}")
        log(f"CONTENT TYPE: {content_type}")
        log("RAW RESPONSE:")
        log(body)

        error_reason = None
        if status < 200 or status >= 300:
            error_reason = f"HTTP {status}"
        elif parsed is None:
            error_reason = "Invalid MCP response (body is neither JSON-RPC JSON nor parseable SSE)"
        elif "error" in parsed:
            error_reason = f"JSON-RPC error: {parsed['error']}"
        elif not isinstance(parsed.get("result"), dict):
            error_reason = "Missing JSON-RPC result"
        elif parsed["result"].get("isError") is True:
            texts = [
                item.get("text", "")
                for item in parsed["result"].get("content", [])
                if isinstance(item, dict)
            ]
            error_reason = "MCP tool error: " + "\n".join(texts)
        else:
            structured = parsed["result"].get("structuredContent")
            if isinstance(structured, dict) and structured.get("status") == "error":
                error_reason = "Tool returned error envelope: " + json.dumps(structured.get("error"), ensure_ascii=False)

        if not error_reason and name in {"read_nav_object_cal_source", "read_nav_procedure_cal_source", "inspect_nav_object_structure"}:
            envelope = parsed["result"].get("structuredContent", {})
            evidence = envelope.get("result", {}) if isinstance(envelope, dict) else {}
            if envelope.get("status") != "success":
                error_reason = "Source audit tool did not return a success envelope"
            elif name == "read_nav_object_cal_source" and (
                not evidence.get("source_sha256") or not evidence.get("source_citation")
                or not evidence.get("source")
            ):
                error_reason = "Object source is missing source hash, citation or source text"
            elif name == "read_nav_procedure_cal_source" and (
                not evidence.get("procedure", {}).get("signature")
                or not evidence.get("source_citation") or not evidence.get("source")
            ):
                error_reason = "Procedure source is missing signature, citation or source text"
            elif name == "inspect_nav_object_structure" and (
                not evidence.get("source", {}).get("sha256")
                or not evidence.get("counts", {}).get("procedures")
            ):
                error_reason = "Object audit is missing source provenance or procedure inventory"

        if not error_reason and name == "analyze_nav_entrypoint_call_graph":
            envelope = parsed["result"].get("structuredContent", {})
            evidence = envelope.get("result", {}) if isinstance(envelope, dict) else {}
            processes = evidence.get("processes", []) if isinstance(evidence, dict) else []
            if envelope.get("status") != "success" or evidence.get("status") != "found":
                error_reason = "Business process analysis did not resolve a real Datascrip process"
            elif evidence.get("runtime_executed") is not False or evidence.get("evidence_policy") != "indexed_source_only":
                error_reason = "Business process analysis incorrectly asserts runtime evidence"
            elif not processes or not all(
                isinstance(p.get("source_evidence"), dict)
                and p["source_evidence"].get("file")
                and isinstance(p["source_evidence"].get("line"), int)
                and p["source_evidence"]["line"] > 0
                and isinstance(p.get("steps"), list)
                and p.get("visited_count", 0) <= arguments.get("max_nodes", 100)
                for p in processes
            ):
                error_reason = "Business process analysis lacks source provenance or bounded traversal"

        if not error_reason and name == "discover_nav_entrypoint_candidates":
            envelope = parsed["result"].get("structuredContent", {})
            evidence = envelope.get("result", {}) if isinstance(envelope, dict) else {}
            candidates = evidence.get("candidates", []) if isinstance(evidence, dict) else []
            if envelope.get("status") != "success" or evidence.get("status") != "found":
                error_reason = "Business discovery did not find a source-indexed NAV process"
            elif not candidates or not all(
                isinstance(item.get("source_evidence"), dict)
                and item["source_evidence"].get("file")
                and isinstance(item["source_evidence"].get("line"), int)
                and item["source_evidence"]["line"] > 0
                for item in candidates
            ):
                error_reason = "Business discovery candidates lack source-file and line provenance"

        if error_reason:
            log(f"STATUS: FAIL - {error_reason}")
            failed += 1
        else:
            log("STATUS: PASS")
            passed += 1

        # Avoid sending a burst of requests to the serverless endpoint.
        time.sleep(0.25)

    log("\n" + "=" * 72)
    log("FINAL SUMMARY")
    log("=" * 72)
    log(f"Tool calls             : {len(SELECTED_TOOLS)}")
    log(f"Tools-list check       : included in total checks")
    log(f"Passed checks          : {passed}")
    log(f"Failed checks          : {failed}")
    log(f"Report                 : {OUTPUT}")
    log("FINAL RESULT            : " + ("PASS" if failed == 0 else "FAIL"))

    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[-12:]))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
