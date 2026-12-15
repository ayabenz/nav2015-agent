"""Read-only access to persisted business-process Candidate Results."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

DEFAULT_RESULTS_DIR = Path("reports/datascrip/business_process")
MAX_REPORT_BYTES = 1_000_000
MAX_PAGE_SIZE = 1000
MAX_FILTER_VALUE_LENGTH = 128
_COMPLETED_STATUSES = {"completed", "completed_with_gaps"}


class CandidateResultError(ValueError):
    """Invalid or unavailable persisted Candidate Result."""


def _load_manifest(results_dir: Path) -> tuple[Path, dict[str, Any]]:
    root = results_dir.expanduser().resolve()
    manifest_path = root / "candidate_manifest.json"
    if not manifest_path.is_file():
        raise CandidateResultError(f"Candidate manifest not found: {manifest_path}")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CandidateResultError(f"Cannot read candidate manifest: {exc}") from exc
    if not isinstance(manifest, dict) or not isinstance(manifest.get("candidates"), dict):
        raise CandidateResultError("Candidate manifest has an invalid structure.")

    records = manifest["candidates"]
    counters = (
        manifest.get("total_candidate_count"),
        manifest.get("completed_candidate_count"),
        manifest.get("remaining_candidate_count"),
    )
    if any(not isinstance(value, int) or isinstance(value, bool) or value < 0 for value in counters):
        raise CandidateResultError("Candidate manifest has invalid coverage counters.")
    total, completed, remaining = counters
    if total < len(records) or completed + remaining != total or completed > len(records):
        raise CandidateResultError("Candidate manifest coverage counters are inconsistent.")

    global_fp = manifest.get("global_analysis_fingerprint")
    analysis_fp = manifest.get("analysis_fingerprint")
    source_sha = manifest.get("source_sha")
    completed_records = 0
    for candidate_id, record in records.items():
        if not isinstance(candidate_id, str) or not candidate_id.strip() or not isinstance(record, dict):
            raise CandidateResultError("Candidate manifest contains an invalid candidate record.")
        if record.get("candidate_id", candidate_id) != candidate_id:
            raise CandidateResultError(f"Candidate identity mismatch in manifest: {candidate_id}")
        if global_fp and record.get("global_analysis_fingerprint") != global_fp:
            raise CandidateResultError(f"Global Analysis fingerprint mismatch: {candidate_id}")
        if analysis_fp and record.get("analysis_fingerprint") != analysis_fp:
            raise CandidateResultError(f"Analysis fingerprint mismatch: {candidate_id}")
        if source_sha and record.get("source_sha") not in (None, source_sha):
            raise CandidateResultError(f"Source revision mismatch: {candidate_id}")
        if record.get("status") in _COMPLETED_STATUSES:
            completed_records += 1
    if completed_records != completed:
        raise CandidateResultError(
            f"Candidate manifest completed count mismatch: counter={completed}, records={completed_records}"
        )
    return root, manifest


def _report_path(root: Path, report: Any) -> Path | None:
    if not isinstance(report, str) or not report.strip():
        return None
    relative = Path(report)
    if relative.is_absolute() or ".." in relative.parts:
        return None
    resolved = (root / relative).resolve()
    try:
        resolved.relative_to(root)
    except ValueError:
        return None
    return resolved if resolved.is_file() else None


def _matches(record: dict[str, Any], key: str, expected: str | None) -> bool:
    if expected is None:
        return True
    return str(record.get(key) or "not_specified").casefold() == expected.casefold()


def list_candidate_results(
    results_dir: str | Path = DEFAULT_RESULTS_DIR,
    *,
    limit: int = MAX_PAGE_SIZE,
    offset: int = 0,
    candidate_type: str | None = None,
    status: str | None = None,
    analysis_kind: str | None = None,
    evidence_class: str | None = None,
    domain: str | None = None,
) -> dict[str, Any]:
    """Return validated manifest metadata and a filtered page without reading reports."""
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= MAX_PAGE_SIZE:
        raise CandidateResultError(f"limit must be between 1 and {MAX_PAGE_SIZE}.")
    if not isinstance(offset, int) or isinstance(offset, bool) or offset < 0:
        raise CandidateResultError("offset must be a non-negative integer.")
    filters = {
        "candidate_type": candidate_type,
        "status": status,
        "analysis_kind": analysis_kind,
        "evidence_class": evidence_class,
        "domain": domain,
    }
    for key, value in filters.items():
        if value is not None and (not isinstance(value, str) or not value.strip()):
            raise CandidateResultError(f"{key} must be a non-empty string when supplied.")
        if value is not None and len(value.strip()) > MAX_FILTER_VALUE_LENGTH:
            raise CandidateResultError(f"{key} must be at most {MAX_FILTER_VALUE_LENGTH} characters.")

    root, manifest = _load_manifest(Path(results_dir))
    candidates = []
    for candidate_id, record in sorted(
        manifest["candidates"].items(), key=lambda item: str(item[0]).casefold()
    ):
        if not isinstance(record, dict):
            continue
        if not all((
            _matches(record, "candidate_type", candidate_type),
            _matches(record, "status", status),
            _matches(record, "analysis_kind", analysis_kind),
            _matches(record, "evidence_class", evidence_class),
            _matches(record, "domain", domain),
        )):
            continue
        candidates.append({
            "candidate_id": str(candidate_id),
            "candidate_index": record.get("candidate_index"),
            "candidate_type": record.get("candidate_type"),
            "name": record.get("candidate_name"),
            "origin": record.get("origin"),
            "domain": record.get("domain"),
            "role_hint": record.get("role_hint"),
            "status": record.get("status", "unknown"),
            "trace_status": record.get("trace_status", "unknown"),
            "analysis_kind": record.get("analysis_kind", "not_specified"),
            "evidence_class": record.get("evidence_class", "not_specified"),
            "procedure_count": record.get("procedure_count", 0),
            "truncated": bool(record.get("truncated", False)),
            "report_available": _report_path(root, record.get("report")) is not None,
        })
    matched_count = len(candidates)
    page = candidates[offset:offset + limit]
    next_offset = offset + len(page)
    return {
        "schema_version": manifest.get("schema_version"),
        "global_analysis_fingerprint": manifest.get("global_analysis_fingerprint"),
        "analysis_fingerprint": manifest.get("analysis_fingerprint"),
        "source_sha": manifest.get("source_sha"),
        "total_candidate_count": manifest.get("total_candidate_count"),
        "completed_candidate_count": manifest.get("completed_candidate_count"),
        "remaining_candidate_count": manifest.get("remaining_candidate_count"),
        "candidate_count_in_manifest": len(manifest["candidates"]),
        "matched_candidate_count": matched_count,
        "returned_candidate_count": len(page),
        "limit": limit,
        "offset": offset,
        "next_offset": next_offset if next_offset < matched_count else None,
        "has_more": next_offset < matched_count,
        "filters": {key: value for key, value in filters.items() if value is not None},
        "last_updated_run_id": manifest.get("last_updated_run_id"),
        "active_generation_compatibility": assess_active_candidate_generation(root),
        "candidates": page,
        "results_dir": str(root),
        "read_only": True,
    }


def get_candidate_result(
    candidate_id: str, results_dir: str | Path = DEFAULT_RESULTS_DIR
) -> dict[str, Any]:
    """Return one candidate's manifest record and its persisted Markdown report."""
    if not isinstance(candidate_id, str) or not candidate_id.strip():
        raise CandidateResultError("candidate_id must be a non-empty string.")
    root, manifest = _load_manifest(Path(results_dir))
    records = manifest["candidates"]
    record = records.get(candidate_id)
    if record is None:
        matches = [value for key, value in records.items()
                   if str(key).casefold() == candidate_id.casefold()]
        if len(matches) != 1:
            raise CandidateResultError(f"Candidate Result not found: {candidate_id}")
        record = matches[0]
    if not isinstance(record, dict):
        raise CandidateResultError(f"Candidate record is invalid: {candidate_id}")
    report_path = _report_path(root, record.get("report"))
    report = None
    report_status = "missing"
    if report_path is not None:
        size = report_path.stat().st_size
        if size > MAX_REPORT_BYTES:
            report_status = "too_large"
        else:
            report = report_path.read_text(encoding="utf-8")
            report_status = "available"
    return {
        "candidate_id": record.get("candidate_id", candidate_id),
        "candidate_index": record.get("candidate_index"),
        "candidate_type": record.get("candidate_type"),
        "name": record.get("candidate_name"),
        "origin": record.get("origin"),
        "domain": record.get("domain"),
        "domain_confidence": record.get("domain_confidence"),
        "role_hint": record.get("role_hint"),
        "status": record.get("status", "unknown"),
        "trace_status": record.get("trace_status", "unknown"),
        "analysis_kind": record.get("analysis_kind", "not_specified"),
        "evidence_class": record.get("evidence_class", "not_specified"),
        "procedure_count": record.get("procedure_count", 0),
        "truncated": bool(record.get("truncated", False)),
        "global_analysis_fingerprint": record.get("global_analysis_fingerprint"),
        "analysis_fingerprint": record.get("analysis_fingerprint"),
        "completed_run_id": record.get("completed_run_id"),
        "source_sha": record.get("source_sha"),
        "report_path": record.get("report"),
        "report_status": report_status,
        "active_generation_compatibility": assess_active_candidate_generation(root),
        "report_markdown": report,
        "read_only": True,
    }


