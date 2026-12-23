from __future__ import annotations

import pytest

pytest.importorskip("mcp")
from starlette.testclient import TestClient

from nav_ai.mcp_http import create_http_app


def _initialize(client: TestClient, token: str):
    return client.post(
        "/",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2025-03-26",
                "capabilities": {},
                "clientInfo": {"name": "nav2015-http-test", "version": "1.0"},
            },
        },
    )


def test_remote_mcp_fails_closed_without_configured_token(monkeypatch):
    monkeypatch.delenv("NAV_MCP_BEARER_TOKEN", raising=False)
    with TestClient(create_http_app()) as client:
        response = client.post("/", json={})
    assert response.status_code == 503
    assert response.json()["error"] == "remote MCP authentication is not configured"


def test_remote_mcp_rejects_missing_or_invalid_bearer_token(monkeypatch):
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "expected-secret")
    with TestClient(create_http_app()) as client:
        missing = client.post("/", json={})
        invalid = client.post(
            "/",
            headers={"Authorization": "Bearer wrong"},
            json={},
        )
    assert missing.status_code == 401
    assert invalid.status_code == 401
    assert invalid.headers["www-authenticate"] == "Bearer"


def test_remote_mcp_health_check_reports_deployed_commit(monkeypatch):
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "health-secret")
    monkeypatch.setenv("NAV_DEPLOYMENT_COMMIT_SHA", "abc123")
    with TestClient(create_http_app()) as client:
        response = client.get(
            "/",
            headers={
                "Authorization": "Bearer health-secret",
                "x-nav-mcp-health-check": "1",
            },
        )
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "commit_sha": "abc123"}

def test_remote_mcp_stateless_get_returns_405_instead_of_opening_idle_sse(monkeypatch):
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "test-secret")
    with TestClient(create_http_app()) as client:
        response = client.get(
            "/",
            headers={
                "Authorization": "Bearer test-secret",
                "Accept": "text/event-stream",
            },
        )
    assert response.status_code == 405
    assert response.headers["allow"] == "POST"
    assert response.json()["error"].startswith("GET is not supported")


def test_remote_mcp_stateless_get_at_root_returns_405(monkeypatch):
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "test-secret")
    with TestClient(create_http_app()) as client:
        response = client.get(
            "/",
            headers={
                "Authorization": "Bearer test-secret",
                "Accept": "text/event-stream",
            },
        )
    assert response.status_code == 405
    assert response.headers["allow"] == "POST"


