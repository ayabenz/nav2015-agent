"""Source-backed, conservative C/AL symbol change analysis.

This is lexical evidence only. The returned delta is not a claim that a
particular execution path is feasible or that a business effect occurred.
"""
from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping

from nav_ai.analysis.semantic_diff import lexical_tokens

HEADER = re.compile(
    r'(?im)^[ \t]*(?:LOCAL[ \t]+)?PROCEDURE[ \t]+'
    r'("(?:[^"]|"")*"|[A-Za-z_@][A-Za-z0-9_@.]*)'
    r'[ \t]*(?:@[0-9]+)?[ \t]*\('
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
            # Reuse the existing canonical C/AL lexer for formatting/comment
            # insensitive structural-token comparison; not runtime proof.
            "token_sha256": _fingerprint(lexical_tokens(block)),
            "effects": sorted(set(x.upper() for x in EFFECT.findall(block))),
        }
    return result

def field_declarations(source: str, object_type: str = "Table") -> dict[str, dict]:
    """Read Table FIELDS declarations, never unrelated Page control IDs.

    Without a full C/AL syntax tree this limits claims to source declarations
    unambiguously within the table's FIELDS section.
    """
    if object_type.casefold() != "table":
        return {}
    opening = re.search(r"(?im)^\s*FIELDS\s*\r?\n\s*\{", source)
    if not opening:
        return {}
    content_start = opening.end()
    depth = 1
    index = content_start
    while index < len(source) and depth:
        ch = source[index]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        index += 1
    if depth:
        return {}
    region = source[content_start:index - 1]
    result = {}
    for match in FIELD.finditer(region):
        key = match.group(1)
        data = {"id": int(key), "name": match.group(2).strip()}
        if key in result and result[key] != data:
            raise ValueError("Ambiguous Table FIELDS declaration: " + key)
        result[key] = data
    return result

def structural_delta(old: Mapping | None, new: Mapping | None) -> dict:
    """Produce balanced before/after lists with explicit interpretation limits."""
    previous = old or {}
    current = new or {}
    a, b = set(previous), set(current)
    changed = a & b
    modified = sorted(k for k in changed if previous[k] != current[k])
    token_modified = sorted(
        k for k in modified
        if isinstance(previous[k], dict) and isinstance(current[k], dict)
        and previous[k].get("token_sha256") != current[k].get("token_sha256")
    )
    return {
        "added": sorted(b - a),
        "removed": sorted(a - b),
        "modified": modified,
        "code_token_modified": token_modified,
        "non_token_modifications": sorted(set(modified) - set(token_modified)),
        "unchanged": len([k for k in changed if previous[k] == current[k]]),
        "evidence_status": "verified_textual_delta",
        "runtime_effect": "unknown",
    }
