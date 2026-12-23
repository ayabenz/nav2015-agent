"""Provider-neutral tool orchestration for conversational NAV clients.

Provider adapters translate their native chat/tool-call format to the small
protocol in this module. This layer owns tool selection/execution sequencing;
it does not contain provider SDKs, credentials, NAV analysis logic, or session
persistence.
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Mapping, Protocol, Sequence

from .agent_contract import ToolContractError, call_tool, list_tools
from .agent_tools import execute_agent_tool, list_agent_tools
from .grounded_response import build_grounded_response


@dataclass(frozen=True)
class ToolCall:
    """A provider-independent request to invoke one declared NAV Agent tool."""

    id: str
    name: str
    arguments: Any


@dataclass(frozen=True)
class AssistantTurn:
    """Normalized assistant response returned by a provider adapter."""

    content: str | None = None
    tool_calls: tuple[ToolCall, ...] = ()


class ChatProvider(Protocol):
    """Minimal interface implemented by OpenAI, Anthropic, or other adapters.

    Messages use a provider-neutral representation. Adapters are responsible
    for translating this representation to and from their provider's API.
    """

    def complete(
        self,
        messages: Sequence[Mapping[str, Any]],
        tools: Sequence[Mapping[str, Any]],
    ) -> AssistantTurn:
        """Return the next assistant turn, optionally requesting NAV tools."""
        ...


@dataclass
class OrchestrationResult:
    status: str
    answer: str | None
    messages: list[dict[str, Any]]
    tool_calls_executed: int
    tool_rounds: int
    stop_reason: str
    grounded_response: dict[str, Any] | None = None


@dataclass
class _Budget:
    max_tool_calls: int
    executed: int = 0


def _tool_error(call: ToolCall, code: str, message: str) -> dict[str, Any]:
    return {
        "contract_version": "1.1.0",
        "tool_name": call.name,
        "status": "error",
        "result": None,
        "error": {"code": code, "message": message, "retryable": False},
    }


def run_turn(
    provider: ChatProvider,
    messages: Sequence[Mapping[str, Any]],
    *,
    max_tool_rounds: int = 4,
    max_tool_calls: int = 12,
) -> OrchestrationResult:
    """Run one user turn, allowing bounded sequential NAV tool calls.

    The caller supplies the conversation messages and owns session persistence.
    The input messages are copied and never mutated. All tool execution passes
    through the stable Agent Tool Contract; arbitrary functions are not exposed.
    """
    if max_tool_rounds < 0:
        raise ValueError("max_tool_rounds must be zero or greater")
    if max_tool_calls < 1:
        raise ValueError("max_tool_calls must be at least one")

    transcript = [dict(message) for message in messages]
    budget = _Budget(max_tool_calls=max_tool_calls)
    rounds = 0
    # Models select one of the registered specialists rather than choosing
    # low-level analyzer functions directly. Persisted Candidate Results remain
    # directly readable; legacy tool calls are still accepted for compatibility.
    candidate_tools = [
        item for item in list_tools()
        if item["name"] in {"list_candidate_analysis_reports", "read_candidate_analysis_report"}
    ]
    catalog = list_agent_tools() + candidate_tools

    while True:
        turn = provider.complete(transcript, catalog)
        if not isinstance(turn, AssistantTurn):
            raise TypeError("Provider.complete must return an AssistantTurn")
        if not turn.tool_calls:
            grounded = None
            answer = turn.content
            if budget.executed:
                tool_envelopes = []
                for message in transcript:
                    if message.get("role") != "tool":
                        continue
                    try:
                        decoded = json.loads(message.get("content", ""))
                    except (TypeError, json.JSONDecodeError):
                        continue
                    if isinstance(decoded, dict):
                        tool_envelopes.append(decoded)
                grounded = build_grounded_response(tool_envelopes)
                # Do not expose an unverified model draft as a NAV conclusion.
                answer = grounded["answer"]
            if answer is not None:
                transcript.append({"role": "assistant", "content": answer})
            return OrchestrationResult(
                status="success",
                answer=answer,
                messages=transcript,
                tool_calls_executed=budget.executed,
                tool_rounds=rounds,
                stop_reason="assistant_completed",
                grounded_response=grounded,
            )

        transcript.append({
            "role": "assistant",
            "content": turn.content,
            "tool_calls": [
                {"id": item.id, "name": item.name, "arguments": item.arguments}
                for item in turn.tool_calls
            ],
        })

        if rounds >= max_tool_rounds:
            for item in turn.tool_calls:
                envelope = _tool_error(
                    item, "TOOL_ROUND_LIMIT",
                    f"Per-turn tool-round limit ({max_tool_rounds}) reached.",
                )
                transcript.append({
                    "role": "tool",
                    "tool_call_id": item.id,
                    "name": item.name,
                    "content": json.dumps(envelope, ensure_ascii=False, default=str),
                })
            return OrchestrationResult(
                status="incomplete",
                answer=turn.content,
                messages=transcript,
                tool_calls_executed=budget.executed,
                tool_rounds=rounds,
                stop_reason="tool_round_limit",
            )

        seen_call_ids: set[str] = set()
        for item in turn.tool_calls:
            if not isinstance(item.id, str) or not item.id.strip() or item.id in seen_call_ids:
                envelope = _tool_error(
                    item, "INVALID_TOOL_CALL_ID",
                    "Tool call IDs must be non-empty and unique within an assistant turn.",
                )
            elif budget.executed >= budget.max_tool_calls:
                envelope = _tool_error(
                    item, "TOOL_CALL_LIMIT",
                    f"Per-turn tool-call limit ({budget.max_tool_calls}) reached.",
                )
            else:
                seen_call_ids.add(item.id)
                try:
                    if item.name in {"delegate_nav_source_analysis", "delegate_nav_issue_diagnosis"}:
                        envelope = execute_agent_tool(item.name, item.arguments)
                    else:
                        envelope = call_tool(item.name, item.arguments)
                except (ToolContractError, ValueError, TypeError) as exc:
                    envelope = _tool_error(item, "TOOL_CONTRACT_ERROR", str(exc))
                budget.executed += 1

            transcript.append({
                "role": "tool",
                "tool_call_id": item.id,
                "name": item.name,
                "content": json.dumps(envelope, ensure_ascii=False, default=str),
            })

        rounds += 1
