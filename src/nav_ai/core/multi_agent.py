"""Deterministic multi-agent dispatch and result aggregation."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from ..agents.base import AgentContext, AgentResult, AgentTask
from .registry import AgentRegistry


@dataclass
class MultiAgentResult:
    status: str
    task_type: str
    agent_results: list[AgentResult] = field(default_factory=list)
    execution_trace: list[dict[str, str]] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "task_type": self.task_type,
            "agent_results": [item.to_dict() for item in self.agent_results],
            "execution_trace": list(self.execution_trace),
        }


class MultiAgentOrchestrator:
    """Dispatch tasks to registered agents without coupling them to an LLM.

    Agent selection is deterministic. An AI planner can later create AgentTask
    instances, while this execution boundary remains independently testable.
    """

    def __init__(self, registry: AgentRegistry) -> None:
        self.registry = registry

    def run(self, task: AgentTask, context: AgentContext,
            *, agent_ids: Iterable[str] | None = None) -> MultiAgentResult:
        if agent_ids is None:
            selected = self.registry.resolve(task)
        else:
            selected = [self.registry.get(agent_id) for agent_id in agent_ids]
            selected = [agent for agent in selected if agent.can_handle(task)]
        if not selected:
            return MultiAgentResult("unsupported", task.task_type)

        results: list[AgentResult] = []
        trace: list[dict[str, str]] = []
        for agent in selected:
            trace.append({"event": "agent_started", "agent_id": agent.agent_id})
            try:
                result = agent.execute(task, AgentContext(
                    company=context.company, data_dir=context.data_dir,
                    session_id=context.session_id, prior_results=tuple(results),
                ))
            except Exception as exc:
                result = AgentResult(
                    agent_id=agent.agent_id, task_type=task.task_type,
                    status="failed", summary="Agent execution failed.",
                    limitations=[f"{type(exc).__name__}: {exc}"],
                )
            results.append(result)
            trace.append({"event": "agent_finished", "agent_id": agent.agent_id,
                          "status": result.status})

        statuses = {item.status for item in results}
        status = "completed" if statuses <= {"completed", "investigated"} else (
            "partial" if statuses - {"failed"} else "failed"
        )
        return MultiAgentResult(status, task.task_type, results, trace)


def build_default_orchestrator() -> MultiAgentOrchestrator:
    """Create the initial platform registry with the two requested agents."""
    from ..agents import CodeIntelligenceAgent, DebuggingAgent

    code_agent = CodeIntelligenceAgent()
    registry = AgentRegistry()
    registry.register(code_agent)
    registry.register(DebuggingAgent(code_agent))
    return MultiAgentOrchestrator(registry)