def test_remote_mcp_initializes_and_lists_existing_tools(monkeypatch):
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "test-secret")
    with TestClient(create_http_app()) as client:
        initialized = _initialize(client, "test-secret")
        assert initialized.status_code == 200
        assert initialized.json()["result"]["serverInfo"]["name"] == "nav2015-agent"

        listed = client.post(
            "/",
            headers={
                "Authorization": "Bearer test-secret",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            json={"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
        )
    assert listed.status_code == 200
    names = {tool["name"] for tool in listed.json()["result"]["tools"]}
    assert {
        "search_nav_source_symbols",
        "delegate_nav_source_analysis",
        "delegate_nav_issue_diagnosis",
        "list_candidate_analysis_reports",
        "read_candidate_analysis_report",
    }.issubset(names)



def test_remote_mcp_accepts_reverse_proxy_api_prefix(monkeypatch):
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "test-secret")
    with TestClient(create_http_app()) as client:
        response = client.post(
            "/api",
            headers={
                "Authorization": "Bearer test-secret",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            json={
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2025-03-26",
                    "capabilities": {},
                    "clientInfo": {"name": "nav2015-api-prefix-test", "version": "1.0"},
                },
            },
        )
    assert response.status_code == 200
    assert response.json()["result"]["serverInfo"]["name"] == "nav2015-agent"


def test_remote_mcp_recursive_tools_end_to_end_with_auth_and_bounded_evidence(monkeypatch, tmp_path):
    """Stage 9: real JSON-RPC HTTP tool invocation through auth and shared contract."""
    from tests.test_agent import _indexes
    data_dir = _indexes(tmp_path)
    source = data_dir / "input" / "demo" / "Codeunit80.txt"
    source.write_text(
        "OBJECT Codeunit 80 Demo\\n{\\n CODE\\n {\\n PROCEDURE PostItemJnlLine();\\n BEGIN\\n END;\\n }\\n}\\n",
        encoding="utf-8")
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "stage9-secret")
    headers = {"Authorization": "Bearer stage9-secret",
               "Content-Type": "application/json", "Accept": "application/json"}
    def invoke(client, name, args, request_id):
        response = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": request_id, "method": "tools/call",
            "params": {"name": name, "arguments": args}})
        assert response.status_code == 200, response.text
        payload = response.json()
        assert "error" not in payload, payload
        result = payload["result"]
        assert not result.get("isError", False), result
        if result.get("structuredContent"):
            return result["structuredContent"]
        import json
        return json.loads(result["content"][0]["text"])
    with TestClient(create_http_app()) as client:
        assert _initialize(client, "stage9-secret").status_code == 200
        denied = client.post("/", headers={**headers, "Authorization": "Bearer invalid"},
            json={"jsonrpc": "2.0", "id": 0, "method": "tools/list"})
        assert denied.status_code == 401
        listed = client.post("/", headers=headers,
            json={"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}})
        names = {item["name"] for item in listed.json()["result"]["tools"]}
        assert {"trace_nav_recursive_call_graph", "search_nav_object_source_previews", "inspect_nav_call_graph_checkpoint", "discover_nav_entrypoint_candidates", "analyze_nav_entrypoint_call_graph"} <= names
        business = invoke(client, "analyze_nav_entrypoint_call_graph",
                          {"company": "demo", "query": "posting", "data_dir": str(data_dir),
                           "max_depth": 1, "max_nodes": 5, "limit": 2}, 20)
        assert business["status"] == "success", business
        assert business["result"]["runtime_executed"] is False
        assert business["result"]["evidence_policy"] == "indexed_source_only"
        args = {"company": "demo", "data_dir": str(data_dir)}
        found = invoke(client, "search_nav_object_source_previews", {**args, "query": "Codeunit 80"}, 2)
        assert found["status"] == "success", found
        assert found["result"]["matches"][0]["source_sha256"]
        trace_args = {**args, "target": "Codeunit 80.PostItemJnlLine",
                      "max_depth": 1, "max_nodes": 5, "include_source": True, "max_chars": 1000}
        first = invoke(client, "trace_nav_recursive_call_graph", trace_args, 3)
        assert first["status"] == "success", first
        assert first["result"]["runtime_executed"] is False
        assert len(__import__("json").dumps(first["result"])) <= 1000
        second = invoke(client, "trace_nav_recursive_call_graph", trace_args, 4)
        assert second["status"] == "success", second
        assert second["result"]["recursive_checkpoint_reused"]
        assert second["result"]["recursive_traversal_zero_work"]
        status = invoke(client, "inspect_nav_call_graph_checkpoint", {**args,
            "target": "Codeunit 80.PostItemJnlLine"}, 5)
        assert status["status"] == "success", status
        assert status["result"]["available"] is True


def test_master_stage1_http_named_target_ambiguity_and_invalid_target(monkeypatch, tmp_path):
    """Authenticated HTTP JSON-RPC preserves typed ambiguity and invalid target failure."""
    import sqlite3
    from .test_agent import _indexes

    data_dir = _indexes(tmp_path)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        for object_type, number in (("Codeunit", 80), ("Page", 60020)):
            db.execute(
                "INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
                "VALUES ('object','Sales-Post',?,?,?,?,?,?,1,1)",
                (number, object_type, number, "Sales-Post", "", "AllObjects.txt"),
            )
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "stage1-secret")
    headers = {
        "Authorization": "Bearer stage1-secret",
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    with TestClient(create_http_app()) as client:
        assert _initialize(client, "stage1-secret").status_code == 200
        def call(target, request_id):
            return client.post("/", headers=headers, json={
                "jsonrpc": "2.0", "id": request_id, "method": "tools/call",
                "params": {"name": "lookup_nav_object_metadata", "arguments": {
                    "company": "demo", "target": target, "data_dir": str(data_dir),
                }},
            })
        ambiguous = call("Sales Post", 11)
        assert ambiguous.status_code == 200
        envelope = ambiguous.json()["result"]["structuredContent"]
        assert envelope["status"] == "error"
        assert envelope["error"]["code"] == "AMBIGUOUS_NAV_TARGET"
        assert len(envelope["error"]["candidates"]) == 2
        invalid = call("Unknown Datascrip Object", 12)
        assert invalid.status_code == 200
        result = invalid.json()["result"]
        assert result["isError"] is True


def test_stage3_http_named_object_and_source_search_parity(monkeypatch, tmp_path):
    import sqlite3
    from .test_agent import _indexes
    data_dir = _indexes(tmp_path)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Sales-Post", 80, "Codeunit", 80, "Sales-Post", "",
                    "Codeunit_80.txt", 1, 200))
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "stage3-secret")
    headers = {"Authorization": "Bearer stage3-secret",
               "Content-Type": "application/json", "Accept": "application/json"}
    with TestClient(create_http_app()) as client:
        assert _initialize(client, "stage3-secret").status_code == 200
        def call(tool, field, value, rid):
            response = client.post("/", headers=headers, json={
                "jsonrpc": "2.0", "id": rid, "method": "tools/call",
                "params": {"name": tool, "arguments": {
                    "company": "demo", "data_dir": str(data_dir), field: value,
                }},
            })
            assert response.status_code == 200
            assert not response.json()["result"].get("isError", False)
            return response.json()["result"]["structuredContent"]
        for tool, field in (("lookup_nav_object_metadata", "target"),
                            ("search_nav_object_source_previews", "query"),
                            ("inspect_nav_call_graph_checkpoint", "target")):
            canonical = call(tool, field, "Codeunit 80", 21)
            named = call(tool, field, "Sales Post", 22)
            assert named == canonical


