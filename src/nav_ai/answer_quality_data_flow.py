"""Bounded symbolic backward data-flow over native CFG assignment observations.

This resolves only syntactic candidate origin chains on compatible static
branches. It deliberately does not prove record types, VAR aliasing, implicit
NAV triggers, SQL state, or executed runtime conditions.
"""
from __future__ import annotations

from collections.abc import Mapping

from .answer_quality_cfg_reasoning import symbolic_dependencies


def _compatible(a: list[Mapping], b: list[Mapping]) -> bool:
    guards = {}
    for group in (a, b):
        for entry in group:
            guard = entry.get("condition")
            branch = entry.get("required_branch")
            if not isinstance(guard, str) or type(branch) is not bool:
                continue
            if guard in guards and guards[guard] != branch:
                return False
            guards[guard] = branch
    return True


def trace_symbolic_origins(cfg_result: Mapping, *, max_hops: int = 4,
                           max_nodes: int = 64) -> dict:
    """Back-slice explicit assignments with source order and guard pruning."""
    if (type(max_hops) is not int or not 0 <= max_hops <= 12 or
            type(max_nodes) is not int or not 0 <= max_nodes <= 500):
        raise ValueError("invalid symbolic lineage budget")
    if cfg_result.get("status") not in ("static_observations", "no_supported_events"):
        return {"status": "unresolved", "paths": [],
                "reason": "cfg_incomplete_or_unavailable",
                "VAR_propagation_verified": False,
                "runtime_verified": False}
    assignments = [event for event in cfg_result.get("events", [])
                   if isinstance(event, Mapping) and
                   event.get("operation") == "ASSIGN" and
                   isinstance(event.get("assignment"), Mapping) and
                   type(event.get("line")) is int]
    paths, visits, unresolved, truncated = [], 0, [], False

    def follow(name, cutoff, guards, depth, seen):
        nonlocal visits, truncated
        if visits >= max_nodes:
            truncated = True
            return {"symbol": name, "status": "budget_exhausted"}
        visits += 1
        if depth >= max_hops:
            return {"symbol": name, "status": "depth_limited"}
        if name.casefold() in seen:
            return {"symbol": name, "status": "cycle_detected"}
        choices = [a for a in assignments if a["line"] < cutoff
                   and a["assignment"].get("target", "").casefold() == name.casefold()
                   and _compatible(guards, a.get("path_predicates", []))]
        if not choices:
            return {"symbol": name, "status": "external_or_unresolved"}
        last_line = max(a["line"] for a in choices)
        nearest = [a for a in choices if a["line"] == last_line]
        # A latest single visible write need not have executed. Alternatives
        # are retained, never silently merged into a definite origin.
        alternatives = []
        for candidate in nearest:
            rhs = candidate["assignment"].get("expression", "")
            deps = symbolic_dependencies(rhs)
            alternatives.append({
                "line": candidate["line"], "expression": rhs,
                "path_predicates": candidate.get("path_predicates", []),
                "sources": [
                    follow(dep, candidate["line"],
                           guards + candidate.get("path_predicates", []),
                           depth + 1, seen | {name.casefold()})
                    for dep in deps],
            })
        return {"symbol": name, "status": "possible_assignment_origins",
                "alternatives": alternatives}

    for event in assignments:
        rhs = event["assignment"].get("expression", "")
        guards = event.get("path_predicates", [])
        paths.append({
            "target": event["assignment"].get("target"),
            "line": event["line"], "expression": rhs,
            "path_predicates": guards,
            "origins": [follow(symbol, event["line"], guards, 0, set())
                        for symbol in symbolic_dependencies(rhs)],
            "source_sha256": event.get("source_sha256"),
            "source_file": event.get("source_file"),
            "branch_feasibility_verified": False,
            "scope_resolution_verified": False,
            "VAR_propagation_verified": False,
        })
    return {
        "status": "partial" if truncated else
                  "symbolic_paths" if paths else "no_assignments",
        "paths": paths, "visited": visits, "truncated": truncated,
        "runtime_verified": False,
        "VAR_propagation_verified": False,
        "semantic_verified": False,
    }
