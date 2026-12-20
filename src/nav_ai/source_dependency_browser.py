"""Compact, optional original-source dependency navigation selected by the model."""
from __future__ import annotations

from .source_explorer import _PATH
from .source_graph_walk import walk_original_source_graph


def navigate_source_dependencies(
    path: str, *, data_dir: str = "data", max_depth: int = 1,
    max_objects: int = 12, max_edges: int = 80,
    ranking_query: str | None = None,
) -> dict:
    """Return bounded links, never a forced answer or verified runtime CALL path."""
    if not isinstance(path, str) or not _PATH.fullmatch(path):
        return {"status": "invalid_source_path", "edges": []}
    if not (isinstance(max_depth, int) and 0 <= max_depth <= 3 and
            isinstance(max_objects, int) and 1 <= max_objects <= 30 and
            isinstance(max_edges, int) and 1 <= max_edges <= 150):
        return {"status": "invalid_budget", "edges": []}
    if ranking_query is not None and (not isinstance(ranking_query, str) or
                                       len(ranking_query) > 400):
        return {"status": "invalid_query", "edges": []}
    result = walk_original_source_graph(
        [path], data_dir=data_dir, max_depth=max_depth,
        max_objects=max_objects, max_edges=max_edges,
        ranking_query=ranking_query,
    )
    edges = [
        {key: edge.get(key) for key in (
            "source_path", "source_line", "caller_procedure", "citation",
            "target_path", "target_object", "method", "kind", "hop",
            "target_method_resolution", "target_method_citation",
            "source_member_sha256",
        ) if edge.get(key) is not None}
        for edge in result.get("edges", [])
    ]
    return {
        "status": result.get("status"),
        "seed_path": path,
        "edges": edges,
        "visited_objects": result.get("visited_objects", []),
        "truncated": result.get("truncated", False),
        "max_depth": max_depth,
        "max_objects": max_objects,
        "max_edges": max_edges,
        "runtime_verified": False,
        "cfg_branch_feasibility_verified": False,
        "source_provenance": result.get("source_provenance"),
    }
