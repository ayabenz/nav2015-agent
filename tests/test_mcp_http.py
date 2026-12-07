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
        "search_symbols",
        "run_code_intelligence",
        "investigate_nav_issue",
        "list_candidate_results",
        "get_candidate_result",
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
