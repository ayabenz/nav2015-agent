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
# A single syntax normalizer serves tool validation, source reads, graph
# traversal and evidence-backed index resolution. Do not route a canonical
# type+number spelling through fuzzy name discovery.
from .object_resolver import CANONICAL as _CANONICAL_TARGET
from .object_resolver import canonical_nav_identity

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
    "company": _string("Indexed NAV dataset/company key, e.g. datascrip. This identifies which source corpus to query, not a NAV Company record filter."),
    "data_dir": {
        "type": "string",
        "minLength": 1,
        "default": "data",
        "description": "Advanced local backend setting, not an NAV business field. Optional root of source/search/depgraph indexes; default 'data' for normal calls. An immutable snapshot resolves and restricts this path, so clients should normally omit it. Keep only for compatible local/test deployments.",
    },
}
_QUERY = _schema(
    {**_COMMON, "query": _string("Symbol name or search terms.")},
    ["company", "query"],
)
_DISCOVERY = _schema(
    {**_COMMON, "query": _string("Business behavior or process terms."),
     "candidate_results_dir": _string("Optional path to validated candidate manifest.")},
    ["company", "query"],
)
_BUSINESS_ANALYSIS = _schema(
    {**_COMMON, "query": _string("Business process or behavior to analyze."),
     "max_depth": {"type": "integer", "minimum": 0, "maximum": 10, "default": 3},
     "max_nodes": {"type": "integer", "minimum": 1, "maximum": 1000, "default": 100},
     "limit": {"type": "integer", "minimum": 1, "maximum": 20, "default": 5}},
    ["company", "query"],
)
_TARGET = _schema(
    {**_COMMON, "target": _string("Canonical NAV object identity (e.g. Codeunit80) or indexed object name (e.g. Sales-Post). Ambiguous names return ranked source-backed choices; choose a verified identity before inspection. For unknown identity, use any suitable source-backed discovery tool; the AI chooses its own tool order.")},
    ["company", "target"],
)
_PROCEDURE = _schema(
    {**_COMMON, "target": _string("Canonical NAV procedure identity (e.g. Codeunit80.PostItemJnlLine) or indexed procedure name. Obtain and disambiguate using symbol/source search; procedure metadata does not prove conditions or execution.")},
    ["company", "target"],
)
_SOURCE_OBJECT = _schema(
    {**_COMMON, "target": _string("Canonical NAV object identity, e.g. Codeunit 90."),
     "start_line": {"type": "integer", "minimum": 1, "default": 1},
     "end_line": {"type": "integer", "minimum": 1},
     "max_chars": {"type": "integer", "minimum": 1000, "maximum": 16000, "default": 16000}},
    ["company", "target"],
)
_SOURCE_PROCEDURE = _schema(
    {**_COMMON, "target": _string("Canonical NAV procedure identity, e.g. Codeunit 90.CheckGudangWMS."),
     "max_chars": {"type": "integer", "minimum": 1000, "maximum": 16000, "default": 16000}},
    ["company", "target"],
)


def _tool(name: str, description: str, schema: dict[str, Any]) -> dict[str, Any]:
    return {"name": name, "description": description, "input_schema": schema}


