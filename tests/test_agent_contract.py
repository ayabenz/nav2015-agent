from __future__ import annotations

import pytest

from nav_ai import agent_contract

from .test_agent import _indexes


def test_tool_catalog_is_versioned_and_has_strict_schemas():
    tools = agent_contract.list_tools()
    assert agent_contract.CONTRACT_VERSION == "1.1.0"
    assert len(tools) == 19
    assert {tool["name"] for tool in tools} == {
        "search_nav_source_symbols", "discover_nav_entrypoint_candidates", "analyze_nav_entrypoint_call_graph", "lookup_nav_object_metadata", "lookup_nav_procedure_metadata",
        "read_nav_object_cal_source", "read_nav_procedure_cal_source", "inspect_nav_object_structure",
        "find_nav_direct_callers", "find_nav_direct_callees", "trace_nav_transitive_callers", "find_nav_table_references",
        "analyze_nav_procedure_conditions", "trace_nav_bounded_call_paths", "trace_nav_recursive_call_graph", "search_nav_object_source_previews", "inspect_nav_call_graph_checkpoint", "list_candidate_analysis_reports", "read_candidate_analysis_report",
    }
    assert all(tool["input_schema"]["additionalProperties"] is False for tool in tools)


@pytest.mark.parametrize(
    ("name", "arguments", "intent"),
    [
        ("search_nav_source_symbols", {"company": "demo", "query": "PostItemJnlLine"}, "symbol_search"),
        ("lookup_nav_object_metadata", {"company": "demo", "target": "Codeunit 80"}, "object_detail"),
        ("lookup_nav_procedure_metadata", {"company": "demo", "target": "Codeunit 80.PostItemJnlLine"}, "procedure_detail"),
        ("find_nav_direct_callers", {"company": "demo", "target": "Codeunit 80.PostItemJnlLine"}, "direct_callers"),
        ("find_nav_direct_callees", {"company": "demo", "target": "Codeunit 80.PostItemJnlLine"}, "direct_callees"),
        ("trace_nav_transitive_callers", {"company": "demo", "target": "Codeunit 80.PostItemJnlLine"}, "transitive_impact"),
        ("find_nav_table_references", {"company": "demo", "target": "Table 36"}, "table_usage"),
        ("analyze_nav_procedure_conditions", {"company": "demo", "target": "Codeunit 80.PostItemJnlLine"}, "condition_explanation"),
        ("trace_nav_bounded_call_paths", {"company": "demo", "target": "Codeunit 80"}, "process_trace"),
    ],
)
def test_tool_dispatch_routes_to_expected_deterministic_intent(tmp_path, name, arguments, intent):
    data_dir = _indexes(tmp_path)
    if name == "analyze_nav_procedure_conditions":
        source = """OBJECT Codeunit 80 Sales-Post
{
  OBJECT-PROPERTIES
  {
  }
  CODE
  {
    PROCEDURE PostItemJnlLine()
    BEGIN
      IF TRUE THEN
        MESSAGE('posting');
    END;
  }
}
"""
        source_path = data_dir / "input" / "demo" / "Codeunit_80.txt"
        source_path.write_text(source, encoding="utf-8")
        lines = source.splitlines()
        procedure_line = next(i for i, line in enumerate(lines, 1) if "PROCEDURE PostItemJnlLine" in line)
        import sqlite3
        with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
            db.execute(
                "UPDATE symbols SET source_file=?,line=?,line_end=? WHERE name=?",
                ("Codeunit_80.txt", procedure_line, len(lines), "PostItemJnlLine"),
            )
    result = agent_contract.call_tool(name, {**arguments, "data_dir": str(data_dir)})
    assert result["contract_version"] == agent_contract.CONTRACT_VERSION
    assert result["tool_name"] == name
    assert result["status"] == "answered"
    assert result["error"] is None
    assert result["result"]["intent"] == intent
    assert result["result"]["runtime_executed"] is False