def test_http_artifact_first_sales_order_tools_list_and_call(monkeypatch):
    """Authenticated HTTP transport serves the committed, checksum-verified report."""
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "artifact-secret")
    headers = {"Authorization": "Bearer artifact-secret",
               "Content-Type": "application/json", "Accept": "application/json"}
    with TestClient(create_http_app()) as client:
        assert _initialize(client, "artifact-secret").status_code == 200
        listed = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 71, "method": "tools/list", "params": {}})
        assert listed.status_code == 200
        assert "get_business_process_reconstruction" in {
            tool["name"] for tool in listed.json()["result"]["tools"]}
        assert "get_analysis_coverage" in {
            tool["name"] for tool in listed.json()["result"]["tools"]}
        discovery_response = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 74, "method": "tools/call",
            "params": {"name": "search_business_knowledge",
                       "arguments": {"query": "jelaskan alur posting order di datascrip"}}})
        assert discovery_response.status_code == 200
        discovered = discovery_response.json()["result"]["structuredContent"]
        assert discovered["status"] == "success"
        assert discovered["results"][0]["artifact_id"] == "datascrip:bpr:sales_order"
        assert discovered["trace_required"] is False
        coverage_response = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 73, "method": "tools/call",
            "params": {"name": "get_analysis_coverage",
                       "arguments": {"process": "invalid_process"}}})
        assert coverage_response.status_code == 200
        assert coverage_response.json()["result"]["structuredContent"]["status"] == "invalid_process"
        response = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 72, "method": "tools/call",
            "params": {"name": "get_business_process_reconstruction",
                       "arguments": {"process": "sales_order", "max_chars": 1200}}})
        assert response.status_code == 200, response.text
        payload = response.json()["result"]
        assert not payload.get("isError", False), payload
        artifact = payload["structuredContent"]
        assert artifact["status"] == "success", artifact
        assert artifact["content"].startswith("# Stage 1 — Sales Order to Cash: source-backed evidence register")
        assert artifact["evidence_class"] == "canonical_source_evidence"
        assert artifact["uri"] == "sales_order_stage1_evidence.md"
        assert artifact["artifact_sha256"]
        assert artifact["runtime_verified"] is False
        assert artifact["truncated"] is True