TOOL_DEFINITIONS = [
    _tool("search_symbols", "Find canonical NAV symbols and source locations (identity discovery). For exact IF/CASE/ERROR/assignment statements, read original source rather than treating an index hit as proof.", _QUERY),
    _tool("discover_business_process", "Discover potential NAV source-backed entrypoints for business questions without an object ID. Returns ranked object/procedure hypotheses, evidence and uncertainty. This is an optional discovery capability, not a mandatory first tool or proof of runtime execution.", _DISCOVERY),
    _tool("analyze_business_process", "Analyze bounded static CALL flow and table usage for source-backed business entrypoints; not runtime execution.", _BUSINESS_ANALYSIS),
    _tool("get_object_details", "Inspect indexed NAV object identity/metadata and dependencies. Unlike get_object_source, does not return the full original C/AL implementation.", _TARGET),
    _tool("get_procedure_details", "Inspect indexed NAV procedure metadata and source pointers. Unlike get_procedure_source, does not establish exact executable IF/CASE/ERROR/assignment statements.", _PROCEDURE),
    _tool("get_object_source", "Read original NAV object source with line numbers, source hash and bounded pagination. start_line/end_line are 1-based within the object.", _SOURCE_OBJECT),
    _tool("get_procedure_source", "Read exact source body and signature for one NAV procedure with absolute line citations.", _SOURCE_PROCEDURE),
    _tool("audit_object", "Audit one NAV object from original source: identity, sections, fields, keys, triggers, variables, procedure signatures, dependencies, counts and source hash. Static evidence only.", _TARGET),
    _tool("find_callers", "Find direct CALL edges into an object or procedure.", _TARGET),
    _tool("find_callees", "Find direct CALL edges from an object or procedure.", _TARGET),
    _tool("analyze_impact", "Find transitive callers affected by an object or procedure.", _TARGET),
    _tool("get_table_usage", "Find indexed READ/WRITE usage for a NAV Table.", _schema(
        {**_COMMON, "target": _string("Canonical Table identity, e.g. Table 36.")},
        ["company", "target"],
    )),
    _tool("explain_condition", "Statically explain IF/ELSE/CASE structure for one procedure.", _PROCEDURE),
    _tool("trace_process", "Trace bounded static CALL paths from an identified NAV object/procedure. For unknown identity, obtain and disambiguate a target using any relevant source/symbol discovery method; no fixed sequence is required.", _TARGET),
]
_RECURSIVE_PROPERTIES = {
    **_COMMON,
    "target": _string("Canonical NAV object or procedure identity."),
    "max_depth": {"type": "integer", "minimum": 0, "maximum": 20, "default": 5},
    "max_nodes": {"type": "integer", "minimum": 1, "maximum": 10000, "default": 5000},
    "max_chars": {"type": "integer", "minimum": 1000, "maximum": 16000, "default": 16000},
    "timeout_seconds": {"type": "integer", "minimum": 1, "maximum": 300, "default": 60},
    "analyze_conditions": {"type": "boolean", "default": False},
    "include_source": {"type": "boolean", "default": False},
    "resolve_object_dispatch": {"type": "boolean", "default": True},
    "reuse_checkpoint": {"type": "boolean", "default": True},
}
TOOL_DEFINITIONS.extend([
    _tool("trace_process_recursive", "Bounded incremental static recursive tracing with source dispatch.", _schema(_RECURSIVE_PROPERTIES, ["company", "target"])),
    _tool("get_trace_status", "Inspect compatible persisted recursive traversal checkpoint.", _schema({
        **_COMMON, "target": _string("Canonical NAV target."),
        "analyze_conditions": {"type": "boolean", "default": False},
        "resolve_object_dispatch": {"type": "boolean", "default": True},
    }, ["company", "target"])),
    _tool("search_object_source", "Find original NAV object source by canonical identity with bounded preview.", _schema({
        **_COMMON, "query": _string("Canonical NAV object identity."),
        "limit": {"type": "integer", "minimum": 1, "maximum": 50, "default": 10},
        "offset": {"type": "integer", "minimum": 0, "default": 0},
        "max_chars": {"type": "integer", "minimum": 1000, "maximum": 16000, "default": 16000},
    }, ["company", "query"])),
])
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
    code = "INVALID_TARGET"
    remediation = "Use a canonical NAV identity or discover indexed source-backed names."
    candidates: tuple = ()

    def as_error(self) -> dict[str, Any]:
        return {"code": self.code, "message": str(self),
                "remediation": self.remediation, "candidates": list(self.candidates),
                "retryable": False}


class IndexUnavailableError(ToolContractError):
    code = "INDEX_UNAVAILABLE"
    remediation = "Build the source-backed symbol index before resolving noncanonical names."


