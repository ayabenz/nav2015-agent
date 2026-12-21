"""Specialized read-only agent for existing NAV source intelligence tools."""
from __future__ import annotations

from typing import Any

from ..agent_contract import ToolContractError, call_tool
from .base import AgentContext, AgentResult, AgentTask


class CodeIntelligenceAgent:
    agent_id = "code_intelligence"
    capabilities = (
        "symbol_search", "object_details", "procedure_details", "callers",
        "callees", "impact", "table_usage", "condition_explanation", "process_trace",
    )

    _INTENT_TO_TOOL = {
        "symbol_search": "search_nav_source_symbols",
        "object_details": "lookup_nav_object_metadata",
        "procedure_details": "lookup_nav_procedure_metadata",
        "callers": "find_nav_direct_callers",
        "callees": "find_nav_direct_callees",
        "impact": "trace_nav_transitive_callers",
        "table_usage": "find_nav_table_references",
        "condition_explanation": "analyze_nav_procedure_conditions",
        "process_trace": "trace_nav_bounded_call_paths",
    }

    def can_handle(self, task: AgentTask) -> bool:
        return task.task_type == "code_intelligence"

    def execute_tool(self, tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        """Execute one read-only tool through the stable public contract."""
        return call_tool(tool_name, arguments)

    def execute(self, task: AgentTask, context: AgentContext) -> AgentResult:
        requested = task.metadata.get("tool_requests")
        if requested is None:
            intent = task.metadata.get("intent")
            if intent not in self._INTENT_TO_TOOL:
                return AgentResult(
                    self.agent_id, task.task_type, "needs_clarification",
                    "Specify a supported NAV intelligence intent and its query or target.",
                    limitations=["No tool was executed because the requested analysis was ambiguous."],
                )
            requested = [{"tool": self._INTENT_TO_TOOL[intent]}]

        if not isinstance(requested, list) or not requested:
            return AgentResult(self.agent_id, task.task_type, "needs_clarification",
                               "At least one valid tool request is required.")

        envelopes: list[dict[str, Any]] = []
        for item in requested:
            if not isinstance(item, dict) or not isinstance(item.get("tool"), str):
                envelopes.append({"status": "error", "error": {"code": "INVALID_TOOL_REQUEST"}})
                continue
            tool = item["tool"]
            arguments = dict(item.get("arguments") or {})
            if tool == "search_nav_source_symbols":
                arguments.setdefault("query", task.query or task.request)
            else:
                arguments.setdefault("target", task.target)
            arguments.setdefault("company", context.company)
            arguments.setdefault("data_dir", str(context.data_dir))
            try:
                envelopes.append(self.execute_tool(tool, arguments))
            except (ToolContractError, TypeError, ValueError) as exc:
                envelopes.append({
                    "tool_name": tool, "status": "error", "result": None,
                    "error": {"code": "TOOL_REQUEST_INVALID", "message": str(exc)},
                })

        successful = [item for item in envelopes if item.get("status") != "error"]
        status = "completed" if successful and len(successful) == len(envelopes) else (
            "partial" if successful else "failed"
        )
        return AgentResult(
            agent_id=self.agent_id,
            task_type=task.task_type,
            status=status,
            summary=f"Executed {len(envelopes)} NAV intelligence request(s); {len(successful)} returned without contract errors.",
            evidence=envelopes,
            limitations=["Results are based on indexed/static evidence; they do not prove NAV runtime execution."],
            metadata={"tool_count": len(envelopes), "successful_tool_count": len(successful)},
        )
