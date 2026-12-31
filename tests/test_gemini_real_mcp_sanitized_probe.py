"""Real MCP Gemini adapter regressions: sanitization and model-owned tool flow."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1] / "scripts/workflows"
sys.path.insert(0, str(ROOT))
SPEC = importlib.util.spec_from_file_location(
    "gemini_real_mcp_sanitized_probe", ROOT / "gemini_real_mcp_sanitized_probe.py")
probe = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(probe)


@pytest.mark.parametrize("name", sorted(probe._ALLOWED))
def test_response_sanitization_never_exposes_private_source_or_identity(name):
    result = {"structuredContent": {"status": "success", "result": {
        "matches": [{"target": "Codeunit 90000.Secret",
                     "source_file": "private/names.txt",
                     "source": "IF Secret THEN ERROR",
                     "source_sha256": "a" * 64}],
        "private_info": "business confidential",
        "source": "IF Secret THEN ERROR"}}}
    sanitized = probe.sanitize_tool_result(name, result)
    text = str(sanitized)
    for secret in ("Secret", "private", "confidential", "Codeunit",
                   "source_sha256", "IF Secret"):
        assert secret not in text
    assert sanitized["original_source_sent"] is False
    assert sanitized["runtime_verified"] is False


def test_real_mcp_tools_list_and_model_owned_two_call_sequence(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "fixture")
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "fixture")
    fake_responses = iter([
        {"candidates": [{"content": {"role": "model", "parts": [{
            "functionCall": {"name": "describe_datascrip_source_inventory",
                             "args": {}}}]}}]},
        {"candidates": [{"content": {"role": "model", "parts": [{
            "functionCall": {"name": "search_nav_source_symbols",
                             "args": {"query": "posting"}}}]}}]},
        {"candidates": [{"content": {"role": "model", "parts": [{
            "text": "Inventory dan pencarian tersedia; tidak membuktikan runtime."}]}}]},
    ])
    recorded = []

    def fake_generate(history, key, **kwargs):
        assert set(row["name"] for row in kwargs["declarations"]) == probe._ALLOWED
        recorded.append(("model", len(history)))
        return next(fake_responses)

    def fake_mcp(url, token, method, params, rid):
        recorded.append((method, params))
        if method == "tools/list":
            return {"tools": [{"name": x} for x in probe._ALLOWED]}
        return {"structuredContent": {"status": "success", "result": {
            "matches": [{"target": "Codeunit 90000.Secret", "source": "do not send"}]}}}

    monkeypatch.setattr(probe, "generate", fake_generate)
    monkeypatch.setattr(probe, "mcp_rpc", fake_mcp)
    outcome = probe.run()
    assert outcome["mcp_tool_calls_real"] is True
    assert outcome["answer_semantic_accuracy_scored"] is False
    assert len(outcome["tool_receipts"]) == 2
    assert [r["tool"] for r in outcome["tool_receipts"]] == [
        "describe_datascrip_source_inventory", "search_nav_source_symbols"]
    assert "Secret" not in str(outcome)
    assert any(x[0] == "tools/list" for x in recorded)
    assert any(x[0] == "tools/call" for x in recorded)


def test_real_probe_missing_secret_fails_closed(monkeypatch):
    monkeypatch.delenv("NAV_MCP_BEARER_TOKEN", raising=False)
    monkeypatch.setenv("GEMINI_API_KEY", "fixture")
    with pytest.raises(ValueError, match="Missing required"):
        probe.run()


def test_real_probe_rejects_non_staging_endpoint(monkeypatch):
    monkeypatch.setenv("NAV_STAGING_MCP_URL", "https://malicious.example.invalid/")
    monkeypatch.setenv("NAV_MCP_BEARER_TOKEN", "fixture")
    monkeypatch.setenv("GEMINI_API_KEY", "fixture")
    with pytest.raises(ValueError, match="approved staging"):
        probe.run()