@pytest.mark.parametrize(
    ("name", "arguments", "message"),
    [
        ("unknown_tool", {"company": "demo"}, "Unknown NAV Agent tool"),
        ("search_nav_source_symbols", {"company": "demo"}, "Missing required"),
        ("search_nav_source_symbols", {"company": "demo", "query": "x", "extra": "y"}, "Unknown argument"),
        ("search_nav_source_symbols", {"company": "../outside", "query": "x"}, "company"),
        ("lookup_nav_object_metadata", {"company": "demo", "target": "not canonical"}, "canonical NAV identity"),
        ("find_nav_table_references", {"company": "demo", "target": "Codeunit 80"}, "requires a Table"),
        ("lookup_nav_object_metadata", {"company": "demo", "target": "Codeunit 80.PostItemJnlLine"}, "without a procedure"),
        ("lookup_nav_procedure_metadata", {"company": "demo", "target": "Codeunit 80"}, "requires an object.procedure"),
    ],
)
def test_contract_rejects_invalid_arguments(name, arguments, message):
    with pytest.raises(agent_contract.ToolContractError, match=message):
        agent_contract.call_tool(name, arguments)



def test_explain_condition_uses_condition_specific_prompt():
    assert agent_contract._question(
        "analyze_nav_procedure_conditions",
        {"target": "Codeunit 80.PostItemJnlLine"},
    ) == "Jelaskan kondisi Codeunit 80.PostItemJnlLine"


def test_procedure_tools_require_canonical_procedure_identity():
    for tool_name in ("lookup_nav_procedure_metadata", "analyze_nav_procedure_conditions"):
        with pytest.raises(agent_contract.ToolContractError, match="requires an object.procedure"):
            agent_contract.call_tool(tool_name, {"company": "demo", "target": "Codeunit 80"})


def test_execution_errors_have_stable_error_envelope():
    result = agent_contract.call_tool(
        "lookup_nav_object_metadata",
        {"company": "missing_company", "target": "Codeunit 80", "data_dir": "/not/a/nav/index"},
    )
    assert result["status"] == "error"
    assert result["result"] is None
    assert result["error"]["code"] == "NAV_ANALYSIS_ERROR"
    assert result["error"]["retryable"] is False


def test_routing_mismatch_fails_closed(monkeypatch):
    monkeypatch.setattr(agent_contract, "answer_question", lambda *args: {"intent": "object_detail"})
    result = agent_contract.call_tool(
        "find_nav_direct_callers",
        {"company": "demo", "target": "Codeunit 80"},
    )
    assert result["status"] == "error"
    assert result["error"]["code"] == "ROUTING_MISMATCH"


def test_source_tools_dispatch_and_validate_ranges(tmp_path):
    from .test_source_audit import _data
    data_dir = _data(tmp_path)
    object_result = agent_contract.call_tool(
        "read_nav_object_cal_source", {"company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir),
                              "start_line": 13, "end_line": 18})
    assert object_result["status"] == "success"
    assert object_result["result"]["line_start"] == 13
    procedure_result = agent_contract.call_tool(
        "read_nav_procedure_cal_source", {"company": "demo", "target": "Codeunit 80.PostItemJnlLine",
                                  "data_dir": str(data_dir)})
    assert procedure_result["status"] == "success"
    audit_result = agent_contract.call_tool(
        "inspect_nav_object_structure", {"company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir)})
    assert audit_result["status"] == "success"
    assert audit_result["result"]["counts"]["procedures"] == 1
    with pytest.raises(agent_contract.ToolContractError, match="end_line"):
        agent_contract.call_tool("read_nav_object_cal_source", {
            "company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir),
            "start_line": 13, "end_line": 5,
        })


def test_mcp_contract_discovery_tool(tmp_path):
    from nav_ai.agent_contract import call_tool, list_tools
    assert "discover_nav_entrypoint_candidates" in {item["name"] for item in list_tools()}
    result = call_tool("discover_nav_entrypoint_candidates", {
        "company": "datascrip", "query": "unknown", "data_dir": str(tmp_path),
    })
    assert result["status"] == "success"
    assert result["result"]["status"] == "index_missing"


def _add_named_object_symbol(data_dir):
    import sqlite3
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Sales-Post", 80, "Codeunit", 80, "Sales-Post", "",
                    "Codeunit_80.txt", 1, 200))


