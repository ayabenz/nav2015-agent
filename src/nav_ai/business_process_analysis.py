"""Bounded, read-only NAV business process flow analysis from indexed evidence.

Edges and table operations are static references, never runtime observations.
"""
from __future__ import annotations

from collections import deque
import re
from pathlib import Path
import sqlite3

from .business_discovery import discover_business_process
from .object_resolver import discover


def analyze_business_process(company: str, query: str, data_dir: str = "data",
                             max_depth: int = 3, max_nodes: int = 100,
                             limit: int = 5) -> dict:
    """Resolve business intent and traverse only indexed CALL edges, with bounds."""
    if isinstance(max_depth, bool) or not isinstance(max_depth, int) or not 0 <= max_depth <= 10:
        raise ValueError("max_depth must be an integer between 0 and 10")
    if isinstance(max_nodes, bool) or not isinstance(max_nodes, int) or not 1 <= max_nodes <= 1000:
        raise ValueError("max_nodes must be an integer between 1 and 1000")
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 20:
        raise ValueError("limit must be an integer between 1 and 20")
    discovery = discover_business_process(company, query, data_dir, limit=limit)
    result = {
        "status": discovery["status"], "query": query,
        "evidence_policy": "indexed_source_only",
        "runtime_executed": False,
        "limitations": "Static indexed CALL references only; not proof of runtime order, execution or mutation.",
        "processes": [],
    }
    if discovery["status"] != "found":
        return result
    candidates = discovery["candidates"]
    explicit = re.search(r"(?i)\b(codeunit|page|table|report|xmlport|query)\s*[-#:]?\s*(\d{1,8})\b", query)
    if explicit:
        target = f"{explicit.group(1).casefold()} {int(explicit.group(2))}"
        candidates = [item for item in candidates
                      if str(item.get("object_identity", "")).casefold() == target]
        if not candidates:
            canonical = f"{explicit.group(1).capitalize()} {int(explicit.group(2))}"
            resolved = discover(company, canonical, data_dir=data_dir, limit=5, kind="object")
            candidates = [
                {**item, "source_evidence": {"file": item["source_file"], "line": item["line"]}}
                for item in resolved.get("candidates", [])
                if str(item.get("object_identity", "")).casefold() == target
                and item.get("source_file") and item.get("line") is not None
            ]
            if candidates:
                result["resolution"] = "canonical_source_index_fallback"
        if not candidates:
            result["status"] = "insufficient_evidence"
            result["reason"] = "explicit_object_not_in_discovery_candidates"
            result["requested_object"] = target
            return result
    return analyze_indexed_roots(company, candidates, data_dir,
                                 max_depth=max_depth, max_nodes=max_nodes, result=result)


def analyze_indexed_roots(company, candidates, data_dir, *, max_depth=2, max_nodes=40, result=None):
    """Read bounded indexed reachability from explicit, already resolved roots."""
    if result is None:
        result = {"status": "found", "processes": [], "runtime_executed": False,
                  "evidence_policy": "indexed_static_reachability"}
    graph_path = Path(data_dir) / "depgraph" / company / "depgraph.db"
    if not graph_path.is_file():
        result["status"] = "partial"
        result["reason"] = "dependency_graph_missing"
        result["processes"] = [{"root": x["identity"], "source_evidence": x["source_evidence"],
                                "steps": [], "table_usage": [], "truncated": False}
                               for x in candidates]
        return result

    with sqlite3.connect(f"file:{graph_path.resolve().as_posix()}?mode=ro", uri=True) as graph:
        for candidate in candidates:
            root = candidate["identity"]
            queue = deque([(root, 0)])
            visited = set()
            steps = []
            tables = {}
            truncated = False
            while queue:
                node, depth = queue.popleft()
                if node in visited:
                    continue
                if len(visited) >= max_nodes:
                    truncated = True
                    break
                visited.add(node)
                steps.append({"node": node, "depth": depth})
                obj = node.split(".", 1)[0]
                rows = graph.execute(
                    "SELECT table_node,usage,SUM(count) FROM table_usage "
                    "WHERE src=? OR (src_object=? AND src=?) "
                    "GROUP BY table_node,usage ORDER BY table_node,usage",
                    (node, obj, node),
                ).fetchall()
                for table, operation, count in rows:
                    key = (table, operation)
                    tables[key] = tables.get(key, 0) + count
                if depth >= max_depth:
                    if graph.execute("SELECT 1 FROM edges WHERE src=? AND kind='CALL' LIMIT 1", (node,)).fetchone():
                        truncated = True
                    continue
                for (dest,) in graph.execute(
                    "SELECT DISTINCT dst FROM edges WHERE src=? AND kind='CALL' ORDER BY dst",
                    (node,),
                ):
                    if dest not in visited:
                        queue.append((dest, depth + 1))
            result["processes"].append({
                "root": root, "source_evidence": candidate["source_evidence"],
                "steps": steps,
                "table_usage": [{"table": t, "operation": op, "count": count}
                                for (t, op), count in sorted(tables.items())],
                "visited_count": len(visited), "truncated": truncated,
            })
    return result


def resolve_indexed_procedure_roots(company, data_dir, objects, procedures, limit=3):
    """Resolve explicit object/procedure pairs against the actual procedure index."""
    path = Path(data_dir) / "depgraph" / company / "depgraph.db"
    if not path.is_file() or not objects or not procedures:
        return []
    roots = []
    with sqlite3.connect(f"file:{path.resolve().as_posix()}?mode=ro", uri=True) as graph:
        for obj in objects:
            for procedure in procedures:
                node = f"{obj}.{procedure}"
                rows = graph.execute(
                    "SELECT node FROM procedures WHERE node = ? COLLATE NOCASE AND object_node = ? COLLATE NOCASE LIMIT 2",
                    (node, obj)).fetchall()
                if len(rows) == 1 and rows[0][0] not in roots:
                    roots.append(rows[0][0])
                if len(roots) >= limit:
                    return roots
    return roots
