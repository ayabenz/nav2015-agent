"""Entity-first reverse NAV dependency discovery with original-source witnesses.

A model supplies a previously discovered Table identity. We enumerate indexed
readers/writers without requiring their names to resemble the user's question.
The client selects which candidates to explore; no business answer is generated.
"""
from __future__ import annotations

import re
from pathlib import Path

from .agent_contract import call_tool

_TABLE = re.compile(r"(?i)^Table\s*(\d+)$")
_OBJECT = re.compile(r"(?i)^(Table|Page|Codeunit|Report|Query|XMLport|Form|Dataport)\s*(\d+)(?:\.([A-Za-z_]\w*))?$")
_ORIGIN_PRIORITY = {
    "CUSTOM": 0, "ADDED": 1, "CHANGED": 2, "MODIFIED_STANDARD": 3,
    "STANDARD_UNCHANGED": 4,
}


def _source_witness(company: str, identity: str, table_no: str,
                    data_dir: str, max_lines: int = 16) -> dict:
    """Return cited original C/AL, if accessible; no invented field lineage."""
    match = _OBJECT.fullmatch(identity)
    if match is None:
        return {"status": "unresolved_identity"}
    tool = "get_procedure_source" if match.group(3) else "get_object_source"
    args = {"company": company, "target": identity, "data_dir": data_dir,
            "max_chars": 16000}
    try:
        response = call_tool(tool, args)
    except (ValueError, OSError) as exc:
        return {"status": "source_unavailable", "reason": type(exc).__name__}
    if response.get("status") != "success" or not isinstance(response.get("result"), dict):
        return {"status": "source_unavailable"}
    result = response["result"]
    source_text = result.get("source")
    if not isinstance(source_text, str):
        return {"status": "source_unavailable"}
    lines = []
    for line in source_text.splitlines():
        item = re.match(r"^\s*(\d+):\s?(.*)$", line)
        if item:
            lines.append((int(item.group(1)), item.group(2)))
    # Discover variable identities by typed declarations, independent of
    # their names (e.g. LLocation, WarehouseRec, arbitrary custom names).
    variable_names = []
    for _, statement in lines:
        match_record = re.search(
            rf"(?i)\b([A-Za-z_]\w*)(?:@\d+)?\s*:\s*Record\s+{re.escape(table_no)}\b",
            statement,
        )
        if match_record:
            variable_names.append(match_record.group(1))
    selected: set[int] = set()
    for idx, (_, statement) in enumerate(lines):
        if re.search(rf"(?i)\bRecord\s+{re.escape(table_no)}\b", statement):
            selected.add(idx)
        for name in variable_names:
            if re.search(rf"(?i)\b{re.escape(name)}\s*(?:\.|\b)", statement):
                for nearby in range(max(0, idx - 1), min(len(lines), idx + 3)):
                    selected.add(nearby)
                break
    # Unresolved implicit Rec/SourceTable bindings are not claimed proven.
    # A procedure may include the evidence after max_chars; mark incomplete.
    snippets = [
        {"line": lines[i][0], "statement": lines[i][1],
         "citation": f"datascrip.zip!/{result.get('source_file', '').split('!/')[-1]}:{lines[i][0]}"}
        for i in sorted(selected)[:max_lines]
    ]
    return {
        "status": "source_span_verified" if snippets else "source_read_without_direct_witness",
        "source_sha256": result.get("source_sha256"),
        "source_file": result.get("source_file"),
        "source_citation": result.get("source_citation"),
        "statements": snippets,
        "source_truncated": bool(result.get("truncated")),
        "runtime_verified": False,
    }



