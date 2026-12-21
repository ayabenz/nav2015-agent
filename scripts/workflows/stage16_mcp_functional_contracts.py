"""Stage 16 bounded authenticated MCP functional-contract probe."""
import ast
import json
import os
import pathlib
import time
import time
import urllib.error
import urllib.request

ENDPOINTS = {
    "production": "https://nav2015-agent-production.up.railway.app/",
    "staging": "https://nav2015-agent-staging.up.railway.app/",
}
# Representative read-only calls across retrieval, source, graph and registry.
CASES = {
    "describe_datascrip_source_inventory": {},
    "list_nav_specialist_capabilities": {},
    "list_reconstruction_artifacts": {},
    "list_candidate_analysis_reports": {"limit": 2},
    "search_business_knowledge": {"query": "sales order posting", "limit": 2},
    "get_analysis_coverage": {"process": "__invalid_stage16_process__"},
    "get_business_process_reconstruction": {"process": "__invalid_stage16_process__"},
    "search_nav_source_symbols": {"company": "datascrip", "query": "Sales-Post"},
    "lookup_nav_object_metadata": {"company": "datascrip", "target": "Codeunit 80"},
}

# Remaining 22 registered tools; bounded existing source and canonical artifact references.
REMAINING = {
    "search_reconstruction_sections": {"query": "sales order", "limit": 1, "max_chars": 500},
    "retrieve_business_evidence": {"query": "sales order", "limit": 1, "max_chars": 500},
    "orchestrate_business_process": {"query": "sales order", "company": "datascrip", "inspect_source": False, "max_steps": 1, "max_source_reads": 0},
    "get_reconstruction_artifact": {"artifact_id": "datascrip:bpr:sales_order", "max_chars": 500},
    "discover_nav_entrypoint_candidates": {"company": "datascrip", "query": "sales order"},
    "analyze_nav_entrypoint_call_graph": {"company": "datascrip", "query": "sales order", "max_depth": 1, "max_nodes": 5, "limit": 1},
    "lookup_nav_procedure_metadata": {"company": "datascrip", "target": "Codeunit 80"},
    "read_nav_object_cal_source": {"company": "datascrip", "target": "Codeunit 80", "start_line": 1, "end_line": 12, "max_chars": 600},
    "read_nav_procedure_cal_source": {"company": "datascrip", "target": "Codeunit 80", "max_chars": 600},
    "inspect_nav_object_structure": {"company": "datascrip", "target": "Codeunit 80"},
    "find_nav_direct_callers": {"company": "datascrip", "target": "Codeunit 80"},
    "find_nav_direct_callees": {"company": "datascrip", "target": "Codeunit 80"},
    "trace_nav_transitive_callers": {"company": "datascrip", "target": "Codeunit 80"},
    "find_nav_table_references": {"company": "datascrip", "target": "Table 36"},
    "analyze_nav_procedure_conditions": {"company": "datascrip", "target": "Codeunit 80"},
    "trace_nav_bounded_call_paths": {"company": "datascrip", "target": "Codeunit 80"},
    "trace_nav_recursive_call_graph": {"company": "datascrip", "target": "Codeunit 80", "max_depth": 1, "max_nodes": 5, "timeout_seconds": 8, "include_source": False, "reuse_checkpoint": True},
    "search_nav_object_source_previews": {"company": "datascrip", "query": "sales", "limit": 1, "max_chars": 500},
    "inspect_nav_call_graph_checkpoint": {"company": "datascrip", "target": "Codeunit 80"},
    "delegate_nav_source_analysis": {"company": "datascrip", "intent": "object_details", "target": "Codeunit 80"},
    "delegate_nav_issue_diagnosis": {"company": "datascrip", "issue": "Inspect source-backed posting behavior", "target": "Codeunit 80"},
    "read_candidate_analysis_report": {"candidate_id": "datascrip:missing-stage16-probe"},
}

def request(endpoint, token, id, method, params, timeout=100):
    payload = {"jsonrpc": "2.0", "id": id, "method": method, "params": params}
    headers = {"Authorization": "Bearer " + token, "Accept": "application/json, text/event-stream", "Content-Type": "application/json"}
    with urllib.request.urlopen(urllib.request.Request(endpoint, data=json.dumps(payload).encode(), headers=headers, method="POST"), timeout=timeout) as response:
        assert response.status == 200
        raw = response.read()
    try:
        result = json.loads(raw)
    except ValueError:
        result = next(json.loads(line[5:].strip()) for line in raw.decode().splitlines() if line.startswith("data:"))
    assert result.get("id") == id, "JSON-RPC ID mismatch"
    return result

