"""Actual recursive MCP adapter: bounded original-source VAR lineage evidence."""
import hashlib
from pathlib import Path

import pytest

from nav_ai.agent_contract import ToolContractError, _validate
from nav_ai import mcp_recursive


SOURCES = {
    "Codeunit 90210": """OBJECT Codeunit 90210 Origin
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 90211;
      Main@2 : Record 81;
    PROCEDURE Start@3();
    BEGIN
      Worker.Middle(Main);
    END;
  }
}""",
    "Codeunit 90211": """OBJECT Codeunit 90211 Middle
{
  CODE
  {
    VAR
      Worker@1 : Codeunit 90212;
    PROCEDURE Middle@2(VAR Header@3 : Record 81);
    BEGIN
      Worker.Apply(Header);
    END;
  }
}""",
    "Codeunit 90212": """OBJECT Codeunit 90212 Final
{
  CODE
  {
    PROCEDURE Apply@1(VAR Journal@2 : Record 81);
    BEGIN
      Journal."Posting Date" := TODAY;
    END;
  }
}""",
}
EDGES = [
    {"src": "Codeunit 90210.Start", "dst": "Codeunit 90211.Middle",
     "kind": "indexed_static_call"},
    {"src": "Codeunit 90211.Middle", "dst": "Codeunit 90212.Apply",
     "kind": "indexed_static_call"},
]


def _source(_base, _company, name):
    source = SOURCES[name]
    return {
        "object_text": source,
        "source_file": f"original-nav!/{name}.txt",
        "source_sha256": hashlib.sha256(source.encode()).hexdigest(),
    }


def test_original_source_multi_hop_var_effects_exposed_to_existing_trace(monkeypatch):
    monkeypatch.setattr(mcp_recursive, "_resolve_object", _source)
    result = mcp_recursive._bounded_original_var_lineage(
        "demo", Path("."), "Codeunit 90210.Start", EDGES,
        max_depth=3)
    assert result["resolved_edge_count"] == 2
    assert result["runtime_evaluated"] is False
    edge = next(e for e in result["edges"]
                if e["caller"] == "Codeunit 90210.Start")
    effects = edge["transitive_possible_effects"]
    assert len(effects) == 1
    assert effects[0]["target"] == 'Main."Posting Date"'
    assert effects[0]["path"] == [
        "Codeunit 90210.Start", "Codeunit 90211.Middle",
        "Codeunit 90212.Apply"]
    assert effects[0]["final_value_verified"] is False
    assert result["causal_claim_verified"] is False


def test_original_source_missing_callee_kept_as_coverage_gap(monkeypatch):
    def missing(_base, _company, name):
        if name == "Codeunit 90212":
            raise FileNotFoundError("unavailable")
        return _source(_base, _company, name)
    monkeypatch.setattr(mcp_recursive, "_resolve_object", missing)
    result = mcp_recursive._bounded_original_var_lineage(
        "demo", Path("."), "Codeunit 90210.Start", EDGES)
    assert "unavailable_original_object_source" in result["coverage_gaps"]
    assert "unresolved_source_call_edges" in result["coverage_gaps"]
    assert result["source_unavailable_objects"] == ["Codeunit 90212"]


def test_bounded_adapter_discloses_omitted_edges_without_data_invention(monkeypatch):
    monkeypatch.setattr(mcp_recursive, "_resolve_object", _source)
    result = mcp_recursive._bounded_original_var_lineage(
        "demo", Path("."), "Codeunit 90210.Start", EDGES, max_edges=1)
    assert result["omitted_indexed_edges"] == 1
    assert "bounded_graph_edge_selection" in result["coverage_gaps"]
    assert result["status"] == "partial"


def test_recursive_public_schema_opt_in_default_and_validation():
    args = {"company": "demo", "target": "Codeunit 90210.Start"}
    assert _validate("trace_nav_recursive_call_graph", args)["include_var_effects"] is False
    assert _validate("trace_nav_recursive_call_graph",
                     {**args, "include_var_effects": True})["include_var_effects"] is True
    with pytest.raises(ToolContractError):
        _validate("trace_nav_recursive_call_graph",
                  {**args, "include_var_effects": "true"})


def test_bounded_response_preserves_var_proof_gap_when_details_omitted():
    result = mcp_recursive._bounded_trace({
        "start": "Codeunit 90210.Start",
        "traversal_checkpoint": {"visited_count": 3, "frontier": []},
        "source_bound_var_lineage": {
            "status": "partial", "coverage_gaps": ["unresolved_transitive_record_alias"],
            "resolved_edge_count": 1,
            "edges": [{"caller": "a" * 1500}],
        },
    }, include_source=False, max_chars=1200)
    lineage = result["source_bound_var_lineage"]
    assert lineage["edges_omitted_response_budget"] is True
    assert lineage["coverage_gaps"] == ["unresolved_transitive_record_alias"]
    assert "edges" not in lineage


