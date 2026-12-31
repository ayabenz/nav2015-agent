"""P0/P5: generic retrieval expansion without loosening source evidence proof."""
import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location(
    "aq_dynamic_dispatch_probe",
    Path("scripts/workflows/aq_dynamic_dispatch_probe.py"))
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


def dispatch(target, *, record=False):
    row = {"source_file": "original.txt", "source_sha256": "a" * 64,
           "candidate_executed": False, "target_invocation_verified": False}
    if record:
        row["runtime_record_field_origin"] = {
            "source_file": "source.txt", "source_sha256": "b" * 64,
            "field_id": 45, "runtime_value_known": False,
            "runtime_dispatch_verified": False}
    return {"status": "success", "result": {"source_bound_dynamic_dispatch": {
        "analysis": "bounded_original_source_dynamic_dispatch_candidates",
        "runtime_evaluated": False, "indirect_calls_executed_verified": False,
        "candidate_count": 1, "candidates": [row]}}}


def test_p0_recovers_later_object_without_object_id_mapping():
    visits = []
    def query(name, params):
        if name == "retrieve_nav_source_body_evidence":
            return {"matches": [{"identity": f"Codeunit {n}.Inspect"}
                                for n in range(300, 303)]} if not params["candidate_offset"] else {
                "matches": [{"identity": "Codeunit 303.Run"}]}
        visits.append(params["target"])
        return dispatch(params["target"], record=params["target"].endswith("303")) if (
            params["target"].endswith(("300", "303"))) else {"status": "success", "result": {}}
    result = probe.probe_dynamic_dispatch(
        query, "company", page_size=3, max_pages=2, max_distinct_objects=8)
    assert result["status"] == "source_bound_record_origin_found"
    assert result["selected_dispatch"]["record_field_origins_attested"] == 1
    assert "Codeunit 303" in visits
    assert result["runtime_verified"] is False
    assert result["search_is_exhaustive"] is False


def test_p0_no_evidence_remains_failure_not_fake_success():
    def query(name, params):
        return {"matches": []} if name.startswith("retrieve") else {"status": "error"}
    result = probe.probe_dynamic_dispatch(query, "company")
    assert result["status"] == "no_attested_dispatch_in_bounded_search"
    assert result["selected_dispatch"] is None
    assert result["search_is_exhaustive"] is False


def test_p0_dispatch_without_record_origin_is_reported_separately():
    def query(name, params):
        if name.startswith("retrieve"):
            return {"matches": [{"identity": "Codeunit 900.Run"}]}
        return dispatch(params["target"])
    result = probe.probe_dynamic_dispatch(query, "company")
    assert result["status"] == "source_bound_dispatch_only"
    assert result["selected_dispatch"] is None
    assert result["other_attested_dispatch"]["source_bound_candidates"] == 1


@pytest.mark.parametrize("bad", [{"runtime_evaluated": True},
                                   {"indirect_calls_executed_verified": True}])
def test_p0_unverified_dispatch_cannot_be_promoted_to_runtime(bad):
    def query(name, params):
        if name.startswith("retrieve"):
            return {"matches": [{"identity": "Codeunit 900.Run"}]}
        value = dispatch(params["target"], record=True)
        value["result"]["source_bound_dynamic_dispatch"].update(bad)
        return value
    with pytest.raises(AssertionError):
        probe.probe_dynamic_dispatch(query, "company")


def test_p0_recover_one_recursive_failure_then_inspect_next_source_candidate():
    visited = []
    def query(name, params):
        if name.startswith("retrieve"):
            return {"matches": [{"identity": "Codeunit 800.Open"},
                                {"identity": "Codeunit 801.Run"}]}
        visited.append(params["target"])
        if params["target"] == "Codeunit 800":
            raise ValueError("MCP remote tool returned isError")
        return dispatch(params["target"], record=True)
    result = probe.probe_dynamic_dispatch(query, "company")
    assert visited == ["Codeunit 800", "Codeunit 801"]
    assert result["status"] == "source_bound_record_origin_found"
    assert result["unresolved_tool_errors"] >= 1
    assert result["complete_tool_coverage_verified"] is False
    assert result["runtime_verified"] is False


def test_p0_tool_arguments_always_respect_authoritative_recursive_tool_contract():
    from nav_ai.agent_contract import TOOL_DEFINITIONS
    recursive = next(x for x in TOOL_DEFINITIONS
                     if x["name"] == "trace_nav_recursive_call_graph")
    schema = recursive["input_schema"]
    observed = []
    def query(name, params):
        if name.startswith("retrieve"):
            return {"matches": [{"identity": "Codeunit 900.Run"}]}
        observed.append(params)
        return dispatch(params["target"], record=True)
    result = probe.probe_dynamic_dispatch(query, "company")
    assert result["selected_dispatch"]
    assert len(observed) == 1
    for key, value in observed[0].items():
        assert key in schema["properties"]
        prop = schema["properties"][key]
        if prop.get("type") == "integer":
            assert prop.get("minimum", value) <= value <= prop.get("maximum", value)
