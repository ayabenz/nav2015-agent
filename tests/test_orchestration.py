from __future__ import annotations

import json

import pytest

from nav_ai import orchestration
from nav_ai.orchestration import AssistantTurn, ToolCall, run_turn
from .test_agent import _indexes


class FakeProvider:
    def __init__(self, *turns):
        self.turns = list(turns)
        self.calls = []

    def complete(self, messages, tools):
        self.calls.append((list(messages), list(tools)))
        return self.turns.pop(0)


def test_provider_neutral_orchestrator_executes_sequential_tool_calls(monkeypatch):
    seen = []

    def fake_call_tool(name, arguments):
        seen.append((name, arguments))
        return {
            "contract_version": "1.1.0",
            "tool_name": name,
            "status": "success",
            "result": {
                "status": "answered",
                "answer": "NAV evidence",
                "evidence": [{"node": "Codeunit 80.PostItemJnlLine"}],
                "runtime_executed": False,
            },
            "error": None,
        }

    monkeypatch.setattr(orchestration, "call_tool", fake_call_tool)
    provider = FakeProvider(
        AssistantTurn(tool_calls=(
            ToolCall("call-1", "search_nav_source_symbols", {"company": "demo", "query": "Item"}),
        )),
        AssistantTurn(content="Found the indexed NAV evidence."),
    )
    original = [{"role": "user", "content": "Find Item"}]

    result = run_turn(provider, original)

    assert result.status == "success"
    assert result.answer == "NAV evidence"
    assert result.grounded_response["status"] == "grounded"
    assert result.grounded_response["citations"][0]["identity"] == "Codeunit 80.PostItemJnlLine"
    assert result.tool_calls_executed == 1
    assert result.tool_rounds == 1
    assert result.stop_reason == "assistant_completed"
    assert seen == [("search_nav_source_symbols", {"company": "demo", "query": "Item"})]
    assert original == [{"role": "user", "content": "Find Item"}]
    assert provider.calls[0][1][0]["name"] == "delegate_nav_source_analysis"
    assert provider.calls[0][1][1]["name"] == "delegate_nav_issue_diagnosis"
    assert "search_nav_source_symbols" not in {item["name"] for item in provider.calls[0][1]}
    tool_message = next(message for message in result.messages if message["role"] == "tool")
    assert tool_message["tool_call_id"] == "call-1"
    assert json.loads(tool_message["content"])["result"]["answer"] == "NAV evidence"


def test_unknown_tool_is_rejected_at_contract_boundary():
    provider = FakeProvider(
        AssistantTurn(tool_calls=(ToolCall("call-x", "run_shell", {}),)),
        AssistantTurn(content="I cannot run arbitrary tools."),
    )

    result = run_turn(provider, [{"role": "user", "content": "Do something"}])

    assert result.status == "success"
    tool_result = json.loads(next(
        message["content"] for message in result.messages if message["role"] == "tool"
    ))
    assert tool_result["error"]["code"] == "TOOL_CONTRACT_ERROR"


def test_tool_call_budget_is_enforced(monkeypatch):
    invoked = []
    monkeypatch.setattr(
        orchestration, "call_tool",
        lambda name, args: invoked.append(name) or {"status": "success"},
    )
    provider = FakeProvider(
        AssistantTurn(tool_calls=(
            ToolCall("1", "search_nav_source_symbols", {}),
            ToolCall("2", "search_nav_source_symbols", {}),
        )),
        AssistantTurn(content="Budget respected."),
    )

    result = run_turn(
        provider, [{"role": "user", "content": "Search"}], max_tool_calls=1,
    )

    assert len(invoked) == 1
    assert result.tool_calls_executed == 1
    tool_messages = [m for m in result.messages if m["role"] == "tool"]
    assert json.loads(tool_messages[1]["content"])["error"]["code"] == "TOOL_CALL_LIMIT"