def test_authenticated_graph_attestation_reports_verified_and_mismatch(monkeypatch, tmp_path):
    import hashlib
    import json
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "attestation-secret")
    graph = tmp_path / "data/depgraph/datascrip/depgraph.db"
    source = tmp_path / "data/input/datascrip/datascrip.zip"
    graph.parent.mkdir(parents=True)
    source.parent.mkdir(parents=True)
    graph.write_bytes(b"verified graph")
    source.write_bytes(b"verified source")
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    graph.with_name("depgraph_manifest.json").write_text(json.dumps({
        "schema_version": 1, "graph_sha256": digest(graph),
        "source_zip_sha256": digest(source)}))
    headers = {"Authorization": "Bearer attestation-secret",
               "x-nav-mcp-health-check": "1", "x-nav-mcp-graph-attestation": "1"}
    with TestClient(create_http_app()) as client:
        verified = client.get("/", headers=headers)
        assert verified.status_code == 200
        assert verified.json()["graph_attestation"] == {
            "status": "verified", "graph_sha256": digest(graph),
            "source_zip_sha256": digest(source)}
        source.write_bytes(b"tampered")
        mismatch = client.get("/", headers=headers)
        assert mismatch.json()["graph_attestation"]["status"] == "mismatch"
        unauthorized = client.get("/", headers={
            "x-nav-mcp-health-check": "1", "x-nav-mcp-graph-attestation": "1"})
        assert unauthorized.status_code == 401


def test_real_datascrip_mcp_orchestration_consumes_promoted_graph_and_canonical_source(monkeypatch):
    """Exercise actual JSON-RPC MCP tool call against committed Datascrip evidence."""
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    assert (root / "data/depgraph/datascrip/depgraph_manifest.json").is_file()
    monkeypatch.chdir(root)
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "real-source-ci-token")
    headers = {"Authorization": "Bearer real-source-ci-token",
               "Content-Type": "application/json", "Accept": "application/json"}
    with TestClient(create_http_app()) as client:
        response = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 37, "method": "tools/call",
            "params": {"name": "orchestrate_business_process", "arguments": {
                "query": "jelaskan alur posting order di datascrip",
                "company": "datascrip", "max_steps": 5, "max_source_reads": 1,
                "inspect_source": True}}})
    assert response.status_code == 200, response.text
    payload = response.json()
    assert "error" not in payload, payload
    tool = payload["result"]
    assert not tool.get("isError"), tool
    result = tool.get("structuredContent") or json.loads(tool["content"][0]["text"])
    assert result["status"] == "success", result
    consumed = result["evidence_consumption"]
    assert consumed["canonical_catalog"]["artifact_ids"] == ["datascrip:bpr:sales_order"], result
    assert consumed["rbp"]["sections"], result
    assert {section["artifact_id"] for section in consumed["rbp"]["sections"]} == {"datascrip:bpr:sales_order"}, result
    assert result["trace_executed"] is False, result
    assert consumed["dependency_graph"]["provenance"]["status"] == "verified", result
    assert consumed["dependency_graph"]["provenance"]["graph_source_verified"] is True, result
    assert consumed["source_objects"]["citations"], result
    # Verify that direct Sales-Post and Warehouse Shipment evidence is not conflated.
    from nav_ai.reconstruction_registry import get_reconstruction_artifact
    narrative = get_reconstruction_artifact(
        "datascrip:bpr:sales_order:narrative",
        "reports/datascrip/business_process", 12000)
    assert narrative["status"] == "success", narrative
    body = narrative.get("content", narrative.get("text", ""))
    assert body, narrative
    assert "Codeunit80" in body and "Codeunit5763" in body, narrative
    assert "SalesPost.RUN(SalesHeader)" in body, narrative
    assert "Warehouse path (alternative entrypoint)" in body, narrative
    assert result["runtime_verified"] is False


