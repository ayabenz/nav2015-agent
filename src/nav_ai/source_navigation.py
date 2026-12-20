"""Conservative NAV cross-object symbol and call-reference navigation.

Resolve declarations and explicit C/AL object references into source identity
hints. A syntactically valid edge is not proof that a branch ran in production.
"""
from __future__ import annotations

import re

from .scoped_symbols import scoped_declarations, resolve_receiver

_OBJECT = re.compile(r"(?i)^(codeunit|table|page|report|query|xmlport|form|dataport|menusuite)/[A-Za-z]+\d+\.txt$")
_DECLARE = re.compile(r"""(?im)^\s*(?P<variable>[A-Za-z_][\w]*)(?:@\d+)?\s*:\s*
(?P<type>Record|Codeunit|Page|Report|Query|XMLport|Form)\s+(?P<id>\d+)\s*;""", re.X)
_EXPLICIT = re.compile(r"(?i)\b(?P<type>Codeunit|Table|Page|Report|Query|XMLport)\s*::\s*(?P<identity>[A-Za-z_][\w]*|\d+)")
_RUN = re.compile(r"(?i)\b(?P<type>CODEUNIT|REPORT|PAGE|XMLPORT)\s*\.\s*RUN(?:MODAL)?\s*\(\s*(?P<id>\d+)")
_REFERENCE = re.compile(r"\b(?P<receiver>[A-Za-z_]\w*)\s*\.\s*(?P<operation>[A-Za-z_]\w*)\s*(?:\(|;)")
_OBJECT_TYPE = {"record": "table", "table": "table", "codeunit": "codeunit", "page": "page",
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
    # Local and parameter declarations override globals, but never leak across
    # unrelated procedures. Source-only symbol scope is not CFG reachability.
    scoped = scoped_declarations(lines)
    declarations = [
        {**entry, "citation": f"datascrip.zip!/{source_path}:{entry['line']}"}
        for name_map in scoped["scopes"].values()
        for candidates in name_map.values()
        for entry in candidates
    ]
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
            "caller_procedure": scoped["procedure_at_line"].get(line_number),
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
            scope = resolve_receiver(scoped, receiver, number)
            matches = scope["candidates"]
            if scope["status"] == "resolved":
                item = matches[0]
                append(number, "typed_member_access", item["object_type"],
                       item["object_id"], receiver, ref["operation"],
                       confidence="scope_resolved_" + item["role"])
            elif scope["status"] == "ambiguous_in_scope":
                append(number, "ambiguous_symbol", None, None, receiver, ref["operation"],
                       confidence="multiple_declarations_same_scope")
    return {
        "status": "success",
        "source_path": source_path, "source_sha256": source_sha256,
        "declarations": declarations[:120],
        "edges": edges, "edges_truncated": len(edges) >= max_edges,
        "scope": "procedure_scoped_symbol_resolution_no_CFG_no_interprocedural_VAR",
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


def expand_related_sources(
    links: dict, archive_path: str, index_path: str,
    terms: list[str], source_archive_sha256: str,
    max_objects: int = 5, max_lines_per_object: int = 4,
) -> dict:
    """Retrieve original source from referenced objects (one bounded hop).

    Unlike matching only the initial object, this follows typed Record/Codeunit
    references into their original source. It does not imply a feasible CALL
    path or runtime entity membership.
    """
    import hashlib
    import sqlite3
    from zipfile import ZipFile

    targets = {}
    for edge in links.get("edges", []):
        target = edge.get("target_object")
        if not target or target in targets:
            continue
        found = re.fullmatch(r"(?i)(codeunit|table|page|report|query|xmlport|form)(\d+)", target)
        if not found:
            continue
        typ = found.group(1).lower()
        number = found.group(2)
        targets[target] = (f"{typ}/{typ.title()}{number}.txt", edge)
        if len(targets) >= max_objects:
            break
    if not targets or not terms:
        return {"status": "no_links", "evidence": [], "objects_considered": len(targets)}
    searchable = [t for t in terms if re.fullmatch(r"[A-Za-z_0-9]{2,80}", t)]
    if not searchable:
        return {"status": "no_terms", "evidence": [], "objects_considered": len(targets)}
    expression = " OR ".join('"' + word.replace('"', '""') + '"' for word in searchable[:20])
    result = []
    with sqlite3.connect(index_path) as db, ZipFile(archive_path) as archive:
        stored = db.execute("SELECT value FROM metadata WHERE key='source_sha256'").fetchone()
        if not stored or stored[0] != source_archive_sha256:
            return {"status": "generation_mismatch", "evidence": [], "objects_considered": 0}
        members = set(archive.namelist())
        for target, (path, edge) in targets.items():
            if path not in members:
                continue
            matches = db.execute(
                "SELECT e.line,COALESCE(p.name,'') FROM evidence_fts "
                "JOIN evidence e ON e.id=evidence_fts.rowid "
                "JOIN source_objects o ON o.id=e.object_id "
                "LEFT JOIN procedures p ON p.id=e.procedure_id "
                "WHERE o.path=? AND evidence_fts MATCH ? "
                "ORDER BY bm25(evidence_fts) LIMIT ?",
                (path, expression, max_lines_per_object),
            ).fetchall()
            if not matches:
                continue
            with archive.open(path) as reader:
                member = reader.read()
            lines = member.decode("utf-8-sig", "replace").splitlines()
            member_sha = hashlib.sha256(member).hexdigest()
            for line, proc in matches:
                if line < 1 or line > len(lines):
                    continue
                result.append({
                    "path": path, "line": line, "procedure": proc,
                    "statement": lines[line - 1],
                    "source_sha256": member_sha,
                    "source_archive_sha256": source_archive_sha256,
                    "source_citation": f"datascrip.zip!/{path}:{line}",
                    "linked_from": edge["citation"],
                    "link_kind": edge["kind"],
                    "verified": True, "runtime_verified": False,
                    "call_path_verified": False, "branch_feasibility_verified": False,
                })
    return {"status": "linked_evidence" if result else "no_matching_related_source",
            "evidence": result,
            "objects_considered": len(targets),
            "source_generation_verified": True,
            "semantic_relation_verified": False}
