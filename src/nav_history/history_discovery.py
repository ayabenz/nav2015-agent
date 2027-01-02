"""Ranked, source-attested historical C/AL discovery, independent of NAV domain.

Read-only across all immutable source versions. Lexical ranking is discovery
evidence, not semantic validation or proof that a change was deployed.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import unicodedata

# Query tokens are derived from user input; no object IDs or business synonyms.
_MAX_TERMS = 12
_SOURCE_ROWS_PER_PAGE = 100
_OBJECT = re.compile(
    r"(?i)\b(table|codeunit|page|report|query|xmlport|form|dataport|menusuite)\s*([0-9]+)\b"
)
_WORD = re.compile(r"[^\W_][\w]*", re.UNICODE)


def _terms(query: str) -> list[str]:
    query = unicodedata.normalize("NFKC", query)
    terms: list[str] = []
    for word in _WORD.findall(query):
        # Short numeric terms can identify objects; shorter stop words are
        # skipped without maintaining domain-specific natural-language maps.
        if len(word) < 4 and not word.isdigit():
            continue
        word = word.casefold()
        if word not in terms:
            terms.append(word)
        if len(terms) == _MAX_TERMS:
            break
    return terms


def _fts_expression(terms: list[str]) -> str:
    # Quote every user-derived term; no FTS syntax is interpolated unsafely.
    # Prefix retrieval is intentionally only a recall aid, never semantic proof.
    clauses = []
    for term in terms:
        literal = term.replace('"', '""')
        if len(literal) >= 5 and not literal.isdigit():
            clauses.append('"' + literal[:max(4, len(literal) - 3)] + '"*')
        else:
            clauses.append('"' + literal + '"')
    return " OR ".join(clauses)


def discover_source_candidates(
    db: sqlite3.Connection, query: str, *,
    object_key: str = "", limit: int = 20, offset: int = 0,
) -> dict:
    """Return paginated, ranked source-version hits with original SHA evidence.

    Ranking is FTS5 BM25 over all recorded versions; it does not conflate
    a historical version with a currently active or deployed version.
    """
    terms = _terms(query)
    identity = _OBJECT.search(query)
    inferred_key = (
        next(k for k in ("Table", "Codeunit", "Page", "Report", "Query",
                          "XMLport", "Form", "Dataport", "MenuSuite")
             if k.casefold() == identity.group(1).casefold()) + str(int(identity.group(2)))
        if identity else ""
    )
    key_filter = object_key or inferred_key
    if not terms and not key_filter:
        return {"hits": [], "has_more": False, "terms": [],
                "candidate_scope": "no_searchable_terms"}
    # Exact canonical identity may not appear in the exported source body;
    # discover through immutable snapshot mapping instead.
    if key_filter and (not terms or (identity is not None
                                      and terms == _terms(identity.group(0)))):
        rows = db.execute(
            """SELECT DISTINCT m.object_key,m.source_sha256
                 FROM history_fts_sources m
                WHERE m.object_key=?
                ORDER BY m.source_sha256 LIMIT ? OFFSET ?""",
            (key_filter, limit + 1, offset),
        ).fetchall()
        matches = [(row[0], row[1], None) for row in rows]
        strategy = "object_identity"
    else:
        if not terms:
            return {"hits": [], "has_more": False, "terms": [],
                    "candidate_scope": "no_searchable_terms"}
        expression = _fts_expression(terms)
        # FTS ranking is computed before LIMIT/OFFSET across all versions,
        # avoiding arbitrary rowid ordering of the older implementation.
        matches = db.execute(
            """SELECT m.object_key,m.source_sha256,
                      bm25(history_source_fts) AS score
                 FROM history_source_fts f
                 JOIN history_fts_sources m ON m.rowid=f.rowid
                WHERE history_source_fts MATCH ?
                  AND (?='' OR m.object_key=?)
                ORDER BY score ASC,m.object_key,m.source_sha256
                LIMIT ? OFFSET ?""",
            (expression, key_filter, key_filter, limit + 1, offset),
        ).fetchall()
        strategy = "ranked_original_source_fts"
    hits = []
    for key, digest, score in matches[:limit]:
        version = db.execute(
            "SELECT source_data,procedures_json FROM object_versions WHERE source_sha256=?",
            (digest,),
        ).fetchone()
        if version is None or hashlib.sha256(version[0]).hexdigest() != digest:
            raise ValueError("Historical source integrity mismatch")
        source = version[0].decode("utf-8", errors="replace")
        positions = [source.casefold().find(term) for term in terms]
        positions = [position for position in positions if position >= 0]
        center = min(positions) if positions else 0
        start, stop = max(0, center - 80), min(len(source), center + 210)
        commits = db.execute(
            """SELECT s.commit_sha,s.commit_time
                 FROM snapshot_objects o
                 JOIN snapshots s ON s.commit_sha=o.commit_sha
                WHERE o.object_key=? AND o.source_sha256=?
                ORDER BY s.rowid DESC LIMIT 13""",
            (key, digest),
        ).fetchall()
        lexical_matched = [term for term in terms if term in source.casefold()]
        hits.append({
            "matched_query_terms": lexical_matched,
            "missing_query_terms": [term for term in terms
                                    if term not in lexical_matched],
            "query_term_coverage": (
                round(len(lexical_matched) / len(terms), 4) if terms else 1.0
            ),
            "match_type": "source_lexical_only_not_semantic_proof",
            "object_key": key,
            "source_sha256": digest,
            "excerpt": ("..." if start else "") + source[start:stop]
                       + ("..." if stop < len(source) else ""),
            "matching_procedures": [
                name for name in json.loads(version[1])
                if any(term in name.casefold() for term in terms)
            ][:16],
            "snapshot_commits": [row[0] for row in commits[:12]],
            "snapshot_commits_truncated": len(commits) > 12,
            "last_indexed_commit": commits[0][0] if commits else None,
            "last_snapshot_commit_time": commits[0][1] if commits else None,
            "relevance_score": round(float(-score), 6) if score is not None else None,
            "evidence_status": "fulltext_candidate_not_semantic_proof",
            "source_sha256_verified": True,
        })
    return {
        "hits": hits, "has_more": len(matches) > limit,
        "terms": terms, "candidate_scope": strategy,
        "matched_version_count_on_page": len(hits),
        "next_offset": offset + limit if len(matches) > limit else None,
        "runtime_verified": False, "deployment_verified": False,
    }
