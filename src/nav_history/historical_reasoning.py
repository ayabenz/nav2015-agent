"""Conservative, evidence-linked semantic change hypotheses for NAV C/AL.

Translates *verified source deltas* into bounded, structured explanations. It
never treats a changed expression as proof that a runtime path is reachable,
a value exists, a database row changed, or that any build was deployed.

No NAV object IDs, procedure names, or business-question mappings appear here.
"""
from __future__ import annotations

from collections import Counter

_KINDS = {
    "condition": ("branch_guard_changed",
                  "A conditional path may become reachable or unreachable depending on runtime values."),
    "case_expression": ("case_dispatch_changed",
                        "The CASE dispatch expression differs; selected arms may change."),
    "case_arm": ("case_label_changed",
                 "The CASE label selection differs; an arm may be selected for different values."),
    "assignment": ("value_origin_or_assignment_changed",
                   "The assigned expression or statement order differs; downstream values may differ."),
    "qualified_call": ("callsite_changed",
                       "A static CALL expression or its guard context differs; the runtime target is not established."),
    "validation_or_effect": ("validation_or_side_effect_changed",
                             "A validation, control exit or data operation differs; execution and data effects are not established."),
    "statement": ("statement_changed",
                  "The executable statement or ordering differs; runtime consequences remain unknown."),
}

_MAX_CLAIMS = 96


def summarize_historical_changes(
    procedure_changes: dict, field_changes: dict, flow: dict,
    *, before_source_sha256: str | None,
    after_source_sha256: str | None,
) -> dict:
    """Produce verifiable claims tied to original source SHA + line.

    'Verified' applies only to observed text deltas. All business/causal
    outcomes are 'possible' or 'unknown', never asserted as runtime facts.
    """
    claims: list[dict] = []
    unknowns = set()
    analysis_partial = bool(flow.get("partial", False))
    changed_symbols = (
        set(procedure_changes.get("added", []))
        | set(procedure_changes.get("removed", []))
        | set(procedure_changes.get("code_token_modified", []))
    )
    analyzed = flow.get("symbols", {})
    if not isinstance(analyzed, dict):
        analyzed = {}
        analysis_partial = True
    if changed_symbols - set(analyzed):
        analysis_partial = True
        unknowns.add("changed_procedures_without_cfg_or_dataflow_analysis")
    if flow.get("omitted", 0):
        analysis_partial = True
        unknowns.add("analysis_symbol_budget_exceeded")
    for symbol in sorted(analyzed):
        result = analyzed[symbol]
        delta = result.get("statement_deltas", {})
        if delta.get("partial") or delta.get("diagnostics_before") or delta.get("diagnostics_after"):
            analysis_partial = True
            unknowns.add("incomplete_cfg_or_source_statement_extraction")
        if not isinstance(delta.get("removed", []), list) or not isinstance(delta.get("added", []), list):
            analysis_partial = True
            unknowns.add("invalid_statement_delta_evidence")
            continue
        for direction, digest in (("removed", before_source_sha256),
                                  ("added", after_source_sha256)):
            events = delta.get(direction, [])
            for event in events:
                kind = event.get("kind")
                classification, possibility = _KINDS.get(
                    kind, ("unclassified_source_change",
                           "The change cannot be interpreted safely from static evidence."))
                if kind not in _KINDS or event.get("guard_context_truncated") or event.get("statement_truncated"):
                    analysis_partial = True
                    unknowns.add("unclassified_or_truncated_source_evidence")
                claims.append({
                    "symbol": symbol,
                    "change_direction": direction,
                    "change_category": classification,
                    "source_evidence": {
                        "source_sha256": digest,
                        "line": event.get("line"),
                        "source_excerpt": event.get("statement"),
                        "excerpt_truncated": event.get("statement_truncated", False),
                        "guard_context": event.get("guard_context", []),
                        "normalized_sha256": event.get("normalized_sha256"),
                        "guard_context_sha256": event.get("guard_context_sha256"),
                    },
                    "verified": "source_statement_change_only",
                    "possible_effect": possibility,
                    "runtime_effect": "unknown",
                    "business_outcome": "unknown",
                })
    for key in ("added", "removed", "code_token_modified"):
        for symbol in procedure_changes.get(key, []):
            if symbol in analyzed:
                continue
            claims.append({
                "symbol": symbol,
                "change_direction": key,
                "change_category": "procedure_structure_changed",
                "verified": "original_source_symbol_delta",
                "source_evidence": {
                    "source_sha256": (
                        before_source_sha256 if key == "removed" else after_source_sha256
                    ),
                    "line": None,
                    "source_excerpt": None,
                },
                "possible_effect": "The procedure or trigger structure changed; no runtime effect is proven.",
                "runtime_effect": "unknown",
                "business_outcome": "unknown",
            })
    for key in ("added", "removed", "modified"):
        for field in field_changes.get(key, []):
            claims.append({
                "symbol": "field:" + field,
                "change_direction": key,
                "change_category": "table_field_declaration_changed",
                "verified": "original_source_field_delta",
                "source_evidence": {
                    "source_sha256": (
                        before_source_sha256 if key == "removed" else after_source_sha256
                    ),
                    "line": None,
                    "source_excerpt": None,
                },
                "possible_effect": "A table field declaration changed; downstream schema or data effects are unknown.",
                "runtime_effect": "unknown",
                "business_outcome": "unknown",
            })
    if procedure_changes.get("non_token_modifications"):
        unknowns.add("source_text_changed_without_detected_code_token_change")
    if before_source_sha256 is None or after_source_sha256 is None:
        unknowns.add("object_not_present_in_both_snapshots")
    unknowns.update({
        "runtime_variable_values_not_known",
        "interprocedural_dispatch_not_proven_by_source_diff",
        "deployment_and_business_data_not_verified",
    })
    if len(claims) > _MAX_CLAIMS:
        analysis_partial = True
        unknowns.add("historical_semantic_claim_budget_exceeded")
    displayed = claims[:_MAX_CLAIMS]
    return {
        "claims": displayed,
        "total_claim_count": len(claims),
        "partial": analysis_partial,
        "unknowns": sorted(unknowns),
        "change_category_counts": dict(sorted(
            Counter(c["change_category"] for c in claims).items())),
        "verified_scope": "original_source_static_evidence",
        "runtime_execution_verified": False,
        "business_effect_verified": False,
        "active_deployment_verified": False,
        "safe_answer_policy": (
            "Describe observed source changes with their original SHA and lines. "
            "Treat effects as conditional possibilities. Abstain from unsupported "
            "runtime, causal, financial or deployment conclusions."
        ),
    }
