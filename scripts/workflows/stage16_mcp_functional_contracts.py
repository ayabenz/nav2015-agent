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
            # Stage16.4 acceptance: compare canonical manifest identity, retrieved digest, and complete citation coverage.
            calls = {
                "list_reconstruction_artifacts": {},
                "get_reconstruction_artifact": {"artifact_id": "datascrip:bpr:sales_order", "max_chars": 1500},
                "get_business_process_reconstruction": {"process": "sales_order", "max_chars": 1500},
                "retrieve_business_evidence": {"query": "sales order posting", "limit": 2, "max_chars": 1500},
                "search_reconstruction_sections": {"query": "sales order", "limit": 2, "max_chars": 1500},
                "get_analysis_coverage": {"process": "sales_order", "max_citations": 200},
                "get_reconstruction_artifact_missing": {"artifact_id": "datascrip:bpr:__missing_stage16__", "max_chars": 1500},
            }
            values = {}
            for idx, (label, args) in enumerate(calls.items(), start=10):
                name = "get_reconstruction_artifact" if label.endswith("_missing") else label
                response = request(endpoint, token, idx, "tools/call", {"name": name, "arguments": args}, timeout=30)
                body = response.get("result", {})
                assert not body.get("isError"), label
                values[label] = body.get("structuredContent") or {}
            manifest = values["list_reconstruction_artifacts"]
            artifacts = manifest.get("artifacts", [])
            entry = next(x for x in artifacts if x.get("artifact_id") == "datascrip:bpr:sales_order")
            direct = values["get_reconstruction_artifact"]
            process = values["get_business_process_reconstruction"]
            evidence = values["retrieve_business_evidence"]["evidence"][0]
            section = values["search_reconstruction_sections"]
            coverage = values["get_analysis_coverage"]
            expected_digest = entry["digest_sha256"]
            assert all(x.get("status") == "success" for x in (manifest, direct, process, section, coverage, values["retrieve_business_evidence"]))
            assert evidence["artifact_sha256"] == section["artifact_sha256"] == expected_digest, "BPR artifact digest mismatch"
            assert evidence["source_sha"] == section["source_sha"] == entry["source_sha"], "BPR source SHA mismatch"
            assert evidence["analysis_fingerprint"] == entry["analysis_fingerprint"], "BPR analysis lineage mismatch"
            assert direct["content"] == process["content"], "BPR reader content mismatch"
            assert coverage["checked"] == coverage["total_citations"] == coverage["verified_source_spans"] == 119
            assert coverage["unverified_source_spans"] == 0 and coverage["truncated"] is False
            assert coverage["runtime_verified"] is False and evidence["runtime_verified"] is False
            assert values["get_reconstruction_artifact_missing"].get("status") != "success", "missing artifact incorrectly accepted"
            generations = sorted({x.get("knowledge_generation", "") for x in values.values() if x.get("knowledge_generation")})
            assert len(generations) == 1, "mixed knowledge generations"
            result["business_lineage"] = {"artifact_id": entry["artifact_id"], "artifact_sha256": expected_digest, "source_sha": entry["source_sha"], "source_zip_sha256": entry["source_zip_sha256"], "analysis_fingerprint": entry["analysis_fingerprint"], "verified_citations": coverage["verified_source_spans"], "unverified_citations": coverage["unverified_source_spans"], "missing_artifact_status": values["get_reconstruction_artifact_missing"].get("status"), "knowledge_generation": generations[0]}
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
        print(env, result["status"], "business_lineage", json.dumps(result.get("business_lineage", {})))
    report["status"] = "passed" if all(v["status"] == "passed" for v in report["environments"].values()) else "partial_or_failed"
    pathlib.Path("stage16-mcp-functional-contracts.json").write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    assert all(v["status"] == "diagnostic_complete" for v in report["environments"].values()), "Diagnostic request failed"

if __name__ == "__main__":
    main()
