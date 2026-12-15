"""Stage 16 bounded authenticated MCP functional-contract probe."""
import ast
import json
import os
import pathlib
import urllib.error
import urllib.request

ENDPOINTS = {
    "production": "https://nav2015-agent-production.up.railway.app/",
    "staging": "https://nav2015-agent-staging.up.railway.app/",
}
# Representative read-only calls across retrieval, source, graph and registry.
CASES = {
    "get_datascrip_context": {},
    "list_specialized_agents": {},
    "list_reconstruction_artifacts": {},
    "list_candidate_results": {"limit": 2},
    "search_business_knowledge": {"query": "sales order posting", "limit": 2},
    "get_analysis_coverage": {"process": "__invalid_stage16_process__"},
    "get_business_process_reconstruction": {"process": "__invalid_stage16_process__"},
    "search_symbols": {"company": "datascrip", "query": "Sales-Post"},
    "get_object_details": {"company": "datascrip", "target": "Codeunit 80"},
}

# Remaining 22 registered tools; bounded existing source and canonical artifact references.
REMAINING = {
    "search_reconstruction_sections": {"query": "sales order", "limit": 1, "max_chars": 500},
    "retrieve_business_evidence": {"query": "sales order", "limit": 1, "max_chars": 500},
    "orchestrate_business_process": {"query": "sales order", "company": "datascrip", "inspect_source": False, "max_steps": 1, "max_source_reads": 0},
    "get_reconstruction_artifact": {"artifact_id": "datascrip:bpr:sales_order", "max_chars": 500},
    "discover_business_process": {"company": "datascrip", "query": "sales order"},
    "analyze_business_process": {"company": "datascrip", "query": "sales order", "max_depth": 1, "max_nodes": 5, "limit": 1},
    "get_procedure_details": {"company": "datascrip", "target": "Codeunit 80"},
    "get_object_source": {"company": "datascrip", "target": "Codeunit 80", "start_line": 1, "end_line": 12, "max_chars": 600},
    "get_procedure_source": {"company": "datascrip", "target": "Codeunit 80", "max_chars": 600},
    "audit_object": {"company": "datascrip", "target": "Codeunit 80"},
    "find_callers": {"company": "datascrip", "target": "Codeunit 80"},
    "find_callees": {"company": "datascrip", "target": "Codeunit 80"},
    "analyze_impact": {"company": "datascrip", "target": "Codeunit 80"},
    "get_table_usage": {"company": "datascrip", "target": "Table 36"},
    "explain_condition": {"company": "datascrip", "target": "Codeunit 80"},
    "trace_process": {"company": "datascrip", "target": "Codeunit 80"},
    "trace_process_recursive": {"company": "datascrip", "target": "Codeunit 80", "max_depth": 1, "max_nodes": 5, "timeout_seconds": 8, "include_source": False, "reuse_checkpoint": True},
    "search_object_source": {"company": "datascrip", "query": "sales", "limit": 1, "max_chars": 500},
    "get_trace_status": {"company": "datascrip", "target": "Codeunit 80"},
    "run_code_intelligence": {"company": "datascrip", "intent": "object_details", "target": "Codeunit 80"},
    "investigate_nav_issue": {"company": "datascrip", "issue": "Inspect source-backed posting behavior", "target": "Codeunit 80"},
    "get_candidate_result": {"candidate_id": "datascrip:missing-stage16-probe"},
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
            # Stage16.3 acceptance: nonzero real CALL edges, table usage, and immutable graph provenance.
            calls = {
                "find_callees": {"company": "datascrip", "target": "Codeunit 80"},
                "find_callers": {"company": "datascrip", "target": "Codeunit 80"},
                "get_table_usage": {"company": "datascrip", "target": "Table 36"},
                "trace_process_recursive": {"company": "datascrip", "target": "Codeunit 80.AdjustFinalInvWith100PctPrepmt", "max_depth": 2, "max_nodes": 12, "timeout_seconds": 8, "include_source": False, "reuse_checkpoint": True},
            }
            values = {}
            for idx, (name, args) in enumerate(calls.items(), start=10):
                response = request(endpoint, token, idx, "tools/call", {"name": name, "arguments": args}, timeout=30)
                body = response.get("result", {})
                payload = body.get("structuredContent") or {}
                assert not body.get("isError") and payload.get("status") in ("success", "answered"), name
                values[name] = payload
            callees = values["find_callees"]["result"]
            callers = values["find_callers"]["result"]
            table = values["get_table_usage"]["result"]
            trace = values["trace_process_recursive"]["result"]
            assert callees["target"] == callers["target"] == "Codeunit 80"
            assert len(callees.get("evidence", [])) > 0 and len(callers.get("evidence", [])) > 0
            assert any(e.get("node") == "Codeunit 22.CollectValueEntryRelation" for e in callees["evidence"]), "known CALL edge absent"
            assert any(e.get("node") == "Codeunit 5760.PostSourceDocument" for e in callers["evidence"]), "known caller absent"
            assert table["target"] == "Table 36" and any(e.get("table_node") == "Table 36" for e in table.get("evidence", []))
            provenance = trace["budget_provenance"]
            assert provenance["graph_digest"] == "ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6", "graph digest changed"
            assert provenance["source_fingerprint"] == "ed9d032b21575d6ae0737fa806c74940d2827383f038b380292f68bac8d7557a", "source fingerprint changed"
            assert trace["runtime_executed"] is False and provenance["runtime_verified"] is False
            result["graph_provenance"] = {"call_targets": len(callees["evidence"]), "callers": len(callers["evidence"]), "table_usage_evidence": len(table["evidence"]), "graph_digest": provenance["graph_digest"], "source_fingerprint": provenance["source_fingerprint"], "checkpoint_identity": provenance["checkpoint_identity"], "knowledge_generations": sorted({v.get("knowledge_generation", "") for v in values.values()})}
            result["status"] = "diagnostic_complete"
            # A missing required field must not be accepted as a successful call.
            invalid = request(endpoint, token, 50, "tools/call", {"name": "get_object_details", "arguments": {}})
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
        print(env, result["status"], "graph_provenance", json.dumps(result.get("graph_provenance", {})))
    report["status"] = "passed" if all(v["status"] == "passed" for v in report["environments"].values()) else "partial_or_failed"
    pathlib.Path("stage16-mcp-functional-contracts.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    assert all(v["status"] == "diagnostic_complete" for v in report["environments"].values()), "Diagnostic request failed"

if __name__ == "__main__":
    main()
