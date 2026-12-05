"""Common contracts for specialized NAV agents."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol


@dataclass(frozen=True)
class AgentTask:
    task_type: str
    request: str
    target: str | None = None
    query: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class AgentContext:
    company: str
    data_dir: Path = Path("data")
    session_id: str | None = None
    prior_results: tuple["AgentResult", ...] = ()


@dataclass
class AgentResult:
    agent_id: str
    task_type: str
    status: str
    summary: str
    evidence: list[dict[str, Any]] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "agent_id": self.agent_id,
            "task_type": self.task_type,
            "status": self.status,
            "summary": self.summary,
            "evidence": self.evidence,
            "limitations": self.limitations,
            "metadata": self.metadata,
        }


class Agent(Protocol):
    agent_id: str
    capabilities: tuple[str, ...]

    def can_handle(self, task: AgentTask) -> bool: ...

    def execute(self, task: AgentTask, context: AgentContext) -> AgentResult: ...
