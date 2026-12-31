"""Source-backed, conservative C/AL symbol change analysis.

This is lexical evidence only. The returned delta is not a claim that a
particular execution path is feasible or that a business effect occurred.
"""
from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping

HEADER = re.compile(
    r"(?im)^\s*(?:LOCAL\s+)?PROCEDURE\s+([A-Za-z_][\w]*)\s*\("
)
TRIGGER = re.compile(r"(?im)^\s*TRIGGER\s+([A-Za-z_][\w]*)\s*\(")
FIELD = re.compile(r"(?im)^\s*\{\s*(\d+)\s*;\s*;\s*([^;{}]+)\s*;")
EFFECT = re.compile(
    r"(?i)\b(ERROR|TESTFIELD|VALIDATE|INSERT|MODIFY|DELETE|COMMIT|"
    r"SETRANGE|SETFILTER|FIND|CALCFIELDS|TRANSFERFIELDS)\s*\("
)

def _fingerprint(source: str) -> str:
    return hashlib.sha256(source.replace("\r\n", "\n").encode(
        "utf-8", "surrogateescape"
    )).hexdigest()

def symbol_sections(source: str) -> dict[str, dict]:
    """Extract textual procedure/trigger segments, not a full C/AL AST."""
    headers = sorted(
        [(m.start(), "procedure", m.group(1)) for m in HEADER.finditer(source)] +
        [(m.start(), "trigger", m.group(1)) for m in TRIGGER.finditer(source)]
    )
    result = {}
    for index, (start, kind, name) in enumerate(headers):
        end = headers[index + 1][0] if index + 1 < len(headers) else len(source)
        block = source[start:end]
        key = f"{kind}:{name.casefold()}"
        if key in result:
            # Ambiguous duplicate lexical identity: do not silently collapse.
            raise ValueError("Ambiguous procedure/trigger identity: " + key)
        result[key] = {
            "kind": kind,
            "name": name,
            "sha256": _fingerprint(block),
            "effects": sorted(set(x.upper() for x in EFFECT.findall(block))),
        }
    return result

def field_declarations(source: str) -> dict[str, dict]:
    result = {}
    for match in FIELD.finditer(source):
        key = match.group(1)
        data = {"id": int(key), "name": match.group(2).strip()}
        if key in result and result[key] != data:
            raise ValueError("Ambiguous field declaration: " + key)
        result[key] = data
    return result

def structural_delta(old: Mapping | None, new: Mapping | None) -> dict:
    """Produce balanced before/after lists with explicit interpretation limits."""
    previous = old or {}
    current = new or {}
    a, b = set(previous), set(current)
    changed = a & b
    return {
        "added": sorted(b - a),
        "removed": sorted(a - b),
        "modified": sorted(
            k for k in changed if previous[k] != current[k]
        ),
        "unchanged": len([k for k in changed if previous[k] == current[k]]),
        "evidence_status": "verified_textual_delta",
        "runtime_effect": "unknown",
    }