def test_real_datascrip_direct_and_warehouse_posting_source_line_evidence():
    """Check branch-specific cited C/AL lines in the real source archive, not narrative text alone."""
    import zipfile
    from pathlib import Path
    source_zip = Path(__file__).resolve().parents[1] / "data/input/datascrip/datascrip.zip"
    assert source_zip.is_file()
    with zipfile.ZipFile(source_zip) as archive:
        def source_line(object_name, number):
            lines = archive.read("codeunit/" + object_name + ".txt").decode(
                "utf-8-sig", errors="replace").splitlines()
            assert len(lines) >= number, (object_name, number, len(lines))
            return lines[number - 1].strip()

        # Direct posting: flags are checked in CU80; distinct custom wrappers
        # explicitly select invoice-only versus ship-only before invoking Sales-Post.
        assert "Ship" in source_line("Codeunit50082", 43)
        assert "Invoice" in source_line("Codeunit50082", 44)
        assert "SalesPost.RUN" in source_line("Codeunit50082", 58)
        assert "Ship" in source_line("Codeunit50081", 50)
        assert "Invoice" in source_line("Codeunit50081", 51)
        assert "SalesPost.RUN" in source_line("Codeunit50081", 100)
        # Warehouse path is a separate entrypoint, converging on Sales-Post.
        assert "SalesPost.RUN" in source_line("Codeunit5763", 390)
        assert "WhseShptLine.GET" in source_line("Codeunit7307", 549)
        assert "INSERT" in source_line("Codeunit80", 656)


def test_real_datascrip_mcp_warehouse_ambiguity_and_bounded_source_reads(monkeypatch):
    """Real HTTP MCP query must preserve both canonical posting paths and budgets."""
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(root)
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "warehouse-ci-token")
    with TestClient(create_http_app()) as client:
        response = client.post("/", headers={
            "Authorization": "Bearer warehouse-ci-token",
            "Content-Type": "application/json", "Accept": "application/json"}, json={
                "jsonrpc": "2.0", "id": 38, "method": "tools/call",
                "params": {"name": "orchestrate_business_process", "arguments": {
                    "query": "posting order WMS", "company": "datascrip",
                    "max_steps": 3, "max_source_reads": 1, "inspect_source": True}}})
    assert response.status_code == 200, response.text
    tool = response.json()["result"]
    assert not tool.get("isError"), tool
    result = tool.get("structuredContent") or json.loads(tool["content"][0]["text"])
    assert result["status"] == "success", result
    assert result["ambiguous"] is True, result
    assert result["related_paths"] == ["sales_order", "warehouse"], result
    assert len(result["steps"]) <= 3, result
    assert result["source_reads"] <= 1, result
    assert result["answer_gate"]["intent"] == "business_process", result
    assert result["evidence_consumption"]["canonical_catalog"]["artifact_ids"], result
    assert result["trace_executed"] is False, result
    assert result["runtime_verified"] is False, result


def test_real_datascrip_mcp_unknown_process_fails_closed(monkeypatch):
    """Unknown business question must not fabricate canonical artifacts or trace."""
    import json
    from pathlib import Path
    monkeypatch.chdir(Path(__file__).resolve().parents[1])
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "unknown-process-ci-token")
    with TestClient(create_http_app()) as client:
        response = client.post("/", headers={
            "Authorization": "Bearer unknown-process-ci-token",
            "Content-Type": "application/json", "Accept": "application/json"}, json={
                "jsonrpc": "2.0", "id": 39, "method": "tools/call",
                "params": {"name": "orchestrate_business_process", "arguments": {
                    "query": "unknown private workflow", "company": "datascrip",
                    "max_steps": 3, "max_source_reads": 1, "inspect_source": True}}})
    assert response.status_code == 200, response.text
    tool = response.json()["result"]
    assert not tool.get("isError"), tool
    result = tool.get("structuredContent") or json.loads(tool["content"][0]["text"])
    assert result["status"] == "unresolved", result
    assert result["steps"] == [], result
    assert result["trace_executed"] is False, result
    assert result["runtime_verified"] is False, result
    assert result["answer_ready"] is False, result
    assert result["server_evidence_policy"] == "incomplete_evidence_fail_closed", result
    assert result["evidence_consumption"]["canonical_catalog"]["artifact_ids"] == [], result


