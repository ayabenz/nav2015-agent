"""Conservative NAV cross-object symbol and call-reference navigation.

Resolve declarations and explicit C/AL object references into source identity
hints. A syntactically valid edge is not proof that a branch ran in production.
"""
from __future__ import annotations

import re
from pathlib import PurePosixPath

_OBJECT = re.compile(r"(?i)^(codeunit|table|page|report|query|xmlport|form|dataport|menusuite)/[A-Za-z]+\d+\.txt$")
_DECLARE = re.compile(r"""(?im)^\s*(?P<variable>[A-Za-z_][\w]*)(?:@\d+)?\s*:\s*
(?P<type>Record|Codeunit|Page|Report|Query|XMLport|Form)\s+(?P<id>\d+)\s*;""", re.X)
_EXPLICIT = re.compile(r"(?i)\b(?P<type>Codeunit|Table|Page|Report|Query|XMLport)\s*::\s*(?P<identity>[A-Za-z_][\w]*|\d+)")
_RUN = re.compile(r"(?i)\b(?P<type>CODEUNIT|REPORT|PAGE|XMLPORT)\s*\.\s*RUN(?:MODAL)?\s*\(\s*(?P<id>\d+)")
_REFERENCE = re.compile(r"\b(?P<receiver>[A-Za-z_]\w*)\s*\.\s*(?P<operation>[A-Za-z_]\w*)\s*(?:\(|;)")
_OBJECT_TYPE = {"record": "table", "codeunit": "codeunit", "page": "page",
                "report": "report", "query": "query", "xmlport": "xmlport",
                "form": "form"}


def _strip_strings_comments(statement: str) -> str:
    out, i = [], 0
    while i < len(statement):
        if statement[i:i+2] == "//":
            break
        if statement[i] in ("'", '"'):
            quote = statement[i]
            out.append(" ")
            i += 1
            while i < len(statement):
                if statement[i] == quote:
                    if i+1 < len(statement) and statement[i+1] == quote:
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            continue
        out.append(statement[i])
        i += 1
    return "".join(out)


def source_edges(source_path: str, lines: list[str], source_sha256: str,
                 max_edges: int = 120) -> dict:
    """Return target candidates with exact source pointers and resolution scope."""
    if not _OBJECT.fullmatch(source_path):
        return {"status": "invalid_object", "edges": [], "declarations": []}
    # Object-level C/AL declarations are visible even if the caller procedure
    # has local variables; unresolved shadowing is reported, not guessed away.
    declarations = {}
    for number, line in enumerate(lines, 1):
        match = _DECLARE.search(line)
        if not match:
            continue
        var = match["variable"].lower()
        mapped = _OBJECT_TYPE[match["type"].lower()]
        declarations.setdefault(var, []).append({
            "symbol": match["variable"], "object_type": mapped,
            "object_id": match["id"], "line": number,
            "citation": f"datascrip.zip!/{source_path}:{number}",
        })
    edges = []
    seen = set()

    def append(line_number, kind, obj_type, obj_id, symbol, method="", confidence="declaration_resolved"):
        key = (line_number, kind, obj_type, obj_id, symbol, method)
        if key in seen or len(edges) >= max_edges:
            return
        seen.add(key)
        edges.append({
            "kind": kind, "source_path": source_path, "source_line": line_number,
            "citation": f"datascrip.zip!/{source_path}:{line_number}",
            "source_sha256": source_sha256,
            "target_object": f"{obj_type.title()}{obj_id}" if obj_id else None,
            "receiver": symbol, "method": method,
            "resolution": confidence,
            "runtime_verified": False, "call_path_verified": False,
        })

    for number, line in enumerate(lines, 1):
        code = _strip_strings_comments(line)
        for run in _RUN.finditer(code):
            typ = _OBJECT_TYPE[run["type"].lower()]
            append(number, "explicit_run", typ, run["id"], run.group(0), confidence="literal_target")
        for exp in _EXPLICIT.finditer(code):
            if exp["identity"].isdigit():
                typ = _OBJECT_TYPE[exp["type"].lower()]
                append(number, "explicit_object_ref", typ, exp["identity"], exp.group(0),
                       confidence="literal_target")
        for ref in _REFERENCE.finditer(code):
            receiver = ref["receiver"]
            matches = declarations.get(receiver.lower(), [])
            if len(matches) == 1:
                item = matches[0]
                append(number, "typed_member_access", item["object_type"],
                       item["object_id"], receiver, ref["operation"])
            elif len(matches) > 1:
                append(number, "ambiguous_symbol", None, None, receiver, ref["operation"],
                       confidence="multiple_declarations")
    return {
        "status": "success",
        "source_path": source_path, "source_sha256": source_sha256,
        "declarations": [entry for values in declarations.values() for entry in values][:120],
        "edges": edges, "edges_truncated": len(edges) >= max_edges,
        "scope": "static_object_references_no_CFG_no_interprocedural_VAR",
    }


def navigate_from_evidence(evidence: list[dict], source_loader,
                           max_objects: int = 4, max_edges: int = 30) -> dict:
    """Expand different source object families from verified retrieval hits."""
    seen, results = set(), []
    for item in evidence:
        if not item.get("verified") or item["path"] in seen:
            continue
        seen.add(item["path"])
        if len(seen) > max_objects:
            break
        try:
            lines = source_loader(item["path"])
        except (KeyError, FileNotFoundError, OSError):
            continue
        resolved = source_edges(item["path"], lines, item["source_sha256"], max_edges=max_edges)
        edges = [e for e in resolved["edges"] if e["kind"] in
                 ("explicit_run", "typed_member_access", "explicit_object_ref")]
        results.extend(edges[:max_edges])
        if len(results) >= max_edges:
            break
    return {"status": "hints_only" if results else "no_links",
            "edges": results[:max_edges], "source_objects_scanned": len(seen),
            "source_path_evidence_verified": True,
            "interprocedural_feasibility_verified": False}
