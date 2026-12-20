"""Conservative C/AL procedure-local symbol scoping.

This is a source-level symbol resolver, not a CFG or runtime call resolver.
It never borrows a variable declaration from a different procedure. Global
scope is the text before the first procedure declaration. Parameters, local
VAR declarations and unambiguous globals have distinct provenance.
"""
from __future__ import annotations
import re

_PROC = re.compile(
    r"(?i)^\s*(?:LOCAL\s+)?PROCEDURE\s+(?P<name>[A-Za-z_]\w*)"
    r"(?:@\d+)?\s*\("
)
_DECL = re.compile(
    r"(?i)^\s*(?P<name>[A-Za-z_]\w*)(?:@\d+)?\s*:\s*"
    r"(?P<type>Record|Codeunit|Page|Report|Query|XMLport|Form)\s+(?P<id>\d+)\s*;"
)
_PARAM = re.compile(
    r"(?i)(?:^|[;(])\s*(?:VAR\s+)?(?P<name>[A-Za-z_]\w*)(?:@\d+)?\s*:\s*"
    r"(?P<type>Record|Codeunit|Page|Report|Query|XMLport|Form)\s+(?P<id>\d+)"
)
_TYPES = {
    "record": "table", "codeunit": "codeunit", "page": "page",
    "report": "report", "query": "query", "xmlport": "xmlport",
    "form": "form",
}


def scoped_declarations(lines: list[str]) -> dict:
    """Build procedure-specific declaration maps using original source lines."""
    starts: list[tuple[int, str]] = []
    for number, line in enumerate(lines, 1):
        match = _PROC.search(line)
        if match:
            starts.append((number, match["name"]))
    procedures: dict[int, str | None] = {}
    by_scope: dict[str | None, dict[str, list[dict]]] = {None: {}}
    active: str | None = None
    start_positions = dict(starts)
    for number, line in enumerate(lines, 1):
        if number in start_positions:
            active = start_positions[number]
            by_scope.setdefault(active, {})
            header = line
            for param in _PARAM.finditer(header[header.index("(")+1:]):
                sym = {
                    "symbol": param["name"],
                    "object_type": _TYPES[param["type"].lower()],
                    "object_id": param["id"], "line": number,
                    "scope": active, "role": "parameter",
                }
                by_scope[active].setdefault(param["name"].lower(), []).append(sym)
        procedures[number] = active
        found = _DECL.search(line)
        if found:
            sym = {
                "symbol": found["name"],
                "object_type": _TYPES[found["type"].lower()],
                "object_id": found["id"], "line": number,
                "scope": active,
                "role": "global" if active is None else "local",
            }
            by_scope.setdefault(active, {}).setdefault(found["name"].lower(), []).append(sym)
    return {"scopes": by_scope, "procedure_at_line": procedures,
            "procedure_starts": starts}


def resolve_receiver(scopes: dict, name: str, line: int) -> dict:
    """Return only unambiguous local/parameter or global symbol assignments."""
    procedure = scopes["procedure_at_line"].get(line)
    local = scopes["scopes"].get(procedure, {}).get(name.lower(), []) if procedure else []
    globals_ = scopes["scopes"].get(None, {}).get(name.lower(), [])
    candidates = local if local else globals_
    return {
        "procedure": procedure,
        "candidates": candidates,
        "status": ("resolved" if len(candidates) == 1 else
                   "ambiguous_in_scope" if len(candidates) > 1 else
                   "unresolved_in_scope"),
        "shadowed_global": bool(local and globals_),
    }