def test_named_object_routes_through_existing_agent(tmp_path):
    data_dir = _indexes(tmp_path)
    _add_named_object_symbol(data_dir)
    canonical = agent_contract.call_tool("lookup_nav_object_metadata", {
        "company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir),
    })
    named = agent_contract.call_tool("lookup_nav_object_metadata", {
        "company": "demo", "target": "Sales Post", "data_dir": str(data_dir),
    })
    assert named["status"] == canonical["status"]
    assert named["result"] == canonical["result"]


def test_named_target_ambiguity_is_fail_closed(tmp_path):
    import sqlite3
    data_dir = _indexes(tmp_path)
    _add_named_object_symbol(data_dir)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
                   "VALUES ('object','Sales-Post',60020,'Page',60020,'Sales-Post','','Page_60020.txt',1,1)")
    result = agent_contract.call_tool("lookup_nav_object_metadata", {
        "company": "demo", "target": "Sales Post", "data_dir": str(data_dir),
    })
    assert result["status"] == "error"
    assert result["error"]["code"] == "AMBIGUOUS_NAV_TARGET"
    assert {item["identity"] for item in result["error"]["candidates"]} == {"Codeunit 80", "Page 60020"}


def test_named_recursive_target_resolves_before_dispatch(tmp_path, monkeypatch):
    data_dir = _indexes(tmp_path)
    _add_named_object_symbol(data_dir)
    from nav_ai import mcp_recursive
    monkeypatch.setattr(mcp_recursive, "inspect_nav_call_graph_checkpoint", lambda **kwargs: kwargs)
    result = agent_contract.call_tool("inspect_nav_call_graph_checkpoint", {
        "company": "demo", "target": "Sales Post", "data_dir": str(data_dir),
    })
    assert result["status"] == "success"
    assert result["result"]["target"] == "Codeunit 80"


def test_master_stage1_sales_post_regression_and_error_envelopes(tmp_path):
    """Reproduce historical name rejection vs canonical path, then verify indexed repair."""
    data_dir = _indexes(tmp_path)
    canonical = agent_contract.call_tool("lookup_nav_object_metadata", {
        "company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir),
    })
    assert canonical["status"] == "answered"
    # Before a matching symbol is indexed, name-only lookup must fail closed.
    with pytest.raises(agent_contract.ToolContractError, match="not found in indexed source"):
        agent_contract.call_tool("lookup_nav_object_metadata", {
            "company": "demo", "target": "Sales Post", "data_dir": str(data_dir),
        })
    _add_named_object_symbol(data_dir)
    repaired = agent_contract.call_tool("lookup_nav_object_metadata", {
        "company": "demo", "target": "Sales Post", "data_dir": str(data_dir),
    })
    assert repaired["status"] == canonical["status"]
    assert repaired["result"] == canonical["result"]
    with pytest.raises(agent_contract.ToolContractError, match="not found"):
        agent_contract.call_tool("lookup_nav_object_metadata", {
            "company": "demo", "target": "Unknown Datascrip Object",
            "data_dir": str(data_dir),
        })
    import sqlite3
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute(
            "INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
            "VALUES ('object','Sales-Post',60020,'Page',60020,'Sales-Post','','Page_60020.txt',1,1)"
        )
    ambiguous = agent_contract.call_tool("lookup_nav_object_metadata", {
        "company": "demo", "target": "Sales Post", "data_dir": str(data_dir),
    })
    assert ambiguous["status"] == "error"
    assert ambiguous["error"]["code"] == "AMBIGUOUS_NAV_TARGET"
    assert ambiguous["error"]["retryable"] is False
    assert len(ambiguous["error"]["candidates"]) == 2


