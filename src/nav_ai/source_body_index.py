"""Immutable full C/AL procedure/trigger body index and bounded source-backed retrieval.

Source content is indexed once at build time; query time never scans or
truncates the symbol table to choose objects. Every returned line is reread
from the canonical original NAV source, and hashes are checked.
"""
from __future__ import annotations

from functools import lru_cache
from math import log
from pathlib import Path
import argparse
import hashlib
import os
import re
import sqlite3

from .analysis.parser import parse_nav_text, split_objects
import zipfile


def iter_objects(path: Path):
    """Yield original NAV source blocks without importing pandas/analysis CLI."""
    path = Path(path)
    if path.is_dir():
        for item in sorted(path.rglob("*.txt")):
            yield from _objects_in_member(item.name, _decode_nav_member(item.read_bytes()))
        for archive in sorted(path.rglob("*.zip")):
            yield from iter_objects(archive)
    elif path.suffix.casefold() == ".zip":
        with zipfile.ZipFile(path) as zf:
            for member in sorted(zf.namelist()):
                if member.casefold().endswith(".txt"):
                    yield from _objects_in_member(
                        member, _decode_nav_member(zf.read(member)))
    else:
        yield from _objects_in_member(
            path.name, _decode_nav_member(path.read_bytes()))


def _objects_in_member(member: str, text: str):
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    prev, line = 0, 1
    for match, body in split_objects(text):
        line += text.count("\n", prev, match.start())
        prev = match.start()
        yield member, line, _canonical_object_text(body)

from .hybrid_retrieval_recovery import lexical_root, matched_query_tokens, source_concept_coherence
from .object_resolver import normalize
from .semantic_relationships import _sanitized_lines
from .statement_locality import statement_locality
from .direct_guarded_effects import direct_guarded_effects, select_relevant_direct_guards

_SCHEMA_VERSION = "nav-source-body-fts-v4"
_MAX_FTS_HITS = 800
_MAX_EVIDENCE_ROWS = 8
_MAX_QUERY_TOKENS = 18
_CONDITION = re.compile(r"\b(?:IF|CASE|TESTFIELD|FIELDERROR|SETFILTER|SETRANGE)\b", re.I)
_EFFECT = re.compile(r":=|[+\-*/]=|\b(?:ERROR|VALIDATE|INSERT|MODIFY|DELETE|RENAME|EXIT)\b", re.I)
_STATEMENT = re.compile(r":=|[+\-*/]=|\b(?:IF|CASE|TESTFIELD|FIELDERROR|SETFILTER|SETRANGE|ERROR|VALIDATE|INSERT|MODIFY|DELETE|RENAME|EXIT|FINDFIRST|FINDSET)\b", re.I)
_STOP = frozenset({
    "what", "when", "where", "which", "how", "does", "will", "would", "should",
    "with", "without", "from", "after", "before", "then", "they", "these",
    "that", "this", "into", "have", "has", "been", "were", "are", "was",
    "and", "the", "for", "its", "any", "all", "their", "who", "why",
    "apa", "apakah", "bagaimana", "kapan", "yang", "dengan", "untuk",
    "dari", "dalam", "saat", "ketika", "jika", "maka", "pada", "atau",
    "serta", "akan", "sudah", "belum", "agar", "oleh", "setelah", "sebelum",
    "terjadi", "sistem", "proses", "kode", "nilai",
})


def _sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


@lru_cache(maxsize=8)
def _file_sha(path: str, size: int, mtime: int) -> str:
    return _sha(Path(path))


def _canonical_object_text(text: str) -> str:
    """Normalize only transport line endings for cross-reader identity checks."""
    return text.replace("\r\n", "\n").replace("\r", "\n").strip()


def _decode_nav_member(payload: bytes) -> str:
    """Use the same per-line encoding fallback as original-source auditing."""
    from .source_audit import _decode_line
    lines, encoding = [], None
    for number, raw in enumerate(payload.splitlines(keepends=True), 1):
        decoded, encoding = _decode_line(raw, number, encoding)
        lines.append(decoded)
    return "".join(lines)


def _roots(value: str) -> str:
    return " ".join(lexical_root(token) for token in normalize(value).split()
                    if len(token) >= 3)


def _trigger_units(parsed: dict, text: str):
    # Share the bounded balanced C/AL trigger extractor, not a trigger-name map.
    from .source_body_retrieval import _trigger_bodies
    bodies, partial = _trigger_bodies(parsed, text)
    return bodies, partial


