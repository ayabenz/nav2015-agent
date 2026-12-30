"""Bounded, model-neutral evidence boundary metadata for independent MCP tools.

This is *tool-output* scope, never a model session/answer-level sufficiency
assessment. No question, object ID or business procedure routing is embedded.
"""
from __future__ import annotations

from collections.abc import Mapping
from functools import wraps
import inspect
import re

from .object_resolver import canonical_nav_identity

# Explicit observations only: do not infer missing caller, untested business
# branch, live configuration, or any other unchecked requirement.
_PARTIAL = frozenset({"partial", "incomplete", "partial_source_evidence",
                      "budget_exhausted", "step_budget_reached", "timeout"})
_SOURCE_FIELDS = frozenset({"source_sha256", "source_file", "source_citation"})
_GRAPH_FIELDS = frozenset({"nodes", "edges", "calls", "graph", "paths",
                           "call_edges", "dependencies"})
_MAX_GAPS = 8


def _observed_result(payload: Mapping) -> Mapping:
    # Adapter tools use a transport envelope; direct tool results do not.
    if isinstance(payload.get("result"), Mapping) and "status" in payload:
        return payload["result"]
    return payload


_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_MAX_HANDOFFS = 8


def _source_handoffs(body: Mapping) -> list[dict]:
    """Bounded, canonical cross-tool references; never leak source content/paths.

    A target is an invitation to inspect source, not evidence that a matching
    snippet proves a claim. Neither ranked hits nor graph nodes are promoted
    to verified causal targets.
    """
    refs = []
    candidates = [body]
    for key in ("matches", "evidence", "entries", "candidates", "call_sites"):
        rows = body.get(key)
        if isinstance(rows, (list, tuple)):
            candidates.extend(row for row in rows[:_MAX_HANDOFFS]
                              if isinstance(row, Mapping))
    for row in candidates[:_MAX_HANDOFFS * 5]:
        raw = row.get("target") or row.get("object_identity") or row.get("object")
        if not isinstance(raw, str):
            continue
        canonical = canonical_nav_identity(raw)
        if not canonical:
            continue
        sha = row.get("source_sha256") or row.get("candidate_source_sha256")
        line = row.get("line") or row.get("line_start") or row.get("callsite_line")
        ref = {"target": canonical, "source_identity_verified": False,
               "runtime_verified": False}
        if isinstance(sha, str) and _SHA256.fullmatch(sha):
            ref["source_sha256"] = sha
            ref["source_identity_verified"] = bool(
                row.get("candidate_original_object_verified") is True
                or row.get("source_attested") is True
                or "source" in row
                or "source_citation" in row
                or "source_line" in row
            )
        if type(line) is int and line > 0:
            ref["line"] = line
        if ref not in refs:
            refs.append(ref)
        if len(refs) >= _MAX_HANDOFFS:
            break
    return refs


def _observed_continuations(body: Mapping) -> list[dict]:
    """Return explicit bounded pagination/checkpoint pointers, not guessed plans."""
    pointers = []
    for field in ("next_offset", "next_candidate_offset", "next_line"):
        value = body.get(field)
        if type(value) is int and value >= 0:
            pointers.append({"field": field, "value": value})
    page = body.get("pagination")
    if isinstance(page, Mapping):
        for name, entry in list(page.items())[:_MAX_HANDOFFS]:
            if isinstance(entry, Mapping) and type(entry.get("next_offset")) is int:
                pointers.append({"field": "pagination." + str(name) + ".next_offset",
                                 "value": entry["next_offset"]})
    continuation = body.get("continuation")
    if isinstance(continuation, Mapping):
        tool = continuation.get("tool")
        if isinstance(tool, str) and tool == "trace_nav_recursive_call_graph":
            target = continuation.get("target")
            identity = canonical_nav_identity(target) if isinstance(target, str) else None
            if identity:
                pointers.append({"tool": tool, "target": identity,
                                 "checkpoint_only": True})
    return pointers[:_MAX_HANDOFFS]


