"""Bounded cross-reference from a verified BPR generation to native candidate SQLite.

The native catalog is optional and never silently substitutes another source
generation. Search hits are pointers only, not validated execution semantics.
"""
from __future__ import annotations

import re
import sqlite3

from .native_candidate_catalog import search as native_search, evidence as native_evidence

_OBJECT = re.compile(r"\b(Codeunit|Page|Table|Report|XMLport|Query)\s*(\d{1,8})\b", re.I)


def correlate(query: str, reports: list[dict], *, limit: int = 6) -> dict:
    if not reports:
        return {"status": "not_requested", "matches": [], "runtime_verified": False}
    if type(limit) is not int or not 1 <= limit <= 12:
        return {"status": "invalid_limit", "matches": [], "runtime_verified": False}
    identities = {(r["source_sha"], r["analysis_fingerprint"]) for r in reports}
    if len(identities) != 1:
        return {"status": "provenance_conflict", "matches": [], "runtime_verified": False}
    source_sha, analysis = next(iter(identities))
    # Query direct object IDs first; only use user terms when no explicit object
    # has been named. A catalog hit remains untrusted until its identity matches.
    refs = sorted({f"{m.group(1).capitalize()}{m.group(2)}"
                   for match in _OBJECT.finditer(query)
                   for m in [match]})
    for report in reports:
        for section in report.get("sections", [])[:6]:
            for obj in section.get("object_references", [])[:8]:
                match = _OBJECT.search(obj)
                if match:
                    refs.append(f"{match.group(1).capitalize()}{match.group(2)}")
    refs = list(dict.fromkeys(refs))[:4]
    terms = refs or [query[:128]]
    hits = []
    seen = set()
    mismatches = 0
    availability = None
    attempts = 0
    for term in terms:
        attempts += 1
        try:
            result = native_search(term, limit=min(12, limit * 2))
        except (OSError, ValueError, RuntimeError, sqlite3.DatabaseError):
            return {"status": "catalog_error", "matches": [],
                    "runtime_verified": False}
        if result.get("status") != "ok":
            availability = result.get("status", "unavailable")
            break
        for row in result.get("results", []):
            if row.get("source_sha") != source_sha or row.get("analysis_fingerprint") != analysis:
                mismatches += 1
                continue
            key = (row.get("candidate_id"), row.get("section"), row.get("ordinal"))
            if key in seen:
                continue
            seen.add(key)
            # The global FTS catalog is only a locator. An exact native record
            # becomes answer evidence after its per-candidate SQLite checksum is
            # checked by the native reader and its identity matches this BPR.
            try:
                detail = native_evidence(row["candidate_id"], row["section"],
                                         row["ordinal"], max_chars=600)
            except (OSError, ValueError, RuntimeError, sqlite3.DatabaseError):
                detail = {"status": "unavailable"}
            if (detail.get("status") != "ok" or
                    detail.get("source_sha") != source_sha or
                    detail.get("analysis_fingerprint") != analysis or
                    detail.get("candidate_zip_sha256") != row.get("candidate_zip_sha256")):
                mismatches += 1
                continue
            item = {k: row[k] for k in ("candidate_id", "section", "ordinal",
                    "name", "source_sha", "analysis_fingerprint",
                    "candidate_zip_sha256") if k in row}
            item.update({"evidence_sha256": detail["evidence_sha256"],
                         "detail_sha256": detail["detail_sha256"],
                         "excerpt": detail.get("payload_chunk", ""),
                         "excerpt_truncated": not detail.get("complete", False),
                         "continuation_offset": detail.get("next_offset"),
                         "evidence_class": "native_sqlite_checksum_verified_static"})
            hits.append(item)
            if len(hits) >= limit:
                break
        if len(hits) >= limit:
            break
    if availability is not None:
        return {"status": availability, "matches": [], "queries": attempts,
                "runtime_verified": False}
    return {"status": ("correlated" if hits else
                       "incompatible_generation" if mismatches else "no_match"),
            "matches": hits, "rejected_identity_mismatches": mismatches,
            "queries": attempts, "next_tool": "read_native_candidate_evidence_by_ordinal" if hits else None,
            "evidence_class": "native_sqlite_checksum_verified_static_not_runtime_proof",
            "runtime_verified": False}