def test_source_bound_dynamic_dispatch_attests_numeric_target_not_runtime(monkeypatch):
    source = """OBJECT Codeunit 90401 Caller
{
  CODE
  {
    PROCEDURE Start@1(Target@2 : Integer);
    BEGIN
      CODEUNIT.RUN(90402);
      CODEUNIT.RUN(Target);
    END;
  }
}"""
    callee = """OBJECT Codeunit 90402 Target
{
  PROPERTIES
  {
    OnRun=BEGIN
            MESSAGE('Source-attested only');
          END;
  }
  CODE
  {
  }
}"""
    def read(_base, _company, name):
        text = {"Codeunit 90401": source, "Codeunit 90402": callee}[name]
        return {
            "object_text": text, "source_file": f"original/{name}.txt",
            "source_sha256": hashlib.sha256(text.encode()).hexdigest(),
        }
    monkeypatch.setattr(mcp_recursive, "_resolve_object", read)
    result = mcp_recursive._bounded_original_dynamic_dispatch(
        "demo", Path("."), "Codeunit 90401.Start", [])
    assert result["source_objects_scanned"] == 1
    assert result["candidate_count"] == 2
    literal, expression = result["candidates"]
    assert literal["candidate_object"] == "Codeunit 90402"
    assert literal["candidate_original_object_verified"] is True
    assert literal["candidate_source_sha256"]
    assert literal["candidate_executed"] is False
    assert expression["candidate_object"] is None
    assert expression["resolution"] == "dynamic_expression_unresolved"
    assert result["indirect_calls_executed_verified"] is False


def test_dynamic_dispatch_missing_candidate_source_stays_unresolved(monkeypatch):
    source = """OBJECT Codeunit 90401 Caller
{
  CODE
  {
    PROCEDURE Start@1();
    BEGIN
      CODEUNIT.RUN(90402);
    END;
  }
}"""
    def read(_base, _company, name):
        if name != "Codeunit 90401":
            raise FileNotFoundError("missing")
        return {"object_text": source, "source_file": "original/caller.txt",
                "source_sha256": "a" * 64}
    monkeypatch.setattr(mcp_recursive, "_resolve_object", read)
    result = mcp_recursive._bounded_original_dynamic_dispatch(
        "demo", Path("."), "Codeunit 90401.Start", [])
    assert result["candidates"][0]["candidate_original_object_verified"] is False
    assert result["unresolved"][0]["reason"] == "candidate_original_object_unavailable"


def test_recursive_public_schema_dynamic_dispatch_opt_in_is_backward_compatible():
    from nav_ai.agent_contract import _validate, ToolContractError
    payload = {"company": "demo", "target": "Codeunit 90401.Start"}
    assert _validate("trace_nav_recursive_call_graph", payload)["include_dynamic_calls"] is False
    assert _validate("trace_nav_recursive_call_graph",
                     {**payload, "include_dynamic_calls": True})["include_dynamic_calls"] is True
    with pytest.raises(ToolContractError):
        _validate("trace_nav_recursive_call_graph",
                  {**payload, "include_dynamic_calls": "TRUE"})


def test_source_assigned_run_candidate_is_attested_but_not_proven_reaching(monkeypatch):
    caller = """OBJECT Codeunit 90401 Caller
{
  CODE
  {
    PROCEDURE Start@1(ID@2 : Integer);
    BEGIN
      ID := 90402;
      CODEUNIT.RUN(ID);
    END;
  }
}"""
    callee = """OBJECT Codeunit 90402 Indirect
{
  PROPERTIES
  {
    OnRun=BEGIN
            ERROR('Conditional failure');
          END;
  }
  CODE
  {
  }
}"""
    def read(_base, _company, name):
        source = {"Codeunit 90401": caller, "Codeunit 90402": callee}[name]
        return {"object_text": source, "source_file": name + ".txt",
                "source_sha256": hashlib.sha256(source.encode()).hexdigest()}
    monkeypatch.setattr(mcp_recursive, "_resolve_object", read)
    result = mcp_recursive._bounded_original_dynamic_dispatch(
        "demo", Path("."), "Codeunit 90401.Start", [])
    site = result["candidates"][0]
    assert site["candidate_object"] is None
    potential = site["possible_source_attested_assignment_targets"]
    assert potential[0]["object"] == "Codeunit 90402"
    assert potential[0]["source_attested"] is True
    assert potential[0]["reaching_definition_verified"] is False
    assert potential[0]["runtime_invoked"] is False
    assert result["indirect_calls_executed_verified"] is False


def test_indirect_run_source_attests_runtime_record_id_field_without_guessing_value(monkeypatch):
    codeunit = """OBJECT Codeunit 90401 Job Dispatcher
{
  PROPERTIES
  {
    TableNo=63000;
    OnRun=BEGIN
            CODEUNIT.RUN("Object ID to Run",Rec);
          END;
  }
  CODE
  {
  }
}"""
    table = """OBJECT Table 63000 Queue Entry
{
  FIELDS
  {
    { 5 ; ;Object ID to Run ;Integer }
  }
}"""
    def read(_root, _company, target):
        text = {"Codeunit 90401": codeunit, "Table 63000": table}[target]
        return {
            "object_text": text, "object_line_start": 1,
            "source_file": f"original/{target}.txt",
            "source_sha256": hashlib.sha256(text.encode()).hexdigest(),
        }
    monkeypatch.setattr(mcp_recursive, "_resolve_object", read)
    result = mcp_recursive._bounded_original_dynamic_dispatch(
        "demo", Path("."), "Codeunit 90401", [])
    assert result["candidate_count"] == 1
    site = result["candidates"][0]
    assert site["candidate_object"] is None
    field = site["runtime_record_field_origin"]
    assert field["table_id"] == 63000
    assert field["field_id"] == 5
    assert field["source_sha256"]
    assert field["runtime_value_known"] is False
    assert field["runtime_dispatch_verified"] is False
    assert site["candidate_executed"] is False
