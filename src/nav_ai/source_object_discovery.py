"""Compact source-grounded object candidates for model-directed NAV exploration."""
from __future__ import annotations

from .universal_retrieval import retrieve_universal_evidence
from .source_header_catalog import find_source_header_objects


def discover_source_objects(
    query: str, *, data_dir: str = "data", limit: int = 12,
    search_variants: list[str] | None = None,
    object_type: str | None = None,
) -> dict:
    """Return candidate identities, not prewritten answers or required traversal."""
    if not isinstance(limit, int) or not 1 <= limit <= 30:
        return {"status": "invalid_limit", "objects": []}
    if object_type is not None and object_type.casefold() not in (
        "table", "page", "codeunit", "report", "query", "xmlport",
        "form", "dataport", "menusuite",
    ):
        return {"status": "invalid_object_type", "objects": []}
    result = retrieve_universal_evidence(
        query, data_dir=data_dir, limit=min(50, max(limit * 3, 12)),
        max_hops=2, max_candidates=200, search_variants=search_variants,
        include_bpr=False,
    )
    headers = find_source_header_objects(
        query, data_dir=data_dir, limit=limit, object_type=object_type,
        search_variants=search_variants,
    )
    candidates = {candidate["path"]: candidate for candidate in headers}
    for record in result.get("evidence", []):
        if record.get("verified") is not True:
            continue
        path = record.get("path")
        if not isinstance(path, str) or not path:
            continue
        if object_type is not None and not path.casefold().startswith(object_type.casefold() + "/"):
            continue
        found = candidates.get(path)
        rank = record.get("relevance", 0)
        if not isinstance(rank, (int, float)):
            rank = 0
        evidence = {
            "line": record.get("line"),
            "procedure": record.get("procedure") or None,
            "source_citation": record.get("source_citation"),
            "statement_preview": str(record.get("statement", ""))[:200],
            "relevance": rank,
        }
        if found is None:
            candidates[path] = {
                "path": path,
                "source_member_sha256": record.get("source_sha256"),
                "score": rank,
                "evidence": [evidence],
            }
        else:
            found["score"] = max(found["score"], rank)
            if len(found["evidence"]) < 3:
                found["evidence"].append(evidence)
    ordered = sorted(candidates.values(), key=lambda obj: (-obj["score"], obj["path"]))
    return {
        "status": ("success" if ordered else result.get("status", "unavailable")),
        "objects": ordered[:limit],
        "object_count": min(len(ordered), limit),
        "source_archive_sha256": result.get("source_sha256"),
        "source_first": True,
        "source_header_discovery": bool(headers),
        "bpr_dependency": False,
        "runtime_verified": False,
        "exhaustive": False,
        "suggested_next_tools": ["explore_nav_source", "find_callees", "find_callers"],
        "retrieval_status": result.get("status"),
        "retrieval_limitations": (result.get("limitations") or [])[:3],
    }
