"""Bounded, source-verified historical CALL impact across indexed NAV snapshots.

The analysis engine discovers caller source via SQLite FTS, then re-resolves
receiver identity and formal arity through existing original-source C/AL
interprocedural analysis. Edges are possible static paths, not runtime facts.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3

from nav_ai.analysis.interprocedural import analyze_direct_call_bindings
from .mcp_readonly import _database, _error, _OBJECT_KEY, _SHA
from .query_history import get_original_object_source
from .procedure_diff import HEADER, TRIGGER

MAX_NODES = 16
_PROCEDURE = re.compile(r'^[A-Za-z_@][A-Za-z0-9_@.]*$')


def _procedure_name_at_line(source: str, line: int) -> str | None:
    headers = sorted(
        [(source.count("\n", 0, m.start()) + 1, m.group(1).strip('"'))
         for m in HEADER.finditer(source)] +
        [(source.count("\n", 0, m.start()) + 1, m.group(1))
         for m in TRIGGER.finditer(source)],
    )
    candidates = [name for start, name in headers if start <= line]
    return candidates[-1] if candidates else None


def _scan_callers(db: sqlite3.Connection, commit: str, object_key: str,
                  procedure: str, *, max_candidates: int) -> dict:
    try:
        callee = get_original_object_source(_database(), commit, object_key)
    except LookupError:
        return {"target_present": False, "edges": [], "partial": False,
                "scanned_candidates": 0, "diagnostics": []}
    # The SQLite source index is one SHA-distinct source version per FTS row.
    # Joining snapshot_objects first limits all evidence to this exact commit.
    expression = '"' + procedure.replace('"', '""') + '"'
    rows = db.execute(
        """SELECT o.object_key,o.source_sha256,v.source_data
             FROM history_source_fts f
             JOIN history_fts_sources m ON m.rowid=f.rowid
             JOIN snapshot_objects o ON o.source_sha256=m.source_sha256
             JOIN object_versions v ON v.source_sha256=o.source_sha256
            WHERE o.commit_sha=? AND history_source_fts MATCH ?
            ORDER BY o.object_key LIMIT ?""",
        (commit, expression, max_candidates + 1),
    ).fetchall()
    incomplete = len(rows) > max_candidates
    edges = []
    diagnostics = []
    for caller_key, caller_sha, original in rows[:max_candidates]:
        if hashlib.sha256(original).hexdigest() != caller_sha:
            raise ValueError("Historical caller source integrity mismatch")
        source = original.decode("utf-8", "surrogateescape")
        try:
            resolution = analyze_direct_call_bindings(
                source, callee["source"], procedure,
                caller_file=caller_key, callee_file=object_key,
            )
        except (ValueError, TypeError, RecursionError, KeyError) as exc:
            incomplete = True
            if len(diagnostics) < 8:
                diagnostics.append({"caller": caller_key,
                                    "reason": type(exc).__name__})
            continue
        for site in resolution.get("call_sites", []):
            if not site.get("argument_count_valid"):
                incomplete = True
                continue
            line = site.get("line", 0)
            if type(line) is not int or line < 1:
                incomplete = True
                continue
            scope = _procedure_name_at_line(source, line)
            lines = source.splitlines()
            evidence = lines[line - 1][:320] if line <= len(lines) else ""
            signature = [{
                "parameter": a.get("parameter"),
                "argument": a.get("argument"),
                "by_reference": a.get("by_reference"),
                "type_match": a.get("type_match"),
            } for a in site.get("arguments", [])]
            arguments_sha = hashlib.sha256(json.dumps(
                signature, sort_keys=True, separators=(",", ":"),
                default=str,
            ).encode("utf-8")).hexdigest()
            edges.append({
                "argument_bindings": signature,
                "argument_bindings_sha256": arguments_sha,
                "caller_object": caller_key,
                "caller_procedure": scope,
                "callee_object": object_key,
                "callee_procedure": procedure,
                "receiver": site.get("receiver"),
                "line": line,
                "statement_excerpt": evidence,
                "caller_source_sha256": caller_sha,
                "callee_source_sha256": callee["source_sha256"],
                "source_commit": commit,
                "resolution": "typed_static_receiver_or_same_object_procedure",
                "runtime_executed": False,
                "business_impact_verified": False,
            })
            if scope is None:
                incomplete = True
    return {
        "target_present": True, "edges": edges,
        "partial": incomplete,
        "scanned_candidates": min(len(rows), max_candidates),
        "diagnostics": diagnostics,
    }


def _walk_snapshot(db: sqlite3.Connection, commit: str,
                   object_key: str, procedure: str,
                   *, depth: int, max_candidates: int) -> dict:
    queue = [(object_key, procedure, 1)]
    visited = set()
    edges = []
    reasons = []
    incomplete = False
    scanned = 0
    while queue:
        if len(visited) == MAX_NODES:
            incomplete = True
            reasons.append("node_budget_exceeded")
            break
        target, proc, current_depth = queue.pop(0)
        if (target, proc.casefold()) in visited:
            continue
        visited.add((target, proc.casefold()))
        response = _scan_callers(db, commit, target, proc,
                                 max_candidates=max_candidates)
        scanned += response["scanned_candidates"]
        incomplete |= response["partial"]
        reasons.extend(response["diagnostics"][:8])
        for edge in response["edges"]:
            edges.append({**edge, "depth": current_depth})
            caller_proc = edge["caller_procedure"]
            if caller_proc and current_depth < depth:
                if (edge["caller_object"], caller_proc.casefold()) not in visited:
                    queue.append((edge["caller_object"], caller_proc,
                                  current_depth + 1))
    return {"edges": edges, "partial": incomplete,
            "visited_nodes": len(visited), "scanned_candidates": scanned,
            "diagnostics": reasons[:12]}


def trace_historical_call_impact(before_commit: str, after_commit: str,
                                 object_key: str, procedure_name: str,
                                 *, max_depth: int = 2,
                                 max_candidates: int = 40) -> dict:
    if (not isinstance(before_commit, str) or not _SHA.fullmatch(before_commit)
            or not isinstance(after_commit, str) or not _SHA.fullmatch(after_commit)
            or not isinstance(object_key, str) or not _OBJECT_KEY.fullmatch(object_key)
            or not isinstance(procedure_name, str) or not _PROCEDURE.fullmatch(procedure_name)
            or type(max_depth) is not int or not 1 <= max_depth <= 2
            or type(max_candidates) is not int or not 1 <= max_candidates <= 80):
        return _error("Two indexed full Git SHAs, canonical object, C/AL procedure and bounded budgets required",
                      "NAV_HISTORY_ARGUMENT")
    database = _database()
    if not database.is_file():
        return _error("Private NAV history database is not configured",
                      "NAV_HISTORY_UNAVAILABLE")
    try:
        with sqlite3.connect(f"file:{database.resolve()}?mode=ro", uri=True) as db:
            for commit in (before_commit, after_commit):
                if db.execute(
                    "SELECT 1 FROM snapshots WHERE commit_sha=?", (commit,)
                ).fetchone() is None:
                    return _error("Historical snapshot is not indexed",
                                  "NAV_HISTORY_SNAPSHOT_NOT_FOUND")
            before = _walk_snapshot(db, before_commit, object_key, procedure_name,
                                    depth=max_depth, max_candidates=max_candidates)
            after = _walk_snapshot(db, after_commit, object_key, procedure_name,
                                   depth=max_depth, max_candidates=max_candidates)

        def identity(edge):
            return (edge["caller_object"], (edge["caller_procedure"] or "").casefold(),
                    edge["callee_object"], edge["callee_procedure"].casefold(),
                    (edge["receiver"] or "").casefold(), edge["depth"])

        previous = {identity(edge) for edge in before["edges"]}
        current = {identity(edge) for edge in after["edges"]}
        before_groups, after_groups = {}, {}
        for edge in before["edges"]:
            before_groups.setdefault(identity(edge), []).append(edge)
        for edge in after["edges"]:
            after_groups.setdefault(identity(edge), []).append(edge)
        retained_changes = []
        duplicate_ambiguity = False
        for key in sorted(previous & current):
            old_edges, new_edges = before_groups[key], after_groups[key]
            if len(old_edges) != 1 or len(new_edges) != 1:
                # A static identity may denote several lexical sites.
                # Never pair arbitrary same-procedure calls as certain.
                duplicate_ambiguity = True
                continue
            old, new = old_edges[0], new_edges[0]
            different_args = (old["argument_bindings_sha256"]
                              != new["argument_bindings_sha256"])
            source_changed = (old["caller_source_sha256"]
                              != new["caller_source_sha256"])
            callee_changed = (old["callee_source_sha256"]
                              != new["callee_source_sha256"])
            if different_args or source_changed or callee_changed:
                retained_changes.append({
                    "caller_object": old["caller_object"],
                    "caller_procedure": old["caller_procedure"],
                    "callee_object": old["callee_object"],
                    "callee_procedure": old["callee_procedure"],
                    "before": old, "after": new,
                    "argument_binding_changed": different_args,
                    "caller_source_changed": source_changed,
                    "callee_source_changed": callee_changed,
                    "guard_changed_verified": False,
                    "runtime_effect_verified": False,
                    "interpretation": "retained_static_call_with_changed_source_or_arguments",
                })
        return {
            "status": "success",
            "object_key": object_key, "procedure": procedure_name,
            "before": before, "after": after,
            "added_call_paths": [edge for edge in after["edges"]
                                 if identity(edge) not in previous],
            "removed_call_paths": [edge for edge in before["edges"]
                                   if identity(edge) not in current],
            "retained_callsite_changes": retained_changes,
            "partial": before["partial"] or after["partial"] or duplicate_ambiguity,
            "ambiguous_duplicate_callsite_identity": duplicate_ambiguity,
            "analysis": "historical_source_verified_bounded_reverse_call_graph",
            "runtime_executed": False, "dependency_effect_verified": False,
            "deployment_verified": False,
            "limitations": [
                "Only typed receiver or same-object direct CALLs with valid arity qualify as source-resolved edges.",
                "Dynamic dispatch, reflection, WITH-scoped unqualified cross-object calls and truncated candidates may remain unknown.",
                "Edges represent possible static paths, never proof of runtime execution or changed business outcome.",
            ],
        }
    except (sqlite3.DatabaseError, OSError, ValueError) as exc:
        return _error(type(exc).__name__, "NAV_HISTORY_INTEGRITY_ERROR")