def main():
    token = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
    assert token, "Missing authorized MCP secret"
    tree = ast.parse(pathlib.Path("src/nav_ai/mcp_server.py").read_text())
    functions = {n.name: n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and any(isinstance(d, ast.Call) and isinstance(d.func, ast.Name) and d.func.id == "tool" for d in n.decorator_list)}
    report = {"scope": "stage16_bounded_authenticated_mcp_functional_contracts", "source_tool_count": len(functions), "environments": {}}
    for env, endpoint in ENDPOINTS.items():
        result = {"tools": {}, "schema": {}, "status": "pending"}
        report["environments"][env] = result
        try:
            init = request(endpoint, token, 1, "initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "stage16-functional-contracts", "version": "1"}})
            assert init.get("result", {}).get("serverInfo"), "initialize failed"
            listing = request(endpoint, token, 2, "tools/list", {})
            tools = {t["name"]: t for t in listing["result"]["tools"]}
            assert set(tools) == set(functions), "tool name mismatch"
            for name, t in tools.items():
                schema = t["inputSchema"]
                assert schema.get("type") == "object", name
                required = schema.get("required", [])
                assert isinstance(required, list) and all(k in schema.get("properties", {}) for k in required), name
                source_args = {a.arg for a in functions[name].args.args}
                assert set(required).issubset(source_args), name
                assert set(schema.get("properties", {})).issubset(source_args), name
                result["schema"][name] = {"required": required, "property_count": len(schema.get("properties", {})), "status": "passed"}
            # Stage16.4: verify all eight persisted business-process artifacts and candidate/global lineage.
            processes = ("sales_order", "purchase_order", "warehouse", "sales_return", "p2b", "purchase_return", "general_journal", "cross_cutting")
            items = {}
            for idx, process in enumerate(processes, start=30):
                response = request(endpoint, token, idx, "tools/call", {"name": "get_reconstruction_artifact", "arguments": {"artifact_id": "datascrip:bpr:" + process, "max_chars": 1200}}, timeout=25)
                body = response.get("result", {})
                payload = body.get("structuredContent") or {}
                assert not body.get("isError") and payload.get("status") == "success", (process, payload.get("status"))
                assert payload.get("artifact_sha256") and payload.get("source_sha"), process
                items[process] = {"artifact_sha256": payload["artifact_sha256"], "source_sha": payload["source_sha"], "generation": payload.get("knowledge_generation")}
            assert len({v["source_sha"] for v in items.values()}) == 1, "mixed BPR source lineage"
            assert len({v["generation"] for v in items.values()}) == 1, "mixed BPR generation"
            response = request(endpoint, token, 60, "tools/call", {"name": "read_candidate_analysis_report", "arguments": {"candidate_id": "Codeunit 103"}}, timeout=25)
            body = response.get("result", {})
            candidate = body.get("structuredContent") or {}
            assert not body.get("isError") and candidate.get("status") == "success"
            result["business_portfolio"] = {"processes": items, "candidate_status": candidate.get("status"), "candidate_generation": candidate.get("knowledge_generation")}
            result["status"] = "diagnostic_complete"
            # A missing required field must not be accepted as a successful call.
            invalid = request(endpoint, token, 50, "tools/call", {"name": "lookup_nav_object_metadata", "arguments": {}})
            assert "error" in invalid or invalid.get("result", {}).get("isError") is True, "missing required args unexpectedly accepted"
            result["invalid_required_args"] = "rejected"
            # Unauthorized transport must reject without disclosing secrets.
            try:
                urllib.request.urlopen(urllib.request.Request(endpoint, data=b'{}', headers={"Content-Type": "application/json"}, method="POST"), timeout=15)
                raise AssertionError("unauthorized request accepted")
            except urllib.error.HTTPError as exc:
                assert exc.code == 401, f"expected 401, got {exc.code}"
            result["unauthorized_http"] = 401
            result["status"] = "diagnostic_complete"
        except Exception as exc:
            result["status"] = "failed"
            result["error_type"] = type(exc).__name__
            result["detail"] = str(exc)[:180]
        print(env, result["status"], "business_portfolio", json.dumps(result.get("business_portfolio", {})))
    report["status"] = "diagnostic_complete" if all(v["status"] == "diagnostic_complete" for v in report["environments"].values()) else "partial_or_failed"
    pathlib.Path("stage16-mcp-functional-contracts.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    assert all(v["status"] == "diagnostic_complete" for v in report["environments"].values()), "Diagnostic request failed"

if __name__ == "__main__":
    main()
