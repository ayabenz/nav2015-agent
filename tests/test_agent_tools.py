from __future__ import annotations

import pytest

from nav_ai.agent_tools import (
    execute_agent_tool,
    list_agent_tools,
    list_specialized_agents,
)
from nav_ai.grounded_response import build_grounded_response

from .test_agent import _indexes


def test_provider_catalog_exposes_only_two_specialists_and_candidate_read_tools():
    names = [item["name"] for item in list_agent_tools()]
    assert names == ["run_code_intelligence", "investigate_nav_issue"]
    assert "search_symbols" not in names
    assert "run_shell" not in names


def test_code_intelligence_specialist_runs_existing_contract_and_returns_evidence(tmp_path):
    data_dir = _indexes(tmp_path)
    envelope = execute_agent_tool("run_code_intelligence", {
        "company": "demo",
        "intent": "symbol_search",
        "query": "PostItemJnlLine",
        "data_dir": str(data_dir),
    })

    assert envelope["status"] == "success"
    assert envelope["result"]["agent"]["agent_id"] == "code_intelligence"
    assert envelope["result"]["runtime_executed"] is False
    grounded = build_grounded_response(envelope)
    assert grounded["status"] == "grounded"
    assert grounded["citations"][0]["location"] == "Codeunit_80.txt:100-180"


def test_debugging_specialist_delegates_to_code_intelligence_and_never_confirms_runtime_root_cause(tmp_path):
    data_dir = _indexes(tmp_path)
    envelope = execute_agent_tool("investigate_nav_issue", {
        "company": "demo",
        "issue": "Unexpected posting result",
        "target": "Codeunit 80",
        "data_dir": str(data_dir),
    })

    agent = envelope["result"]["agent"]
    assert envelope["status"] == "success"
    assert agent["agent_id"] == "debugging"
    assert agent["metadata"]["root_cause_confirmed"] is False
    assert agent["metadata"]["investigation_tools"] == [
        "audit_object", "get_object_details", "analyze_impact", "trace_process"
    ]
    assert any("runtime" in item.casefold() for item in agent["limitations"])


@pytest.mark.parametrize(
    ("name", "arguments", "message"),
    [
        ("run_code_intelligence", {"company": "demo", "intent": "unknown", "query": "x"}, "Unsupported"),
        ("run_code_intelligence", {"company": "demo", "intent": "symbol_search"}, "requires 'query'"),
        ("run_code_intelligence", {"company": "demo", "intent": "impact", "target": "../../etc/passwd"}, "canonical"),
        ("investigate_nav_issue", {"company": "demo", "issue": "broken", "target": "Codeunit 80; DROP"}, "canonical"),
        ("investigate_nav_issue", {"company": "demo", "target": "Codeunit 80"}, "Missing required"),
    ],
)
def test_specialist_dispatch_rejects_invalid_requests(name, arguments, message):
    with pytest.raises(ValueError, match=message):
        execute_agent_tool(name, arguments)


def test_specialist_catalog_is_defensively_copied():
    tools = list_agent_tools()
    tools[0]["name"] = "run_shell"
    assert list_agent_tools()[0]["name"] == "run_code_intelligence"



def test_registry_discovery_returns_exactly_the_two_enabled_specialists():
    agents = list_specialized_agents()["agents"]
    assert [item["agent_id"] for item in agents] == ["code_intelligence", "debugging"]
    assert "symbol_search" in agents[0]["capabilities"]
    assert "root_cause_investigation" in agents[1]["capabilities"]


@pytest.mark.parametrize(("tool", "intent"), [
    ("run_code_intelligence", "object_details"),
    ("run_code_intelligence", "callers"),
    ("run_code_intelligence", "callees"),
    ("run_code_intelligence", "impact"),
    ("run_code_intelligence", "process_trace"),
    ("investigate_nav_issue", None),
])
def test_stage3_specialists_resolve_source_backed_names(tmp_path, tool, intent):
    import sqlite3
    data_dir = _indexes(tmp_path)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                   ("object", "Sales-Post", 80, "Codeunit", 80, "Sales-Post", "",
                    "Codeunit_80.txt", 1, 200))
    args = {"company": "demo", "target": "Sales Post", "data_dir": str(data_dir)}
    if intent:
        args["intent"] = intent
    else:
        args["issue"] = "Unexpected posting"
    result = execute_agent_tool(tool, args)
    assert result["status"] == "success"
    assert result["result"]["target"] == "Codeunit 80"
    assert result["result"]["runtime_executed"] is False


def test_stage3_specialist_ambiguous_name_fails_closed(tmp_path):
    import sqlite3
    data_dir = _indexes(tmp_path)
    with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
        for typ, num in (("Codeunit", 80), ("Page", 60020)):
            db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                       ("object", "Sales-Post", num, typ, num, "Sales-Post", "",
                        f"{typ}_{num}.txt", 1, 200))
    with pytest.raises(ValueError, match="Ambiguous NAV target"):
        execute_agent_tool("investigate_nav_issue", {
            "company": "demo", "issue": "posting issue", "target": "Sales Post",
            "data_dir": str(data_dir)})


def test_stage3_debugging_agent_resolves_named_procedure(tmp_path):
    data_dir = _indexes(tmp_path)
    result = execute_agent_tool("investigate_nav_issue", {
        "company": "demo", "issue": "Posting procedure investigation",
        "target": "PostItemJnlLine", "data_dir": str(data_dir)})
    assert result["status"] == "success"
    assert result["result"]["target"] == "Codeunit 80.PostItemJnlLine"
    assert result["result"]["runtime_executed"] is False