def test_master_stage1_inventory_baseline_read_only():
    """Protect persisted candidate counts and fingerprint identities without retracing."""
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1] / "reports/datascrip/business_process"
    summary_path = root / "candidate_inventory_summary.json"
    manifest_path = root / "candidate_manifest.json"
    summary_before = summary_path.read_bytes()
    manifest_before = manifest_path.read_bytes()
    summary = json.loads(summary_before)
    manifest = json.loads(manifest_before)
    assert summary["total_candidate_count"] == 785
    assert summary["completed_candidate_count"] == 785
    assert summary["remaining_candidate_count"] == 0
    assert manifest["total_candidate_count"] == 785
    assert len(manifest["candidates"]) == 785
    for key in ("global_analysis_fingerprint", "analysis_fingerprint", "source_sha"):
        assert summary[key] and summary[key] == manifest[key]
    assert all(candidate["status"] == "completed" for candidate in manifest["candidates"].values())
    assert summary_path.read_bytes() == summary_before
    assert manifest_path.read_bytes() == manifest_before


@pytest.mark.parametrize(("tool", "canonical", "named"), [
    ("lookup_nav_object_metadata", "Codeunit 80", "Sales Post"),
    ("find_nav_direct_callers", "Codeunit 80", "Sales Post"),
    ("find_nav_direct_callees", "Codeunit 80", "Sales Post"),
    ("trace_nav_transitive_callers", "Codeunit 80", "Sales Post"),
    ("trace_nav_bounded_call_paths", "Codeunit 80", "Sales Post"),
    ("lookup_nav_procedure_metadata", "Codeunit 80.PostItemJnlLine", "PostItemJnlLine"),
    ("analyze_nav_procedure_conditions", "Codeunit 80.PostItemJnlLine", "PostItemJnlLine"),
    ("find_nav_table_references", "Table 36", "Sales Header"),
])
def test_stage3_indexed_name_parity_across_agent_tools(tmp_path, tool, canonical, named):
    import sqlite3
    data_dir = _indexes(tmp_path)
    _add_named_object_symbol(data_dir)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Sales Header", 36, "Table", 36, "Sales Header", "",
                    "Table_36.txt", 1, 100))
    canonical_result = agent_contract.call_tool(tool, {
        "company": "demo", "target": canonical, "data_dir": str(data_dir)})
    named_result = agent_contract.call_tool(tool, {
        "company": "demo", "target": named, "data_dir": str(data_dir)})
    assert named_result == canonical_result


@pytest.mark.parametrize("tool", [
    "lookup_nav_object_metadata", "read_nav_object_cal_source", "inspect_nav_object_structure", "find_nav_direct_callers",
    "find_nav_direct_callees", "trace_nav_transitive_callers", "trace_nav_bounded_call_paths", "trace_nav_recursive_call_graph",
    "inspect_nav_call_graph_checkpoint", "search_nav_object_source_previews",
])
def test_stage3_ambiguity_consistent_across_object_tools(tmp_path, tool):
    import sqlite3
    data_dir = _indexes(tmp_path)
    _add_named_object_symbol(data_dir)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Sales-Post", 60020, "Page", 60020, "Sales-Post", "",
                    "Page_60020.txt", 1, 1))
    args = {"company": "demo", "data_dir": str(data_dir)}
    args["query" if tool == "search_nav_object_source_previews" else "target"] = "Sales Post"
    result = agent_contract.call_tool(tool, args)
    assert result["status"] == "error"
    assert result["error"]["code"] == "AMBIGUOUS_NAV_TARGET"
    assert {"Codeunit 80", "Page 60020"} <= {c["identity"] for c in result["error"]["candidates"]}
    assert result["error"]["candidates"][0]["score"] == result["error"]["candidates"][1]["score"]