def test_tool_round_limit_stops_repeated_provider_requests(monkeypatch):
    invoked = []
    monkeypatch.setattr(
        orchestration, "call_tool",
        lambda name, args: invoked.append(name) or {"status": "success"},
    )
    provider = FakeProvider(
        AssistantTurn(tool_calls=(ToolCall("1", "search_nav_source_symbols", {}),)),
        AssistantTurn(tool_calls=(ToolCall("2", "search_nav_source_symbols", {}),)),
    )

    result = run_turn(
        provider, [{"role": "user", "content": "Search"}], max_tool_rounds=1,
    )

    assert result.status == "incomplete"
    assert result.stop_reason == "tool_round_limit"
    assert result.tool_rounds == 1
    assert result.tool_calls_executed == 1
    assert len(provider.calls) == 2
    assert len(invoked) == 1
    tool_messages = [m for m in result.messages if m["role"] == "tool"]
    assert json.loads(tool_messages[-1]["content"])["error"]["code"] == "TOOL_ROUND_LIMIT"


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"max_tool_rounds": -1}, "max_tool_rounds"),
        ({"max_tool_calls": 0}, "max_tool_calls"),
    ],
)
def test_invalid_orchestration_limits_are_rejected(kwargs, message):
    with pytest.raises(ValueError, match=message):
        run_turn(FakeProvider(AssistantTurn(content="unused")), [], **kwargs)


def test_provider_must_return_normalized_assistant_turn():
    provider = FakeProvider({"content": "not normalized"})
    with pytest.raises(TypeError, match="AssistantTurn"):
        run_turn(provider, [])



def test_orchestrator_invokes_real_agent_tool_contract(tmp_path):
    data_dir = _indexes(tmp_path)
    provider = FakeProvider(
        AssistantTurn(tool_calls=(ToolCall(
            "lookup-1",
            "search_nav_source_symbols",
            {"company": "demo", "query": "PostItemJnlLine", "data_dir": str(data_dir)},
        ),)),
        AssistantTurn(content="The NAV index returned the symbol evidence."),
    )

    result = run_turn(provider, [{"role": "user", "content": "Find PostItemJnlLine"}])

    assert result.status == "success"
    assert result.tool_calls_executed == 1
    tool_result = json.loads(next(
        message["content"] for message in result.messages if message["role"] == "tool"
    ))
    assert tool_result["contract_version"] == "1.1.0"
    assert tool_result["tool_name"] == "search_nav_source_symbols"
    assert tool_result["status"] == "answered"
    assert tool_result["result"]["intent"] == "symbol_search"
    assert tool_result["result"]["runtime_executed"] is False



def test_duplicate_tool_call_ids_are_rejected_without_second_dispatch(monkeypatch):
    invoked = []
    monkeypatch.setattr(
        orchestration, "call_tool",
        lambda name, args: invoked.append(name) or {"status": "success"},
    )
    provider = FakeProvider(
        AssistantTurn(tool_calls=(
            ToolCall("duplicate", "search_nav_source_symbols", {}),
            ToolCall("duplicate", "search_nav_source_symbols", {}),
        )),
        AssistantTurn(content="Duplicate call ID was rejected."),
    )

    result = run_turn(provider, [{"role": "user", "content": "Search"}])

    assert invoked == ["search_nav_source_symbols"]
    tool_messages = [m for m in result.messages if m["role"] == "tool"]
    assert json.loads(tool_messages[-1]["content"])["error"]["code"] == "INVALID_TOOL_CALL_ID"



def test_orchestrator_does_not_return_model_claim_when_tool_evidence_is_missing(monkeypatch):
    monkeypatch.setattr(
        orchestration, "call_tool",
        lambda name, args: {
            "contract_version": "1.1.0",
            "tool_name": name,
            "status": "answered",
            "result": {"status": "answered", "answer": "No evidence.", "evidence": []},
            "error": None,
        },
    )
    provider = FakeProvider(
        AssistantTurn(tool_calls=(ToolCall("no-evidence", "search_nav_source_symbols", {}),)),
        AssistantTurn(content="Invented claim: posting definitely occurred."),
    )

    result = run_turn(provider, [{"role": "user", "content": "Did posting occur?"}])

    assert result.grounded_response["status"] == "insufficient_evidence"
    assert result.answer == "Bukti terindeks yang cukup tidak ditemukan; NAV Agent tidak akan menyimpulkan hasil."
    assert "Invented claim" not in result.answer


