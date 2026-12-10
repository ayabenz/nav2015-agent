"""Artifact-first, fail-closed evidence retrieval for Datascrip process questions.

A verified reconstruction is a static report, not proof of runtime or C/AL lines.
Fallbacks are recommendations, never automatic tracing.
"""
from __future__ import annotations

from .reconstruction_search import search_reconstructions, search_reconstruction_sections


def retrieve_business_evidence(
    query: str,
    results_dir: str = "reports/datascrip/business_process",
    limit: int = 3,
    max_chars: int = 2400,
    expected_source_sha: str | None = None,
    expected_source_zip_sha256: str | None = None,
    expected_analysis_fingerprint: str | None = None,
) -> dict:
    """Return compatible evidence or a deterministic next step without tracing."""
    if not isinstance(query, str) or not query.strip() or len(query) > 1000:
        return {"status": "invalid_query"}
    if type(limit) is not int or not 1 <= limit <= 8:
        return {"status": "invalid_limit"}
    if type(max_chars) is not int or not 1000 <= max_chars <= 10000:
        return {"status": "invalid_limit"}
    for value, size in ((expected_source_sha, 40),
                        (expected_source_zip_sha256, 64),
                        (expected_analysis_fingerprint, 64)):
        if value is not None and (not isinstance(value, str) or len(value) != size
                                  or any(c not in "0123456789abcdefABCDEF" for c in value)):
            return {"status": "invalid_source_identity"}

    discovery = search_reconstructions(query, results_dir, limit=limit)
    if discovery["status"] != "success":
        return discovery
    evidence = []
    diagnostics = []
    for item in discovery["results"]:
        artifact_id = item["artifact_id"]
        if item["status"] != "success":
            diagnostics.append({"artifact_id": artifact_id, "status": item["status"],
                                "reason": item.get("reason", "artifact_not_verified"),
                                "next_step": "inspect_source_or_targeted_trace"})
            continue
        from .reconstruction_registry import get_reconstruction_artifact
        verified = get_reconstruction_artifact(artifact_id, results_dir, 1000)
        if verified["status"] != "success":
            diagnostics.append({"artifact_id": artifact_id, "status": verified["status"],
                                "reason": verified.get("reason", "artifact_not_verified"),
                                "next_step": "inspect_source_or_targeted_trace"})
            continue
        mismatches = [
            name for name, expected in (
                ("source_sha", expected_source_sha),
                ("source_zip_sha256", expected_source_zip_sha256),
                ("analysis_fingerprint", expected_analysis_fingerprint),
            ) if expected is not None and verified[name].lower() != expected.lower()
        ]
        if mismatches:
            diagnostics.append({"artifact_id": artifact_id, "status": "artifact_stale",
                                "reason": "identity_mismatch", "mismatched_fields": mismatches,
                                "next_step": "revalidate_source_and_analysis"})
            continue
        sections = search_reconstruction_sections(query, artifact_id, results_dir,
                                                  limit=limit, max_chars=max_chars)
        if sections["status"] != "success":
            diagnostics.append({"artifact_id": artifact_id, "status": sections["status"],
                                "reason": sections.get("reason", "section_index_unavailable"),
                                "next_step": "inspect_source_or_targeted_trace"})
            continue
        if sections.get("artifact_sha256") != verified["artifact_sha256"]:
            diagnostics.append({"artifact_id": artifact_id, "status": "artifact_invalid",
                                "reason": "section_digest_mismatch",
                                "next_step": "revalidate_source_and_analysis"})
            continue
        # Do not mix evidence from reports produced against different source/analysis identities.
        evidence.append({"artifact_id": artifact_id, "process": item["process"],
                         "artifact_sha256": verified["artifact_sha256"],
                         "source_sha": verified["source_sha"],
                         "source_zip_sha256": verified["source_zip_sha256"],
                         "analysis_fingerprint": verified["analysis_fingerprint"],
                         "process_fingerprint": verified["process_fingerprint"],
                         "freshness": verified["freshness"],
                         "coverage_status": verified["coverage_status"],
                         "runtime_verified": False,
                         "evidence_class": "verified_artifact_integrity_not_source_line",
                         "confidence": "verified_report_inferred_business_flow",
                         "coverage_complete": False,
                         "sections": sections["results"],
                         "unresolved": ["C/AL source-line proof", "runtime execution",
                                        "complete control-flow coverage"]})
    if len(evidence) > 1:
        identities = {(x["source_sha"], x["source_zip_sha256"],
                       x["analysis_fingerprint"]) for x in evidence}
        if len(identities) != 1:
            diagnostics.extend({"artifact_id": x["artifact_id"],
                                "status": "artifact_conflict",
                                "reason": "incompatible_provenance",
                                "next_step": "revalidate_source_and_analysis"} for x in evidence)
            evidence = []
    status = "success" if evidence else "unresolved"
    fallback_priority = ["compatible_analysis_artifacts", "source_object_inspection",
                         "bounded_targeted_trace"]
    return {"status": status, "query": query, "evidence": evidence,
            "diagnostics": diagnostics, "ambiguous": discovery["ambiguous"],
            "related_paths": discovery["related_paths"],
            "trace_executed": False,
            "trace_required": not bool(evidence),
            "fallback_priority": fallback_priority if not evidence else [],
            "fallback_executed": False,
            "next_step": ("read_verified_report_then_inspect_source_gaps" if evidence
                          else "discover_business_process_then_inspect_source_before_targeted_trace"),
            "evidence_policy": "static_reconstruction_not_runtime_proof"}