def build_source_body_index(source: Path, dest: Path) -> dict:
    """Atomically produce a content-based FTS5 index from original NAV exports."""
    source, dest = Path(source), Path(dest)
    if not source.is_file() and not source.is_dir():
        raise FileNotFoundError(source)
    dest.parent.mkdir(parents=True, exist_ok=True)
    archive_sha = _sha(source) if source.is_file() else None
    tmp = dest.with_name(dest.name + ".building")
    tmp.unlink(missing_ok=True)
    object_count, unit_count, incomplete_triggers, window_count = 0, 0, 0, 0
    try:
        with sqlite3.connect(tmp) as db:
            db.execute("PRAGMA journal_mode=DELETE")
            db.execute("PRAGMA synchronous=FULL")
            db.executescript("""
                CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
                CREATE TABLE units(
                    id INTEGER PRIMARY KEY, object_type TEXT NOT NULL,
                    object_id INTEGER NOT NULL, procedure TEXT NOT NULL,
                    unit_kind TEXT NOT NULL, original_member TEXT NOT NULL,
                    object_source_start INTEGER NOT NULL,
                    procedure_start INTEGER NOT NULL,
                    object_sha256 TEXT NOT NULL
                );
                CREATE VIRTUAL TABLE body_fts USING fts5(
                    name_terms, body_terms, tokenize='unicode61'
                );
                CREATE VIRTUAL TABLE body_vocab USING fts5vocab(body_fts,'row');
                CREATE INDEX ix_units_obj ON units(object_type,object_id);
                CREATE TABLE source_windows(id INTEGER PRIMARY KEY, unit_id INTEGER NOT NULL,
                    source_line INTEGER NOT NULL);
                CREATE VIRTUAL TABLE source_window_fts USING fts5(
                    context_terms, tokenize='unicode61');
            """)
            db.executemany("INSERT INTO metadata VALUES (?,?)", [
                ("schema", _SCHEMA_VERSION),
                ("source_sha256", archive_sha or ""),
                ("source_name", source.name),
            ])
            for member, first_line, block in iter_objects(source):
                try:
                    parsed = parse_nav_text(block, member)
                except ValueError:
                    continue
                obj = parsed["object"]
                object_count += 1
                triggers, incomplete = _trigger_units(parsed, block)
                incomplete_triggers += int(incomplete)
                units = [{**p, "kind": "procedure"} for p in parsed["procedures"]] + triggers
                obj_hash = hashlib.sha256(block.encode("utf-8")).hexdigest()
                for unit in units:
                    raw = unit["raw"]
                    # Treat comments as non-executable text for matching.
                    start_line = unit["line_start"]
                    prefixed = "\n".join(
                        f"{start_line+i}: {line}"
                        for i, line in enumerate(raw.splitlines()))
                    clean = "\n".join(line for _, line in _sanitized_lines(prefixed))
                    name_terms = _roots(
                        f'{obj["name"]} {unit["name"]} {unit.get("signature", "")}'
                    )
                    body_terms = _roots(clean)
                    db.execute(
                        "INSERT INTO units(object_type,object_id,procedure,unit_kind,"
                        "original_member,object_source_start,procedure_start,object_sha256)"
                        " VALUES(?,?,?,?,?,?,?,?)",
                        (obj["type"], obj["id"], unit["name"], unit["kind"],
                         member, first_line, start_line, obj_hash))
                    rid = db.execute("SELECT last_insert_rowid()").fetchone()[0]
                    db.execute("INSERT INTO body_fts(rowid,name_terms,body_terms) "
                               "VALUES(?,?,?)", (rid, name_terms, body_terms))
                    # A local source-index row cannot join distant branches of
                    # one large procedure: only an executable statement and
                    # its immediately neighboring source lines are indexed.
                    # Structural execution is not inferred from this proximity.
                    source_lines = list(_sanitized_lines(prefixed))
                    for j, (at_line, statement) in enumerate(source_lines):
                        if not _STATEMENT.search(statement):
                            continue
                        context = " ".join(
                            body for _, body in source_lines[max(0,j-1):j+2])
                        context_roots = _roots(context)
                        if not context_roots:
                            continue
                        window_count += 1
                        db.execute("INSERT INTO source_windows(id,unit_id,source_line) VALUES(?,?,?)",
                                   (window_count, rid, at_line))
                        db.execute("INSERT INTO source_window_fts(rowid,context_terms) VALUES(?,?)",
                                   (window_count, context_roots))
                    unit_count += 1
            db.executemany("INSERT INTO metadata VALUES (?,?)", [
                ("object_count", str(object_count)),
                ("unit_count", str(unit_count)),
                ("source_window_count", str(window_count)),
                ("incomplete_trigger_objects", str(incomplete_triggers)),
            ])
            db.execute("INSERT INTO body_fts(body_fts) VALUES('optimize')")
            db.execute("INSERT INTO source_window_fts(source_window_fts) VALUES('optimize')")
            db.commit()
        os.replace(tmp, dest)
    finally:
        tmp.unlink(missing_ok=True)
    return {"schema": _SCHEMA_VERSION, "object_count": object_count,
            "unit_count": unit_count, "source_window_count": window_count,
            "source_sha256": archive_sha,
            "incomplete_trigger_objects": incomplete_triggers,
            "path": str(dest)}


