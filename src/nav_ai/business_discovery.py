"""Source-index-first business process discovery, independent of candidate fingerprints."""
from __future__ import annotations

import sqlite3
from pathlib import Path

from .object_resolver import normalize

from .object_resolver import discover


def discover_business_process(company: str, query: str, data_dir: str = "data",
                              limit: int = 10, object_type: str | None = None) -> dict:
    """Discover source-backed entrypoints and their graph relationships.

    No source ZIP scan or mutable index is required. Rebuilding the existing
    search/depgraph artifacts invalidates results automatically.
    """
    limit = max(1, min(int(limit), 50))
    matches = discover(company, query, data_dir=data_dir, limit=50, object_type=object_type)
    if matches["status"] != "found":
        return {"status": matches["status"], "query": query, "candidates": [],
                "evidence_policy": "indexed_source_only"}
    path = Path(data_dir) / "depgraph" / company / "depgraph.db"
    graph_available = path.is_file()
    graph = sqlite3.connect(f"file:{path.resolve().as_posix()}?mode=ro", uri=True) if graph_available else None
    candidates = []
    try:
        for item in matches["candidates"]:
            node = item["identity"]
            obj = item["object_identity"]
            record = {
                **item,
                "source_evidence": {"file": item["source_file"], "line": item["line"]},
                "entrypoint": item["kind"] in {"procedure", "trigger"},
                "callers": [], "callees": [], "table_usage": [],
                "graph_status": "available" if graph else "missing",
            }
            if graph:
                for direction, key in (("dst", "callers"), ("src", "callees")):
                    other = "src" if direction == "dst" else "dst"
                    rows = graph.execute(
                        f"SELECT {other},kind,count FROM edges WHERE {direction}=? "
                        f"ORDER BY {other},kind LIMIT 25", (node,),
                    ).fetchall()
                    record[key] = [{"node": n, "kind": k, "count": count} for n, k, count in rows]
                rows = graph.execute(
                    "SELECT table_node,usage,count FROM table_usage "
                    "WHERE src=? OR src_object=? ORDER BY table_node,usage LIMIT 25",
                    (node, obj),
                ).fetchall()
                record["table_usage"] = [{"table": n, "operation": usage, "count": count}
                                         for n, usage, count in rows]
                record["entrypoint"] = record["entrypoint"] and not record["callers"]
            # Confidence reflects evidence quality, not execution probability.
            # A missing graph cannot justify high-confidence flow claims.
            score = int(item["score"])
            has_graph_evidence = bool(record["callers"] or record["callees"] or record["table_usage"])
            record["confidence"] = (
                "high" if score >= 90 and has_graph_evidence
                else "medium" if score >= 75 or has_graph_evidence
                else "low"
            )
            record["confidence_basis"] = {
                "name_score": score,
                "source_indexed": True,
                "graph_evidence": has_graph_evidence,
                "runtime_executed": False,
            }
            candidates.append(record)
    finally:
        if graph:
            graph.close()
    return {
        "status": "found", "query": query, "ambiguous": matches["ambiguous"],
        "candidates": candidates[:limit], "total_ranked": len(matches["candidates"]),
        "graph_status": "available" if graph_available else "missing",
        "evidence_policy": "indexed_source_only",
        "limitations": "Static references only; graph edges do not prove runtime execution.",
    }
