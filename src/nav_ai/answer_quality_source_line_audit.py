"""Verify native CFG event lines against exact original NAV procedure source.

Provenance is established from the independent original-source reader. Static
line agreement does not prove branch feasibility, execution, or answer meaning.
"""
from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping

_SHA = re.compile(r"^[0-9a-f]{64}$")
_NUMBERED = re.compile(r"^\s*(\d+):\s?(.*)$")


def _path(path: object) -> str:
    if not isinstance(path, str):
        return ""
    return path.replace("\\", "/").split("!/", 1)[-1].strip("/").casefold()


def match_original_source_lines(cfg: Mapping, procedure_reader: Mapping,
                                *, expected_target: str) -> dict:
    result = procedure_reader.get("result", procedure_reader)
    if not isinstance(result, Mapping):
        result = {}
    actual_target = result.get("target")
    expected = "".join(expected_target.casefold().split())
    actual = "".join(str(actual_target or "").casefold().split())
    filename = result.get("source_file")
    digest = result.get("source_sha256")
    source = result.get("source")
    if (expected != actual or not isinstance(digest, str) or
            not _SHA.fullmatch(digest) or not isinstance(source, str) or
            _path(filename) != _path(cfg.get("source_file")) or
            not _path(filename)):
        return {"status": "unresolved", "reason": "source_identity_mismatch",
                "cfg": dict(cfg), "audited_events": 0,
                "runtime_verified": False}
    lines = {}
    for row in source.splitlines():
        match = _NUMBERED.match(row)
        if match:
            lines[int(match.group(1))] = match.group(2).strip()
    def audit_records(records):
        audited_records, matched_count = [], 0
        for record in records:
            if not isinstance(record, Mapping):
                continue
            line = record.get("line")
            stmt = str(record.get("statement") or "").strip()
            original = lines.get(line)
            # Match complete numbered NAV source text, not a search snippet.
            matched = bool(stmt and original and stmt == original)
            audited = dict(record)
            audited["source_sha256"] = digest
            audited["source_file"] = filename
            audited["source_line_verified"] = matched
            audited["source_citation"] = (
                f"{filename}:{line}-{line}" if matched else None)
            audited["source_line_digest_sha256"] = (
                hashlib.sha256(original.encode("utf-8")).hexdigest()
                if matched else None)
            audited_records.append(audited)
            matched_count += int(matched)
        return audited_records, matched_count

    events, attested = audit_records(cfg.get("events", []))
    record_filters, attested_filters = audit_records(cfg.get("record_filters", []))
    updated = dict(cfg)
    updated["events"] = events
    updated["record_filters"] = record_filters
    updated["source_file"] = filename
    updated["source_sha256"] = digest
    updated["source_span_audit_status"] = (
        "all_event_lines_match" if events and attested == len(events)
        else "partial_line_matches" if attested else "no_line_matches")
    return {"status": "source_reader_matched",
            "cfg": updated, "audited_events": attested,
            "audited_filters": attested_filters,
            "event_count": len(events), "runtime_verified": False}
