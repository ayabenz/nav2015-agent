"""Generic bounded original-source dynamic-dispatch coverage probe.

This is an integration *diagnostic*, not business answer evaluation. It keeps
the strict source-backed evidence contract while expanding discovery across
paginated retrieval and genuine alternative C/AL dispatch syntax. No NAV object
IDs, expected answers, or company-specific routing are embedded here.
"""
from __future__ import annotations

from collections import Counter
import re
from typing import Callable, Any

_OBJECT = re.compile(r"^(?:Table|Codeunit|Report|Page|XMLport|Query) \d+$", re.I)
_SYNTAX = (
    ("CODEUNIT.RUN", "REPORT.EXECUTE"),
    ("CODEUNIT.RUN", "REPORT.RUN", "PAGE.RUN", "RUNMODAL"),
)


def probe_dynamic_dispatch(
    query: Callable[[str, dict], dict], company: str, *,
    page_size: int = 12, max_pages: int = 3,
    max_distinct_objects: int = 24,
) -> dict[str, Any]:
    """Seek source-attested dispatch with Record-field provenance if available.

    Never equate a retrieval hit with an actual RUN candidate. The result
    separates dispatch existence from optional Record-field origin coverage,
    so a missing sub-capability cannot be misdiagnosed as no dispatch at all.
    """
    if not (1 <= page_size <= 32 and 1 <= max_pages <= 6 and
            1 <= max_distinct_objects <= 72):
        raise ValueError("Invalid bounded dispatch probe budgets")
    visited = set()
    counts = Counter()
    best = None
    with_origin = None
    exhausted = False
    for term_group in _SYNTAX:
        for page in range(max_pages):
            evidence = query("retrieve_nav_source_body_evidence", {
                "company": company,
                "query": " ".join(term_group) + " indirect native dispatch",
                "search_terms": list(term_group),
                "limit": page_size,
                "candidate_offset": page * page_size,
                "max_objects": max_distinct_objects,
            })
            hits = evidence.get("matches") or []
            counts["retrieval_requests"] += 1
            counts["retrieval_hits"] += len(hits)
            for hit in hits:
                target = str(hit.get("identity") or "").split(".", 1)[0]
                if not _OBJECT.fullmatch(target):
                    counts["invalid_identity"] += 1
                    continue
                target = re.sub(r"\s+", " ", target).strip()
                if target in visited:
                    counts["duplicate_object"] += 1
                    continue
                if len(visited) >= max_distinct_objects:
                    exhausted = True
                    break
                visited.add(target)
                counts["trace_requests"] += 1
                try:
                    traced = query("trace_nav_recursive_call_graph", {
                        "company": company, "target": target,
                        "max_depth": 1, "max_nodes": 32, "max_chars": 32000,
                        "timeout_seconds": 45, "include_dynamic_calls": True,
                        "reuse_checkpoint": True,
                    })
                except (ValueError, OSError, TimeoutError, RuntimeError):
                    # A read-only tool failure on one source candidate must
                    # not suppress independent alternatives. The failure
                    # still counts against completeness and acceptance.
                    counts["trace_tool_error"] += 1
                    continue
                if traced.get("status") != "success":
                    counts["trace_unavailable"] += 1
                    continue
                dispatch = (traced.get("result") or {}).get(
                    "source_bound_dynamic_dispatch") or {}
                if not dispatch or dispatch.get("candidate_count", 0) < 1:
                    counts["no_dispatch_in_scanned_source"] += 1
                    continue
                # These invariants MUST NOT be weakened by recovery.
                if (dispatch.get("analysis") !=
                        "bounded_original_source_dynamic_dispatch_candidates"
                        or dispatch.get("runtime_evaluated") is not False
                        or dispatch.get("indirect_calls_executed_verified") is not False):
                    raise AssertionError("Dynamic dispatch proof boundary violated")
                candidates = dispatch.get("candidates") or []
                if not candidates:
                    counts["candidate_details_omitted"] += 1
                    continue
                if not all(row.get("source_file") and row.get("source_sha256")
                           and row.get("candidate_executed") is False
                           and row.get("target_invocation_verified") is False
                           for row in candidates):
                    raise AssertionError("Dispatch candidate lacks source or runtime caveat")
                summary = {
                    "object": target,
                    "source_bound_candidates": dispatch["candidate_count"],
                    "record_field_origins_attested": 0,
                    "unresolved_candidates": len(dispatch.get("unresolved", [])),
                    "coverage_gaps": dispatch.get("coverage_gaps", []),
                }
                if best is None:
                    best = summary
                record_origins = [
                    x["runtime_record_field_origin"] for x in candidates
                    if isinstance(x.get("runtime_record_field_origin"), dict)
                ]
                if not record_origins:
                    counts["no_record_field_origin"] += 1
                    continue
                if not all(x.get("source_file") and x.get("source_sha256")
                           and isinstance(x.get("field_id"), int)
                           and x.get("runtime_value_known") is False
                           and x.get("runtime_dispatch_verified") is False
                           for x in record_origins):
                    raise AssertionError("Record ID origin not source-attested")
                with_origin = {**summary,
                               "record_field_origins_attested": len(record_origins)}
                break
            if with_origin is not None or exhausted:
                break
            if len(hits) < page_size:
                break
        if with_origin is not None or exhausted:
            break
    return {
        "status": ("source_bound_record_origin_found" if with_origin else
                   "source_bound_dispatch_only" if best else
                   "no_attested_dispatch_in_bounded_search"),
        "selected_dispatch": with_origin,
        "other_attested_dispatch": best,
        "counts": dict(counts),
        "distinct_objects_inspected": len(visited),
        "budget_exhausted": exhausted,
        "search_is_exhaustive": False,
        "unresolved_tool_errors": counts.get("trace_tool_error", 0),
        "complete_tool_coverage_verified": False,
        "runtime_verified": False,
        "business_answer_verified": False,
    }
