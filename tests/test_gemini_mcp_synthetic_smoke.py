"""Scoped offline tests for provider adapter; does not score NAV source behavior."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/workflows/gemini_mcp_synthetic_smoke.py"
SPEC = importlib.util.spec_from_file_location("gemini_mcp_synthetic_smoke", SCRIPT)
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)


def test_fixture_never_returns_datascrip_source_or_claims_original_attestation():
    hit = mod.synthetic_tool("search_nav_source_symbols", {"query": "CheckDocument"})
    assert hit["matches"][0]["identity_status"] == "synthetic_fixture"
    source = mod.synthetic_tool("read_nav_procedure_cal_source",
                                {"target": hit["matches"][0]["target"]})
    assert source["provenance"] == "synthetic_fixture_not_original_source"
    assert source["runtime_verified"] is False
    assert "IF Quantity = 0" in source["source"]
    with pytest.raises(ValueError):
        mod.synthetic_tool("unregistered_tool", {})


def test_model_function_call_roundtrip_is_model_controlled(monkeypatch):
    replies = iter([
        {"candidates": [{"content": {"role": "model", "parts": [
            {"functionCall": {"name": "search_nav_source_symbols",
                              "args": {"query": "CheckDocument"}}}]}}]},
        {"candidates": [{"content": {"role": "model", "parts": [
            {"functionCall": {"name": "read_nav_procedure_cal_source",
                              "args": {"target": "Codeunit 70123.CheckDocument"}}}]}}]},
        {"candidates": [{"content": {"role": "model", "parts": [
            {"text": "Dalam source sintetis, Quantity = 0 memicu ERROR. "
                     "Hasil runtime tidak dapat dipastikan."}]}}]},
    ])
    observations = []

    def mock_generate(history, key):
        assert key == "placeholder"
        observations.append(history)
        return next(replies)

    monkeypatch.setenv("GEMINI_API_KEY", "placeholder")
    monkeypatch.setattr(mod, "generate", mock_generate)
    report = mod.run()
    assert report["synthetic_assertions_passed"] is True
    assert [call["name"] for call in report["tool_calls"]] == [
        "search_nav_source_symbols", "read_nav_procedure_cal_source"]
    assert any(part.get("functionResponse") for content in observations[1]
               for part in content["parts"])
    assert report["real_mcp_invoked"] is False
    assert report["independent_nav_semantic_accuracy_scored"] is False


def test_missing_secret_fails_closed(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="GEMINI_API_KEY"):
        mod.run()
