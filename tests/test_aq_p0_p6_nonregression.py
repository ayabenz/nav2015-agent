"""P0–P6 evidence monotonicity, source-bound VAR and per-request caching."""
from __future__ import annotations

from nav_ai import source_lineage_explanation as exp
from nav_ai.analysis.interprocedural import _object


def fixture(raw, path):
    parsed, block = _object(raw, path)
    return {"parsed": parsed, "object_text": block,
            "source_file": path, "source_sha256": "a" * 64,
            "object_line_start": 1}


def test_p1_p2_p3_p6_additive_contract_and_shared_callee_memoization(monkeypatch):
    caller = """OBJECT Codeunit 70001 Caller
{
  CODE
  {
    VAR
      Worker@100 : Codeunit 70002;
    PROCEDURE Post@1(Input@10 : Decimal);
    VAR
      Amount@20 : Decimal;
    BEGIN
      Amount := Input;
      IF Amount > 0 THEN BEGIN
        Worker.Check(Amount);
        Worker.Check(Amount);
      END;
    END;
  }
}"""
    callee = """OBJECT Codeunit 70002 Worker
{
  CODE
  {
    PROCEDURE Check@1(VAR Amount@20 : Decimal);
    BEGIN
      IF Amount = 0 THEN
        ERROR('zero');
      Amount := Amount + 1;
    END;
  }
}"""
    objects = {"Codeunit 70001": fixture(caller, "caller.txt"),
               "Codeunit 70002": fixture(callee, "callee.txt")}
    calls = []
    def source(path, company, target):
        obj = target.split(".", 1)[0]
        calls.append(obj)
        return objects[obj]
    monkeypatch.setattr(exp, "_resolve_object", source)
    result = exp.explain_nav_procedure_lineage(
        "company", "Codeunit70001.Post", focus_symbol="Amount")
    assert len(result["calls"]) == 2
    assert all(row["source_bound"] is True for row in result["calls"])
    assert all(row["callee_var_mutation_candidates"] for row in result["calls"])
    assert all(row["callee_var_mutation_candidates"][0]["expression"] ==
               "Amount + 1" for row in result["calls"])
    assert all(row["parameter_lineage_joint_path_feasibility_verified"] is False
               for row in result["calls"])
    assert result["investigation_coverage"]["calls_resolved"] == 2
    assert result["investigation_coverage"]["runtime_execution_verified"] is False
    assert result["per_request_callee_analysis_cache"]["callee_analysis_reuse"] == 1
    assert calls.count("Codeunit 70002") == 1
    assert result["source_relationships_are_static_candidates"] is True
    # Existing P9/P10 fields are preserved rather than replaced.
    for field in ("source_sha256", "formal_parameters", "variable_origin_candidates",
                  "possible_effects", "inbound_parameter_lineage",
                  "cfg_diagnostics", "limitations"):
        assert field in result


def test_p3_truncated_call_budget_does_not_assert_completeness(monkeypatch):
    caller = """OBJECT Codeunit 71001 Caller
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 71002;
    PROCEDURE Run@1();
    BEGIN
      Worker.Step;
      Worker.Step;
      Worker.Step;
    END;
  }
}"""
    callee = """OBJECT Codeunit 71002 Callee
{
  CODE
  {
    PROCEDURE Step@1();
    BEGIN
      MESSAGE('ok');
    END;
  }
}"""
    objects = {"Codeunit 71001": fixture(caller, "a.txt"),
               "Codeunit 71002": fixture(callee, "b.txt")}
    monkeypatch.setattr(exp, "_resolve_object", lambda root, company, name:
                        objects[name.split(".", 1)[0]])
    result = exp.explain_nav_procedure_lineage(
        "company", "Codeunit71001.Run", max_calls=1)
    assert result["investigation_coverage"]["truncated"] is True
    assert result["investigation_continuation"]["available"] is True
    assert "call_budget_exhausted" in (
        result["investigation_continuation"]["unresolved_reasons"])
    assert result["investigation_continuation"]["model_controls_next_action"] is True
    assert result["business_answer_verified"] is False
