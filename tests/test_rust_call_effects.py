"""Exact native/Python comparison of CALL effects on bounded NAV examples."""
import json
import pytest

from nav_ai.analysis.interprocedural import build_caller_var_effect_map as baseline
from nav_ai.analysis.rust_call_effects import build_caller_var_effect_map

def sample():
    return {"call_sites": [
        {"line": 12, "arguments": [
            {"parameter": "DoUpdate", "argument": "TRUE", "type_match": "compatible_literal", "formal_type": "Boolean"}],
         "var_parameter_effects": [
             {"parameter": "SalesHeader", "caller_argument": "Header",
              "mutations": [
                  {"target": "SalesHeader.Status", "expression": "Released", "line": 22, "source_file": "callee.txt",
                   "path": [{"if": "DoUpdate", "outcome": True}]},
                  {"target": "SalesHeader.Blocked", "expression": "TRUE", "line": 23,
                   "path": [{"if": "DoUpdate", "outcome": False}]},
                  {"target": "SalesHeader.Name", "expression": "X", "line": 24, "path": []}]}]},
        {"line": 15, "arguments": [], "var_parameter_effects": [
            {"parameter": "A", "caller_argument": "B", "mutations": [
                {"target": "A", "expression": "3", "line": 3, "path": []}]}]}]}

def test_python_baseline(monkeypatch):
    monkeypatch.setenv("NAV_CALL_EFFECTS_BACKEND", "python")
    assert build_caller_var_effect_map(sample()) == baseline(sample())

def test_rust_native_exact_equivalence(monkeypatch):
    import importlib
    importlib.import_module("nav_ai._nav_call_effects")
    monkeypatch.setenv("NAV_CALL_EFFECTS_BACKEND", "rust")
    cases = [sample(), {"call_sites": []}]
    for binding in cases:
        assert build_caller_var_effect_map(binding) == baseline(binding)
        assert json.dumps(build_caller_var_effect_map(binding), sort_keys=True) == json.dumps(baseline(binding), sort_keys=True)

def test_missing_wheel_fails_closed(monkeypatch):
    monkeypatch.setenv("NAV_CALL_EFFECTS_BACKEND", "unsupported")
    with pytest.raises(ValueError):
        build_caller_var_effect_map(sample())