def test_stage3_search_object_source_name_resolves_before_dispatch(tmp_path, monkeypatch):
    from nav_ai import mcp_recursive
    data_dir = _indexes(tmp_path)
    _add_named_object_symbol(data_dir)
    monkeypatch.setattr(mcp_recursive, "search_nav_object_source_previews", lambda **kwargs: kwargs)
    named = agent_contract.call_tool("search_nav_object_source_previews", {
        "company": "demo", "query": "Sales Post", "data_dir": str(data_dir)})
    canonical = agent_contract.call_tool("search_nav_object_source_previews", {
        "company": "demo", "query": "Codeunit 80", "data_dir": str(data_dir)})
    assert named == canonical
    assert named["result"]["query"] == "Codeunit 80"


def test_stage3_named_recursive_trace_and_checkpoint_reuse(tmp_path, monkeypatch):
    from nav_ai import mcp_recursive
    data_dir = _indexes(tmp_path)
    _add_named_object_symbol(data_dir)
    captured = []
    def fake(**kwargs):
        captured.append(kwargs)
        return {"target": kwargs["target"], "runtime_executed": False}
    monkeypatch.setattr(mcp_recursive, "trace_nav_recursive_call_graph", fake)
    for target in ("Sales Post", "Codeunit 80"):
        result = agent_contract.call_tool("trace_nav_recursive_call_graph", {
            "company": "demo", "target": target, "data_dir": str(data_dir),
            "reuse_checkpoint": True, "max_depth": 2})
        assert result["status"] == "success"
        assert result["result"]["target"] == "Codeunit 80"
    assert captured[0] == captured[1]


def test_stage3_named_procedure_source_and_object_audit_parity(tmp_path):
    import sqlite3
    from .test_source_audit import _SOURCE
    data_dir = _indexes(tmp_path)
    (data_dir / "input" / "demo" / "AllObjects.txt").write_bytes(_SOURCE.encode("cp1252"))
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Sales-Post", 80, "Codeunit", 80, "Sales-Post", "",
                    "Codeunit_80.txt", 1, 200))
    for tool, named, canonical in (
        ("read_nav_object_cal_source", "Sales Post", "Codeunit 80"),
        ("inspect_nav_object_structure", "Sales Post", "Codeunit 80"),
        ("read_nav_procedure_cal_source", "PostItemJnlLine", "Codeunit 80.PostItemJnlLine"),
    ):
        args = {"company": "demo", "data_dir": str(data_dir)}
        actual = agent_contract.call_tool(tool, {**args, "target": named})
        expected = agent_contract.call_tool(tool, {**args, "target": canonical})
        assert actual == expected


def test_stage6_missing_index_preserves_legacy_invalid_params(tmp_path):
    with pytest.raises(agent_contract.ToolContractError, match="canonical NAV identity"):
        agent_contract.call_tool("lookup_nav_object_metadata", {
            "company": "demo", "target": "Sales Post", "data_dir": str(tmp_path)})


def test_stage6_missing_name_preserves_legacy_error(tmp_path):
    data_dir = _indexes(tmp_path)
    with pytest.raises(agent_contract.ToolContractError, match="not found"):
        agent_contract.call_tool("trace_nav_recursive_call_graph", {
            "company": "demo", "target": "zzunknown_target_001", "data_dir": str(data_dir)})


def test_stage6_ambiguity_has_explicit_clarification(tmp_path):
    import sqlite3
    data_dir = _indexes(tmp_path)
    _add_named_object_symbol(data_dir)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Sales-Post", 60020, "Page", 60020, "Sales-Post", "",
                    "Page_60020.txt", 1, 1))
    result = agent_contract.call_tool("lookup_nav_object_metadata", {
        "company": "demo", "target": "Sales Post", "data_dir": str(data_dir)})
    assert result["error"]["type"] == "AMBIGUOUS_TARGET"
    assert result["error"]["requires_clarification"] is True
    assert len(result["error"]["candidates"]) >= 2