def build_evidence_metadata(payload: Mapping) -> dict:
    """Report *observed* tool output boundaries, never invented proof gaps."""
    body = _observed_result(payload)
    transport_status = payload.get("status")
    status = body.get("status", transport_status)
    error = payload.get("error")
    source = any(body.get(k) for k in _SOURCE_FIELDS)
    graph = any(k in body for k in _GRAPH_FIELDS)
    claims = bool(body.get("verified_static_claims"))
    observed = []
    if source:
        observed.append("original_source_reference_present")
    if graph:
        observed.append("static_graph_or_dependency_result_present")
    if claims:
        observed.append("derived_static_claims_present")
    gaps = []
    def gap(code: str, evidence_key: str) -> None:
        if code not in (row["code"] for row in gaps) and len(gaps) < _MAX_GAPS:
            gaps.append({"code": code, "observed_field": evidence_key})
    if transport_status == "error" or status == "error" or error:
        gap("tool_error", "status")
    for key in ("truncated", "has_more", "partial", "incomplete_execution"):
        if body.get(key) is True or payload.get(key) is True:
            gap("reported_" + key, key)
    for key in ("next_offset", "next_line"):
        value = body.get(key)
        if value is not None and value is not False:
            gap("continuation_available", key)
    if isinstance(status, str) and (status.casefold() in _PARTIAL or
                                     status.casefold().startswith("partial_")):
        gap("reported_partial_status", "status")
    for key in ("unresolved", "unresolved_targets", "unresolved_cfg_targets",
                "unresolved_calls", "unresolved_dispatch", "unmet_requirements"):
        value = body.get(key)
        if isinstance(value, (list, tuple, Mapping)) and bool(value):
            gap("reported_unresolved", key)
    handoffs = _source_handoffs(body)
    continuations = _observed_continuations(body)
    if body.get("coverage_gaps"):
        gap("reported_coverage_gap", "coverage_gaps")
    for section in ("source_bound_dynamic_dispatch", "source_bound_var_lineage"):
        nested = body.get(section)
        if isinstance(nested, Mapping):
            if nested.get("coverage_gaps") or nested.get("unresolved") or nested.get("unresolved_edges"):
                gap("reported_nested_analysis_gap", section)
            if nested.get("candidates_omitted_response_budget") or nested.get("edges_omitted_response_budget"):
                gap("reported_nested_evidence_omitted", section)
    for key in ("candidate_source_unavailable", "entrypoint_source_unavailable",
                "source_evidence_omitted", "call_edges_omitted"):
        if body.get(key) is True:
            gap("reported_" + key, key)
    evidence_kind = (
        "original_source" if source else
        "derived_analysis" if graph or claims else
        "tool_result_only"
    )
    return {
        "schema_version": "nav-tool-evidence-metadata-v1",
        "scope": "single_tool_result",
        "evidence_kind": evidence_kind,
        "observed": observed,
        "source_reference_present": source,
        "source_line_independently_attested": False,
        "causal_claim_verified": False,
        "answer_semantically_verified": False,
        "runtime_verified": False,
        "coverage_scope": "tool_result_only",
        "coverage_complete_for_user_question": "not_assessed",
        "observed_gaps": gaps,
        "source_handoffs": handoffs,
        "continuation_pointers": continuations,
        "handoffs_are_source_claims": False,
        "next_investigation": (
            "inspect_observed_gaps_or_collect_additional_evidence"
            if gaps else "model_assesses_question_requirements"
        ),
        "optional_audit_tool": "assess_nav_evidence_sufficiency",
        "stop_decision": "model_owned",
    }


def with_evidence_metadata(function):
    """Decorate a public MCP callback without altering its SDK signature."""
    signature = inspect.signature(function)

    @wraps(function)
    def wrapped(*args, **kwargs):
        result = function(*args, **kwargs)
        if not isinstance(result, dict):
            return result
        # Never overwrite a different capability's own metadata.
        if "evidence_metadata" in result:
            return result
        return {**result, "evidence_metadata": build_evidence_metadata(result)}

    wrapped.__signature__ = signature
    return wrapped
