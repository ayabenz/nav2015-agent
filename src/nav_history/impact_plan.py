"""Conservative NAV source-change invalidation across two graph versions.

An edge is a static dependency, never proof that the caller executed. Missing
prior or current graph invalidates selective reuse rather than guessing.
"""
from __future__ import annotations

from collections import deque
from pathlib import Path
import sqlite3

def _read_reverse(path: Path) -> dict[str, set[str]]:
    if not path.is_file():
        raise FileNotFoundError(str(path))
    graph = {}
    with sqlite3.connect(f"file:{path.resolve()}?mode=ro", uri=True) as db:
        columns = {r[1] for r in db.execute("PRAGMA table_info(edges)")}
        if not {"src_object", "dst_object"}.issubset(columns):
            raise ValueError("Incompatible dependency graph schema")
        for source, target in db.execute(
            "SELECT src_object,dst_object FROM edges WHERE src_object IS NOT NULL AND dst_object IS NOT NULL"
        ):
            src = "".join(str(source).split()).casefold()
            dst = "".join(str(target).split()).casefold()
            graph.setdefault(dst, set()).add(src)
    return graph

def _closure(roots: set[str], graphs: list[dict[str, set[str]]]) -> dict[str, int]:
    seen = {r: 0 for r in roots}
    queue = deque(sorted(roots))
    while queue:
        target = queue.popleft()
        for graph in graphs:
            for parent in sorted(graph.get(target, ())):
                if parent not in seen:
                    seen[parent] = seen[target] + 1
                    queue.append(parent)
    return seen

def plan_change_impact(changes: list[dict], previous_graph: Path | None,
                       current_graph: Path | None) -> dict:
    changed = {
        "".join(str(item.get("object_key", "")).split()).casefold()
        for item in changes if item.get("kind") in {"added", "modified", "removed"}
    }
    changed.discard("")
    non_executable = {
        "".join(str(item["object_key"]).split()).casefold()
        for item in changes
        if item.get("kind") == "modified"
        and item.get("classification") == "non_executable_source_edit"
    }
    # A comment or whitespace-only edit still requires re-indexing its own
    # source and citations. It cannot change callers' executable semantics.
    # Never suppress propagation for an added/deleted/behavioral object.
    propagation_roots = changed - non_executable
    if not changed:
        return {"mode": "no_change", "changed_objects": [],
                "affected_objects": [], "runtime_verified": False,
                "requires_full_analysis": False}
    if previous_graph is None or current_graph is None:
        return {"mode": "full_invalidation", "reason": "versioned_graph_missing",
                "changed_objects": sorted(changed), "affected_objects": [],
                "requires_full_analysis": True, "runtime_verified": False}
    try:
        graphs = [_read_reverse(previous_graph), _read_reverse(current_graph)]
    except (ValueError, OSError, sqlite3.DatabaseError):
        return {"mode": "full_invalidation", "reason": "versioned_graph_unavailable_or_invalid",
                "changed_objects": sorted(changed), "affected_objects": [],
                "requires_full_analysis": True, "runtime_verified": False}
    distance = _closure(propagation_roots, graphs)
    distance.update({key: 0 for key in changed if key not in distance})
    return {"mode": "static_conservative_invalidation",
            "non_executable_source_edits": sorted(non_executable),
            "changed_objects": sorted(changed),
            "affected_objects": [{"object": key, "distance": distance[key]}
                                 for key in sorted(distance)],
            "graph_versions_required": 2, "requires_full_analysis": False,
            "runtime_verified": False,
            "effect_verified": False}