def test_stage6_missing_name_error_is_typed_with_source_backed_nearest(tmp_path):
    import sqlite3
    data_dir = _indexes(tmp_path)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Sales-Post", 80, "Codeunit", 80, "Sales-Post", "",
                    "Codeunit_80.txt", 1, 10))
    with pytest.raises(agent_contract.MissingTargetError) as captured:
        agent_contract.call_tool("lookup_nav_object_metadata", {
            "company": "demo", "target": "Sales Unknown", "data_dir": str(data_dir)})
    error = captured.value.as_error()
    assert error["code"] == "NOT_FOUND"
    assert error["candidates"]
    assert error["candidates"][0]["identity"] == "Codeunit 80"
    assert error["candidates"][0]["source_file"] == "Codeunit_80.txt"
    assert error["retryable"] is False


def test_stage6_schema_preserves_optional_source_backed_discovery():
    tools = {t["name"]: t for t in agent_contract.list_tools()}
    assert "business questions" in tools["discover_nav_entrypoint_candidates"]["description"]
    object_target = tools["lookup_nav_object_metadata"]["input_schema"]["properties"]["target"]["description"]
    procedure_target = tools["lookup_nav_procedure_metadata"]["input_schema"]["properties"]["target"]["description"]
    assert "any suitable source-backed discovery tool" in object_target
    assert "symbol/source search" in procedure_target
    assert "discover_nav_entrypoint_candidates" not in object_target
    assert "search_nav_source_symbols" not in procedure_target


def test_stage6_missing_index_has_typed_remediation_and_legacy_error(tmp_path):
    with pytest.raises(agent_contract.IndexUnavailableError, match="canonical NAV identity") as caught:
        agent_contract.call_tool("lookup_nav_object_metadata", {
            "company": "demo", "target": "Sales Post", "data_dir": str(tmp_path)})
    err = caught.value.as_error()
    assert err["code"] == "INDEX_UNAVAILABLE"
    assert "symbol index" in err["remediation"]


@pytest.mark.parametrize("tool", sorted(agent_contract._RESOLVABLE_TARGET_TOOLS))
def test_stage7_all_target_tools_fail_closed_on_unindexed_names(tmp_path, tool):
    """M7.2/M7.3: every target-taking adapter must refuse fabricated identities."""
    data_dir = _indexes(tmp_path)
    args = {"company": "demo", "data_dir": str(data_dir)}
    args["query" if tool == "search_nav_object_source_previews" else "target"] = "Totally Unknown Custom Object"
    with pytest.raises(agent_contract.MissingTargetError) as captured:
        agent_contract.call_tool(tool, args)
    error = captured.value.as_error()
    assert error["code"] == "NOT_FOUND"
    assert error["candidates"] == []
    assert error["retryable"] is False


@pytest.mark.parametrize("tool", sorted(agent_contract._RESOLVABLE_TARGET_TOOLS))
def test_stage7_all_target_tools_reject_malformed_names(tmp_path, tool):
    """M7.3: malformed input is never accepted as a name or source identity."""
    data_dir = _indexes(tmp_path)
    args = {"company": "demo", "data_dir": str(data_dir)}
    args["query" if tool == "search_nav_object_source_previews" else "target"] = "Sales Post; DROP TABLE symbols"
    with pytest.raises(agent_contract.ToolContractError, match="Invalid target"):
        agent_contract.call_tool(tool, args)

def test_business_analysis_contract_bounded_validation(tmp_path):
    from nav_ai.agent_contract import ToolContractError
    from .test_agent import _indexes
    data_dir = _indexes(tmp_path)
    base = {"company": "demo", "query": "sales posting", "data_dir": str(data_dir)}
    result = agent_contract.call_tool("analyze_nav_entrypoint_call_graph", base)
    assert result["status"] == "success"
    assert result["result"]["runtime_executed"] is False
    assert result["result"]["evidence_policy"] == "indexed_source_only"
    for bad in ({"max_depth": 11}, {"max_nodes": 0}, {"limit": 21}, {"max_depth": True}):
        with pytest.raises(ToolContractError):
            agent_contract.call_tool("analyze_nav_entrypoint_call_graph", {**base, **bad})