def test_real_datascrip_canonical_aliases_and_bounded_large_artifact():
    """Use real canonical artifacts for custom NAV aliases and pagination."""
    from pathlib import Path
    from nav_ai.reconstruction_search import search_reconstructions
    from nav_ai.reconstruction_registry import get_reconstruction_artifact
    root = Path(__file__).resolve().parents[1] / "reports/datascrip/business_process"
    for alias, process in (("Gen. Journal Line", "general_journal"),
                           ("Purch.-Post", "purchase_order"),
                           ("owner transfer", "p2b")):
        result = search_reconstructions(alias, str(root))
        assert any(x["process"] == process and x["status"] == "success"
                   for x in result["results"]), (alias, result)
    first = get_reconstruction_artifact("datascrip:bpr:sales_order", str(root), 1000)
    assert first["status"] == "success", first
    assert first["truncated"] is True, first
    assert first["next_offset"] == 1000, first
    second = get_reconstruction_artifact("datascrip:bpr:sales_order", str(root), 1000, 1000)
    assert second["status"] == "success", second
    assert second["offset"] == 1000 and second["content"] != first["content"], second
    assert first["artifact_sha256"] == second["artifact_sha256"]


def test_real_datascrip_dynamic_dispatch_and_partial_claims_are_not_runtime_proof():
    """Real source-derived graph cannot prove dynamic dispatch or runtime branches."""
    from pathlib import Path
    from nav_ai.business_process_orchestrator import orchestrate_business_process
    root = str(Path(__file__).resolve().parents[1] / "reports/datascrip/business_process")
    result = orchestrate_business_process("posting order", root, max_steps=20)
    assert result["status"] == "success", result
    assert result["runtime_verified"] is False
    assert result["multi_source_complete"] is False
    assert result["coverage"]["complete_process_coverage"] is False
    assert result["coverage"]["claims_semantically_verified"] == 0
    assert result["coverage"]["claims_returned"] > 0
    assert all(not claim["semantic_verified"] for step in result["steps"]
               for claim in step["claims"])
    assert all(claim["verification_scope"] == "excerpt_token_only"
               for step in result["steps"] for claim in step["claims"])
    assert result["trace_executed"] is False


def test_real_datascrip_mcp_natural_language_citations_are_bounded_and_source_backed(monkeypatch):
    """End-to-end MCP response must cite canonical report, real source, and graph provenance."""
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(root)
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "canonical-e2e-ci-token")
    with TestClient(create_http_app()) as client:
        response = client.post("/", headers={
            "Authorization": "Bearer canonical-e2e-ci-token",
            "Content-Type": "application/json", "Accept": "application/json"}, json={
                "jsonrpc": "2.0", "id": 42, "method": "tools/call",
                "params": {"name": "orchestrate_business_process", "arguments": {
                    "query": "jelaskan alur posting order di datascrip",
                    "company": "datascrip", "max_steps": 8,
                    "max_source_reads": 2, "inspect_source": True}}})
    assert response.status_code == 200, response.text
    tool = response.json()["result"]
    assert not tool.get("isError"), tool
    result = tool.get("structuredContent") or json.loads(tool["content"][0]["text"])
    assert result["status"] == "success", result
    assert result["steps"] and len(result["steps"]) <= 8, result
    assert result["source_reads"] <= 2, result
    evidence = result["evidence_consumption"]
    assert evidence["canonical_catalog"]["artifact_ids"] == ["datascrip:bpr:sales_order"], result
    assert evidence["rbp"]["sections"], result
    assert evidence["dependency_graph"]["provenance"]["graph_source_verified"] is True, result
    assert evidence["source_objects"]["citations"], result
    assert all(step["artifact_id"] == "datascrip:bpr:sales_order"
               and step["artifact_sha256"] and step["report_line_start"] > 0
               and step["report_line_end"] >= step["report_line_start"]
               for step in result["steps"]), result
    assert all(citation["path"] and citation["start"] > 0
               for citation in evidence["source_objects"]["citations"]), result
    assert result["runtime_verified"] is False
    assert result["multi_source_complete"] is False