def select_diverse_source_candidates(ordered: list[dict],
                                     frequencies: dict[str, int],
                                     source_units: int, *, limit: int = 120) -> list[dict]:
    """Reserve independent identity, local-statement and body evidence channels.

    An overall high-scoring generic procedure cannot consume the entire
    original-source attestation budget. Channel membership is source-derived;
    no object/domain names or question templates influence the allocation.
    """
    if type(limit) is not int or limit < 3:
        raise ValueError("candidate budget must be >= 3")
    def idf(roots):
        return sum(log((source_units + 1) / (frequencies[x] + 1)) + 1
                   for x in roots if x in frequencies)
    channels = [
        sorted((e for e in ordered if "semantic_similarity" in e),
               key=lambda e: (-e["semantic_similarity"], e["posting"][:4])),
        sorted((e for e in ordered if e.get("name_matched")),
               key=lambda e: (-idf(e["name_matched"]), -len(e["matched"]),
                              e["posting"][:4])),
        sorted((e for e in ordered if e.get("local_window_pairs")),
               key=lambda e: (-len(e["local_window_pairs"]), -idf(e["matched"]),
                              e["posting"][:4])),
        sorted(ordered, key=lambda e: (-idf(e["matched"]),
                                      -len(e.get("near_pairs", ())),
                                      e["posting"][:4])),
    ]
    selected, seen = [], set()
    quotas = [limit // len(channels)] * len(channels)
    for idx in range(limit % len(channels)):
        quotas[idx] += 1
    for group, quota in zip(channels, quotas):
        added = 0
        for entry in group:
            key = entry["posting"][:8]
            if key in seen:
                continue
            seen.add(key)
            selected.append(entry)
            added += 1
            if added == quota:
                break
    for entry in ordered:
        if len(selected) >= limit:
            break
        key = entry["posting"][:8]
        if key not in seen:
            selected.append(entry)
            seen.add(key)
    return selected


def search_source_body_index(
    company: str, query: str, data_dir: str, *,
    limit: int = 10, search_terms: list[str] | None = None,
    candidate_offset: int = 0,
) -> dict | None:
    """Search fully indexed source bodies, then attest bounded original spans.

    Return None only if the full-body index is absent, to preserve an explicit
    legacy fallback. A stale/broken present index always fails closed.
    """
    if type(candidate_offset) is not int or not 0 <= candidate_offset <= 4096:
        raise ValueError("candidate_offset must be an integer from 0 to 4096")
    from .source_audit import _resolve_object

    db_path = Path(data_dir) / "search" / company / "source_body.db"
    if not db_path.is_file():
        return None
    source = Path(data_dir) / "input" / company / f"{company}.zip"
    if not source.is_file():
        return {"status": "source_missing", "matches": [],
                "question_answer_verified": False, "runtime_verified": False}
    try:
        with sqlite3.connect(f"file:{db_path.resolve().as_posix()}?mode=ro",
                             uri=True) as db:
            metadata = dict(db.execute("SELECT key,value FROM metadata"))
            actual_sha = _file_sha(
                str(source.resolve()), source.stat().st_size, source.stat().st_mtime_ns)
            if (metadata.get("schema") != _SCHEMA_VERSION or
                    metadata.get("source_sha256") != actual_sha):
                return {"status": "stale_or_unverified_body_index", "matches": [],
                        "index_coverage": {"source_sha256_matches": False},
                        "question_answer_verified": False, "runtime_verified": False}
            extra = search_terms or []
            if not isinstance(extra, list) or len(extra) > 12 or any(
                    not isinstance(t, str) or len(t) > 80 for t in extra):
                raise ValueError("search_terms must be up to 12 short strings")
            question_terms = {
                t for t in normalize(query).split() if len(t) >= 3 and t not in _STOP}
            expansion_terms = {
                t for t in normalize(" ".join(extra)).split()
                if len(t) >= 3 and t not in _STOP}
            terms = question_terms | expansion_terms
            # Three-character source identifiers are meaningful in C/AL.
            # Admit them only when present in the immutable source corpus;
            # corpus document frequency then controls their candidate budget.
            all_roots = {
                lexical_root(t) for t in terms if len(lexical_root(t)) >= 3}
            if not all_roots:
                return {"status": "insufficient_query_terms", "matches": [],
                        "question_answer_verified": False, "runtime_verified": False}
            all_frequencies = {}
            for term in sorted(all_roots):
                row = db.execute("SELECT doc FROM body_vocab WHERE term=?", (term,)).fetchone()
                if row and int(row[0]) > 0:
                    all_frequencies[term] = int(row[0])
            # Select query roots using source corpus statistics rather than
            # character length. Reserve slots for both the user's wording and
            # model-generated cross-language expansions; never require a
            # question-, object-, or business-specific translation map.
            qroots = {lexical_root(t) for t in question_terms} & all_frequencies.keys()
            eroots = {lexical_root(t) for t in expansion_terms} & all_frequencies.keys()
            sort_by_source_rarity = lambda v: (all_frequencies[v], v)
            if eroots and qroots:
                per_group = max(1, _MAX_QUERY_TOKENS // 2)
                selected = (
                    sorted(qroots, key=sort_by_source_rarity)[:per_group]
                    + sorted(eroots - qroots, key=sort_by_source_rarity)[:per_group])
            else:
                selected = []
            selected_set = set(selected)
            roots = (selected + [
                root for root in sorted(all_frequencies, key=sort_by_source_rarity)
                if root not in selected_set])[:_MAX_QUERY_TOKENS]
            frequencies = {root: all_frequencies[root] for root in roots}
            missing_terms = sorted(all_roots - all_frequencies.keys())
            omitted_matched_terms = sorted(all_frequencies.keys() - frequencies.keys())
            # Independent per-term posting lists prevent one frequent term
            # from consuming a global OR-query result cap before rarer terms
            # can contribute candidates. Every list remains bounded.
            per_term_limit = max(40, _MAX_FTS_HITS // max(1, len(frequencies)))
            records = {}
            source_units = max(1, int(metadata["unit_count"]))
            for term in sorted(frequencies, key=lambda x: (frequencies[x], x)):
                postings = db.execute("""
                    SELECT u.object_type,u.object_id,u.procedure,u.unit_kind,
                           u.original_member,u.object_source_start,u.procedure_start,
                           u.object_sha256,bm25(body_fts,5.0,1.0) AS rank,
                           body_fts.name_terms
                    FROM body_fts JOIN units u ON u.id=body_fts.rowid
                    WHERE body_fts MATCH ? ORDER BY rank LIMIT ?
                """, (f'"{term}"', per_term_limit)).fetchall()
                for posting in postings:
                    key = posting[:8]
                    entry = records.setdefault(key, {
                        "posting": posting, "matched": set(), "best_bm25": 0.0})
                    entry["matched"].add(term)
                    entry.setdefault("name_matched", set()).update(
                        set(posting[9].split()) & frequencies.keys())
                    entry["best_bm25"] = min(entry["best_bm25"], float(posting[8]))
            # Independently reserve identity candidates from the exact indexed
            # object/procedure/signature column. A long generic body must not
            # evict a rare exact source identity before original-source audit.
            # These are candidates only: no source fact or runtime assertion.
            identity_hit_count = 0
            identity_posting_budget_reached = False
            for term in sorted(frequencies, key=lambda x: (frequencies[x], x)):
                identity_rows = db.execute("""
                    SELECT u.object_type,u.object_id,u.procedure,u.unit_kind,
                           u.original_member,u.object_source_start,u.procedure_start,
                           u.object_sha256,bm25(body_fts,10.0,0.0) AS rank,
                           body_fts.name_terms
                    FROM body_fts JOIN units u ON u.id=body_fts.rowid
                    WHERE body_fts MATCH ? ORDER BY rank LIMIT ?
                """, (f'name_terms:"{term}"', per_term_limit)).fetchall()
                identity_posting_budget_reached |= len(identity_rows) == per_term_limit
                for posting in identity_rows:
                    key = posting[:8]
                    entry = records.setdefault(key, {
                        "posting": posting, "matched": set(), "best_bm25": 0.0})
                    entry["matched"].add(term)
                    entry.setdefault("name_matched", set()).update(
                        set(posting[9].split()) & frequencies.keys())
                    entry["best_bm25"] = min(entry["best_bm25"], float(posting[8]))
                    identity_hit_count += 1
            # Rank identity terms together as well as individually. An OR
            # query over the source-derived name/signature column allows
            # multi-term name matches to survive per-term posting saturation.
            # FTS returns hypotheses; the original source is reread below.
            identity_combined_hits = 0
            if frequencies:
                name_query = "name_terms:(" + " OR ".join(
                    f'"{term}"' for term in sorted(frequencies)) + ")"
                combined_rows = db.execute("""
                    SELECT u.object_type,u.object_id,u.procedure,u.unit_kind,
                           u.original_member,u.object_source_start,u.procedure_start,
                           u.object_sha256,bm25(body_fts,10.0,0.0) AS rank,
                           body_fts.name_terms
                    FROM body_fts JOIN units u ON u.id=body_fts.rowid
                    WHERE body_fts MATCH ? ORDER BY rank LIMIT 120
                """, (name_query,)).fetchall()
                for posting in combined_rows:
                    matched_names = set(posting[9].split()) & frequencies.keys()
                    if not matched_names:
                        continue
                    entry = records.setdefault(posting[:8], {
                        "posting": posting, "matched": set(), "best_bm25": 0.0})
                    entry["matched"].update(matched_names)
                    entry.setdefault("name_matched", set()).update(matched_names)
                    entry["best_bm25"] = min(entry["best_bm25"], float(posting[8]))
                    identity_combined_hits += 1
            # Preserve each model-generated concept expression as a distinct
            # retrieval hypothesis. Flattened per-token lists can miss units
            # where individually common terms co-occur, particularly when
            # the question is in a different language from the source.
            # All roots must exist in the source corpus; no translation or
            # causal equivalence is inferred from this query.
            concept_groups = set()
            for expression in [query, *extra]:
                group = frozenset(lexical_root(t) for t in normalize(expression).split()
                                  if len(t) >= 3 and t not in _STOP)
                group = group & frequencies.keys()
                if 2 <= len(group) <= _MAX_QUERY_TOKENS:
                    concept_groups.add(tuple(sorted(group)))
            concept_hits = 0
            concept_budget_reached = False
            for group in sorted(concept_groups):
                expression = " AND ".join(f'"{term}"' for term in group)
                rows = db.execute("""
                    SELECT u.object_type,u.object_id,u.procedure,u.unit_kind,
                           u.original_member,u.object_source_start,u.procedure_start,
                           u.object_sha256,bm25(body_fts,5.0,1.0) AS rank,
                           body_fts.name_terms
                    FROM body_fts JOIN units u ON u.id=body_fts.rowid
                    WHERE body_fts MATCH ? ORDER BY rank,u.id LIMIT 41
                """, (expression,)).fetchall()
                concept_budget_reached |= len(rows) > 40
                for posting in rows[:40]:
                    entry = records.setdefault(posting[:8], {
                        "posting": posting, "matched": set(), "best_bm25": 0.0})
                    entry["matched"].update(group)
                    entry.setdefault("name_matched", set()).update(
                        set(posting[9].split()) & frequencies.keys())
                    entry["best_bm25"] = min(entry["best_bm25"], float(posting[8]))
                    concept_hits += 1
            # Independently search short original-source token neighborhoods.
            # A full procedure matching two concepts on unrelated branches
            # is weaker than a procedure matching them near the same statement.
            # FTS proximity remains a retrieval hypothesis, never CFG proof.
            from itertools import combinations
            rare_roots = sorted(frequencies, key=lambda t: (frequencies[t], t))[:10]
            candidate_pairs = list(combinations(rare_roots, 2))[:32]
            for left, right in candidate_pairs:
                phrase = f'body_terms:NEAR("{left}" "{right}", 24)'
                near_rows = db.execute("""
                    SELECT u.object_type,u.object_id,u.procedure,u.unit_kind,
                           u.original_member,u.object_source_start,u.procedure_start,
                           u.object_sha256,bm25(body_fts,5.0,1.0) AS rank,
                           body_fts.name_terms
                    FROM body_fts JOIN units u ON u.id=body_fts.rowid
                    WHERE body_fts MATCH ? ORDER BY rank LIMIT ?
                """, (phrase, 40)).fetchall()
                for posting in near_rows:
                    key = posting[:8]
                    entry = records.setdefault(key, {
                        "posting": posting, "matched": set(), "best_bm25": 0.0})
                    entry["matched"].update((left, right))
                    entry.setdefault("name_matched", set()).update(
                        set(posting[9].split()) & frequencies.keys())
                    entry.setdefault("near_pairs", set()).add((left, right))
                    entry["best_bm25"] = min(entry["best_bm25"], float(posting[8]))
            # Correlate rare source-language terms within physically local
            # statement windows, not across an entire procedure. This expands
            # the original-source candidate pool before the 120-unit attestation
            # budget; every final match must still be SHA-reread from NAV source.
            local_window_pairs = 0
            window_posting_budget_reached = False
            for left, right in candidate_pairs:
                phrase = f'context_terms:"{left}" AND context_terms:"{right}"'
                window_rows = db.execute("""
                    SELECT u.object_type,u.object_id,u.procedure,u.unit_kind,
                           u.original_member,u.object_source_start,u.procedure_start,
                           u.object_sha256,w.source_line,body_fts.name_terms
                    FROM source_window_fts
                    JOIN source_windows w ON w.id=source_window_fts.rowid
                    JOIN units u ON u.id=w.unit_id
                    JOIN body_fts ON body_fts.rowid=u.id
                    WHERE source_window_fts MATCH ?
                    ORDER BY bm25(source_window_fts) LIMIT ?
                """, (phrase, 40)).fetchall()
                window_posting_budget_reached |= len(window_rows) == 40
                for posting in window_rows:
                    key = posting[:8]
                    entry = records.setdefault(key, {
                        "posting": (*posting[:8], 0.0, posting[9]),
                        "matched": set(), "best_bm25": 0.0})
                    entry["matched"].update((left, right))
                    entry.setdefault("name_matched", set()).update(
                        set(posting[9].split()) & frequencies.keys())
                    entry.setdefault("local_window_pairs", set()).add((left, right))
                    entry.setdefault("source_windows", set()).add(posting[8])
                    local_window_pairs += 1
            # Independent multilingual candidate channel. A vector match is
            # never executable source evidence: only the original-source
            # attestation below can establish an identity or source statement.
            from .source_semantic_index import semantic_candidates
            semantic = semantic_candidates(
                company, query, data_dir, source_sha256=actual_sha,
                search_terms=extra, limit=80)
            if semantic["status"] == "ready":
                for semantic_hit in semantic["candidates"]:
                    posting = db.execute("""
                        SELECT u.object_type,u.object_id,u.procedure,u.unit_kind,
                               u.original_member,u.object_source_start,u.procedure_start,
                               u.object_sha256,0.0,body_fts.name_terms
                        FROM units u JOIN body_fts ON body_fts.rowid=u.id
                        WHERE u.id=?
                    """, (semantic_hit["unit_id"],)).fetchone()
                    if posting is None:
                        continue
                    entry = records.setdefault(posting[:8], {
                        "posting": posting, "matched": set(),
                        "best_bm25": 0.0})
                    entry["semantic_similarity"] = semantic_hit["similarity"]
            # Query-independent source IDF plus local-source proximity.
            # Near-matched source terms are stronger *retrieval* evidence.
            ordered = sorted(records.values(), key=lambda entry: (
                -sum(log((source_units + 1) / (frequencies[t] + 1)) + 1
                     for t in entry["matched"])
                - 1.5 * len(entry.get("near_pairs", ()))
                - 2.5 * len(entry.get("local_window_pairs", ())),
                - 2.0 * sum(log((source_units + 1) / (frequencies[t] + 1)) + 1
                            for t in entry.get("name_matched", ())),
                -len(entry["matched"]),
                -entry.get("semantic_similarity", -1.0),
                entry["best_bm25"],
                entry["posting"][:4]))
            budget = len(ordered) > _MAX_FTS_HITS
            audit_candidates = select_diverse_source_candidates(
                ordered, frequencies, source_units, limit=120)
            first_ids = {entry["posting"][:8] for entry in audit_candidates}
            audit_pool = audit_candidates + [entry for entry in ordered
                                              if entry["posting"][:8] not in first_ids]
            audit_candidates = audit_pool[candidate_offset:candidate_offset + 120]
            next_candidate_offset = (candidate_offset + len(audit_candidates)
                                     if candidate_offset + len(audit_candidates) < len(audit_pool)
                                     else None)
            candidate_limit_reached = next_candidate_offset is not None
            # Retain the existing bounded original-source attestation path.
            # These scores are retrieval scores, not semantic claim scores.
            shortlisted = []
            for entry in audit_candidates:
                posting = entry["posting"]
                idf = sum(log((source_units + 1) / (frequencies[t] + 1)) + 1
                          for t in entry["matched"])
                shortlisted.append((
                    *posting[:8], -round(10 * idf + 4 * len(entry["matched"])
                                         + 15 * len(entry.get("near_pairs", ()))
                                         + 25 * len(entry.get("local_window_pairs", ()))
                                         + 20 * sum(log((source_units + 1) / (frequencies[t] + 1)) + 1
                                                    for t in entry.get("name_matched", ()))
                                         + 30 * max(0.0, entry.get("semantic_similarity", 0.0)), 3),
                    entry.get("semantic_similarity")))
    except (sqlite3.DatabaseError, OSError):
        return {"status": "body_index_unavailable", "matches": [],
                "question_answer_verified": False, "runtime_verified": False}
    results, failed = [], []
    scanned = 0
    resolved_objects = {}
    for typ, oid, name, kind, member, obj_line, proc_line, objhash, rank, semantic_similarity in shortlisted:
        identity = f"{typ} {oid}"
        try:
            if identity not in resolved_objects:
                resolved_objects[identity] = _resolve_object(Path(data_dir), company, identity)
            resolved = resolved_objects[identity]
            # Match the exact body in the verified source, not a cached label.
            if hashlib.sha256(_canonical_object_text(resolved["object_text"]).encode("utf-8")).hexdigest() != objhash:
                failed.append({"identity": identity, "reason": "object_digest_mismatch"})
                continue
            if kind == "procedure":
                unit = next((p for p in resolved["parsed"]["procedures"]
                             if p["name"] == name and p["line_start"] == proc_line), None)
            else:
                triggers, _ = _trigger_units(resolved["parsed"], resolved["object_text"])
                unit = next((p for p in triggers if p["name"] == name
                             and p["line_start"] == proc_line), None)
            if unit is None:
                failed.append({"identity": identity, "reason": "unit_not_found"})
                continue
        except (OSError, ValueError, KeyError, FileNotFoundError):
            failed.append({"identity": identity, "reason": "source_unavailable"})
            continue
        scanned += 1
        start = resolved["object_line_start"] + proc_line - 1
        text = "\n".join(f"{start+i}: {line}" for i, line in enumerate(unit["raw"].splitlines()))
        attested = _sanitized_lines(text)
        hits, coverage = [], set()
        for lineno, statement in attested:
            if not _STATEMENT.search(statement):
                continue
            observed = matched_query_tokens(statement, terms)
            if not observed:
                continue
            coverage.update(observed)
            hits.append({"line": lineno, "statement": statement.strip()[:360],
                         "kind": ("condition" if _CONDITION.search(statement) else
                                  "effect" if _EFFECT.search(statement) else "operation"),
                         "matched_query_terms": sorted(observed),
                         "source_citation": f'{resolved["source_file"]}:{lineno}-{lineno}'})
        # Identity-only matches are useful entrypoints even when the body
        # delegates all business work to a differently named procedure.
        # Keep them explicitly separate from statement evidence.
        identity_coverage = matched_query_tokens(
            f'{resolved["parsed"]["object"]["name"]} {name} {unit.get("signature", "")}',
            terms)
        if not hits and not identity_coverage and semantic_similarity is None:
            continue
        locality = statement_locality(hits)
        guard_edges = direct_guarded_effects(
            text, source_file=resolved["source_file"],
            source_sha256=resolved["source_sha256"])
        relevant_guards = select_relevant_direct_guards(guard_edges["edges"], terms)
        # Context coherence requires multiple related source terms within an
        # original question or model-proposed concept group. A single generic
        # word match must not gain an artificial "business process" bonus.
        coherence = source_concept_coherence(
            [query, *extra], identity_terms=identity_coverage,
            statement_terms=coverage)
        score = (len(coverage) * 14 + len({h["kind"] for h in hits}) * 7
                 + 18 * len(identity_coverage) + locality["score"] - float(rank)
                 + coherence["score"])
        results.append({
            "identity": f"{identity}.{name}", "object_identity": identity,
            "procedure_name": name, "source_unit_kind": kind,
            # Source-backed object identity is always safe to follow.
            # Procedure-level tools are offered only for a fully identified
            # PROCEDURE, never a possibly ambiguous repeated On* trigger.
            "next_tool_arguments": {
                "inspect_nav_object_structure": {
                    "company": company, "target": identity},
                "read_nav_object_cal_source": {
                    "company": company, "target": identity,
                    "start_line": start - resolved["object_line_start"] + 1,
                    "end_line": start - resolved["object_line_start"]
                                + len(unit["raw"].splitlines())},
                **({
                    "read_nav_procedure_cal_source": {
                        "company": company, "target": f"{identity}.{name}"},
                    "analyze_nav_procedure_conditions": {
                        "company": company, "target": f"{identity}.{name}"},
                    "find_nav_direct_callers": {
                        "company": company, "target": f"{identity}.{name}"},
                    "find_nav_direct_callees": {
                        "company": company, "target": f"{identity}.{name}"},
                } if kind == "procedure" else {}),
            },
            "source_file": resolved["source_file"],
            "source_sha256": resolved["source_sha256"],
            "source_citation": f'{resolved["source_file"]}:{start}-{start+len(unit["raw"].splitlines())-1}',
            "body_evidence": hits[:_MAX_EVIDENCE_ROWS],
            "match_scope": ("statement" if hits else
                            "identity_only" if identity_coverage else "semantic_candidate_only"),
            "semantic_similarity": semantic_similarity,
            "semantic_similarity_is_causal_proof": False,
            "body_evidence_truncated": len(hits) > _MAX_EVIDENCE_ROWS,
            "observed_body_terms": sorted(coverage),
            "observed_identity_terms": sorted(identity_coverage),
            "identity_evidence_scope": "sha_attested_original_object_procedure_signature",
            "unmatched_query_terms": sorted(terms-coverage-identity_coverage),
            "retrieval_score": round(score, 3),
            "context_coherence": coherence,
            "context_coherence_is_business_classification": False,
            "statement_locality": locality,
            "direct_guarded_effects": relevant_guards["edges"],
            "direct_guarded_effects_truncated": guard_edges["truncated"] or relevant_guards["truncated"],
            "direct_guarded_effects_scope": "query_matching_direct_syntactic_guards_only",
            "direct_guarded_effects_are_runtime_proof": False,
            "source_line_independently_attested": True,
            "statement_overlap_verified": bool(hits),
            "cfg_path_verified": False, "causal_answer_verified": False,
            "runtime_verified": False,
            "next_investigation": "inspect_full_procedure_cfg_dataflow_and_callers",
            # Explicitly communicate missing proof to any AI model. Discovery,
            # SHA-attestation and keyword overlap are not a causal answer.
            "evidence_gaps": (
                (["executable_statement_not_established"] if not hits else [])
                + ["branch_path_not_verified", "data_origin_not_verified",
                   "interprocedural_effects_not_verified",
                   "business_claim_not_verified", "runtime_state_unknown"]
            ),
            "claim_status": "Unknown",
            "reason_to_continue": (
                "source_identity_hypothesis_only" if not hits else
                "source_statement_relevance_not_causal_proof"
            ),
        })
    results.sort(key=lambda r: (-r["retrieval_score"], -len(r["observed_body_terms"]), r["identity"]))
    # Keep a separately ranked, SHA-attested semantic investigation channel.
    # A strong lexical match cannot silently evict all semantic-only options
    # from the model's bounded response. These rows remain *hypotheses*:
    # similarity ranks candidate identity, never verifies a business claim.
    independent_semantic = sorted(
        (row for row in results
         if row["match_scope"] == "semantic_candidate_only"
         and row["semantic_similarity"] is not None),
        key=lambda row: (-row["semantic_similarity"], row["identity"]))
    semantic_hypotheses = independent_semantic[:min(limit, 10)]

    partial = (budget or window_posting_budget_reached or identity_posting_budget_reached or candidate_limit_reached
               or concept_budget_reached or bool(failed) or len(results) > limit)
    return {
        "status": ("partial" if partial else
                   "found" if any(row["body_evidence"] for row in results) else
                   "semantic_candidates_only" if any(
                       row["match_scope"] == "semantic_candidate_only" for row in results) else
                   "identity_candidates_only" if results else "no_statement_overlap"),
        "query": query, "matches": results[:limit],
        "semantic_hypotheses": semantic_hypotheses,
        "semantic_hypotheses_are_causal_proof": False,

        "index_coverage": {
            "status": "source_body_fts_ready",
            "selection": "full_original_procedure_trigger_body_index",
            "index_source_sha256_verified": True,
            "indexed_units": int(metadata["unit_count"]),
            "index_row_limit_reached": budget,
            "query_terms_not_in_index": missing_terms,
            "indexed_query_terms_omitted_by_budget": omitted_matched_terms,
            "term_selection": "corpus_rarity_with_balanced_original_and_expansion",
            "term_posting_selection": "independent_bounded_lists_with_source_idf",
            "identity_relevance_signal": "source_indexed_object_procedure_signature_roots",
            "identity_candidate_selection": "independent_name_fts_postings_before_source_attestation",
            "identity_posting_hits": identity_hit_count,
            "identity_combined_posting_hits": identity_combined_hits,
            "concept_group_count": len(concept_groups),
            "concept_group_posting_hits": concept_hits,
            "concept_group_posting_budget_reached": concept_budget_reached,
            "identity_posting_budget_reached": identity_posting_budget_reached,
            "source_proximity_search": "bounded_fts24_token_NEAR_pair_candidates",
            "source_proximity_pairs": len(candidate_pairs),
            "source_window_index": "source_local_statement_neighbors_v3",
            "source_window_count": int(metadata["source_window_count"]),
            "source_window_pair_hits": local_window_pairs,
            "source_window_posting_budget_reached": window_posting_budget_reached,
            "source_window_is_causal_proof": False,
            "semantic_index_status": semantic["status"],
            "semantic_candidates_returned": len(semantic["candidates"]),
            "attested_semantic_only_candidates": len(independent_semantic),
            "semantic_hypotheses_returned": len(semantic_hypotheses),
            "semantic_hypotheses_truncated": len(independent_semantic) > len(semantic_hypotheses),

            "semantic_truncated_source_units": semantic.get("truncated_units"),
            "semantic_complete_text_coverage_verified": semantic.get("complete_text_coverage", False),
            "semantic_ranking_is_source_proof": False,
            "source_proximity_is_causal_proof": False,
            "statement_locality_scoring": "bounded_attested_source_lines_only",
            "full_original_source_index_built": True,
            "cross_language_semantic_equivalence_verified": False,
        },
        "source_scan": {
            "objects_scanned": scanned, "failed_objects": failed[:16],
            "candidate_offset": candidate_offset,
            "next_candidate_offset": next_candidate_offset,
            "candidate_pool_count": len(audit_pool),
            "total_observed_matches": len(results),
            "matches_truncated": len(results) > limit,
            "semantic_channel_attested_candidates": len(independent_semantic),

            "retrieval_candidate_limit_reached": candidate_limit_reached,
            "attestation_candidate_policy": "reserved_identity_local_body_channels",
            "complete_corpus_coverage": False,
            "reason": "only query-matching indexed units are verified against source",
        },
        "question_answer_verified": False, "runtime_verified": False,
        "limitations": [
            "FTS and morphology are retrieval heuristics, not source causality",
            "Indonesian-English business terminology may require model-supplied search_terms",
            "Verify CFG, interprocedural paths, value origins, and claim semantics separately",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(build_source_body_index(args.source, args.output))


if __name__ == "__main__":
    main()
