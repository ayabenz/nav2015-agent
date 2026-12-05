from pathlib import Path

import pytest

from nav_ai.agents import AgentContext, AgentTask, CodeIntelligenceAgent, DebuggingAgent
from nav_ai.agents.base import AgentResult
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



def test_orchestrator_passes_prior_agent_results_for_deterministic_handoff():
    class FirstAgent:
        agent_id = "first"
        capabilities = ("shared_analysis",)

        def can_handle(self, task):
            return task.task_type == "shared_analysis"

        def execute(self, task, context):
            return AgentResult("first", task.task_type, "completed", "first evidence")

    class SecondAgent:
        agent_id = "second"
        capabilities = ("shared_analysis",)

        def can_handle(self, task):
            return task.task_type == "shared_analysis"

        def execute(self, task, context):
            assert len(context.prior_results) == 1
            assert context.prior_results[0].summary == "first evidence"
            return AgentResult("second", task.task_type, "completed", "handoff consumed")

    registry = AgentRegistry()
    registry.register(FirstAgent())
    registry.register(SecondAgent())
    result = MultiAgentOrchestrator(registry).run(
        AgentTask("shared_analysis", "coordinate"), AgentContext("Datascrip")
    )

    assert result.status == "completed"
    assert [item.agent_id for item in result.agent_results] == ["first", "second"]
    assert result.agent_results[1].summary == "handoff consumed"


def test_orchestrator_isolates_agent_failure_and_keeps_other_results():
    class FailingAgent:
        agent_id = "failing"
        capabilities = ("shared_analysis",)

        def can_handle(self, task):
            return task.task_type == "shared_analysis"

        def execute(self, task, context):
            raise RuntimeError("simulated specialist failure")

    class HealthyAgent:
        agent_id = "healthy"
        capabilities = ("shared_analysis",)

        def can_handle(self, task):
            return task.task_type == "shared_analysis"

        def execute(self, task, context):
            return AgentResult("healthy", task.task_type, "completed", "valid evidence")

    registry = AgentRegistry()
    registry.register(FailingAgent())
    registry.register(HealthyAgent())
    result = MultiAgentOrchestrator(registry).run(
        AgentTask("shared_analysis", "continue after failure"), AgentContext("Datascrip")
    )

    assert result.status == "partial"
    assert [item.status for item in result.agent_results] == ["failed", "completed"]
    assert result.execution_trace[-1]["status"] == "completed"