def test_real_datascrip_mcp_canonical_aliases_are_consumed(monkeypatch):
    """Standard NAV and custom aliases resolve through actual MCP orchestration."""
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(root)
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "alias-consumption-ci-token")
    headers = {"Authorization": "Bearer alias-consumption-ci-token",
               "Content-Type": "application/json", "Accept": "application/json"}
    with TestClient(create_http_app()) as client:
        for index, (alias, process) in enumerate((
            ("Gen. Journal Line", "general_journal"),
            ("Purch.-Post", "purchase_order"),
            ("owner transfer", "p2b"),
        ), start=60):
            response = client.post("/", headers=headers, json={
                "jsonrpc": "2.0", "id": index, "method": "tools/call",
                "params": {"name": "orchestrate_business_process", "arguments": {
                    "query": alias, "company": "datascrip",
                    "max_steps": 4, "max_source_reads": 0,
                    "inspect_source": False}}})
            assert response.status_code == 200, (alias, response.text)
            tool = response.json()["result"]
            assert not tool.get("isError"), (alias, tool)
            result = tool.get("structuredContent") or json.loads(tool["content"][0]["text"])
            assert result["status"] == "success", (alias, result)
            consumed = result["evidence_consumption"]
            assert f"datascrip:bpr:{process}" in consumed["canonical_catalog"]["artifact_ids"], (alias, result)
            assert consumed["rbp"]["sections"], (alias, result)
            assert result["trace_executed"] is False, (alias, result)
            assert result["runtime_verified"] is False, (alias, result)



def test_mcp_orchestrator_server_policy_fails_closed_independently_of_client(monkeypatch):
    from nav_ai import business_process_orchestrator
    from nav_ai.mcp_server import create_server

    def fake_orchestrate(*args, **kwargs):
        return {"status": "success", "answer_ready": True,
                "answer_gate": {"ready": False, "mandatory_unmet": ["source_objects"]}}

    monkeypatch.setattr(business_process_orchestrator, "orchestrate_business_process",
                        fake_orchestrate)
    server = create_server()
    # Inspect registered MCP tools through the public tool manager contract.
    tool = server._tool_manager.get_tool("orchestrate_business_process")
    result = tool.fn("posting order")
    assert result["answer_ready"] is False
    assert result["server_evidence_policy"] == "incomplete_evidence_fail_closed"



def test_real_datascrip_instrumented_evidence_spans_and_server_gate(monkeypatch):
    """Actual MCP transport must return consumed evidence, not merely tool success."""
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(root)
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "evidence-ci-token")
    headers = {"Authorization": "Bearer evidence-ci-token",
               "Content-Type": "application/json", "Accept": "application/json"}
    with TestClient(create_http_app()) as client:
        response = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 115, "method": "tools/call",
            "params": {"name": "orchestrate_business_process", "arguments": {
                "query": "jelaskan alur posting order di datascrip",
                "company": "datascrip", "inspect_source": True,
                "max_steps": 5, "max_source_reads": 1}}})
    assert response.status_code == 200, response.text
    envelope = response.json()
    assert "error" not in envelope, envelope
    tool = envelope["result"]
    assert not tool.get("isError"), tool
    result = tool.get("structuredContent") or json.loads(tool["content"][0]["text"])
    consumed = result["evidence_consumption"]
    assert consumed["canonical_catalog"]["artifact_ids"], result
    sections = consumed["rbp"]["sections"]
    assert sections and all(s["artifact_id"] and 0 < s["line_start"] <= s["line_end"]
                            for s in sections), result
    graph = consumed["dependency_graph"]
    assert graph["provenance"]["status"] == "verified", result
    assert graph["correlations"], result
    citations = consumed["source_objects"]["citations"]
    assert citations, result
    assert result["trace_executed"] is False, result
    assert result["runtime_verified"] is False
    assert result["server_evidence_policy"] in (
        "mandatory_evidence_gate_passed", "incomplete_evidence_fail_closed")
    assert result["answer_ready"] is (result["answer_gate"]["ready"] is True)
    if result["answer_ready"]:
        assert not result["answer_gate"]["mandatory_unmet"]
    assert result["retrieval_performance"]["elapsed_ms"] >= 0



