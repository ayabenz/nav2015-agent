"""Digest-bound in-memory section index for published BPR reports.

No persistent index is written: a changed artifact digest invalidates the cache.
"""
from __future__ import annotations

import hashlib
import re
from collections import OrderedDict
from pathlib import Path

from .reconstruction_registry import get_reconstruction_artifact

_CACHE: OrderedDict[tuple[str, str], tuple[dict, ...]] = OrderedDict()
_MAX_CACHED_ARTIFACTS = 8


def classify_report_section(heading: str, body: str) -> dict:
    """Classify report structure, never infer executable NAV semantics.

    Unknown prose remains a phase candidate so missing citations are not hidden.
    Source witnesses under an acceptance heading remain evidence-bearing.
    """
    title = heading.lstrip("# ").casefold()
    content = body.partition("\n")[2].strip()
    citation = bool(re.search(
        r"(?i)(?:Codeunit|Page|Table|Report|XMLport|Query|CU|P)\s*\d+(?:\.txt)?:\d+",
        content))
    context_titles = {
        "interpretation and non-claims", "provenance and interpretation",
        "accepted static scope and remaining coverage limits",
        "unresolved acceptance gates", "coverage gaps that prevent full acceptance",
        "limits beyond bounded static acceptance",
    }
    if not content:
        kind, reason = "structural", "heading_without_body"
    elif title in context_titles:
        kind, reason = "context", "explicit_scope_or_disclaimer_heading"
    elif heading.startswith("# ") and not citation:
        kind, reason = "structural", "report_title_and_metadata"
    elif title.startswith(("historical checkpoint", "historical status", "execution history")):
        kind, reason = "history", "explicit_historical_heading"
    elif citation:
        kind, reason = "source_evidence", "source_location_mentioned_not_semantics"
    else:
        kind, reason = "unclassified", "retain_unknown_process_prose"
    # A source citation proves a location, not that the heading denotes a phase.
    # Admit only explicit operation/action headings as *static phase candidates*.
    phase_candidate = bool(
        kind in ("source_evidence", "unclassified")
        and re.search(r"(?i)(?:/\s*(?:ActionPost|Post|Validate|Release|Approve|"
                      r"CheckVat|ItemLedger|GenJnl|OnRun)|"
                      r"\b(?:shipment posting|invoice posting|dispatch phase|"
                      r"financial posting|inventory posting)\b)", title)
        and not re.search(r"(?i)(?:object scope|candidate evidence|"
                          r"source.level reconstruction|coverage gaps|provenance)", title))
    return {"section_kind": kind,
            "section_classification_reason": ("explicit_action_heading_static_candidate"
                                              if phase_candidate else reason),
            "counts_as_process_phase": phase_candidate,
            "classification_scope": "heading_semantics_not_executed_control_flow"}


def indexed_sections(artifact_id: str, results_dir: str) -> dict:
    verified = get_reconstruction_artifact(artifact_id, results_dir, 1000)
    if verified["status"] != "success":
        return verified
    key = (str(Path(results_dir).resolve()), artifact_id)
    digest = verified["artifact_sha256"]
    cached = _CACHE.get(key)
    if cached is not None and cached[0]["digest"] == digest:
        _CACHE.move_to_end(key)
        return {"status": "success", "artifact_sha256": digest,
                "source_sha": verified["source_sha"], "sections": cached[1:],
                "cache_hit": True}
    path = Path(results_dir) / verified.get("uri", f'reconstructed/{verified["process"]}.md')
    try:
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            return {"status": "artifact_invalid", "reason": "checksum_mismatch"}
        lines = data.decode("utf-8").splitlines(keepends=True)
    except (OSError, UnicodeError):
        return {"status": "artifact_invalid", "reason": "read_failed"}
    headings = [(i, line.strip()) for i, line in enumerate(lines) if re.match(r"^#{1,6} ", line)]
    sections = []
    for n, (start, heading) in enumerate(headings):
        end = headings[n + 1][0] if n + 1 < len(headings) else len(lines)
        body = "".join(lines[start:end])
        # Extract only explicit NAV object references present in the source-backed report.
        references = sorted(set(re.findall(
            r"\b(?:Codeunit|Page|Table|Report|XMLport|Query)\s*(?:No\.?\s*)?#?\s*\d{1,6}\b",
            body, flags=re.IGNORECASE,
        )), key=str.casefold)
        # Only explicit procedure declarations or qualified NAV object.method
        # references are indexable. Bare prose verbs are not call-path evidence.
        procedures = sorted(set(re.findall(
            r"\b(?:PROCEDURE|Procedure|procedure)\s+([A-Za-z_][A-Za-z_0-9]*)\s*\(",
            body,
        )) | set(re.findall(
            r"\b(?:Codeunit|Page|Table|Report|XMLport|Query)\s*\d{1,8}\.((?!txt\b)[A-Za-z_][A-Za-z_0-9]*)\b",
            body, flags=re.IGNORECASE,
        )) | set(re.findall(
            r"\b(?:Codeunit|Page|Table|Report|XMLport|Query)\s*\d{1,8}\s*,\s*`([A-Za-z_][A-Za-z_0-9]*)`",
            body, flags=re.IGNORECASE,
        )), key=str.casefold)
        # A source object path is a pointer to inspect, not proof of source-line coverage.
        source_paths = sorted(set(re.findall(
            r"(?m)^Source object:\s*((?:codeunit|page|table|report|xmlport|query)/[A-Za-z0-9_.-]+\.txt)\s*$",
            body, flags=re.IGNORECASE,
        )))
        candidate_paths = sorted(set(re.findall(
            r"(?m)^Candidate:\s*(candidates/[A-Za-z0-9_.-]+\.md)\s*$", body,
        )))
        sections.append({"heading": heading, "line_start": start + 1, "line_end": end,
                         **classify_report_section(heading, body),
                         "body": body, "object_references": references,
                         "procedure_references": procedures,
                         "source_object_paths": source_paths,
                         "candidate_paths": candidate_paths})
    _CACHE[key] = ({"digest": digest}, *sections)
    _CACHE.move_to_end(key)
    while len(_CACHE) > _MAX_CACHED_ARTIFACTS:
        _CACHE.popitem(last=False)
    return {"status": "success", "artifact_sha256": digest,
            "source_sha": verified["source_sha"], "sections": tuple(sections),
            "cache_hit": False}
