"""Interprocedural static evidence joins with strict CALL identity matching.

CALL graph edges and CFG statements are observations, not runtime paths.
No procedure/field identities or business answers are hardcoded.
"""
from __future__ import annotations

from collections.abc import Mapping


def _canonical(value: object) -> str:
    return "".join(str(value or "").casefold().split())


def compose_static_call_effects(frontier: Mapping, cfg_results: list[Mapping],
                                *, limit: int = 24) -> dict:
    """Join only exact indexed callees to their own CFG effect observations.

    This does not prove that the caller entered the callee, that a branch
    could execute, or that a VAR parameter reached the effect.
    """
    if type(limit) is not int or not 0 <= limit <= 100:
        raise ValueError("invalid join limit")
    known = {}
    for procedure in frontier.get("procedures", []):
        if not isinstance(procedure, Mapping):
            continue
        target = procedure.get("target")
        if isinstance(target, str) and "." in target and not procedure.get("execution_verified"):
            known[_canonical(target)] = target
    joins, unresolved, visited = [], [], set()
    for item in cfg_results:
        if not isinstance(item, Mapping):
            continue
        target = item.get("target")
        key = _canonical(target)
        if key not in known:
            if target:
                unresolved.append({"target": target, "reason": "no_matching_indexed_CALL"})
            continue
        visited.add(key)
        if item.get("status") not in ("static_observations", "no_supported_events"):
            unresolved.append({"target": target, "reason": "missing_cfg_evidence"})
            continue
        for event in item.get("events", []):
            if not isinstance(event, Mapping) or event.get("kind") != "effect":
                continue
            if len(joins) >= limit:
                break
            joins.append({
                "indexed_callee": known[key],
                "operation": event.get("operation"),
                "source_file": event.get("source_file"),
                "source_line": event.get("line"),
                "source_sha256": event.get("source_sha256"),
                "guard_conditions": event.get("path_predicates", []),
                "status": "possible_static",
                "caller_reachability_verified": False,
                "branch_feasibility_verified": False,
                "VAR_value_lineage_verified": False,
                "runtime_executed": False,
                "semantic_claim_verified": False,
            })
    for key, target in known.items():
        if key not in visited:
            unresolved.append({"target": target, "reason": "callee_CFG_not_available"})
    return {
        "status": "static_candidates" if joins else "unresolved",
        "joined_effects": joins,
        "unresolved": unresolved,
        "truncated": len(joins) >= limit and limit > 0,
        "runtime_verified": False, "semantic_verified": False,
    }
