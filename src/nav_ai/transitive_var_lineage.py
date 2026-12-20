"""Transitive source-grounded C/AL VAR argument mutation lineage.

Evidence paths require a declared callee, exact procedure ownership, positional
VAR bindings, lvalue actuals and a source-cited terminal write. A graph edge or
write in a different procedure does not establish propagation. This analysis
does not prove CFG feasibility, runtime execution or field-level equality.
"""
from __future__ import annotations

from collections import defaultdict


def trace_transitive_var_writes(edges: list[dict], *,
                                max_depth: int = 5,
                                max_paths: int = 80) -> dict:
    if not (1 <= max_depth <= 12 and 1 <= max_paths <= 500):
        return {"status": "invalid_budget", "paths": []}
    by_caller: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for edge in edges:
        if edge.get("target_method_resolution") != "declared_in_target_source":
            continue
        method_owner = edge.get("caller_procedure")
        if method_owner:
            by_caller[(edge.get("source_path", "").lower(),
                       method_owner.lower())].append(edge)

    paths: list[dict] = []
    seen_paths: set[tuple] = set()
    budget_exhausted = False
    max_depth_hit = False
    cycles_suppressed = 0

    def bindings_for(edge: dict) -> list[dict]:
        envelope = edge.get("VAR_parameter_evidence") or {}
        return [item for item in envelope.get("bindings", [])
                if item.get("is_VAR") is True
                and item.get("interprocedural_binding_verified") is True
                and item.get("actual_is_lvalue") is True]

    def walk(edge: dict, binding: dict, chain: list[dict],
             active: frozenset[tuple[str, str, str]], depth: int):
        nonlocal budget_exhausted, max_depth_hit, cycles_suppressed
        if len(paths) >= max_paths:
            budget_exhausted = True
            return
        # Each hop has its own verified source citation and declared procedure.
        witnesses = binding.get("callee_write_witnesses") or []
        if witnesses:
            key = tuple((hop["call_citation"], hop["formal"]) for hop in chain)
            key += tuple(witnesses)
            if key not in seen_paths:
                seen_paths.add(key)
                paths.append({
                    "root_actual": chain[0]["actual"],
                    "root_caller_path": chain[0]["caller_path"],
                    "root_caller_procedure": chain[0]["caller_procedure"],
                    "hop_count": len(chain),
                    "call_chain": chain,
                    "terminal_write_citations": witnesses,
                    "terminal_write_details": binding.get("callee_write_details", []),
                    "evidence_class": "possible_static_VAR_mutation",
                    "all_hops_positionally_bound": True,
                    "branch_feasibility_verified": False,
                    "transitive_runtime_mutation_verified": False,
                    "runtime_verified": False,
                })
        next_scope = (edge.get("target_path") or "").lower(), (
            edge.get("method") or "").lower()
        symbol = binding.get("formal_parameter", "").lower()
        current = (*next_scope, symbol)
        if current in active:
            cycles_suppressed += 1
            return
        candidates = by_caller.get(next_scope, [])
        if depth >= max_depth:
            if any(
                item.get("actual_argument", "").casefold() == symbol
                for candidate in candidates
                for item in bindings_for(candidate)
            ):
                max_depth_hit = True
            return
        for child in candidates:
            if len(paths) >= max_paths:
                budget_exhausted = True
                break
            for next_binding in bindings_for(child):
                # Only forwarding the exact VAR formal preserves alias identity.
                # A field expression is not accepted as whole-record aliasing.
                if next_binding["actual_argument"].casefold() != symbol:
                    continue
                hop = {
                    "caller_path": child["source_path"],
                    "caller_procedure": child["caller_procedure"],
                    "callee_path": child["target_path"],
                    "callee_procedure": child["method"],
                    "actual": next_binding["actual_argument"],
                    "formal": next_binding["formal_parameter"],
                    "call_citation": next_binding["caller_citation"],
                    "declaration_citation": next_binding["callee_declaration_citation"],
                }
                walk(child, next_binding, chain + [hop],
                     active | {current}, depth + 1)

    for edge in edges:
        if len(paths) >= max_paths:
            budget_exhausted = True
            break
        if edge.get("target_method_resolution") != "declared_in_target_source":
            continue
        for binding in bindings_for(edge):
            hop = {
                "caller_path": edge["source_path"],
                "caller_procedure": edge.get("caller_procedure"),
                "callee_path": edge["target_path"],
                "callee_procedure": edge["method"],
                "actual": binding["actual_argument"],
                "formal": binding["formal_parameter"],
                "call_citation": binding["caller_citation"],
                "declaration_citation": binding["callee_declaration_citation"],
            }
            walk(edge, binding, [hop], frozenset(), 1)

    return {
        "status": "bounded_static_lineage",
        "paths": paths,
        "transitive_paths": [p for p in paths if p["hop_count"] >= 2],
        "path_count": len(paths),
        "transitive_path_count": sum(p["hop_count"] >= 2 for p in paths),
        "max_depth": max_depth,
        "max_paths": max_paths,
        "budget_exhausted": budget_exhausted,
        "depth_truncated": max_depth_hit,
        "cycles_suppressed": cycles_suppressed,
        "provenance": "original_source_call_citations_and_VAR_declarations",
        "scope": "bounded_positional_VAR_possible_write_static_only",
        "branch_feasibility_verified": False,
        "runtime_verified": False,
    }