def test_real_datascrip_stale_source_and_missing_catalog_fail_closed_at_mcp(monkeypatch, tmp_path):
    """MCP must not promote stale or absent canonical evidence into a ready answer."""
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(root)
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "stale-evidence-ci-token")
    bad_archive = tmp_path / "input/datascrip/datascrip.zip"
    bad_archive.parent.mkdir(parents=True)
    bad_archive.write_bytes(b"stale-not-canonical")
    headers = {"Authorization": "Bearer stale-evidence-ci-token",
               "Content-Type": "application/json", "Accept": "application/json"}
    with TestClient(create_http_app()) as client:
        for request_id, arguments in enumerate((
            {"data_dir": str(tmp_path)},
            {"results_dir": str(tmp_path / "missing-canonical")},
        ), start=120):
            response = client.post("/", headers=headers, json={
                "jsonrpc": "2.0", "id": request_id, "method": "tools/call",
                "params": {"name": "orchestrate_business_process", "arguments": {
                    "query": "posting order", "company": "datascrip",
                    "inspect_source": True, "max_steps": 3, "max_source_reads": 1,
                    **arguments}}})
            assert response.status_code == 200, response.text
            tool = response.json()["result"]
            assert not tool.get("isError"), tool
            result = tool.get("structuredContent") or json.loads(tool["content"][0]["text"])
            assert result["status"] == "unresolved", result
            assert result["answer_ready"] is False, result
            assert result["server_evidence_policy"] == "incomplete_evidence_fail_closed", result
            assert result["trace_executed"] is False, result


def test_real_datascrip_mcp_feedback_answer_selection_and_report_citations(monkeypatch):
    """HTTP MCP selects the existing canonical Feedback extension and keeps ambiguity explicit."""
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(root)
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "feedback-stage12-ci-token")
    headers = {"Authorization": "Bearer feedback-stage12-ci-token",
               "Content-Type": "application/json", "Accept": "application/json"}
    with TestClient(create_http_app()) as client:
        response = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 131, "method": "tools/call",
            "params": {"name": "orchestrate_business_process", "arguments": {
                "query": "Feedback Sales Delivery batch",
                "company": "datascrip", "inspect_source": True,
                "max_steps": 5, "max_source_reads": 2}}})
        assert response.status_code == 200, response.text
        tool = response.json()["result"]
        assert not tool.get("isError"), tool
        result = tool.get("structuredContent") or json.loads(tool["content"][0]["text"])
        assert result["status"] == "success", result
        catalog_ids = result["evidence_consumption"]["canonical_catalog"]["artifact_ids"]
        assert "datascrip:bpr:cross_cutting" in catalog_ids, result
        sections = result["evidence_consumption"]["rbp"]["sections"]
        assert any(x["artifact_id"] == "datascrip:bpr:cross_cutting"
                   and 0 < x["line_start"] <= x["line_end"] for x in sections), result
        assert result["trace_executed"] is False, result
        assert result["runtime_verified"] is False

        ambiguous_response = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 132, "method": "tools/call",
            "params": {"name": "orchestrate_business_process", "arguments": {
                "query": "Feedback Sales Delivery WMS",
                "company": "datascrip", "inspect_source": False,
                "max_steps": 3, "max_source_reads": 0}}})
        assert ambiguous_response.status_code == 200, ambiguous_response.text
        ambiguous_tool = ambiguous_response.json()["result"]
        assert not ambiguous_tool.get("isError"), ambiguous_tool
        ambiguous = ambiguous_tool.get("structuredContent") or json.loads(
            ambiguous_tool["content"][0]["text"])
        assert ambiguous["ambiguous"] is True, ambiguous
        ambiguous_ids = ambiguous["evidence_consumption"]["canonical_catalog"]["artifact_ids"]
        assert {"datascrip:bpr:cross_cutting", "datascrip:bpr:warehouse"} <= set(ambiguous_ids), ambiguous
        assert ambiguous["runtime_verified"] is False


@pytest.mark.parametrize("override,railway,expected", [("", "railway-sha", "railway-sha"), (None, "railway-sha", "railway-sha"), ("explicit-sha", "railway-sha", "explicit-sha"), (None, "", "")])
def test_health_uses_platform_identity_without_overriding_explicit_build(monkeypatch, override, railway, expected):
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "health-secret")
    monkeypatch.delenv("NAV_DEPLOYMENT_COMMIT_SHA", raising=False)
    if override is not None:
        monkeypatch.setenv("NAV_DEPLOYMENT_COMMIT_SHA", override)
    monkeypatch.setenv("RAILWAY_GIT_COMMIT_SHA", railway)
    with TestClient(create_http_app()) as client:
        response = client.get("/", headers={"Authorization":"Bearer health-secret", "x-nav-mcp-health-check":"1"})
    assert response.status_code == 200
    assert response.json()["commit_sha"] == expected
