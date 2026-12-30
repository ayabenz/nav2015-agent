"""Claim-safe source-backed condition → possible effect analysis for C/AL.

This module links *syntactic* paths in original NAV code. Neither a static
statement nor a CALL graph implies that a branch executed or data was committed.
"""
from __future__ import annotations

from typing import Any

EFFECT_KINDS = {
    "terminal_statement", "record_mutation_candidate",
    "interprocedural_var_mutation",
}


def summarize_static_causal_evidence(
    assignment_flow: dict[str, Any], *,
    source_file: str, source_sha256: str,
    cfg_diagnostics: list[str] | None = None,
    max_chains: int = 64,
) -> dict[str, Any]:
    """Expose bounded source-attested branch/loop causes and possible effects."""
    if not 1 <= max_chains <= 256:
        raise ValueError("Invalid static causal evidence budget")
    diagnostics = list(cfg_diagnostics or [])
    all_events = [
        event for event in assignment_flow.get("events", [])
        if event.get("kind") in EFFECT_KINDS
    ]
    chains = []
    for event in all_events[:max_chains]:
        path = event.get("path") or []
        if not isinstance(path, list):
            path = []
        guards = []
        gaps = []
        for item in path:
            if not isinstance(item, dict):
                gaps.append("unrecognized_path_scope")
                continue
            if "if" in item:
                guards.append({
                    "kind": "if", "condition": item["if"],
                    "outcome": item.get("outcome"),
                })
                if not isinstance(item.get("outcome"), bool):
                    gaps.append("unresolved_branch_outcome")
            elif "case" in item:
                guards.append({
                    "kind": "case", "expression": item["case"],
                    "labels": item.get("labels"),
                })
            elif "loop" in item:
                guards.append({
                    "kind": "loop", "loop_kind": item["loop"],
                    "condition": item.get("condition"),
                    "iteration_count_verified": False,
                })
                gaps.append("unresolved_loop_iteration")
            else:
                gaps.append("unresolved_path_scope")
        if diagnostics:
            gaps.append("incomplete_cfg_parse")
        kind = event["kind"]
        effect = {
            "kind": kind,
            "operation": event.get("operation"),
            "receiver": event.get("receiver"),
            "target": event.get("target"),
            "expression": event.get("expression"),
        }
        chain_line = int(event.get("line", 0))
        event_source = str(event.get("source_file") or source_file)
        source_matches = event_source == source_file
        if not source_matches:
            # A callee mutation may be mapped to a caller call-site line.
            # Never attach the caller object SHA to an unverified callee line.
            gaps.append("event_source_line_and_sha_not_attested")
        chains.append({
            "cause": guards,
            "possible_effect": effect,
            "source_file": event_source,
            "source_sha256": source_sha256 if source_matches else None,
            "source_line": chain_line if chain_line > 0 and source_matches else None,
            "source_citation": (f"{source_file}:{chain_line}"
                                if chain_line > 0 and source_matches else None),
            "claim_status": (
                "Unknown" if gaps else
                "Conditional" if guards else "Possible"
            ),
            "source_path_syntactically_extracted": not diagnostics and source_matches,
            "causal_runtime_verified": False,
            "database_write_verified": False,
            "execution_verified": False,
            "evidence_gaps": sorted(set(gaps + [
                "runtime_branch_feasibility_unverified",
                "downstream_effects_unverified",
            ])),
        })
    return {
        "analysis": "bounded_original_source_static_causal_hypotheses",
        "source_file": source_file,
        "source_sha256": source_sha256,
        "chain_count": len(chains),
        "total_effect_candidates": len(all_events),
        "truncated": len(all_events) > len(chains),
        "max_chains": max_chains,
        "chains": chains,
        "runtime_evaluated": False,
        "causal_answer_verified": False,
        "limitations": [
            "Syntactic guards are not runtime branch feasibility proofs.",
            "VAR, database triggers, transaction rollback and indirect CALL effects require independent source traversal.",
            "Incomplete or truncated CFG requires evidence expansion; a source citation alone does not verify a business claim.",
        ],
    }
