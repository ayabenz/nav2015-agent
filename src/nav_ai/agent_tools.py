"""Provider-facing tools and safe dispatch for the registered NAV specialists.

The model can select only registered specialist capabilities through this
catalog. Specialists delegate to the stable Agent Tool Contract; they do not
receive arbitrary Python functions or direct filesystem access.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .agents import AgentContext, AgentTask
from .core.multi_agent import build_default_orchestrator

CODE_INTENTS = (
    "symbol_search", "object_details", "procedure_details", "callers",
    "callees", "impact", "table_usage", "condition_explanation", "process_trace",
)

_AGENT_TOOLS = [
    {
        "name": "delegate_nav_source_analysis",
        "description": (
            "Delegate a NAV source-code question to Agent 1 — Code Intelligence. "
            "Use this for symbol search, object/procedure details, callers, callees, "
            "impact, table usage, condition explanation, or static process tracing."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "company": {"type": "string", "minLength": 1},
                "intent": {"type": "string", "enum": list(CODE_INTENTS)},
                "query": {"type": "string", "minLength": 1},
                "target": {"type": "string", "minLength": 1},
                "data_dir": {"type": "string", "minLength": 1, "default": "data"},
            },
            "required": ["company", "intent"],
            "additionalProperties": False,
        },
    },
    {
        "name": "delegate_nav_issue_diagnosis",
        "description": (
            "Delegate a reported NAV defect or unexpected behavior to Agent 3 — "
            "Debugging Agent. Requires a canonical object or procedure target. "
            "Returns static investigation leads, not a confirmed runtime root cause."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "company": {"type": "string", "minLength": 1},
                "issue": {"type": "string", "minLength": 1},
                "target": {"type": "string", "minLength": 1},
                "data_dir": {"type": "string", "minLength": 1, "default": "data"},
            },
            "required": ["company", "issue", "target"],
            "additionalProperties": False,
        },
    },
]
_AGENT_TOOL_MAP = {item["name"]: item for item in _AGENT_TOOLS}
_COMPANY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
_TARGET = re.compile(
    r"^(?:Table|Page|Codeunit|Report|Query|XMLport|MenuSuite|Form|Dataport) "
    r"\d+(?:\.[A-Za-z_][A-Za-z0-9_]*)?$",
    re.IGNORECASE,
)


def list_agent_tools() -> list[dict[str, Any]]:
    """Return defensive copies of the provider-visible specialist tool catalog."""
    import copy
    return copy.deepcopy(_AGENT_TOOLS)


def _validate_agent_arguments(name: str, arguments: Any) -> dict[str, str]:
    if name not in _AGENT_TOOL_MAP:
        raise ValueError(f"Unknown specialist tool: {name}")
    if not isinstance(arguments, dict):
        raise ValueError("Specialist tool arguments must be an object.")
    schema = _AGENT_TOOL_MAP[name]["input_schema"]
    allowed = set(schema["properties"])
    unknown = set(arguments) - allowed
    if unknown:
        raise ValueError("Unknown argument(s): " + ", ".join(sorted(unknown)))
    missing = set(schema["required"]) - set(arguments)
    if missing:
        raise ValueError("Missing required argument(s): " + ", ".join(sorted(missing)))
    normalized: dict[str, str] = {}
    for key, value in arguments.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Argument '{key}' must be a non-empty string.")
        normalized[key] = value.strip()
    company = normalized["company"]
    if not _COMPANY.fullmatch(company) or company in {".", ".."}:
        raise ValueError("Argument 'company' must be a simple company identifier.")
    normalized.setdefault("data_dir", "data")
    if "target" in normalized and not _TARGET.fullmatch(normalized["target"]):
        # Specialists use the same source-backed resolver as public MCP tools.
        # Never guess an identity or scan the ZIP on a tool request.
        from .agent_contract import AmbiguousTargetError, _resolve_named_target
        intent = normalized.get("intent")
        contract_tool = {
            "object_details": "lookup_nav_object_metadata",
            "procedure_details": "lookup_nav_procedure_metadata",
            "callers": "find_nav_direct_callers",
            "callees": "find_nav_direct_callees",
            "impact": "trace_nav_transitive_callers",
            "table_usage": "find_nav_table_references",
            "condition_explanation": "analyze_nav_procedure_conditions",
            "process_trace": "trace_nav_bounded_call_paths",
        }.get(intent, "find_nav_direct_callers" if name == "delegate_nav_issue_diagnosis" else "")
        if contract_tool:
            try:
                normalized = _resolve_named_target(contract_tool, normalized)
            except AmbiguousTargetError as exc:
                raise ValueError(str(exc)) from exc
            except ValueError as exc:
                raise ValueError(str(exc)) from exc
    if name == "delegate_nav_source_analysis":
        intent = normalized["intent"]
        if intent not in CODE_INTENTS:
            raise ValueError("Unsupported Code Intelligence intent.")
        if intent == "symbol_search":
            if "query" not in normalized:
                raise ValueError("symbol_search requires 'query'.")
            if "target" in normalized:
                raise ValueError("symbol_search does not accept 'target'.")
        else:
            if "target" not in normalized:
                raise ValueError(f"{intent} requires 'target'.")
            if not _TARGET.fullmatch(normalized["target"]):
                raise ValueError("Argument 'target' must be a canonical NAV object or procedure identity.")
            if intent in {"procedure_details", "condition_explanation"} and "." not in normalized["target"]:
                raise ValueError(f"{intent} requires an object.procedure target.")
            if intent == "object_details" and "." in normalized["target"]:
                raise ValueError("object_details requires an object identity without a procedure.")
            if intent == "table_usage" and not normalized["target"].casefold().startswith("table "):
                raise ValueError("table_usage requires a Table target.")
    else:
        if not _TARGET.fullmatch(normalized["target"]):
            raise ValueError("Argument 'target' must be a canonical NAV object or procedure identity.")
    return normalized


def list_nav_specialist_capabilities() -> dict[str, Any]:
    """Return the registered specialist IDs and declared capabilities."""
    registry = build_default_orchestrator().registry
    return {"agents": registry.describe()}


def execute_agent_tool(name: str, arguments: Any) -> dict[str, Any]:
    """Validate, route and execute one registered specialist task."""
    args = _validate_agent_arguments(name, arguments)
    if name == "delegate_nav_source_analysis":
        task = AgentTask(
            task_type="code_intelligence",
            request=f"Run {args['intent']} for {args.get('target') or args.get('query')}.",
            target=args.get("target"),
            query=args.get("query"),
            metadata={"intent": args["intent"]},
        )
    else:
        task = AgentTask(
            task_type="debugging",
            request=args["issue"],
            target=args["target"],
        )
    context = AgentContext(
        company=args["company"],
        data_dir=Path(args["data_dir"]),
    )
    outcome = build_default_orchestrator().run(task, context)
    if not outcome.agent_results:
        return {
            "contract_version": "1.1.0",
            "tool_name": name,
            "status": "error",
            "result": None,
            "error": {"code": "AGENT_UNAVAILABLE", "message": "No registered specialist accepted the task.", "retryable": False},
        }
    agent_result = outcome.agent_results[0]
    if agent_result.status == "failed":
        return {
            "contract_version": "1.1.0",
            "tool_name": name,
            "status": "error",
            "result": None,
            "error": {
                "code": "AGENT_EXECUTION_FAILED",
                "message": "The selected specialist could not complete its investigation.",
                "retryable": False,
            },
        }
    result_status = "needs_clarification" if agent_result.status == "needs_clarification" else "answered"
    return {
        "contract_version": "1.1.0",
        "tool_name": name,
        "status": "success",
        "result": {
            "status": result_status,
            "intent": task.task_type,
            "target": task.target,
            "answer": agent_result.summary,
            "evidence": agent_result.evidence,
            "runtime_executed": False,
            "evidence_basis": "registered NAV specialist backed by the stable Agent Tool Contract",
            "limitations": list(agent_result.limitations),
            "agent": agent_result.to_dict(),
            "execution_trace": outcome.execution_trace,
        },
        "error": None,
    }
