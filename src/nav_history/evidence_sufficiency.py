"""Conservative sufficiency assessment for NAV history evidence, not answer scoring.

A source hit verifies that a byte-identical version exists; it does not verify
the relevance of that source to a business question. A comparison can justify
only the static change claims it explicitly attests.
"""
from __future__ import annotations


def assess_historical_evidence(
    search_result: dict, comparison: dict | None = None,
) -> dict:
    """Separate original-source provenance, lexical discovery, and causality."""
    if not isinstance(search_result, dict):
        raise ValueError("search_result must be a mapping")
    if comparison is not None and not isinstance(comparison, dict):
        raise ValueError("comparison must be a mapping")
    if search_result.get("status") == "error":
        return {
            "status": "UNKNOWN", "sufficient_for_source_discovery": False,
            "sufficient_for_static_change": False,
            "sufficient_for_business_outcome": False,
            "recovery_needed": True, "reasons": ["retrieval_error"],
        }
    hits = search_result.get("source_hits", [])
    if not isinstance(hits, list):
        raise ValueError("source_hits must be a list")
    reasons = []
    provenance_verified = bool(hits) and all(
        hit.get("source_sha256_verified") is True
        and isinstance(hit.get("source_sha256"), str)
        and len(hit["source_sha256"]) == 64
        and hit.get("snapshot_commits")
        for hit in hits
    )
    if not hits:
        reasons.append("no_source_candidates_found")
    if hits and not provenance_verified:
        reasons.append("source_provenance_or_snapshot_missing")
    if search_result.get("truncated") or search_result.get("source_hits_truncated"):
        reasons.append("candidate_page_truncated")
    discovery = search_result.get("source_discovery", {})
    if not isinstance(discovery, dict):
        discovery = {}
    if discovery.get("candidate_scope") == "no_searchable_terms":
        reasons.append("question_has_no_lexically_discoverable_terms")
    if hits and not all(hit.get("query_term_coverage", 0.0) >= 1.0 for hit in hits):
        reasons.append("partial_lexical_term_coverage")
    reasons.append("lexical_relevance_is_not_semantic_answer_proof")

    static_verified = False
    contradictory = False
    if comparison is not None:
        if comparison.get("status") != "success":
            reasons.append("source_comparison_unavailable")
        else:
            old = comparison.get("before", {})
            new = comparison.get("after", {})
            if (old.get("present") and new.get("present")
                    and old.get("source_sha256") == new.get("source_sha256")
                    and comparison.get("change_kind") != "unchanged"):
                contradictory = True
                reasons.append("comparison_contradicts_identical_source_sha")
            semantic = comparison.get("semantic_change_evidence", {})
            static_verified = bool(
                comparison.get("evidence_class") == "source_verified_static_comparison"
                and isinstance(semantic, dict)
                and semantic.get("verified_scope") == "original_source_static_evidence"
                and not semantic.get("partial")
                and not contradictory
            )
            if not static_verified:
                reasons.append("static_change_evidence_partial_or_unverified")
            if comparison.get("historical_cfg_paths", {}).get("partial"):
                reasons.append("cfg_branch_analysis_partial")
            if comparison.get("historical_dataflow", {}).get("partial"):
                reasons.append("symbolic_lineage_partial")
    return {
        "status": ("CONTRADICTED" if contradictory else
                   "VERIFIED_STATIC_SOURCE_ONLY" if static_verified else
                   "POSSIBLE_RELEVANCE" if provenance_verified else "UNKNOWN"),
        "sufficient_for_source_discovery": provenance_verified,
        "sufficient_for_static_change": static_verified,
        "sufficient_for_business_outcome": False,
        "recovery_needed": not provenance_verified or bool(
            search_result.get("truncated") or
            comparison is not None and not static_verified),
        "reasons": sorted(set(reasons)),
        "allowed_answer_scope": (
            "cite_only_original_source_static_deltas" if static_verified
            else "identify_candidates_and_request_more_evidence"
        ),
        "unsupported_claim_categories": [
            "confirmed_runtime_execution", "active_production_deployment",
            "proven_transaction_or_database_business_effect",
            "dynamic_dispatch_resolved_without_type_evidence",
        ],
    }
