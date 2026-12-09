"""Evidence-grounded NAV name resolution using the existing symbol SQLite index.

This module is deliberately read-only and does not affect analyzer fingerprints.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

ABBREVIATIONS = {
    "gen": "general", "jnl": "journal", "whse": "warehouse",
    "purch": "purchase", "cust": "customer", "vend": "vendor",
    "qty": "quantity", "no": "number", "inv": "invoice",
    "rcpt": "receipt", "shpt": "shipment",
}
CANONICAL = re.compile(
    r"^(Table|Page|Codeunit|Report|Query|XMLport|MenuSuite|Form|Dataport)\s+(\d+)(?:\.([A-Za-z_][A-Za-z0-9_]*))?$",
    re.I,
)


def normalize(value: str) -> str:
    """Normalize punctuation and NAV abbreviations without changing source names."""
    tokens = re.findall(r"[a-z0-9]+", value.casefold())
    return " ".join(ABBREVIATIONS.get(token, token) for token in tokens)


def discover(company: str, query: str, data_dir: str = "data", limit: int = 20) -> dict:
    """Return ranked source-index candidates, never silently choose an ambiguous match."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", company):
        raise ValueError("Invalid company identifier")
    if not query.strip() or len(query) > 256:
        raise ValueError("Query must contain 1 to 256 characters")
    limit = max(1, min(int(limit), 50))
    match = CANONICAL.fullmatch(query.strip())
    path = Path(data_dir) / "search" / company / "search.db"
    if not path.is_file():
        return {"status": "index_missing", "query": query, "candidates": []}
    uri = f"file:{path.resolve().as_posix()}?mode=ro"
    with sqlite3.connect(uri, uri=True) as db:
        if match:
            rows = db.execute(
                "SELECT kind,name,object_type,object_id,object_name,source_file,line "
                "FROM symbols WHERE kind='object' AND object_type=? COLLATE NOCASE AND object_id=? LIMIT 2",
                (match.group(1), int(match.group(2))),
            ).fetchall()
        else:
            # Narrow in SQLite before Python scoring; never silently truncate.
            first = normalize(query).split()[0]
            variants = sorted({first} | {a for a, expanded in ABBREVIATIONS.items() if expanded == first})
            predicates = " OR ".join(
                "(instr(lower(name), ?) > 0 OR instr(lower(object_name), ?) > 0)"
                for _ in variants
            )
            args = [value for variant in variants for value in (variant, variant)]
            rows = db.execute(
                "SELECT kind,name,object_type,object_id,object_name,source_file,line "
                "FROM symbols WHERE kind IN ('object','procedure','trigger') "
                f"AND ({predicates}) ORDER BY object_type,object_id,kind,name",
                args,
            ).fetchall()
    needle = normalize(query)
    words = set(needle.split())
    candidates = []
    for kind, name, typ, oid, object_name, source_file, line in rows:
        norm_name = normalize(name)
        norm_object = normalize(object_name or "")
        tokens = set(norm_name.split()) | set(norm_object.split())
        if match:
            score = 100
        elif norm_name == needle:
            score = 100
        elif norm_object == needle:
            score = 90
        elif words and words.issubset(tokens):
            score = 75
        elif needle in norm_name or needle in norm_object:
            score = 60
        else:
            continue
        identity = f"{typ} {oid}" + (f".{name}" if kind == "procedure" else "")
        candidates.append({
            "identity": identity, "object_identity": f"{typ} {oid}",
            "name": name, "object_name": object_name, "kind": kind,
            "score": score, "source_file": source_file, "line": line,
        })
    candidates.sort(key=lambda c: (-c["score"], c["kind"] != "object", c["identity"]))
    candidates = candidates[:limit]
    return {
        "status": "found" if candidates else "not_found",
        "query": query, "normalized_query": needle,
        "candidates": candidates,
        "ambiguous": len(candidates) > 1 and candidates[0]["score"] == candidates[1]["score"],
    }


def resolve_unique(company: str, target: str, data_dir: str = "data", kind: str | None = None) -> str:
    """Resolve unique top-ranked identity or fail closed with evidence-based options."""
    if CANONICAL.fullmatch(target.strip()):
        return target.strip()
    result = discover(company, target, data_dir=data_dir)
    candidates = [c for c in result["candidates"] if kind is None or c["kind"] == kind]
    if not candidates:
        raise ValueError(f"NAV target {target!r} not found in indexed source ({result['status']})")
    top = candidates[0]
    if len(candidates) > 1 and candidates[1]["score"] == top["score"]:
        options = ", ".join(f"{c['identity']} ({c['name']})" for c in candidates[:5])
        raise ValueError(f"Ambiguous NAV target {target!r}; candidates: {options}")
    return top["identity"]
