from __future__ import annotations

import json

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
    monkeypatch.setenv("VERCEL_GIT_COMMIT_SHA", "abc123")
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
        "search_symbols",
        "run_code_intelligence",
        "investigate_nav_issue",
        "list_candidate_results",
        "get_candidate_result",
    }.issubset(names)


def test_vercel_remote_trace_budgets_are_bounded(monkeypatch):
    from pathlib import Path
    import os
    import runpy

    entrypoint = Path(__file__).resolve().parents[1] / "api" / "index.py"
    monkeypatch.delenv("NAV_MCP_TRACE_MAX_DEPTH", raising=False)
    monkeypatch.delenv("NAV_MCP_TRACE_MAX_NODES", raising=False)
    monkeypatch.delenv("NAV_MCP_TRACE_INTERPROCEDURAL_DEPTH", raising=False)
    runpy.run_path(str(entrypoint))
    assert os.environ["NAV_MCP_TRACE_MAX_DEPTH"] == "1"
    assert os.environ["NAV_MCP_TRACE_MAX_NODES"] == "100"
    assert os.environ["NAV_MCP_TRACE_INTERPROCEDURAL_DEPTH"] == "0"


def test_vercel_bundle_excludes_non_runtime_artifacts_only():
    from pathlib import Path

    config = json.loads((Path(__file__).resolve().parents[1] / "vercel.json").read_text())
    function = config["functions"]["api/index.py"]
    excluded = function["excludeFiles"]
    assert config["installCommand"] == "pip install --no-deps -e . && pip install 'mcp==2.3.0'"

    assert "excludeFiles" in function
    assert function["includeFiles"] == "data/input/datascrip/nav2015-source-bundle.zip"
    assert config["buildCommand"] == "python -u scripts/build_vercel_source_bundle.py"
    assert len(excluded) <= 256
    for pattern in (
        "tests",
        "data/{parsed,snapshots,input/original}",
        "reports/datascrip",
        "business_process/{batches,archive,cohorts,objects,discovery,clusters,recovery*}",
    ):
        assert pattern in excluded

    # These files remain available to MCP: indexed NAV data, source evidence,
    # candidate manifest, and candidate Markdown reports.
    for runtime_path in (
        "data/search/datascrip/search.db",
        "data/depgraph/datascrip/depgraph.db",
        "data/input/datascrip/datascrip.zip",
        "data/input/datascrip/nav2015-source-bundle.zip",
        "reports/datascrip/business_process/candidate_manifest.json",
        "reports/datascrip/business_process/candidates/**",
    ):
        assert runtime_path not in excluded


def test_remote_mcp_accepts_vercel_api_prefix(monkeypatch):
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
