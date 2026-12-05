from pathlib import Path

import pytest

from nav_ai.agents import AgentContext, AgentTask, CodeIntelligenceAgent, DebuggingAgent
from nav_ai.core.multi_agent import MultiAgentOrchestrator, build_default_orchestrator
from nav_ai.core.registry import AgentRegistry


def test_default_registry_exposes_only_requested_specialists():
    orchestrator = build_default_orchestrator()
    descriptions = orchestrator.registry.describe()
    assert [item["agent_id"] for item in descriptions] == ["code_intelligence", "debugging"]


def test_registry_rejects_duplicate_agent_ids():
    registry = AgentRegistry()
    registry.register(CodeIntelligenceAgent())
    with pytest.raises(ValueError, match="already registered"):
        registry.register(CodeIntelligenceAgent())


def test_code_intelligence_requires_explicit_supported_intent_without_tool_requests():
    agent = CodeIntelligenceAgent()
    result = agent.execute(AgentTask("code_intelligence", "inspect"), AgentContext("Datascrip"))
    assert result.status == "needs_clarification"
    assert result.evidence == []


def test_debugging_requires_target_and_does_not_claim_root_cause():
    result = DebuggingAgent().execute(
        AgentTask("debugging", "investigate posting error"), AgentContext("Datascrip")
    )
    assert result.status == "needs_clarification"
    assert result.metadata.get("root_cause_confirmed") is None


def test_orchestrator_routes_debugging_task_to_debugging_agent_only(monkeypatch):
    agent = DebuggingAgent()
    captured = {}

    def fake_execute(task, context):
        captured["task"] = task
        return __import__("nav_ai.agents.base", fromlist=["AgentResult"]).AgentResult(
            "debugging", task.task_type, "investigated", "static leads only"
        )

    monkeypatch.setattr(agent, "execute", fake_execute)
    registry = AgentRegistry()
    registry.register(CodeIntelligenceAgent())
    registry.register(agent)
    result = MultiAgentOrchestrator(registry).run(
        AgentTask("debugging", "posting error", target="Codeunit 80.PostItemJnlLine"),
        AgentContext("Datascrip", Path("data")),
    )
    assert result.status == "completed"
    assert [item.agent_id for item in result.agent_results] == ["debugging"]
    assert captured["task"].target == "Codeunit 80.PostItemJnlLine"


def test_unknown_task_returns_unsupported_without_running_agents():
    result = build_default_orchestrator().run(
        AgentTask("object_development", "modify codeunit"), AgentContext("Datascrip")
    )
    assert result.status == "unsupported"
    assert result.agent_results == []