def assess_active_candidate_generation(results_dir: str | Path = DEFAULT_RESULTS_DIR) -> dict[str, Any]:
    """Compare active persisted manifests without equating fingerprint scopes.

    Candidate reports remain independently readable. This gate never authorizes
    cross-generation evidence fusion without an explicit immutable equivalence proof.
    """
    root, candidate = _load_manifest(Path(results_dir))
    canonical_path = root / "canonical_evidence_manifest.json"
    state_path = root / "reconstruction_state.json"
    try:
        canonical = json.loads(canonical_path.read_text(encoding="utf-8"))
        state = json.loads(state_path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return {"status": "unproved", "fusion_allowed": False,
                "reason": "active_canonical_manifest_unavailable"}
    if not isinstance(canonical, dict) or not isinstance(state, dict):
        return {"status": "unproved", "fusion_allowed": False,
                "reason": "active_canonical_manifest_invalid"}
    canonical_fields = ("source_sha", "source_zip_sha256", "analysis_fingerprint")
    if any(not isinstance(canonical.get(k), str) or not canonical[k] or
           canonical.get(k) != state.get(k) for k in canonical_fields):
        return {"status": "unproved", "fusion_allowed": False,
                "reason": "canonical_manifest_state_identity_unverified"}
    records = list(candidate["candidates"].values())
    dependency_proofs = [
        record.get("source_compatibility_proof")
        for record in records
    ]
    independently_attested = sum(
        isinstance(proof, dict)
        and proof.get("proof") == "unchanged_candidate_source_dependencies"
        and proof.get("source_equivalence") == "all_archive_members_identical"
        and proof.get("changed_source_labels") == []
        and isinstance(proof.get("semantic_fingerprint"), str)
        and len(proof["semantic_fingerprint"]) == 64
        and isinstance(proof.get("dependency_snapshot_sha256"), str)
        and len(proof["dependency_snapshot_sha256"]) == 64
        and isinstance(record.get("report_sha256"), str)
        and len(record["report_sha256"]) == 64
        for record, proof in zip(records, dependency_proofs)
    )
    # Independently verify persisted report bytes against the manifest. This
    # attests historical report integrity only, never active generation fusion.
    report_rehashed = 0
    report_mismatch = 0
    report_unavailable = 0
    for record in records:
        report_path = _report_path(root, record.get("report"))
        expected = record.get("report_sha256")
        if report_path is None or not isinstance(expected, str) or len(expected) != 64:
            report_unavailable += 1
            continue
        digest = hashlib.sha256()
        try:
            with report_path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
        except OSError:
            report_unavailable += 1
            continue
        report_rehashed += 1
        if digest.hexdigest() != expected.lower():
            report_mismatch += 1
    historical_report_integrity = {
        "total": len(records),
        "independently_rehashed": report_rehashed,
        "digest_mismatches": report_mismatch,
        "unavailable": report_unavailable,
        "scope": "persisted_historical_candidate_reports_not_active_canonical_generation",
        "verified": report_rehashed == len(records) and report_mismatch == 0,
    }
    candidate_dependency_proof_coverage = {
        "total": len(records),
        "manifest_attested": independently_attested,
        "not_attested": len(records) - independently_attested,
        "scope": "candidate_historical_source_dependencies_not_active_canonical_generation",
        "independently_rehashed": False,
    }
    # Fingerprints are recorded separately; equality is meaningful only when
    # their generation contracts and scopes have been independently attested.
    fingerprint_comparison = {
        "candidate_analysis_fingerprint": candidate.get("analysis_fingerprint"),
        "canonical_analysis_fingerprint": canonical.get("analysis_fingerprint"),
        "candidate_global_analysis_fingerprint": candidate.get("global_analysis_fingerprint"),
        "canonical_global_analysis_fingerprint": state.get("global_analysis_fingerprint"),
        "analysis_fingerprint_values_equal": candidate.get("analysis_fingerprint") == canonical.get("analysis_fingerprint"),
        "global_analysis_fingerprint_values_equal": candidate.get("global_analysis_fingerprint") == state.get("global_analysis_fingerprint"),
        "scope_contract_attested": False,
        "fusion_allowed": False,
    }
    candidate_source = candidate.get("source_sha")
    canonical_source = canonical["source_sha"]
    source_identity_match = (isinstance(candidate_source, str) and
                             bool(candidate_source) and
                             candidate_source.lower() == canonical_source.lower())
    return {
        "status": "active_source_identity_matched" if source_identity_match else "unproved",
        "fusion_allowed": False,
        "reason": "immutable_generation_equivalence_not_attested",
        "source_identity_match": source_identity_match,
        "candidate_source_sha": candidate_source,
        "canonical_source_sha": canonical_source,
        "canonical_source_zip_sha256": canonical["source_zip_sha256"],
        "candidate_source_zip_sha256": None,
        "fingerprint_scopes_comparable": False,
        "candidate_dependency_proof_coverage": candidate_dependency_proof_coverage,
        "historical_report_integrity": historical_report_integrity,
        "fingerprint_comparison": fingerprint_comparison,
    }


def assess_candidate_lineage_compatibility(
    candidate_manifest: dict[str, Any], knowledge_snapshot: dict[str, Any]
) -> dict[str, Any]:
    """Assess lineage only; never treat a historical match as live fusion approval.

    A historical candidate lineage can match exactly while generation-level
    lifecycle equivalence remains unproved. Fail closed on missing metadata.
    """
    fields = ("analysis_fingerprint", "global_analysis_fingerprint", "source_sha")
    lineage = knowledge_snapshot.get("historical_candidate_lineage")
    if not isinstance(lineage, dict):
        return {"status": "unproved", "historical_lineage_matched": False,
                "fusion_allowed": False, "reason": "candidate_lineage_missing"}
    missing = [key for key in fields if not candidate_manifest.get(key) or not lineage.get(key)]
    if missing:
        return {"status": "unproved", "historical_lineage_matched": False,
                "fusion_allowed": False, "reason": "lineage_fields_missing",
                "fields": missing}
    mismatches = [key for key in fields
                  if candidate_manifest[key].lower() != lineage[key].lower()]
    if mismatches:
        return {"status": "incompatible", "historical_lineage_matched": False,
                "fusion_allowed": False, "reason": "lineage_mismatch",
                "fields": mismatches}
    lifecycle = knowledge_snapshot.get("lifecycle_compatibility")
    # The existing snapshot only attests a historical lineage; even a
    # claimed lifecycle status cannot substitute for a verified immutable
    # generation equivalence manifest, so never approve fusion here.
    return {"status": "historical_lineage_matched",
            "historical_lineage_matched": True, "fusion_allowed": False,
            "reason": "generation_equivalence_not_verified",
            "lifecycle_compatibility": lifecycle or "unproved"}
