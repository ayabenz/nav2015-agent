"""One-roundtrip, model-directed source evidence brief for unseen NAV questions.

This is a compact projection of independently source-verified retrieval, not a
business answer engine. The model decides if further inspection is necessary.
Never hardcodes process names, object IDs, field values, or business outcomes.
"""
from __future__ import annotations

import re
from .universal_retrieval import retrieve_universal_evidence
from .source_fact_extractor import classify_line


def inspect_nav_question(query: str, *, data_dir: str = "data",
                         limit: int = 4, evidence_per_procedure: int = 12,
                         search_variants: list[str] | None = None,
                         offset: int = 0,
                         expected_source_sha256: str | None = None) -> dict:
    """Return verified procedure contexts, not all orchestration/graph payloads.

    Offset provides stateless paging over a stable source generation. The model
    can carry forward source identity/path/line without re-reading entire objects.
    """
    if (not isinstance(query, str) or not query.strip() or len(query) > 2000 or
        type(limit) is not int or not 1 <= limit <= 12 or
        type(offset) is not int or not 0 <= offset <= 200 or
        type(evidence_per_procedure) is not int or
        not 1 <= evidence_per_procedure <= 24):
        return {"status": "invalid_request", "procedures": []}
    if expected_source_sha256 is not None and not re.fullmatch(
        r"[0-9a-f]{64}", expected_source_sha256
    ):
        return {"status": "invalid_sha256", "procedures": []}
    raw = retrieve_universal_evidence(
        query, data_dir=data_dir, limit=50, max_candidates=300,
        max_hops=2, search_variants=search_variants, include_bpr=False,
    )
    if raw.get("status") != "success":
        return {
            "status": raw.get("status", "unavailable"), "procedures": [],
            "limitations": raw.get("limitations", []),
        }
    sha = raw.get("source_sha256")
    if expected_source_sha256 is not None and sha != expected_source_sha256:
        return {"status": "stale_source_generation",
                "expected_source_sha256": expected_source_sha256,
                "actual_source_sha256": sha, "procedures": []}
    groups = {}
    for item in raw.get("evidence", []):
        if item.get("verified") is not True:
            continue
        path = item.get("path")
        procedure = item.get("procedure") or ""
        if not path or not item.get("source_sha256"):
            continue
        key = (path, procedure)
        group = groups.setdefault(key, {
            "path": path, "procedure": procedure,
            "source_member_sha256": item["source_sha256"],
            "score": item.get("relevance", 0),
            "source_citations": [],
            "source_statements": [],
            "source_context_truncated": False,
        })
        group["score"] = max(group["score"], item.get("relevance", 0))
        group["source_context_truncated"] |= item.get("procedure_context_complete") is False
        group["source_citations"].append(item.get("source_citation"))
        seen = {line["line"] for line in group["source_statements"]}
        for entry in item.get("context", []):
            if entry["line"] in seen:
                continue
            fact = classify_line(entry["statement"])
            if fact is None and not re.search(r"\b(?:LOCAL\s+)?PROCEDURE\b",
                                               entry["statement"], re.I):
                continue
            group["source_statements"].append({
                "line": entry["line"], "text": entry["statement"][:500],
                "kind": fact["kind"] if fact else "declaration",
                "citation": f"datascrip.zip!/{path}:{entry['line']}",
            })
            seen.add(entry["line"])
    ranked = sorted(groups.values(), key=lambda item: (
        -item["score"], item["path"], item["procedure"]))
    page = ranked[offset:offset + limit]
    for item in page:
        # Preserve causal witness diversity under tight budgets rather than
        # selecting only the earliest source lines. Each witness still carries
        # its original absolute line and source citation.
        priority = {"filter": 0, "range": 1, "exit": 2, "branch": 3,
                    "error": 4, "validation": 5, "declaration": 6}
        ordered = sorted(item["source_statements"], key=lambda row:
                         (priority.get(row["kind"], 7), row["line"]))
        item["source_context_truncated"] |= len(ordered) > evidence_per_procedure
        item["source_statements"] = sorted(
            ordered[:evidence_per_procedure], key=lambda row: row["line"])
        item["source_citations"] = list(dict.fromkeys(item["source_citations"]))[:3]
        item["next_tool"] = "explore_nav_source"
    return {
        "status": "success", "query": query,
        "source_archive_sha256": sha, "procedures": page,
        "returned": len(page), "total_ranked": len(ranked),
        "next_offset": offset + len(page) if offset + len(page) < len(ranked) else None,
        "evidence_policy": "Source statements are verified; execution and semantic correctness are not.",
        "runtime_verified": False, "complete_answer_ready": False,
        "suggested_followup": ("Continue with next_offset and expected_source_sha256 "
                               "or inspect a selected path with explore_nav_source."),
    }
