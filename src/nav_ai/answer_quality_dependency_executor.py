"""Bounded generic dependency resolver for source-grounded reasoning tasks.

Tool arguments are derived from discovered symbol identities. Retrieval or a
successful call is never promoted to a verified causal/semantic business claim.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

_OBJECT = re.compile(r"(?i)^(codeunit|page|table|report|xmlport|query)\s*(\d+)$")
_TARGET_TOOLS = frozenset({
    "find_nav_direct_callers", "find_nav_direct_callees", "analyze_nav_procedure_conditions", "find_nav_table_references",
    "trace_nav_transitive_callers", "lookup_nav_object_metadata", "lookup_nav_procedure_metadata",
})


def _resolved_identity(candidate: Mapping) -> tuple[str, str | None]:
    target = candidate.get("target")
    if not isinstance(target, str) or not _OBJECT.fullmatch(target):
        return "", None
    symbol = candidate.get("symbol")
    kind = str(candidate.get("symbol_kind") or "").casefold()
    if kind not in ("procedure", "function") or not isinstance(symbol, str):
        return target, None
    # Accept a declared symbol identity, never construct a procedure from
    # free-form question text or from an unrelated object.
    clean = symbol.strip()
    if not clean or not re.fullmatch(r"[\w .'\-]+", clean):
        return target, None
    canonical = target.strip()
    compact = canonical.replace(" ", "")
    # Normalize both historical compact indexed nodes and already-canonical
    # procedure identities. Internal NAV tool validation needs the space.
    if clean.casefold().startswith(compact.casefold() + "."):
        clean = clean[len(compact) + 1:]
    elif clean.casefold().startswith(canonical.casefold() + "."):
        clean = clean[len(canonical) + 1:]
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", clean):
        return target, None
    # A procedure name tied to the symbol-index hit can be scoped to that
    # source object; never infer it from freeform user text.
    return target, canonical + "." + clean


def bind_dependency_tasks(plan: Mapping, ranked: Mapping, *, max_tasks: int = 4) -> dict:
    """Produce safe existing-tool calls from verified-format object identities."""
    if type(max_tasks) is not int or not 0 <= max_tasks <= 20:
        raise ValueError("invalid task budget")
    requested = [x for x in plan.get("tasks", []) if x in _TARGET_TOOLS]
    candidates = list(ranked.get("candidates") or [])
    explicit = list(plan.get("understanding", {}).get("explicit_objects") or [])
    identities = []
    for candidate in candidates:
        if not isinstance(candidate, Mapping):
            continue
        obj, proc = _resolved_identity(candidate)
        if obj:
            identities.append((obj, proc, candidate))
    # Explicit object identity is user supplied, not an inferred discovery.
    # It remains eligible but never becomes a verified claim by itself.
    for obj in explicit:
        if isinstance(obj, str) and _OBJECT.fullmatch(obj):
            identities.append((obj, None, {"target": obj, "symbol_kind": "explicit_object"}))
    commands, blocked, seen = [], [], set()
    for tool in requested:
        emitted = False
        for obj, proc, evidence in identities:
            if tool == "analyze_nav_procedure_conditions" and proc is None:
                continue
            if tool == "lookup_nav_procedure_metadata" and proc is None:
                continue
            if tool == "find_nav_table_references" and not obj.casefold().startswith("table "):
                continue
            target = proc if tool in ("analyze_nav_procedure_conditions", "lookup_nav_procedure_metadata") else obj
            key = (tool, target)
            if key in seen:
                continue
            if len(commands) >= max_tasks:
                break
            seen.add(key)
            commands.append({
                "tool": tool, "target": target,
                "origin": "indexed_symbol" if evidence.get("symbol_kind") != "explicit_object"
                          else "user_explicit_object",
                "origin_source_file": evidence.get("source_file"),
                "origin_source_sha256": evidence.get("source_sha256"),
                "semantic_verified": False,
            })
            emitted = True
            # One best grounded target per obligation, while preserving
            # downstream budget for a different capability.
            break
        if not emitted:
            blocked.append({"tool": tool, "reason":
                            "budget_exhausted" if len(commands) >= max_tasks
                            else "procedure_identity_unresolved"
                            if tool in ("analyze_nav_procedure_conditions", "lookup_nav_procedure_metadata")
                            else "table_identity_unresolved"
                            if tool == "find_nav_table_references"
                            else "object_identity_unresolved"})
    return {"status": "planned" if commands else "unresolved",
            "tasks": commands, "blocked": blocked,
            "budget": max_tasks, "semantic_verified": False,
            "runtime_verified": False}


def summarize_dependency_results(bound: Mapping, outcomes: list[Mapping]) -> dict:
    """Record execution without confusing returned structures with proof."""
    output = []
    for task, outcome in zip(bound.get("tasks", []), outcomes):
        result = outcome.get("result")
        status = result.get("status", "unknown") if isinstance(result, Mapping) else "invalid"
        output.append({"tool": task["tool"], "target": task["target"],
                       "status": status, "result": result,
                       "source_identity": task.get("origin_source_sha256"),
                       "semantic_verified": False, "runtime_verified": False})
    return {
        "executed": output,
        "blocked": list(bound.get("blocked", [])),
        "incomplete_execution": len(outcomes) < len(bound.get("tasks", [])),
        "semantic_verified": False,
        "runtime_verified": False,
    }



def expand_indexed_procedure_frontier(parent_target: str, response: Mapping,
                                      *, max_procedures: int = 2) -> dict:
    """Resolve declared CALL nodes from an indexed result, never runtime paths.

    The source tool may contain unresolved or malformed nodes; those cannot
    be converted into procedure tool arguments. We do not infer CALL order.
    """
    if type(max_procedures) is not int or not 0 <= max_procedures <= 10:
        raise ValueError("invalid expansion budget")
    if max_procedures == 0:
        return {"status": "budget_exhausted", "procedures": [],
                "reason": "no_expansion_budget",
                "semantic_verified": False, "runtime_verified": False}
    if not isinstance(parent_target, str) or not _OBJECT.fullmatch(parent_target):
        return {"status": "unresolved", "procedures": [],
                "reason": "unverified_parent_identity"}
    payload = response.get("result", response) if isinstance(response, Mapping) else {}
    if not isinstance(payload, Mapping) or payload.get("status") not in ("answered", "success"):
        return {"status": "unresolved", "procedures": [],
                "reason": "call_result_not_available"}
    if payload.get("target") != parent_target:
        return {"status": "unresolved", "procedures": [],
                "reason": "target_mismatch"}
    evidence = payload.get("evidence")
    if not isinstance(evidence, list):
        return {"status": "unresolved", "procedures": [],
                "reason": "missing_call_evidence"}
    procedures, seen = [], set()
    # A CALL graph edge is a candidate, not proof that this procedure ran.
    for item in evidence:
        if not isinstance(item, Mapping) or item.get("kind") != "CALL":
            continue
        node = item.get("node")
        if not isinstance(node, str) or "." not in node:
            continue
        obj, proc = node.split(".", 1)
        if not _OBJECT.fullmatch(obj) or not re.fullmatch(r"[\w '\-]+", proc):
            continue
        if not proc.strip() or node in seen:
            continue
        seen.add(node)
        procedures.append({"target": node, "origin": "indexed_CALL_evidence",
                           "call_count": item.get("count"),
                           "execution_verified": False,
                           "branch_feasibility_verified": False})
        if len(procedures) >= max_procedures:
            break
    return {"status": "resolved_candidates" if procedures else "unresolved",
            "procedures": procedures,
            "semantic_verified": False, "runtime_verified": False}
