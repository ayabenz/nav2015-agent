"""Model-directed, bounded navigation of original C/AL source ZIP members.

The model chooses what to inspect, which object to follow, and when to stop.
This primitive does not infer business answers or runtime execution.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from zipfile import ZipFile

_PATH = re.compile(r"(?i)^(codeunit|table|page|report|query|xmlport|form|dataport|menusuite)/[a-z]+[0-9]+\.txt$")
_PROC = re.compile(r"(?i)^\s*(?:LOCAL\s+)?PROCEDURE\s+([^(@;]+)")
_SECTION = re.compile(r"(?i)^\s*(CODE|FIELDS|KEYS|CONTROLS|ACTIONS|DATAITEMS|OBJECT-PROPERTIES|PROPERTIES|VAR)\s*$")
_MAX_MEMBER_BYTES = 64 * 1024 * 1024


def explore_source_member(
    path: str, *, data_dir: str = "data", mode: str = "outline",
    start_line: int = 1, limit: int = 80, query: str = "",
    expected_sha256: str | None = None,
    context_before: int = 3, context_after: int = 5,
) -> dict:
    """Use an exact object member path from source discovery, never a guessed filename.

    'outline': show declarations and section boundaries;
    'read': source lines from a requested starting line;
    'find': case-insensitive literal substring matches with continuation by line.
    'find_context': returns the matching source line and nearby original lines
    in one call, avoiding an extra find-then-read round-trip.
    All modes are bounded, and preserve member SHA and absolute source line numbers.
    """
    if not isinstance(path, str) or not _PATH.fullmatch(path):
        return {"status": "invalid_source_path", "matches": [], "lines": []}
    if mode not in ("outline", "read", "find", "find_context") or type(start_line) is not int or start_line < 1:
        return {"status": "invalid_request", "matches": [], "lines": []}
    if not isinstance(limit, int) or not 1 <= limit <= 200:
        return {"status": "invalid_limit", "matches": [], "lines": []}
    if (type(context_before) is not int or not 0 <= context_before <= 12 or
            type(context_after) is not int or not 0 <= context_after <= 12):
        return {"status": "invalid_context", "results": []}
    if mode in ("find", "find_context") and (not isinstance(query, str) or not query.strip() or len(query) > 200):
        return {"status": "invalid_query", "matches": [], "lines": []}
    if expected_sha256 is not None and (
        not isinstance(expected_sha256, str) or not re.fullmatch(r"[0-9a-f]{64}", expected_sha256)
    ):
        return {"status": "invalid_sha256", "matches": [], "lines": []}
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    if not archive.is_file():
        return {"status": "source_unavailable", "matches": [], "lines": []}
    out = []
    count = 0
    last = 0
    window = []
    pending_after = 0
    digest = hashlib.sha256()
    # A bounded member cap protects the process, not a limited context window.
    with ZipFile(archive) as source:
        try:
            info = source.getinfo(path)
        except KeyError:
            return {"status": "object_not_found", "matches": [], "lines": []}
        if info.file_size > _MAX_MEMBER_BYTES:
            return {"status": "source_member_too_large", "member_bytes": info.file_size,
                    "matches": [], "lines": []}
        with source.open(info) as stream:
            for line_number, raw in enumerate(stream, 1):
                digest.update(raw)
                last = line_number
                value = raw.decode("utf-8-sig", "replace").rstrip("\r\n")
                if line_number < start_line and mode != "find_context":
                    continue
                if mode == "read":
                    selected = True
                    kind = "source"
                elif mode in ("find", "find_context"):
                    selected = line_number >= start_line and query.casefold() in value.casefold()
                    kind = "match"
                    if mode == "find_context":
                        if selected and count < limit:
                            for before_line, before_text in window:
                                if before_line < start_line or before_line in {v["line"] for v in out}:
                                    continue
                                out.append({"line": before_line, "text": before_text[:1200],
                                            "kind": "context", "citation": f"datascrip.zip!/{path}:{before_line}"})
                            out.append({"line": line_number, "text": value[:1200],
                                        "kind": "match", "citation": f"datascrip.zip!/{path}:{line_number}"})
                            pending_after = context_after
                        elif pending_after and count <= limit and line_number >= start_line:
                            if not out or out[-1]["line"] != line_number:
                                out.append({"line": line_number, "text": value[:1200],
                                            "kind": "context", "citation": f"datascrip.zip!/{path}:{line_number}"})
                            pending_after -= 1
                        window.append((line_number, value))
                        if len(window) > context_before:
                            window.pop(0)
                        if selected:
                            count += 1
                        continue
                else:
                    procedure = _PROC.search(value)
                    section = _SECTION.search(value)
                    selected = bool(procedure or section)
                    kind = "procedure" if procedure else "section"
                if selected:
                    if count < limit:
                        out.append({"line": line_number, "text": value[:1200],
                                    "kind": kind,
                                    "citation": f"datascrip.zip!/{path}:{line_number}"})
                    count += 1
    sha = digest.hexdigest()
    if expected_sha256 and expected_sha256 != sha:
        return {"status": "source_sha_mismatch", "path": path, "actual_sha256": sha,
                "matches": [], "lines": []}
    # Since the scan verifies the complete source SHA, a later call resumes by
    # start_line rather than relying on mutable offset tokens.
    more = count > limit
    selected = out
    return {
        "status": "success", "path": path, "mode": mode,
        "source_member_sha256": sha, "total_lines": last,
        "results": sorted(selected, key=lambda item: item["line"]), "returned": len(selected),
        "matched_count": min(count, limit) if mode == "find_context" else len(selected),
        "has_more": more,
        "next_start_line": (next((item["line"] + 1 for item in reversed(selected)
                                   if item["kind"] == "match"), None)
                            if mode == "find_context" and more else
                            selected[-1]["line"] + 1 if more and selected else None),
        "query": query if mode in ("find", "find_context") else None,
        "runtime_verified": False,
        "source_kind": "original_nav_cal_export",
    }
