"""Registry for discoverable specialized agents and their capabilities."""
from __future__ import annotations

from ..agents.base import Agent, AgentTask


class AgentRegistry:
    def __init__(self) -> None:
        self._agents: dict[str, Agent] = {}

    def register(self, agent: Agent) -> None:
        agent_id = getattr(agent, "agent_id", None)
        if not isinstance(agent_id, str) or not agent_id.strip():
            raise ValueError("Agent must expose a non-empty agent_id")
        if agent_id in self._agents:
            raise ValueError(f"Agent already registered: {agent_id}")
        self._agents[agent_id] = agent

    def get(self, agent_id: str) -> Agent:
        try:
            return self._agents[agent_id]
        except KeyError as exc:
            raise KeyError(f"Unknown agent: {agent_id}") from exc

    def resolve(self, task: AgentTask) -> list[Agent]:
        return [agent for agent in self._agents.values() if agent.can_handle(task)]

    def describe(self) -> list[dict[str, object]]:
        return [
            {"agent_id": agent.agent_id, "capabilities": list(agent.capabilities)}
            for agent in self._agents.values()
        ]
