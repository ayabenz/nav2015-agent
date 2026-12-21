"""P1 read-only per-call investigation trace for model-led NAV MCP sessions.

A trace describes what the MCP *actually* executed. It does not invent a
model's decision rationale, merge users' sessions, or store query contents.
Clients may correlate events in their own investigation transcript.
"""
from __future__ import annotations

from functools import wraps
import inspect
import re
import time
from uuid import uuid4
from collections.abc import Mapping

SAFE_BUDGETS = frozenset({
    "max_steps", "max_depth", "max_nodes", "max_source_reads", "max_chars",
    "limit", "offset", "timeout_seconds", "start_line", "end_line",
    "max_citations", "ordinal",
})
SAFE_FLAGS = frozenset({
    "inspect_source", "analyze_conditions", "include_source",
    "resolve_object_dispatch", "reuse_checkpoint",
})
SHA256 = re.compile(r"^[0-9a-f]{64}$")
CANONICAL = re.compile(r"(?i)^(table|page|codeunit|report|query|xmlport)\s*\d{1,8}(?:\.[\w '\-]+)?$")


def _parameters(signature: inspect.Signature, args: tuple, kwargs: dict) -> dict:
    """Whitelist only bounded non-sensitive arguments; NEVER log raw queries."""
    bound = signature.bind(*args, **kwargs)
    bound.apply_defaults()
    summary: dict = {}
    for key, value in bound.arguments.items():
        if key in SAFE_BUDGETS and type(value) is int:
            summary[key] = value
        elif key in SAFE_FLAGS and type(value) is bool:
            summary[key] = value
        elif key == "company" and value == "datascrip":
            summary["company"] = "datascrip"
        elif key == "target" and isinstance(value, str):
            summary["target_format"] = (
                "canonical_object_or_procedure" if CANONICAL.fullmatch(value)
                else "unresolved_or_noncanonical")
        elif key in ("query", "issue", "intent", "candidate_id", "artifact_id",
                     "section", "target", "data_dir", "results_dir"):
            summary.setdefault("redacted_argument_names", []).append(key)
    return summary


def _result_summary(result: Mapping) -> dict:
    """Never copy source excerpts, personal data, tool arguments or token data."""
    status = result.get("status")
    output = {
        "status": status if isinstance(status, str) and len(status) < 80
                  else "not_reported",
        "knowledge_generation": result.get("knowledge_generation")
            if isinstance(result.get("knowledge_generation"), str)
            and SHA256.fullmatch(result["knowledge_generation"]) else None,
        "source_sha256": None,
        "semantic_answer_verified": False,
        "runtime_verified": False,
    }
    for key in ("source_sha256", "source_hash", "sha256"):
        value = result.get(key)
        if isinstance(value, str) and SHA256.fullmatch(value):
            output["source_sha256"] = value
            break
    for key in ("evidence", "matches", "candidates", "results", "calls", "procedures"):
        value = result.get(key)
        if isinstance(value, list):
            output[key + "_returned"] = len(value)
    for key in ("truncated", "has_more", "partial", "incomplete_execution"):
        if type(result.get(key)) is bool:
            output[key] = result[key]
    proof = result.get("answer_contract")
    if isinstance(proof, Mapping):
        output["semantic_answer_verified"] = (
            proof.get("answer_semantically_verified") is True)
    # Never equate transport success, a citation or CALL edge with proof.
    return output


def make_trace_event(name: str, signature: inspect.Signature, args: tuple,
                     kwargs: dict, result: Mapping, started: float,
                     event_id: str) -> dict:
    """Produce the same privacy-safe contract inside a stable SDK wrapper."""
    return {
        "schema_version": "nav-mcp-tool-trace-v1",
        "event_id": event_id,
        "tool": name,
        "observed_parameters": _parameters(signature, args, kwargs),
        "elapsed_ms": round((time.monotonic() - started) * 1000, 3),
        "observed_result": _result_summary(result),
        "model_decision_rationale": "not_observed_by_mcp",
        "session_correlation": "client_managed",
        "trace_scope": "single_tool_call",
        "trace_persisted": False,
    }


def trace_tool(function, *, tool_name: str | None = None):
    """Add a bounded result-owned event without changing the tool schema."""
    signature = inspect.signature(function)
    name = tool_name or function.__name__

    @wraps(function)
    def traced(*args, **kwargs):
        event_id = uuid4().hex
        start = time.monotonic()
        # Do not execute any trace hooks before validating argument binding.
        parameters = _parameters(signature, args, kwargs)
        try:
            result = function(*args, **kwargs)
        except Exception as exc:
            # Preserve original MCP error and its semantics. No global store
            # or cross-user trace buffer; event can correlate server diagnostics.
            if hasattr(exc, "add_note"):
                exc.add_note("NAV_MCP_TRACE_ID=" + event_id)
            raise
        if not isinstance(result, dict):
            return result
        # The trace is data, not a statement about why the AI selected a tool.
        return {
            **result,
            "investigation_trace": make_trace_event(
                name, signature, args, kwargs, result, start, event_id),
        }

    traced.__signature__ = signature
    return traced
