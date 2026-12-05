"""Read-only access to persisted business-process Candidate Results."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DEFAULT_RESULTS_DIR = Path("reports/datascrip/business_process")
MAX_REPORT_BYTES = 1_000_000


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
    return root, manifest


def list_candidate_results(results_dir: str | Path = DEFAULT_RESULTS_DIR) -> dict[str, Any]:
    """Return manifest metadata and candidate summaries without reading reports."""
    root, manifest = _load_manifest(Path(results_dir))
    candidates = []
    for candidate_id, record in sorted(
        manifest["candidates"].items(), key=lambda item: str(item[0]).casefold()
    ):
        if not isinstance(record, dict):
            continue
        candidates.append({
            "candidate_id": str(candidate_id),
            "candidate_index": record.get("candidate_index"),
            "status": record.get("status", "unknown"),
            "trace_status": record.get("trace_status", "unknown"),
            "procedure_count": record.get("procedure_count", 0),
            "truncated": bool(record.get("truncated", False)),
            "report_available": _report_path(root, record.get("report")) is not None,
        })
    return {
        "schema_version": manifest.get("schema_version"),
        "global_analysis_fingerprint": manifest.get("global_analysis_fingerprint"),
        "analysis_fingerprint": manifest.get("analysis_fingerprint"),
        "source_sha": manifest.get("source_sha"),
        "total_candidate_count": manifest.get("total_candidate_count"),
        "completed_candidate_count": manifest.get("completed_candidate_count"),
        "remaining_candidate_count": manifest.get("remaining_candidate_count"),
        "candidate_count_in_manifest": len(candidates),
        "last_updated_run_id": manifest.get("last_updated_run_id"),
        "candidates": candidates,
        "results_dir": str(root),
        "read_only": True,
    }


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
        "status": record.get("status", "unknown"),
        "trace_status": record.get("trace_status", "unknown"),
        "procedure_count": record.get("procedure_count", 0),
        "truncated": bool(record.get("truncated", False)),
        "global_analysis_fingerprint": record.get("global_analysis_fingerprint"),
        "analysis_fingerprint": record.get("analysis_fingerprint"),
        "completed_run_id": record.get("completed_run_id"),
        "source_sha": record.get("source_sha"),
        "report_path": record.get("report"),
        "report_status": report_status,
        "report_markdown": report,
        "read_only": True,
    }
