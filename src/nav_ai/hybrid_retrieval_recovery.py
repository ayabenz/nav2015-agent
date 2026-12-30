"""Bounded, index-backed morphology recovery for NAV source symbol discovery.

This only proposes hypotheses already present in the immutable symbol index.
It cannot assert execution, field lineage, business categories, or answer quality.
No business-specific aliases, object IDs, or question/answer mapping.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

from .object_resolver import normalize

_MAX_TERMS = 12
_MAX_ROWS = 20000
_MAX_OUTPUT = 120
_MIN_ROOT = 4


def lexical_root(token: str) -> str:
    """Conservative suffix folding, used symmetrically on query and source."""
    if len(token) < 5 or not token.isascii() or not token.isalpha():
        return token
    if token.endswith("ies") and len(token) >= 7:
        return token[:-3] + "y"
    for suffix in ("ingly", "ation", "ments", "ment", "ing", "ied", "ed", "es", "s"):
        if token.endswith(suffix) and len(token) - len(suffix) >= 4:
            stem = token[:-len(suffix)]
            if suffix in ("ing", "ed") and len(stem) >= 5 and stem[-1] == stem[-2]:
                stem = stem[:-1]
            return stem
    if token.endswith("e") and len(token) >= 6:
        return token[:-1]
    return token


def matched_query_tokens(label: str, query_tokens: set[str]) -> set[str]:
    """Evidence-oriented surface/inflection coverage, not embedding similarity."""
    words = normalize(label).split()
    compact = "".join(words)
    roots = {lexical_root(word) for word in words}
    return {token for token in query_tokens
            if lexical_root(token) in roots
            or (len(lexical_root(token)) >= 5
                and lexical_root(token) in compact)}


def recover_indexed_symbols(company: str, query: str, *, data_dir: str,
                            ignored_terms: set[str] | frozenset[str] = frozenset(),
                            object_type: str | None = None,
                            limit: int = _MAX_OUTPUT) -> dict:
    """Retrieve additional hypotheses by source-name roots; fail closed on caps."""
    tokens = set(normalize(query).split())
    focus = {t for t in tokens if len(t) >= 4 and t not in ignored_terms}
    roots = sorted({lexical_root(t) for t in focus
                    if len(lexical_root(t)) >= _MIN_ROOT},
                   key=lambda v: (-len(v), v))[:_MAX_TERMS]
    if len(roots) < 2:
        return {"status": "not_applicable", "candidates": [], "truncated": False,
                "method": "indexed_morphology_v1"}
    path = Path(data_dir) / "search" / company / "search.db"
    if not path.is_file():
        return {"status": "index_missing", "candidates": [], "truncated": False,
                "method": "indexed_morphology_v1"}
    try:
        with sqlite3.connect(f"file:{path.resolve().as_posix()}?mode=ro", uri=True) as db:
            columns = {row[1] for row in db.execute("PRAGMA table_info(symbols)")}
            has_signature = "detail" in columns
            where = ["kind IN ('object','procedure','trigger')", "source_file IS NOT NULL"]
            args: list[str] = []
            if object_type:
                where.append("object_type=? COLLATE NOCASE")
                args.append(object_type)
            searchable = ("name", "object_name", "detail") if has_signature else (
                "name", "object_name")
            where.append("(" + " OR ".join(
                "(" + " OR ".join(
                    f"instr(lower({field}), ?) > 0" for field in searchable
                ) + ")"
                for _ in roots) + ")")
            for root in roots:
                args.extend(root for _ in searchable)
            signature_column = "detail" if has_signature else "''"
            rows = db.execute(
                "SELECT kind,name,object_type,object_id,object_name,source_file,line,"
                + signature_column + " FROM symbols WHERE " + " AND ".join(where) +
                " ORDER BY object_type,object_id,kind,name LIMIT ?",
                [*args, _MAX_ROWS + 1],
            ).fetchall()
    except sqlite3.DatabaseError:
        return {"status": "index_unavailable", "candidates": [],
                "truncated": False, "method": "indexed_morphology_v1"}
    # If bounded search could exclude better candidates, never claim exhaustive
    # discovery. Return no additions rather than a biased prefix of the index.
    if len(rows) > _MAX_ROWS:
        return {"status": "budget_exhausted", "candidates": [],
                "truncated": True, "method": "indexed_morphology_v1"}
    candidates = {}
    for kind, name, typ, oid, object_name, source_file, line, signature in rows:
        label_hits = matched_query_tokens(name, focus)
        object_hits = matched_query_tokens(object_name or "", focus)
        signature_hits = matched_query_tokens((signature or "")[:4096], focus)
        covered = label_hits | object_hits | signature_hits
        if len({lexical_root(t) for t in covered}) < 2:
            continue
        identity = f"{typ} {oid}" + (f".{name}" if kind == "procedure" else "")
        score = min(64, 24 + 6 * len({lexical_root(t) for t in label_hits})
                    + 3 * len({lexical_root(t) for t in object_hits})
                    + 2 * len({lexical_root(t) for t in signature_hits}))
        item = {
            "identity": identity, "object_identity": f"{typ} {oid}",
            "name": name, "object_name": object_name, "kind": kind,
            "score": score, "match_reason": "indexed_morphology_recovery",
            "source_file": source_file, "line": line,
            "recovery_evidence": {
                "matched_terms": sorted(covered),
                "source_name_match": sorted(label_hits),
                "object_name_match": sorted(object_hits),
                "signature_match": sorted(signature_hits),
                "signature_indexed": bool(signature),
                "signature_source_line_independently_attested": False,
                "causal_claim_verified": False,
            },
            "provenance": {
                "origin": "indexed_source", "scope": company, "version": "1",
                "validated": True, "source_file": source_file, "line": line,
                "alias_origin": (
                    "source_signature_inflection" if signature_hits else
                    "source_name_inflection"),
            },
        }
        candidates.setdefault(identity, item)
    ranked = sorted(candidates.values(), key=lambda c: (
        -len(c["recovery_evidence"]["source_name_match"]),
        -len(c["recovery_evidence"]["signature_match"]),
        -len(c["recovery_evidence"]["matched_terms"]),
        -c["score"], c["identity"]))
    return {"status": "found" if ranked else "no_morphology_match",
            "candidates": ranked[:max(1, min(limit, _MAX_OUTPUT))],
            "truncated": len(ranked) > max(1, min(limit, _MAX_OUTPUT)),
            "method": "indexed_morphology_v1",
            "total_ranked": len(ranked),
            "limitations": "indexed names and procedure signatures only, no source-body or causal proof"}


def source_concept_coherence(groups: list[str], *, identity_terms: set[str],
                             statement_terms: set[str]) -> dict:
    """Rank candidate *context*, never assert a causal/business fact.

    Keep each caller-supplied concept expression distinct: unrelated individual
    term matches spread across one procedure must not outweigh a coherent
    source identity plus executable statements. No NAV object, domain or
    business vocabulary is hardcoded.
    """
    if len(groups) > 13:
        raise ValueError("Too many source concept groups")
    identity = {lexical_root(t) for t in identity_terms}
    statements = {lexical_root(t) for t in statement_terms}
    observed = identity | statements
    components = []
    best = 0.0
    for expression in groups:
        if not isinstance(expression, str) or len(expression) > 256:
            raise ValueError("Invalid concept expression")
        roots = {lexical_root(t) for t in normalize(expression).split()
                 if len(t) >= 3}
        if len(roots) < 2:
            continue
        matched = roots & observed
        if len(matched) < 2:
            continue
        coverage = len(matched) / len(roots)
        # Rank a full concept expression ahead of a weak partial overlap,
        # but keep the score bounded regardless of query length.
        strength = coverage * min(1.0, len(matched) / 3)
        best = max(best, strength)
        components.append({
            "group_term_count": len(roots),
            "matched_count": len(matched),
            "matched_identity_terms": sorted(roots & identity),
            "matched_statement_terms": sorted(roots & statements),
            "coverage": round(coverage, 4),
        })
    return {
        "score": round(best * 24, 4),
        "matched_groups": components,
        "source_scope": "source_attested_identity_and_executable_statement_tokens",
        "causal_claim_verified": False,
        "process_context_verified": False,
    }
