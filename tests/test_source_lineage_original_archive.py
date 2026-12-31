"""P10 original Datascrip source integration; no hardcoded NAV objects/procedures.

This tests provenance and bounded static explanation on automatically selected
named procedures in two source object kinds. It does NOT establish independent
semantic answer accuracy or the absence of untraversed paths.
"""
from __future__ import annotations

import re
import zipfile
from pathlib import Path

from nav_ai.source_audit import inspect_nav_object_structure
from nav_ai.source_lineage_explanation import explain_nav_procedure_lineage

ARCHIVE = Path("data/input/datascrip/datascrip.zip")
OBJECT = re.compile(
    r"(?i)(?:^|/)(?P<kind>table|codeunit|report|page)/"
    r"(?:Table|Codeunit|Report|Page)(?P<number>\d+)\.txt$")


def test_p10_original_archive_uses_original_procedure_and_sha_without_name_mapping():
    assert ARCHIVE.is_file(), "Original NAV archive is required; no synthetic fallback"
    names = {}
    with zipfile.ZipFile(ARCHIVE) as original:
        for path in sorted(original.namelist()):
            match = OBJECT.search(path.replace("\\", "/"))
            if match:
                kind = match.group("kind").capitalize()
                names.setdefault(kind, []).append(int(match.group("number")))
    results = {}
    for kind, numbers in names.items():
        for number in numbers[:12]:
            obj = f"{kind} {number}"
            try:
                info = inspect_nav_object_structure("datascrip", obj, Path("data"))
            except (FileNotFoundError, ValueError, KeyError, OSError):
                continue
            named = [proc for proc in info.get("procedures", [])
                     if proc.get("name") and proc.get("line_start")]
            if not named:
                continue
            proc = named[0]
            report = explain_nav_procedure_lineage(
                "datascrip", f"{obj}.{proc['name']}", Path("data"),
                max_calls=1)
            assert report["source_sha256"] == info["source"]["sha256"]
            assert report["source_file"] == info["source"]["file"]
            assert report["procedure_line_start"] == proc["line_start"]
            assert report["runtime_verified"] is False
            assert report["business_answer_verified"] is False
            assert report["source_relationships_are_static_candidates"] is True
            assert all(not call["runtime_verified"] for call in report["calls"])
            assert all(not effect["causal_runtime_verified"]
                       for effect in report["possible_effects"])
            results[kind] = True
            break
        if len(results) >= 2:
            break
    assert len(results) >= 2, "Need source-verified named procedures in two NAV object kinds"
