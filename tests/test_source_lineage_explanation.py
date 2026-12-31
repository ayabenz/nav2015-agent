"""P10 domain-neutral original-source variable/CALL explanation regressions."""
from __future__ import annotations

import pytest

from nav_ai import source_lineage_explanation as exp
from nav_ai.analysis.interprocedural import _object

CALLER = """OBJECT Codeunit 62010 Caller
{
  CODE
  {
    VAR
      Worker@1000 : Codeunit 62011;
    PROCEDURE RunTask@1(Input@10 : Decimal);
    VAR
      Amount@20 : Decimal;
    BEGIN
      Amount := Input;
      IF Amount > 0 THEN BEGIN
        Worker.CheckAmount(Amount);
      END;
    END;
  }
}"""

CALLEE = """OBJECT Codeunit 62011 Worker
{
  CODE
  {
    PROCEDURE CheckAmount@1(VAR Amount@20 : Decimal);
    BEGIN
      IF Amount = 0 THEN
        ERROR('Quantity invalid');
      Amount := Amount + 1;
    END;
  }
}"""


def _source_fixture(text, filename):
    parsed, block = _object(text, filename)
    return {
        "parsed": parsed, "object_text": block,
        "source_file": filename, "source_sha256": "a" * 64,
        "object_line_start": 1,
    }


def _fixtures(monkeypatch):
    index = {
        "Codeunit 62010": _source_fixture(CALLER, "caller.txt"),
        "Codeunit 62011": _source_fixture(CALLEE, "callee.txt"),
    }

    def resolve(path, company, target):
        obj = target.split(".", 1)[0]
        return index[obj]
    monkeypatch.setattr(exp, "_resolve_object", resolve)


def test_p10_source_origin_and_conditional_effect_are_not_runtime_claims(monkeypatch):
    _fixtures(monkeypatch)
    r = exp.explain_nav_procedure_lineage(
        "example", "Codeunit62010.RunTask", focus_symbol="Amount")
    assert r["source_sha256"] == "a" * 64
    assert r["business_answer_verified"] is False
    assert r["runtime_verified"] is False
    assert r["variable_origin_candidates"]
    first = r["variable_origin_candidates"][0]
    assert first["target"] == "Amount"
    assert first["expression"] == "Input"
    assert first["source_category"] == "formal_parameter"
    assert first["runtime_value_verified"] is False
    assert exp._origin_category("'Ready'", []) == "literal"
    assert exp._origin_category("Header.Quantity", []) == "record_field_or_qualified_symbol"
    assert exp._origin_category("Input * Factor", []) == "symbolic_expression_or_call"
    assert "Input" in first["expression_references"]
    assert all(item["runtime_verified"] is False
               for item in r["variable_origin_candidates"])
    assert r["calls"]
    verified_calls = [call for call in r["calls"] if call["source_bound"]]
    assert len(verified_calls) == 1
    assert verified_calls[0]["candidate_target"] == "Codeunit 62011.CheckAmount"
    assert verified_calls[0]["binding"][0]["parameter"] == "Amount"
    assert verified_calls[0]["binding"][0]["argument"] == "Amount"
    assert verified_calls[0]["binding"][0]["by_reference"] is True
    assert verified_calls[0]["caller_guards"]
    assert verified_calls[0]["caller_guards"][0][0]["if"] == "Amount > 0"
    assert verified_calls[0]["callee_possible_effects"]
    assert any(effect["possible_effect"]["kind"] == "terminal_statement"
               for effect in verified_calls[0]["callee_possible_effects"])
    assert all(effect["causal_runtime_verified"] is False
               for effect in verified_calls[0]["callee_possible_effects"])
    assert verified_calls[0]["related_tool_arguments"][
        "read_nav_procedure_cal_source"]["target"] == "Codeunit 62011.CheckAmount"


def test_p10_inbound_parameter_lineage_has_explicit_source_boundary(monkeypatch):
    _fixtures(monkeypatch)
    r = exp.explain_nav_procedure_lineage(
        "example", "Codeunit62011.CheckAmount",
        caller_target="Codeunit62010.RunTask", focus_symbol="Amount")
    assert r["inbound_parameter_lineage"]["runtime_verified"] is False
    assert r["formal_parameters"][0]["name"] == "Amount"
    assert r["formal_parameters"][0]["by_reference"] is True
    assert r["inbound_parameter_lineage"]["status"] == "Possible"
    assert len(r["inbound_parameter_lineage"]["sites"]) == 1
    assert r["inbound_parameter_lineage"]["sites"][0]["arguments"][0]["argument"] == "Amount"
    assert r["possible_effects"]
    assert all(x["causal_runtime_verified"] is False
               for x in r["possible_effects"])


def test_p10_invalid_symbol_and_target_fail_closed(monkeypatch):
    _fixtures(monkeypatch)
    with pytest.raises(ValueError):
        exp.explain_nav_procedure_lineage(
            "example", "Codeunit62010", focus_symbol="Amount")
    with pytest.raises(ValueError):
        exp.explain_nav_procedure_lineage(
            "example", "Codeunit62010.RunTask",
            focus_symbol="Amount; DELETEALL")
    with pytest.raises(ValueError):
        exp.explain_nav_procedure_lineage(
            "example", "Codeunit62010.RunTask",
            caller_target="not a NAV identity")
    with pytest.raises(ValueError):
        exp.explain_nav_procedure_lineage(
            "example", "Codeunit62010.RunTask", max_calls=100)