def test_orchestrator_combines_citations_from_multiple_tool_rounds(monkeypatch):
    calls = iter([
        {
            "contract_version": "1.1.0", "tool_name": "find_nav_direct_callers", "status": "answered",
            "result": {"status": "answered", "answer": "Caller ditemukan.",
                       "evidence": [{"node": "Codeunit 50081.Receive"}]},
            "error": None,
        },
        {
            "contract_version": "1.1.0", "tool_name": "find_nav_table_references", "status": "answered",
            "result": {"status": "answered", "answer": "Table usage ditemukan.",
                       "evidence": [{"node": "Codeunit 80.PostItemJnlLine"}]},
            "error": None,
        },
    ])
    monkeypatch.setattr(orchestration, "call_tool", lambda name, args: next(calls))
    provider = FakeProvider(
        AssistantTurn(tool_calls=(ToolCall("caller", "find_nav_direct_callers", {}),)),
        AssistantTurn(tool_calls=(ToolCall("usage", "find_nav_table_references", {}),)),
        AssistantTurn(content="A polished but unverified synthesis."),
    )

    result = run_turn(provider, [{"role": "user", "content": "Trace the dependency"}])

    assert result.grounded_response["status"] == "grounded"
    assert [item["id"] for item in result.grounded_response["citations"]] == ["E1", "E2"]
    assert "Caller ditemukan." in result.answer
    assert "Table usage ditemukan." in result.answer



def test_ai_tool_catalog_routes_code_questions_through_specialist_and_grounded_evidence(tmp_path):
    from .test_agent import _indexes

    data_dir = _indexes(tmp_path)
    provider = FakeProvider(
        AssistantTurn(tool_calls=(ToolCall(
            "agent-code-1",
            "delegate_nav_source_analysis",
            {
                "company": "demo",
                "intent": "symbol_search",
                "query": "PostItemJnlLine",
                "data_dir": str(data_dir),
            },
        ),)),
        AssistantTurn(content="Model draft must be replaced by grounded evidence."),
    )

    result = run_turn(provider, [{"role": "user", "content": "Find PostItemJnlLine"}])

    assert result.status == "success"
    assert result.tool_calls_executed == 1
    assert result.grounded_response["status"] == "grounded"
    assert result.grounded_response["citations"][0]["location"] == "Codeunit_80.txt:100-180"
    tool_message = next(item for item in result.messages if item["role"] == "tool")
    envelope = json.loads(tool_message["content"])
    assert envelope["tool_name"] == "delegate_nav_source_analysis"
    assert envelope["result"]["agent"]["agent_id"] == "code_intelligence"
    assert envelope["result"]["runtime_executed"] is False


def test_ai_tool_catalog_routes_debugging_to_agent_three_with_static_limitations(tmp_path):
    from .test_agent import _indexes

    data_dir = _indexes(tmp_path)
    provider = FakeProvider(
        AssistantTurn(tool_calls=(ToolCall(
            "agent-debug-1",
            "delegate_nav_issue_diagnosis",
            {
                "company": "demo",
                "issue": "Posting produces an unexpected result",
                "target": "Codeunit 80",
                "data_dir": str(data_dir),
            },
        ),)),
        AssistantTurn(content="Unverified model diagnosis."),
    )

    result = run_turn(provider, [{"role": "user", "content": "Investigate posting issue"}])

    assert result.grounded_response["status"] == "grounded"
    tool_message = next(item for item in result.messages if item["role"] == "tool")
    envelope = json.loads(tool_message["content"])
    agent = envelope["result"]["agent"]
    assert agent["agent_id"] == "debugging"
    assert agent["metadata"]["root_cause_confirmed"] is False
    assert any("runtime" in item.casefold() for item in agent["limitations"])
    assert result.answer != "Unverified model diagnosis."


def test_specialist_tool_validation_rejects_noncanonical_targets_without_execution():
    provider = FakeProvider(
        AssistantTurn(tool_calls=(ToolCall(
            "agent-invalid",
            "delegate_nav_issue_diagnosis",
            {"company": "demo", "issue": "broken posting", "target": "../../etc/passwd"},
        ),)),
        AssistantTurn(content="The invalid target was rejected."),
    )

    result = run_turn(provider, [{"role": "user", "content": "Investigate"}])

    envelope = json.loads(next(item["content"] for item in result.messages if item["role"] == "tool"))
    assert envelope["status"] == "error"
    assert envelope["error"]["code"] == "TOOL_CONTRACT_ERROR"
