"""Read-only original-ZIP fallback when source FTS or dependent tools fail.

This is a deliberately bounded partial scan; it must never claim exhaustive
coverage, executable data flow, or active production configuration.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from zipfile import ZipFile, BadZipFile

_SOURCE_MEMBER = re.compile(
    r"(?i)^(?:codeunit|table|page|report|query|xmlport|form|dataport|menusuite)/[A-Za-z]+\d+\.txt$"
)


def archive_fallback(query_plan: dict, archive_path: str, *, limit: int = 12,
                     max_objects: int = 600, max_lines: int = 300_000) -> dict:
    """Bounded scan from verified source, no derived index or unverified snippets."""
    from .reasoning_evidence import split_identifiers, observe_statement
    from .source_fact_extractor import extract_structural_facts
    archive = Path(archive_path)
    if not archive.is_file():
        return {"status": "unavailable", "reason": "source_archive_missing",
                "answer_ready": False, "complete_answer_ready": False}
    try:
        digest = hashlib.sha256()
        with archive.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        sha = digest.hexdigest()
        query_terms = set(query_plan.get("original_terms", []))
        broader = set(query_plan.get("expanded_terms", []))
        ranked, scanned, nlines = [], 0, 0
        with ZipFile(archive) as zipped:
            members = sorted(x for x in zipped.namelist() if _SOURCE_MEMBER.fullmatch(x))
            # Scan a deterministic, distributed subset: no object-family shortcut.
            step = max(1, len(members) // max_objects)
            for path in members[::step]:
                if scanned >= max_objects or nlines >= max_lines:
                    break
                if zipped.getinfo(path).file_size > 20 * 1024 * 1024:
                    continue
                scanned += 1
                with zipped.open(path) as stream:
                    member = stream.read()
                source_sha = hashlib.sha256(member).hexdigest()
                lines = member.decode("utf-8-sig", "replace").splitlines()
                procedure = ""
                local_ranked = []
                for i, statement in enumerate(lines, 1):
                    nlines += 1
                    if nlines > max_lines:
                        break
                    decl = re.search(r"\b(?:LOCAL\s+)?PROCEDURE\s+([A-Za-z_]\w*)", statement, re.I)
                    if decl:
                        procedure = decl.group(1)
                    words = split_identifiers(statement + " " + procedure)
                    direct = len(query_terms & words)
                    related = len(broader & words)
                    if not direct and not related:
                        continue
                    observation = observe_statement(statement)
                    goal_bonus = 3 if (observation["values"] or observation["assignment"]
                                       or observation["condition_present"]) else 0
                    score = 6 * direct + 2 * related + goal_bonus
                    local_ranked.append({
                        "path": path, "line": i, "procedure": procedure,
                        "statement": statement, "source_sha256": source_sha,
                        "source_citation": f"datascrip.zip!/{path}:{i}",
                        "context": [{"line": j, "statement": lines[j-1]}
                                    for j in range(max(1,i-2), min(len(lines), i+2)+1)],
                        "relevance": score, "verified": True,
                        "runtime_verified": False, "recovery_method": "original_zip_scan",
                    })
                ranked.extend(sorted(local_ranked, key=lambda x: -x["relevance"])[:6])
                if nlines > max_lines:
                    break
        ranked.sort(key=lambda r: (-r["relevance"], r["path"], r["line"]))
        selected, counts = [], {}
        for item in ranked:
            count = counts.get(item["path"], 0)
            if count >= max(2, (limit+2)//3):
                continue
            counts[item["path"]] = count+1
            selected.append(item)
            if len(selected) >= limit:
                break
        return {
            "status": "degraded_source_evidence" if selected else "degraded_no_evidence",
            "evidence": selected,
            "structural_facts": extract_structural_facts(selected),
            "source_sha256": sha,
            "source_evidence_ready": bool(selected),
            "answer_ready": False, "complete_answer_ready": False,
            "recovery": {
                "used": True, "method": "bounded_original_source_zip_scan",
                "objects_scanned": scanned, "statements_scanned": min(nlines, max_lines),
                "whole_archive_scanned": scanned >= len(members) and nlines <= max_lines,
                "source_generation_verified": True,
                "recall_or_completeness_guaranteed": False,
            },
            "limitations": ["Partial fallback scan; do not infer missing facts from absence.",
                            "Not proof of runtime warehouse or other entity configuration."],
        }
    except (OSError, ValueError, KeyError, BadZipFile) as exc:
        return {"status": "recovery_unavailable", "reason": type(exc).__name__,
                "answer_ready": False, "complete_answer_ready": False,
                "recovery": {"used": True, "method": "failed_closed"}}
