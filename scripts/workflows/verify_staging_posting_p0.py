"""Authenticated staging-only posting retrieval contract smoke test.

Never log private NAV C/AL lines, tokens, or full answers.
"""
import json
import os
from pathlib import Path

from evaluate_staging_mcp_answers import tool


def main():
    token = os.environ["NAV_MCP_BEARER_TOKEN"]
    if len(token) < 24:
        raise RuntimeError("staging token absent")
    observations = {}
    for ordinal, (name, arguments) in enumerate([
        ("get_object_source", {"company": "datascrip", "target": "Codeunit 80",
                               "start_line": 1, "end_line": 8, "max_chars": 2000}),
        ("get_procedure_source", {"company": "datascrip",
                                  "target": "Codeunit 80.OnRun", "max_chars": 2000}),
        ("orchestrate_business_process", {"query": "Jelaskan alur proses posting Sales Order di Datascrip",
                                          "max_steps": 8, "max_source_reads": 3})
    ], 101):
        response = tool(token, name, arguments, ordinal)
        data = response.get("data") or {}
        if response.get("error") or not isinstance(data, dict):
            raise RuntimeError(name + " failed (response unavailable)")
        if name == "orchestrate_business_process":
            contract = data.get("answer_contract") or {}
            if contract.get("complete_answer_ready") is not False:
                raise RuntimeError("incomplete Sales Order process incorrectly marked complete")
            graph = data.get("graph_correlation_diagnostics") or {}
            roots = graph.get("indexed_roots") or []
            normalized_roots = {str(root).lower().split(".", 1)[0].replace(" ", "")
                                for root in roots}
            if not {"codeunit80", "codeunit50081"}.issubset(normalized_roots):
                raise RuntimeError("Sales posting source root family missing")
            if any(str(root).lower().startswith("codeunit 90.") for root in roots):
                raise RuntimeError("sales_order selected purchase posting root")
            native = (data.get("evidence_consumption") or {}).get("native_candidate_evidence") or {}
            if not native:
                native = data.get("native_candidate_evidence") or {}
            if native.get("status") != "correlated" or not native.get("matches"):
                raise RuntimeError("native candidate evidence not correlated: " + str(native.get("status")))
            observations["sales_flow"] = {"root_count": len(roots),
                                           "native_status": native["status"],
                                           "native_matches": len(native["matches"]),
                                           "complete_process_coverage": bool(
                                               (data.get("coverage") or {}).get("complete_process_coverage"))}
            continue
        # Source tools return a typed tool-envelope or direct parsed result,
        # depending on deployment contract.
        payload = data.get("result", data) if data.get("status") == "success" else data
        if not isinstance(payload, dict) or not payload.get("source_citation") or not payload.get("source"):
            raise RuntimeError(name + " returned no cited original source")
        if payload.get("runtime_executed") is not False:
            raise RuntimeError(name + " claimed runtime execution")
        observations[name] = {"source_cited": True, "runtime_verified": False}
    Path("mcp-staging-posting-p0-p2.json").write_text(json.dumps({
        "status": "pass", "scope": "read_only_staging_retrieval",
        "results": observations}, indent=2) + "\n", encoding="utf-8")
    print("STAGING_POSTING_P0_SOURCE_GRAPH_NATIVE_PASS")


if __name__ == "__main__":
    main()
