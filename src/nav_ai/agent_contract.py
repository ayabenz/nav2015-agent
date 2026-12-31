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
    read_candidate_analysis_report,
    list_candidate_analysis_reports,
)

CONTRACT_VERSION = "1.1.0"
_TOOL_INTENTS = {
    "search_nav_source_symbols": "symbol_search",
    "lookup_nav_object_metadata": "object_detail",
    "lookup_nav_procedure_metadata": "procedure_detail",
    "find_nav_direct_callers": "direct_callers",
    "find_nav_direct_callees": "direct_callees",
    "trace_nav_transitive_callers": "transitive_impact",
    "find_nav_table_references": "table_usage",
    "analyze_nav_procedure_conditions": "condition_explanation",
    "trace_nav_bounded_call_paths": "process_trace",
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
    {**_COMMON, "target": _string("Canonical NAV procedure or source entrypoint identity (e.g. Codeunit80.PostItemJnlLine or Codeunit80.@OnRun). Use @OnRun for a Codeunit trigger, @OnOpenPage/@OnPreReport for object triggers, and @Action:ID for Page actions; static trigger reachability is not runtime execution.")},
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
    _tool("search_nav_source_symbols", "Find canonical NAV symbols and source locations (identity discovery). For exact IF/CASE/ERROR/assignment statements, read original source rather than treating an index hit as proof.", _QUERY),
    _tool("discover_nav_entrypoint_candidates", "Discover potential NAV source-backed entrypoints for business questions without an object ID. Returns ranked object/procedure hypotheses, evidence and uncertainty. This is an optional discovery capability, not a mandatory first tool or proof of runtime execution.", _DISCOVERY),
    _tool("analyze_nav_entrypoint_call_graph", "Analyze bounded static CALL flow and table usage for source-backed business entrypoints; not runtime execution.", _BUSINESS_ANALYSIS),
    _tool("lookup_nav_object_metadata", "Inspect indexed NAV object identity/metadata and dependencies. Unlike read_nav_object_cal_source, does not return the full original C/AL implementation.", _TARGET),
    _tool("lookup_nav_procedure_metadata", "Inspect indexed NAV procedure metadata and source pointers. Unlike read_nav_procedure_cal_source, does not establish exact executable IF/CASE/ERROR/assignment statements.", _PROCEDURE),
    _tool("read_nav_object_cal_source", "Read original NAV object source with line numbers, source hash and bounded pagination. start_line/end_line are 1-based within the object.", _SOURCE_OBJECT),
    _tool("read_nav_procedure_cal_source", "Read exact source body and signature for one NAV procedure with absolute line citations.", _SOURCE_PROCEDURE),
    _tool("inspect_nav_object_structure", "Audit one NAV object from original source: identity, sections, fields, keys, triggers, variables, procedure signatures, dependencies, counts and source hash. Static evidence only.", _TARGET),
    _tool("find_nav_direct_callers", "Find direct CALL edges into an object or procedure.", _TARGET),
    _tool("find_nav_direct_callees", "Find direct CALL edges from an object or procedure.", _TARGET),
    _tool("trace_nav_transitive_callers", "Find transitive callers affected by an object or procedure.", _TARGET),
    _tool("find_nav_table_references", "Find indexed READ/WRITE usage for a NAV Table.", _schema(
        {**_COMMON, "target": _string("Canonical Table identity, e.g. Table 36.")},
        ["company", "target"],
    )),
    _tool("analyze_nav_procedure_conditions", "Statically explain IF/ELSE/CASE structure for one procedure.", _PROCEDURE),
    _tool("trace_nav_bounded_call_paths", "Trace bounded static CALL paths from an identified NAV object/procedure. For unknown identity, obtain and disambiguate a target using any relevant source/symbol discovery method; no fixed sequence is required.", _TARGET),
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
    "include_var_effects": {"type": "boolean", "default": False},
    "include_dynamic_calls": {"type": "boolean", "default": False},
    "resolve_object_dispatch": {"type": "boolean", "default": True},
    "reuse_checkpoint": {"type": "boolean", "default": True},
}
TOOL_DEFINITIONS.extend([
    _tool("trace_nav_recursive_call_graph", "Bounded incremental static recursive tracing with source dispatch.", _schema(_RECURSIVE_PROPERTIES, ["company", "target"])),
    _tool("inspect_nav_call_graph_checkpoint", "Inspect compatible persisted recursive traversal checkpoint.", _schema({
        **_COMMON, "target": _string("Canonical NAV target."),
        "analyze_conditions": {"type": "boolean", "default": False},
        "resolve_object_dispatch": {"type": "boolean", "default": True},
    }, ["company", "target"])),
    _tool("search_nav_object_source_previews", "Find original NAV object source by canonical identity with bounded preview.", _schema({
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
        "list_candidate_analysis_reports",
        "List persisted Candidate Results with pagination and evidence-aware filters.",
        _schema(_CANDIDATE_LIST_PROPERTIES, []),
    ),
    _tool(
        "read_candidate_analysis_report",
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
    remediation = "Select a source-backed candidate or use discover_nav_entrypoint_candidates."

    def __init__(self, target: str, candidates: list[dict[str, Any]]):
        self.candidates = tuple(candidates[:5])
        super().__init__(f"NAV target {target!r} not found in indexed source. "
                         "Use search_nav_source_symbols or discover_nav_entrypoint_candidates.")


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
    identity_field = "query" if name == "search_nav_object_source_previews" else "target"
    if identity_field in arguments:
        canonical = canonical_nav_identity(arguments[identity_field])
        if canonical is not None:
            arguments = {**arguments, identity_field: canonical}
    normalized: dict[str, Any] = {}
    recursive_tools = {"trace_nav_recursive_call_graph", "inspect_nav_call_graph_checkpoint", "search_nav_object_source_previews"}
    if name in recursive_tools:
        defaults = {"data_dir": "data", "max_depth": 5, "max_nodes": 5000,
                    "max_chars": 16000, "analyze_conditions": False,
                    "include_source": False, "include_var_effects": False,
                    "include_dynamic_calls": False,
                    "resolve_object_dispatch": True,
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
        if name == "search_nav_object_source_previews":
            # Search is discovery, not a known-target source read. Accept a
            # bounded natural-language query; the search index supplies the
            # canonical identities before any original source is opened.
            if len(identity) > 256 or any(c in identity for c in (";", "\\x00", "\\n", "\\r")):
                raise ToolContractError("Invalid bounded NAV source search query.")
            if _CANONICAL_TARGET.fullmatch(identity) and "." in identity:
                raise ToolContractError("Object source search requires an object, not procedure.")
        elif not _CANONICAL_TARGET.fullmatch(identity):
            raise ToolContractError("Canonical NAV identity required.")
        for key in schema["properties"]:
            if key not in normalized and key in defaults:
                normalized[key] = defaults[key]
        return normalized
    candidate_tools = {"list_candidate_analysis_reports", "read_candidate_analysis_report"}
    source_tools = {"read_nav_object_cal_source", "read_nav_procedure_cal_source", "inspect_nav_object_structure"}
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
        if name == "analyze_nav_entrypoint_call_graph" and key in {"max_depth", "max_nodes", "limit"}:
            if type(value) is not int:
                raise ToolContractError(f"Argument '{key}' must be an integer.")
            lower, upper = {"max_depth": (0, 10), "max_nodes": (1, 1000), "limit": (1, 20)}[key]
            if not lower <= value <= upper:
                raise ToolContractError(f"Argument '{key}' must be between {lower} and {upper}.")
            normalized[key] = value
            continue
        if name == "list_candidate_analysis_reports" and key in {"limit", "offset"}:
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
        if name in {"read_nav_object_cal_source", "inspect_nav_object_structure"} and "." in target:
            raise ToolContractError(f"{name} requires an object identity without a procedure.")
        if name == "read_nav_procedure_cal_source" and "." not in target:
            raise ToolContractError("read_nav_procedure_cal_source requires an object.procedure target.")
        normalized.setdefault("data_dir", "data")
        normalized.setdefault("max_chars", 16000)
        if name == "read_nav_object_cal_source":
            normalized.setdefault("start_line", 1)
            if normalized.get("end_line") is not None and normalized["end_line"] < normalized["start_line"]:
                raise ToolContractError("Argument 'end_line' must be >= 'start_line'.")
        return normalized

    if name in candidate_tools:
        normalized.setdefault("results_dir", "reports/datascrip/business_process")
        if name == "list_candidate_analysis_reports":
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
        if name == "lookup_nav_object_metadata" and "." in target:
            raise ToolContractError("lookup_nav_object_metadata requires an object identity without a procedure.")
        if name == "find_nav_table_references" and not target.casefold().startswith("table "):
            raise ToolContractError("find_nav_table_references requires a Table target.")
        if name in {"lookup_nav_procedure_metadata", "analyze_nav_procedure_conditions"} and "." not in target:
            raise ToolContractError(f"{name} requires an object.procedure target.")
    return normalized


def validate_tool_arguments(name: str, arguments: Any) -> dict[str, Any]:
    """Public transport-neutral argument validation for NAV MCP tools.

    Both recursive entrypoints and ordinary procedure identities share the
    same canonical source-backed parser and schema validation.
    """
    return _validate(name, arguments)


def _question(name: str, arguments: dict[str, str]) -> str:
    if name == "search_nav_source_symbols":
        return f"Cari {arguments['query']}"
    target = arguments["target"]
    prompts = {
        "lookup_nav_object_metadata": f"Tampilkan {target}",
        "lookup_nav_procedure_metadata": f"Jelaskan {target}",
        "find_nav_direct_callers": f"Siapa yang memanggil {target}?",
        "find_nav_direct_callees": f"Apa yang dipanggil {target}?",
        "trace_nav_transitive_callers": f"Apa dampak {target}?",
        "find_nav_table_references": f"Di mana {target} digunakan?",
        "analyze_nav_procedure_conditions": f"Jelaskan kondisi {target}",
        "trace_nav_bounded_call_paths": f"Telusuri alur proses {target}",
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
    "lookup_nav_object_metadata", "lookup_nav_procedure_metadata", "read_nav_object_cal_source",
    "read_nav_procedure_cal_source", "inspect_nav_object_structure", "find_nav_direct_callers", "find_nav_direct_callees",
    "trace_nav_transitive_callers", "find_nav_table_references", "analyze_nav_procedure_conditions", "trace_nav_bounded_call_paths",
    "trace_nav_recursive_call_graph", "inspect_nav_call_graph_checkpoint", "search_nav_object_source_previews",
}


def _resolve_named_target(name: str, arguments: Any) -> Any:
    """Resolve noncanonical names only with indexed evidence; retain strict legacy validation."""
    if name not in _RESOLVABLE_TARGET_TOOLS or not isinstance(arguments, dict):
        return arguments
    if name == "search_nav_object_source_previews":
        # This is a discovery tool. Ambiguity is an expected search result,
        # not a target-resolution error that stops investigation.
        return arguments
    field = "query" if name == "search_nav_object_source_previews" else "target"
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
    kind = ("procedure" if name in {"lookup_nav_procedure_metadata", "read_nav_procedure_cal_source", "analyze_nav_procedure_conditions"}
            else "object" if name in {"lookup_nav_object_metadata", "read_nav_object_cal_source", "inspect_nav_object_structure", "find_nav_table_references", "search_nav_object_source_previews"}
            else None)
    object_type = "Table" if name == "find_nav_table_references" else None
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
    if name == "analyze_nav_entrypoint_call_graph":
        args = _validate(name, arguments)
        from .business_process_analysis import analyze_nav_entrypoint_call_graph
        try:
            result = analyze_nav_entrypoint_call_graph(args["company"], args["query"], args["data_dir"],
                                              max_depth=args.get("max_depth", 3),
                                              max_nodes=args.get("max_nodes", 100),
                                              limit=args.get("limit", 5))
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "success", "result": result, "error": None}
        except (ValueError, OSError, sqlite3.Error) as exc:
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "error", "result": None,
                    "error": {"code": "BUSINESS_ANALYSIS_UNAVAILABLE", "message": str(exc), "retryable": False}}
    if name == "discover_nav_entrypoint_candidates":
        args = _validate(name, arguments)
        from .business_discovery import discover_nav_entrypoint_candidates
        try:
            result = discover_nav_entrypoint_candidates(args["company"], args["query"], args["data_dir"],
                                               candidate_results_dir=args.get("candidate_results_dir"))
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "success", "result": result, "error": None}
        except (ValueError, OSError, sqlite3.Error) as exc:
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "error", "result": None,
                    "error": {"code": "DISCOVERY_UNAVAILABLE", "message": str(exc), "retryable": False}}
    args = _validate(name, arguments)
    if name in {"trace_nav_recursive_call_graph", "inspect_nav_call_graph_checkpoint", "search_nav_object_source_previews"}:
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

    if name in {"list_candidate_analysis_reports", "read_candidate_analysis_report"}:
        try:
            result = (
                list_candidate_analysis_reports(
                    args["results_dir"], limit=args["limit"], offset=args["offset"],
                    candidate_type=args.get("candidate_type"), status=args.get("status"),
                    analysis_kind=args.get("analysis_kind"), evidence_class=args.get("evidence_class"),
                    domain=args.get("domain"),
                )
                if name == "list_candidate_analysis_reports"
                else read_candidate_analysis_report(args["candidate_id"], args["results_dir"])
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

    if name in {"read_nav_object_cal_source", "read_nav_procedure_cal_source", "inspect_nav_object_structure"}:
        from .source_audit import inspect_nav_object_structure, read_nav_object_cal_source, read_nav_procedure_cal_source
        try:
            if name == "read_nav_object_cal_source":
                result = read_nav_object_cal_source(
                    args["company"], args["target"], Path(args["data_dir"]),
                    start_line=args["start_line"], end_line=args.get("end_line"),
                    max_chars=args["max_chars"],
                )
            elif name == "read_nav_procedure_cal_source":
                result = read_nav_procedure_cal_source(
                    args["company"], args["target"], Path(args["data_dir"]),
                    max_chars=args["max_chars"],
                )
            else:
                result = inspect_nav_object_structure(args["company"], args["target"], Path(args["data_dir"]))
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "success", "result": result, "error": None}
        except (FileNotFoundError, ValueError, OSError, sqlite3.Error) as exc:
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "error", "result": None,
                    "error": {"code": "NAV_SOURCE_UNAVAILABLE", "message": str(exc), "retryable": False}}

    if name == "lookup_nav_procedure_metadata" and ".@" in args["target"]:
        # Triggers/actions are original-source entrypoints, not necessarily
        # stored as procedure rows in the older dependency graph. Serve their
        # identity from the same verified source reader used by the AI.
        from .source_audit import read_nav_procedure_cal_source
        try:
            original = read_nav_procedure_cal_source(
                args["company"], args["target"], Path(args["data_dir"]), max_chars=1000)
            evidence = {
                "target": original["target"],
                "procedure": original["procedure"],
                "entrypoint": original.get("entrypoint"),
                "object": original["object"],
                "source_file": original["source_file"],
                "source_sha256": original["source_sha256"],
                "source_citation": original["source_citation"],
                "line_start": original["line_start"],
                "truncated": original["truncated"],
                "runtime_executed": False,
                "graph_procedure_row_verified": False,
            }
            result = {
                "status": "answered", "intent": "procedure_detail",
                "target": args["target"], "evidence": evidence,
                "answer": "Original-source entrypoint metadata available.",
                "runtime_executed": False,
                "semantic_answer_verified": False,
                "limitations": ["Trigger identity is verified from source, not an indexed procedure row."],
            }
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "answered", "result": result, "error": None}
        except (FileNotFoundError, ValueError, OSError, sqlite3.Error) as exc:
            return {"contract_version": CONTRACT_VERSION, "tool_name": name,
                    "status": "error", "result": None,
                    "error": {"code": "NAV_SOURCE_UNAVAILABLE", "message": str(exc),
                              "retryable": False}}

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
