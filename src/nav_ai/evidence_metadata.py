"""Bounded, model-neutral evidence boundary metadata for independent MCP tools.

This is *tool-output* scope, never a model session/answer-level sufficiency
assessment. No question, object ID or business procedure routing is embedded.
"""
from __future__ import annotations

from collections.abc import Mapping
from functools import wraps
import inspect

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
    if payload.get("contract_version") and isinstance(payload.get("result"), Mapping):
        return payload["result"]
    return payload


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
