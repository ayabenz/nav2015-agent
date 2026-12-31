"""P9-P11 real MCP Gemini test runner: deterministic boundary/unit regression."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "scripts/workflows"
sys.path.insert(0, str(ROOT))
SPEC = importlib.util.spec_from_file_location("explain", ROOT / "gemini_mcp_explanation_e2e.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)


def test_source_is_synthetic_and_gold_defined_before_investigation():
    assert "OBJECT Codeunit 72101" in mod.SOURCE
    assert "OBJECT Codeunit 72102" in mod.CALLEE
    assert "datascrip" not in mod.QUESTION.casefold()
    assert len(mod._EXPECTED_SOURCE_FACTS) == 6
    assert "VAR" in mod.CALLEE
    assert "IF Amount > 0" in mod.SOURCE


def test_raw_mcp_payload_redaction_and_explicit_static_uncertainty():
    payload = {"status": "success", "result": {
        "source_lineage_explanation": {
            "target": "Codeunit 72101.Submit",
            "source_file": "private/never-emit.txt",
            "source_sha256": "a" * 64,
            "formal_parameters": [{"name": "Input"}],
            "variable_origin_candidates": [{"target": "Amount", "expression": "Input"}],
            "calls": [{"candidate_target": "Codeunit 72102.CheckAmount"}],
            "possible_effects": [{"claim_status": "Conditional"}],
        },
        "unrelated_private": "not forwarded"}}
    sanitized = mod._bounded_result("analyze_nav_procedure_conditions", payload)
    assert sanitized["source_lineage_available"] is True
    assert sanitized["runtime_verified"] is False
    assert "not forwarded" not in str(sanitized)
    assert "never-emit.txt" not in str(sanitized)
    assert sanitized["variable_origin_candidates"][0]["expression"] == "Input"


def test_error_is_not_promoted_to_evidence():
    payload = {"status": "error", "error": {"code": "NAV_SOURCE_UNAVAILABLE"}}
    output = mod._bounded_result("analyze_nav_procedure_conditions", payload)
    assert output == {"status": "error", "reason": "NAV_SOURCE_UNAVAILABLE"}