class MissingTargetError(ToolContractError):
    code = "NOT_FOUND"
    remediation = "Select a source-backed candidate or use discover_business_process."

    def __init__(self, target: str, candidates: list[dict[str, Any]]):
        self.candidates = tuple(candidates[:5])
        super().__init__(f"NAV target {target!r} not found in indexed source. "
                         "Use search_symbols or discover_business_process.")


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

    # Calls through the common adapter and calls through individual tool
    # callbacks must receive identical canonical NAV identities.
    identity_field = "query" if name == "search_object_source" else "target"
    if identity_field in arguments:
        canonical = canonical_nav_identity(arguments[identity_field])
        if canonical is not None:
            arguments = {**arguments, identity_field: canonical}
    normalized: dict[str, Any] = {}
    recursive_tools = {"trace_process_recursive", "get_trace_status", "search_object_source"}
    if name in recursive_tools:
        defaults = {"data_dir": "data", "max_depth": 5, "max_nodes": 5000,
                    "max_chars": 16000, "analyze_conditions": False,
                    "include_source": False, "resolve_object_dispatch": True,
                    "reuse_checkpoint": True, "limit": 10, "offset": 0}
        normalized = {}
        for key, value in arguments.items():
            prop = schema["properties"][key]
            if prop["type"] == "boolean":
                if type(value) is not bool:
                    raise ToolContractError(f"Argument '{key}' must be boolean.")
            elif prop["type"] == "integer":
                if type(value) is not int or not prop.get("minimum", 0) <= value <= prop.get("maximum", 2**31-1):
                    raise ToolContractError(f"Argument '{key}' is outside allowed integer range.")
            elif not isinstance(value, str) or not value.strip():
                raise ToolContractError(f"Argument '{key}' must be a non-empty string.")
            normalized[key] = value.strip() if isinstance(value, str) else value
        if not _COMPANY.fullmatch(normalized["company"]):
            raise ToolContractError("Invalid company identifier.")
        identity = normalized.get("target", normalized.get("query"))
        if not _CANONICAL_TARGET.fullmatch(identity):
            raise ToolContractError("Canonical NAV identity required.")
        if name == "search_object_source" and "." in identity:
            raise ToolContractError("Object source search requires an object, not procedure.")
        for key in schema["properties"]:
            if key not in normalized and key in defaults:
                normalized[key] = defaults[key]
        return normalized
    candidate_tools = {"list_candidate_results", "get_candidate_result"}
    source_tools = {"get_object_source", "get_procedure_source", "audit_object"}
    for key, value in arguments.items():
        if key in {"start_line", "end_line", "max_chars"}:
            if key == "end_line" and value is None:
                continue
            if not isinstance(value, int) or isinstance(value, bool):
                raise ToolContractError(f"Argument '{key}' must be an integer.")
            lower, upper = (1000, 16000) if key == "max_chars" else (1, 2**31 - 1)
            if not lower <= value <= upper:
                raise ToolContractError(f"Argument '{key}' must be between {lower} and {upper}.")
            normalized[key] = value
            continue
        if name == "analyze_business_process" and key in {"max_depth", "max_nodes", "limit"}:
            if type(value) is not int:
                raise ToolContractError(f"Argument '{key}' must be an integer.")
            lower, upper = {"max_depth": (0, 10), "max_nodes": (1, 1000), "limit": (1, 20)}[key]
            if not lower <= value <= upper:
                raise ToolContractError(f"Argument '{key}' must be between {lower} and {upper}.")
            normalized[key] = value
            continue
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

    if name in source_tools:
        company = normalized["company"]
        if not _COMPANY.fullmatch(company) or company in {".", ".."}:
            raise ToolContractError("Argument 'company' must be a simple company identifier.")
        target = normalized["target"]
        if not _CANONICAL_TARGET.fullmatch(target):
            raise ToolContractError("Argument 'target' must use a canonical NAV identity, e.g. 'Codeunit 90'.")
        if name in {"get_object_source", "audit_object"} and "." in target:
            raise ToolContractError(f"{name} requires an object identity without a procedure.")
        if name == "get_procedure_source" and "." not in target:
            raise ToolContractError("get_procedure_source requires an object.procedure target.")
        normalized.setdefault("data_dir", "data")
        normalized.setdefault("max_chars", 16000)
        if name == "get_object_source":
            normalized.setdefault("start_line", 1)
            if normalized.get("end_line") is not None and normalized["end_line"] < normalized["start_line"]:
                raise ToolContractError("Argument 'end_line' must be >= 'start_line'.")
        return normalized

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


