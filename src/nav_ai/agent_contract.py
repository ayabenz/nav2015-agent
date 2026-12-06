"""Versioned, provider-neutral tool contract for the deterministic NAV Agent.

This module is the stable adapter boundary for MCP and other AI clients. It
validates tool arguments and normalizes results without changing the existing
CLI or analyzer implementations.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path
from typing import Any

from .agent import answer_question
from .candidate_results import (
    CandidateResultError,
    get_candidate_result,
    list_candidate_results,
)

CONTRACT_VERSION = "1.1.0"
_TOOL_INTENTS = {
    "search_symbols": "symbol_search",
    "get_object_details": "object_detail",
    "get_procedure_details": "procedure_detail",
    "find_callers": "direct_callers",
    "find_callees": "direct_callees",
    "analyze_impact": "transitive_impact",
    "get_table_usage": "table_usage",
    "explain_condition": "condition_explanation",
    "trace_process": "process_trace",
}
_CANONICAL_TARGET = re.compile(
    r"^(?:Table|Page|Codeunit|Report|Query|XMLport|MenuSuite|Form|Dataport) "
    r"\d+(?:\.[A-Za-z_][A-Za-z0-9_]*)?$",
    re.IGNORECASE,
)
_COMPANY = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")


def _schema(properties: dict[str, Any], required: list[str]) -> dict[str, Any]:
    return {
        "type": "object",
        "properties": properties,
        "required": required,
        "additionalProperties": False,
    }


def _string(description: str) -> dict[str, str]:
    return {"type": "string", "minLength": 1, "description": description}


_COMMON = {
    "company": _string("Indexed NAV company identifier."),
    "data_dir": {
        "type": "string",
        "minLength": 1,
        "default": "data",
        "description": "Root directory containing search and depgraph indexes.",
    },
}
_QUERY = _schema(
    {**_COMMON, "query": _string("Symbol name or search terms.")},
    ["company", "query"],
)
_TARGET = _schema(
    {**_COMMON, "target": _string("Canonical NAV identity, e.g. Codeunit 80.")},
    ["company", "target"],
)
_PROCEDURE = _schema(
    {**_COMMON, "target": _string("Canonical NAV procedure identity, e.g. Codeunit 80.PostItemJnlLine.")},
    ["company", "target"],
)


def _tool(name: str, description: str, schema: dict[str, Any]) -> dict[str, Any]:
    return {"name": name, "description": description, "input_schema": schema}


TOOL_DEFINITIONS = [
    _tool("search_symbols", "Search indexed NAV symbols and return source locations.", _QUERY),
    _tool("get_object_details", "Get indexed metadata and dependencies for one NAV object.", _TARGET),
    _tool("get_procedure_details", "Get indexed details and source evidence for one procedure.", _PROCEDURE),
    _tool("find_callers", "Find direct CALL edges into an object or procedure.", _TARGET),
    _tool("find_callees", "Find direct CALL edges from an object or procedure.", _TARGET),
    _tool("analyze_impact", "Find transitive callers affected by an object or procedure.", _TARGET),
    _tool("get_table_usage", "Find indexed READ/WRITE usage for a NAV Table.", _schema(
        {**_COMMON, "target": _string("Canonical Table identity, e.g. Table 36.")},
        ["company", "target"],
    )),
    _tool("explain_condition", "Statically explain IF/ELSE/CASE structure for one procedure.", _PROCEDURE),
    _tool("trace_process", "Trace bounded static CALL paths from an object or procedure.", _TARGET),
]
_RESULTS_DIR = {
    "results_dir": {
        "type": "string",
        "minLength": 1,
        "default": "reports/datascrip/business_process",
        "description": "Directory containing candidate_manifest.json and candidates/ reports.",
    },
}
_CANDIDATE_LIST_PROPERTIES = {
    **_RESULTS_DIR,
    "limit": {"type": "integer", "minimum": 1, "maximum": 1000, "default": 1000},
    "offset": {"type": "integer", "minimum": 0, "default": 0},
    "candidate_type": _string("Filter by NAV object type, e.g. Codeunit or Page."),
    "status": _string("Filter by registry status."),
    "analysis_kind": _string("Filter by analysis kind."),
    "evidence_class": _string("Filter by evidence class."),
    "domain": _string("Filter by classified business domain."),
}
TOOL_DEFINITIONS.extend([
    _tool(
        "list_candidate_results",
        "List persisted Candidate Results with pagination and evidence-aware filters.",
        _schema(_CANDIDATE_LIST_PROPERTIES, []),
    ),
    _tool(
        "get_candidate_result",
        "Read one persisted Candidate Result and its Markdown evidence report.",
        _schema({
            **_RESULTS_DIR,
            "candidate_id": _string("Exact NAV candidate identity, e.g. Codeunit 80."),
        }, ["candidate_id"]),
    ),
])
TOOLS = {item["name"]: item for item in TOOL_DEFINITIONS}


class ToolContractError(ValueError):
    """Invalid tool name or arguments supplied at the public contract boundary."""


def list_tools() -> list[dict[str, Any]]:
    """Return a defensive copy of the versioned tool definitions."""
    return [
        {
            "name": item["name"],
            "description": item["description"],
            "input_schema": {
                **item["input_schema"],
                "properties": dict(item["input_schema"]["properties"]),
                "required": list(item["input_schema"]["required"]),
            },
        }
        for item in TOOL_DEFINITIONS
    ]


def _validate(name: str, arguments: Any) -> dict[str, Any]:
    if name not in TOOLS:
        raise ToolContractError(f"Unknown NAV Agent tool: {name}")
    if not isinstance(arguments, dict):
        raise ToolContractError("Tool arguments must be an object.")
    schema = TOOLS[name]["input_schema"]
    allowed = set(schema["properties"])
    unknown = set(arguments) - allowed
    if unknown:
        raise ToolContractError("Unknown argument(s): " + ", ".join(sorted(unknown)))
    missing = set(schema["required"]) - set(arguments)
    if missing:
        raise ToolContractError("Missing required argument(s): " + ", ".join(sorted(missing)))

    normalized: dict[str, Any] = {}
    candidate_tools = {"list_candidate_results", "get_candidate_result"}
    for key, value in arguments.items():
        if name == "list_candidate_results" and key in {"limit", "offset"}:
            if not isinstance(value, int) or isinstance(value, bool):
                raise ToolContractError(f"Argument '{key}' must be an integer.")
            lower, upper = (1, 1000) if key == "limit" else (0, 2**31 - 1)
            if not lower <= value <= upper:
                raise ToolContractError(f"Argument '{key}' must be between {lower} and {upper}.")
            normalized[key] = value
            continue
        if not isinstance(value, str) or not value.strip():
            raise ToolContractError(f"Argument '{key}' must be a non-empty string.")
        normalized[key] = value.strip()

    if name in candidate_tools:
        normalized.setdefault("results_dir", "reports/datascrip/business_process")
        if name == "list_candidate_results":
            normalized.setdefault("limit", 1000)
            normalized.setdefault("offset", 0)
        if "candidate_id" in normalized and len(normalized["candidate_id"]) > 256:
            raise ToolContractError("Argument 'candidate_id' is too long.")
        return normalized

    company = normalized["company"]
    if not _COMPANY.fullmatch(company) or company in {".", ".."}:
        raise ToolContractError("Argument 'company' must be a simple company identifier.")
    normalized.setdefault("data_dir", "data")

    if "target" in normalized:
        target = normalized["target"]
        if not _CANONICAL_TARGET.fullmatch(target):
            raise ToolContractError(
                "Argument 'target' must use a canonical NAV identity, e.g. "
                "'Codeunit 80' or 'Codeunit 80.PostItemJnlLine'."
            )
        if name == "get_object_details" and "." in target:
            raise ToolContractError("get_object_details requires an object identity without a procedure.")
        if name == "get_table_usage" and not target.casefold().startswith("table "):
            raise ToolContractError("get_table_usage requires a Table target.")
        if name in {"get_procedure_details", "explain_condition"} and "." not in target:
            raise ToolContractError(f"{name} requires an object.procedure target.")
    return normalized


def _question(name: str, arguments: dict[str, str]) -> str:
    if name == "search_symbols":
        return f"Cari {arguments['query']}"
    target = arguments["target"]
    prompts = {
        "get_object_details": f"Tampilkan {target}",
        "get_procedure_details": f"Jelaskan {target}",
        "find_callers": f"Siapa yang memanggil {target}?",
        "find_callees": f"Apa yang dipanggil {target}?",
        "analyze_impact": f"Apa dampak {target}?",
        "get_table_usage": f"Di mana {target} digunakan?",
        "explain_condition": f"Jelaskan kondisi {target}",
        "trace_process": f"Telusuri alur proses {target}",
    }
    return prompts[name]


def call_tool(name: str, arguments: Any) -> dict[str, Any]:
    """Execute one declared tool and return a stable, JSON-serializable envelope.

    Validation errors raise ToolContractError so transports can map them to
    protocol-level invalid-params errors. Execution errors are normalized.
    """
    args = _validate(name, arguments)
    if name in {"list_candidate_results", "get_candidate_result"}:
        try:
            result = (
                list_candidate_results(
                    args["results_dir"], limit=args["limit"], offset=args["offset"],
                    candidate_type=args.get("candidate_type"), status=args.get("status"),
                    analysis_kind=args.get("analysis_kind"), evidence_class=args.get("evidence_class"),
                    domain=args.get("domain"),
                )
                if name == "list_candidate_results"
                else get_candidate_result(args["candidate_id"], args["results_dir"])
            )
            return {
                "contract_version": CONTRACT_VERSION,
                "tool_name": name,
                "status": "success",
                "result": result,
                "error": None,
            }
        except (CandidateResultError, OSError) as exc:
            return {
                "contract_version": CONTRACT_VERSION,
                "tool_name": name,
                "status": "error",
                "result": None,
                "error": {
                    "code": "CANDIDATE_RESULT_UNAVAILABLE",
                    "message": str(exc),
                    "retryable": False,
                },
            }

    expected_intent = _TOOL_INTENTS[name]
    try:
        result = answer_question(
            args["company"],
            _question(name, args),
            Path(args["data_dir"]),
        )
        actual_intent = result.get("intent")
        if actual_intent != expected_intent:
            return {
                "contract_version": CONTRACT_VERSION,
                "tool_name": name,
                "status": "error",
                "result": None,
                "error": {
                    "code": "ROUTING_MISMATCH",
                    "message": f"Expected intent '{expected_intent}', received '{actual_intent}'.",
                    "retryable": False,
                },
            }
        return {
            "contract_version": CONTRACT_VERSION,
            "tool_name": name,
            "status": result.get("status", "success"),
            "result": result,
            "error": None,
        }
    except (FileNotFoundError, ValueError, OSError, sqlite3.Error) as exc:
        return {
            "contract_version": CONTRACT_VERSION,
            "tool_name": name,
            "status": "error",
            "result": None,
            "error": {
                "code": "NAV_ANALYSIS_ERROR",
                "message": str(exc),
                "retryable": False,
            },
        }
