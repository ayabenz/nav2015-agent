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