class TargetResolutionError(ToolContractError):
    def __init__(self, code: str, target: str, candidates: list[dict[str, Any]], remediation: str):
        self.code, self.target, self.candidates, self.remediation = code, target, candidates, remediation
        super().__init__(f"{code}: NAV target {target!r}. {remediation}")


class AmbiguousTargetError(ToolContractError):
    def __init__(self, target: str, candidates: list[dict[str, Any]]):
        self.target = target
        self.candidates = candidates
        super().__init__(f"Ambiguous NAV target {target!r}; select a canonical identity.")


_RESOLVABLE_TARGET_TOOLS = {
    "get_object_details", "get_procedure_details", "get_object_source",
    "get_procedure_source", "audit_object", "find_callers", "find_callees",
    "analyze_impact", "get_table_usage", "explain_condition", "trace_process",
    "trace_process_recursive", "get_trace_status", "search_object_source",
}


def _resolve_named_target(name: str, arguments: Any) -> Any:
    """Resolve noncanonical names only with indexed evidence; retain strict legacy validation."""
    if name not in _RESOLVABLE_TARGET_TOOLS or not isinstance(arguments, dict):
        return arguments
    field = "query" if name == "search_object_source" else "target"
    target = arguments.get(field)
    company = arguments.get("company")
    if not isinstance(target, str):
        return arguments
    canonical = canonical_nav_identity(target)
    if canonical is not None:
        # This is a format-only normalization, not a claim that the indexed
        # object exists. The downstream source/index layer remains authoritative.
        return {**arguments, field: canonical}
    if not isinstance(company, str) or not _COMPANY.fullmatch(company) or company in {".", ".."}:
        return arguments
    from .object_resolver import discover
    from pathlib import Path
    data_dir = arguments.get("data_dir", "data")
    if not isinstance(data_dir, str) or not data_dir.strip():
        return arguments
    # Malformed identities remain protocol-level invalid params, even if the index
    # is absent. Preserve legacy strict validation and transport is_error.
    if any(char in target for char in (";", "\\n", "\\r", "\\x00")) or len(target) > 256:
        raise ToolContractError("Invalid target: canonical NAV identity or indexed NAV name required.")
    index = Path(data_dir) / "search" / company / "search.db"
    if not index.is_file():
        raise IndexUnavailableError("Argument target must use a canonical NAV identity; symbol index unavailable for name resolution.")
    kind = ("procedure" if name in {"get_procedure_details", "get_procedure_source", "explain_condition"}
            else "object" if name in {"get_object_details", "get_object_source", "audit_object", "get_table_usage", "search_object_source"}
            else None)
    object_type = "Table" if name == "get_table_usage" else None
    result = discover(company, target, data_dir=data_dir, limit=50,
                      kind=kind, object_type=object_type)
    candidates = result.get("candidates", [])
    if not candidates:
        # Search for near matches using the same source-backed resolver; do not
        # invent identities or trust names not present in the symbol index.
        words = [w for w in re.findall(r"[A-Za-z0-9]+", target) if len(w) >= 3]
        nearest = []
        for word in words[:3]:
            matches = discover(company, word, data_dir=data_dir, limit=10,
                               kind=kind, object_type=object_type).get("candidates", [])
            for item in matches:
                if item.get("source_file") and item.get("identity") not in {c["identity"] for c in nearest}:
                    nearest.append({"identity": item["identity"], "name": item["name"],
                                    "source_file": item["source_file"], "line": item["line"],
                                    "score": item["score"]})
                if len(nearest) >= 5:
                    break
        raise MissingTargetError(target, nearest)
    if result.get("ambiguous"):
        options = [{"identity": item["identity"], "name": item["name"],
                    "score": item["score"], "source_file": item["source_file"]}
                   for item in candidates[:10]]
        raise AmbiguousTargetError(target, options)
    return {**arguments, field: candidates[0]["identity"]}