def _source_only_relation_candidates(table_no: str, data_dir: str,
                                     max_index_hits: int = 3000) -> list[dict]:
    """Recover typed Record references from original source when graph DB is absent.

    Search an SHA-bound FTS derivative, then re-read exact original ZIP lines
    for each accepted candidate. This is structural discovery, not a proven
    reader/writer or complete table-field data flow.
    """
    import hashlib
    import sqlite3
    from zipfile import ZipFile

    from .universal_retrieval import build_source_index
    index = build_source_index(data_dir)
    if index.get("status") != "ready":
        return []
    expression = '"record" AND "' + table_no + '"'
    with sqlite3.connect(index["index_path"]) as db:
        matches = db.execute(
            "SELECT o.path,e.line,COALESCE(p.name,'') "
            "FROM evidence_fts JOIN evidence e ON e.id=evidence_fts.rowid "
            "JOIN source_objects o ON o.id=e.object_id "
            "LEFT JOIN procedures p ON p.id=e.procedure_id "
            "WHERE evidence_fts MATCH ? ORDER BY o.path,e.line LIMIT ?",
            (expression, max_index_hits),
        ).fetchall()
    original = Path(data_dir) / "input/datascrip/datascrip.zip"
    candidates: dict[str, dict] = {}
    with ZipFile(original) as archive:
        previous_path, previous_lines, previous_sha = None, None, None
        for path, line_number, procedure in matches:
            found = re.fullmatch(
                r"(?i)(table|page|codeunit|report|query|xmlport|form|dataport)/[a-z]+(\d+)\.txt",
                path,
            )
            if not found:
                continue
            if path != previous_path:
                with archive.open(path) as stream:
                    member = stream.read()
                previous_lines = member.decode("utf-8-sig", "replace").splitlines()
                previous_sha = hashlib.sha256(member).hexdigest()
                previous_path = path
            source_lines, sha = previous_lines, previous_sha
            if not 1 <= line_number <= len(source_lines):
                continue
            statement = source_lines[line_number - 1]
            # Match only a typed declaration, never mere FTS token proximity.
            if not re.search(rf"(?i)\bRecord\s+{re.escape(table_no)}\b", statement):
                continue
            identity = f"{found.group(1).title()} {found.group(2)}"
            if procedure:
                identity += "." + procedure
            candidate = candidates.setdefault(identity, {
                "identity": identity,
                "origin": "SOURCE_DERIVED",
                "operations": ["TYPED_REFERENCE"],
                "indexed_table_identity": f"Table {table_no}",
                "indexed_relation_only": False,
                "source_witness": {
                    "status": "source_span_verified",
                    "source_sha256": sha,
                    "source_file": "datascrip.zip!/" + path,
                    "source_citation": f"datascrip.zip!/{path}:{line_number}",
                    "statements": [],
                    "runtime_verified": False,
                    "source_truncated": False,
                },
            })
            if len(candidate["source_witness"]["statements"]) < 8:
                candidate["source_witness"]["statements"].append({
                    "line": line_number,
                    "statement": statement,
                    "citation": f"datascrip.zip!/{path}:{line_number}",
                })
    return list(candidates.values())

def discover_entity_relations(
    table: str, *, company: str = "datascrip", data_dir: str = "data",
    query: str = "", offset: int = 0, limit: int = 12,
    with_source: bool = True,
) -> dict:
    """Reverse-read/write discovery; pagination never drops non-lexical objects."""
    found = _TABLE.fullmatch(table.strip()) if isinstance(table, str) else None
    if found is None:
        return {"status": "invalid_table_identity", "candidates": []}
    if (type(limit) is not int or not 1 <= limit <= 40 or
            type(offset) is not int or offset < 0 or
            not isinstance(query, str) or len(query) > 300):
        return {"status": "invalid_request", "candidates": []}
    canonical = f"Table {found.group(1)}"
    try:
        raw = call_tool("get_table_usage", {
            "company": company, "target": canonical, "data_dir": data_dir,
        })
        evidence = (raw.get("result") or {}).get("evidence") or []
    except (ValueError, OSError):
        evidence = []
    source_only = []
    if not evidence:
        try:
            source_only = _source_only_relation_candidates(found.group(1), data_dir)
        except (OSError, ValueError):
            source_only = []
    if not evidence and not source_only:
        return {"status": "no_indexed_relations", "table": canonical, "candidates": []}
    # A hit remains even if its name has zero lexical overlap with the query.
    grouped: dict[str, dict] = {}
    for edge in evidence:
        identity = edge.get("src")
        if not isinstance(identity, str) or not _OBJECT.fullmatch(identity):
            continue
        candidate = grouped.setdefault(identity, {
            "identity": identity, "origin": edge.get("src_origin") or "UNKNOWN",
            "operations": [], "indexed_table_identity": canonical,
            "indexed_relation_only": True,
        })
        operation = edge.get("usage")
        if operation and operation not in candidate["operations"]:
            candidate["operations"].append(operation)
    for candidate in source_only:
        grouped.setdefault(candidate["identity"], candidate)
    words = [w.casefold() for w in re.findall(r"[\w]+", query) if len(w) >= 3]
    def sort_key(item: dict):
        name = item["identity"].casefold()
        similarity = sum(token in name for token in words)
        return (-similarity,
                _ORIGIN_PRIORITY.get(item["origin"], 5),
                item["identity"].casefold())
    ordered = sorted(grouped.values(), key=sort_key)
    window = ordered[offset:offset + limit]
    if with_source:
        for candidate in window:
            if "source_witness" in candidate:
                continue
            candidate["source_witness"] = _source_witness(
                company, candidate["identity"], found.group(1), data_dir
            )
    return {
        "status": "success", "table": canonical,
        "query": query, "total_candidates": len(ordered),
        "offset": offset, "returned": len(window),
        "next_offset": offset + len(window) if offset + len(window) < len(ordered) else None,
        "candidates": window, "runtime_verified": False,
        "complete_relation_coverage": False,
        "source_witnesses_required_for_claims": True,
        "model_selects_next_object": True,
    }