def call_tool(name: str, arguments: Any) -> dict[str, Any]:
    """Execute one declared tool and return a stable, JSON-serializable envelope.

    Validation errors raise ToolContractError so transports can map them to
    protocol-level invalid-params errors. Execution errors are normalized.
    """
    try:
        arguments = _resolve_named_target(name, arguments)
    except TargetResolutionError as exc:
        return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                "status": "error", "result": None,
                "error": {"code": exc.code, "message": str(exc), "retryable": exc.code == "INDEX_UNAVAILABLE",
                          "remediation": exc.remediation, "candidates": exc.candidates}}
    except AmbiguousTargetError as exc:
        return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                "status": "error", "result": None,
                "error": {"code": "AMBIGUOUS_NAV_TARGET", "message": str(exc),
                          "retryable": False, "type": "AMBIGUOUS_TARGET",
                          "remediation": "Select one canonical identity from the ranked candidates.",
                          "requires_clarification": True, "candidates": exc.candidates}}
    if name == "analyze_business_process":
        args = _validate(name, arguments)
        from .business_process_analysis import analyze_business_process
        try:
            result = analyze_business_process(args["company"], args["query"], args["data_dir"],
                                              max_depth=args.get("max_depth", 3),
                                              max_nodes=args.get("max_nodes", 100),
                                              limit=args.get("limit", 5))
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "success", "result": result, "error": None}
        except (ValueError, OSError, sqlite3.Error) as exc:
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "error", "result": None,
                    "error": {"code": "BUSINESS_ANALYSIS_UNAVAILABLE", "message": str(exc), "retryable": False}}
    if name == "discover_business_process":
        args = _validate(name, arguments)
        from .business_discovery import discover_business_process
        try:
            result = discover_business_process(args["company"], args["query"], args["data_dir"],
                                               candidate_results_dir=args.get("candidate_results_dir"))
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "success", "result": result, "error": None}
        except (ValueError, OSError, sqlite3.Error) as exc:
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "error", "result": None,
                    "error": {"code": "DISCOVERY_UNAVAILABLE", "message": str(exc), "retryable": False}}
    args = _validate(name, arguments)
    if name in {"trace_process_recursive", "get_trace_status", "search_object_source"}:
        from . import mcp_recursive
        try:
            params = dict(args)
            params["data_dir"] = Path(params["data_dir"])
            result = getattr(mcp_recursive, name)(**params)
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "success", "result": result, "error": None}
        except (FileNotFoundError, ValueError, TimeoutError, OSError, sqlite3.Error, KeyError) as exc:
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "error", "result": None,
                    "error": {"code": "RECURSIVE_TRACE_UNAVAILABLE", "message": str(exc),
                              "retryable": False}}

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

    if name in {"get_object_source", "get_procedure_source", "audit_object"}:
        from .source_audit import audit_object, get_object_source, get_procedure_source
        try:
            if name == "get_object_source":
                result = get_object_source(
                    args["company"], args["target"], Path(args["data_dir"]),
                    start_line=args["start_line"], end_line=args.get("end_line"),
                    max_chars=args["max_chars"],
                )
            elif name == "get_procedure_source":
                result = get_procedure_source(
                    args["company"], args["target"], Path(args["data_dir"]),
                    max_chars=args["max_chars"],
                )
            else:
                result = audit_object(args["company"], args["target"], Path(args["data_dir"]))
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "success", "result": result, "error": None}
        except (FileNotFoundError, ValueError, OSError, sqlite3.Error) as exc:
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "error", "result": None,
                    "error": {"code": "NAV_SOURCE_UNAVAILABLE", "message": str(exc), "retryable": False}}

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
