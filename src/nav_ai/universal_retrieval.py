"""Question-agnostic, source-grounded NAV retrieval.

The index is a SHA-bound derivative of the original source ZIP, not a replacement
for original source or native candidate receipts. Never assert runtime execution.
"""
from __future__ import annotations

import hashlib
import os
import re
import sqlite3
import tempfile
from pathlib import Path
from zipfile import ZipFile

_WORD = re.compile(r"[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ_0-9]*|\d+")
_OBJECT = re.compile(r"^(?:codeunit|page|table|report|query|xmlport|form|dataport|menusuite)/[A-Za-z]+\d+\.txt$", re.I)
_DECL = re.compile(r"\b(?:LOCAL\s+)?PROCEDURE\s+([A-Za-z_]\w*)", re.I)
_STOP = frozenset("apa apakah bagaimana mengapa kenapa siapa mana saja yang sudah belum adalah dari dalam pada untuk dengan atau dan di ke ini itu ketika jika terdapat semua menggunakan memakai sistem suatu the what which where when why how does do a an of in is are to for by and or".split())
_LEXICON = {
    "gudang": ("warehouse", "whse", "location", "bin"),
    "warehouse": ("gudang", "whse", "location"),
    "stok": ("inventory", "stock", "item"),
    "persediaan": ("inventory", "stock", "item"),
    "pesanan": ("order", "sales", "purchase"),
    "pengiriman": ("shipment", "ship", "delivery"),
    "penerimaan": ("receipt", "receive"),
    "posting": ("post", "posted"),
    "pelanggan": ("customer", "cust"),
    "pemasok": ("vendor", "purchase"),
    "nilai": ("value", "amount"),
    "jumlah": ("quantity", "qty"),
}
_MAX_TOKENS = 10


def _words(query: str) -> list[str]:
    if not isinstance(query, str) or not query.strip() or len(query) > 2000:
        raise ValueError("query must contain 1-2000 characters")
    words = list(dict.fromkeys(x.lower() for x in _WORD.findall(query)))
    return [x for x in words if len(x) > 1 and x not in _STOP][:_MAX_TOKENS]


_QUERY_QUOTE = re.compile(r'''(?P<quote>["'\x60])(?P<literal>.+?)(?P=quote)''', re.S)


def _quoted_evidence_anchors(query: str) -> list[str]:
    """Generic user-specified exact literal anchors, regardless of domain."""
    if not isinstance(query, str):
        return []
    return [
        value for value in dict.fromkeys(
            re.sub(r"\s+", " ", match["literal"]).strip()
            for match in _QUERY_QUOTE.finditer(query)
        )
        if 5 <= len(value) <= 180
    ][:3]


def plan_query(query: str, search_variants: list[str] | None = None) -> dict:
    """Plan evidence types from universal syntax and user/LLM-provided paraphrases."""
    tokens = _words(query)
    if search_variants is None:
        search_variants = []
    if not isinstance(search_variants, list) or len(search_variants) > 3 or any(
        not isinstance(variant, str) or len(variant) > 200 or not variant.strip()
        for variant in search_variants
    ):
        raise ValueError("search_variants must be at most three non-empty strings of 200 characters")
    broadened = list(tokens)
    for token in tokens:
        broadened.extend(_LEXICON.get(token, ()))
    # Generic bilingual concept alternatives are searchable C/AL synonyms.
    # They are NOT per-question answer templates or company-specific values.
    from .semantic_concepts import concepts
    for concept in concepts(query):
        broadened.extend(concept["alternatives"])
    for variant in search_variants:
        broadened.extend(_words(variant))
    expanded = list(dict.fromkeys(broadened))[:40]
    return {
        "original_terms": tokens, "expanded_terms": expanded,
        "exact_literal_anchors": _quoted_evidence_anchors(query),
        "semantic_search_variants": search_variants,
        "evidence_needed": ["source_statement", "enclosing_procedure",
                            "related_conditions", "cross_object_reference"],
        "requires_enumeration": bool(re.search(r"\b(mana saja|apa saja|sebutkan|daftar|list|which|all|enumerate)\b", query, re.I)),
        "requires_causal_analysis": bool(re.search(r"\b(kenapa|mengapa|why|sebab|cause)\b", query, re.I)),
        "runtime_claims_allowed": False,
    }


def _digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for part in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(part)
    return h.hexdigest()


def _identifier_words(value: str) -> str:
    """Split NAV CamelCase/acronyms/digits, preserving original token too."""
    parts = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", value)
    parts = re.sub(r"([A-Z])([A-Z][a-z])", r"\1 \2", parts)
    parts = re.sub(r"([A-Za-z])([0-9])", r"\1 \2", parts)
    parts = re.sub(r"([0-9])([A-Za-z])", r"\1 \2", parts)
    original_identifiers = [word for word in _WORD.findall(value)
                            if _identifier_is_compound(word)]
    return parts + " " + " ".join(original_identifiers)


def _identifier_is_compound(word: str) -> bool:
    return bool(re.search(r"[a-z][A-Z]|[A-Za-z][0-9]|[0-9][A-Za-z]", word))


def _index_path(archive: Path, digest: str) -> Path:
    override = os.getenv("NAV_UNIVERSAL_INDEX_DIR")
    # Never mutate the sealed, verified NAV knowledge generation.
    root = (Path(override) if override else
            Path(tempfile.gettempdir()) / ("nav-universal-index-" + str(os.getuid())))
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    return root / ("source-v6-" + digest[:32] + ".sqlite")


def build_source_index(data_dir: str = "data") -> dict:
    """Serialize per-generation builds on Linux, so concurrent requests cannot OOM."""
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    if not archive.is_file():
        return {"status": "unavailable", "reason": "source_archive_missing"}
    digest = _digest(archive)
    lock_path = _index_path(archive, digest).with_suffix(".lock")
    # Platform fallback is for local development; Railway and Actions use Linux.
    try:
        import fcntl
    except ImportError:
        return _build_source_index_unlocked(data_dir, digest)
    with lock_path.open("a+b") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        try:
            return _build_source_index_unlocked(data_dir, digest)
        finally:
            fcntl.flock(lock.fileno(), fcntl.LOCK_UN)


def _build_source_index_unlocked(data_dir: str, digest: str) -> dict:
    """Contentless FTS3: source text remains exclusively in the original ZIP."""
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    destination = _index_path(archive, digest)
    if destination.is_file():
        try:
            with sqlite3.connect(str(destination)) as db:
                row = db.execute("SELECT value FROM metadata WHERE key='source_sha256'").fetchone()
                if row and row[0] == digest:
                    count = db.execute("SELECT count(*) FROM evidence").fetchone()[0]
                    return {"status": "ready", "index_path": str(destination),
                            "source_sha256": digest, "records": count, "reused": True}
        except sqlite3.DatabaseError:
            pass
    fd, temporary = tempfile.mkstemp(prefix=".source-build-", suffix=".sqlite", dir=str(destination.parent))
    os.close(fd)
    try:
        with sqlite3.connect(temporary) as db:
            db.execute("CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL)")
            db.execute("CREATE TABLE source_objects(id INTEGER PRIMARY KEY, path TEXT NOT NULL UNIQUE)")
            db.execute("CREATE TABLE procedures(id INTEGER PRIMARY KEY, object_id INTEGER NOT NULL, name TEXT NOT NULL, line INTEGER NOT NULL)")
            db.execute("CREATE TABLE evidence(id INTEGER PRIMARY KEY, object_id INTEGER NOT NULL, line INTEGER NOT NULL, procedure_id INTEGER NOT NULL)")
            # Never duplicate original C/AL source text in a second SQLite payload.
            db.execute("CREATE VIRTUAL TABLE evidence_fts USING fts5(tokens, content='', detail='none', columnsize=0, tokenize='unicode61')")
            with ZipFile(archive) as source:
                for name in sorted(source.namelist()):
                    if not _OBJECT.fullmatch(name):
                        continue
                    info = source.getinfo(name)
                    if info.file_size > 20 * 1024 * 1024:
                        continue
                    object_id = db.execute("INSERT INTO source_objects(path) VALUES(?)", (name,)).lastrowid
                    procedure_id = 0
                    with source.open(info) as raw:
                        for number, raw_line in enumerate(raw, 1):
                            line = raw_line.decode("utf-8-sig", "replace").rstrip("\r\n")
                            decl = _DECL.search(line)
                            if decl:
                                procedure_id = db.execute(
                                    "INSERT INTO procedures(object_id,name,line) VALUES(?,?,?)",
                                    (object_id, decl.group(1), number),
                                ).lastrowid
                            if not line.strip():
                                continue
                            evidence_id = db.execute(
                                "INSERT INTO evidence(object_id,line,procedure_id) VALUES(?,?,?)",
                                (object_id, number, procedure_id),
                            ).lastrowid
                            db.execute(
                                "INSERT INTO evidence_fts(rowid,tokens) VALUES(?,?)",
                                (evidence_id, _identifier_words(line)),
                            )
            db.execute("CREATE INDEX procedures_exact_name ON procedures(name COLLATE NOCASE)")
            db.execute("INSERT INTO metadata VALUES('source_sha256',?)", (digest,))
            db.commit()
        os.replace(temporary, destination)
    finally:
        if os.path.exists(temporary):
            os.remove(temporary)
    with sqlite3.connect(str(destination)) as db:
        count = db.execute("SELECT count(*) FROM evidence").fetchone()[0]
    return {"status": "ready", "index_path": str(destination),
            "source_sha256": digest, "records": count, "reused": False}


def _search(db: sqlite3.Connection, tokens: list[str], limit: int) -> list[tuple]:
    if not tokens:
        return []
    query = " OR ".join('"' + term.replace('"', '""') + '"' for term in tokens)
    return db.execute(
        "SELECT o.path,e.line,COALESCE(p.name,''),bm25(evidence_fts) "
        "FROM evidence_fts JOIN evidence e ON e.id=evidence_fts.rowid "
        "JOIN source_objects o ON o.id=e.object_id "
        "LEFT JOIN procedures p ON p.id=e.procedure_id "
        "WHERE evidence_fts MATCH ? ORDER BY bm25(evidence_fts) LIMIT ?",
        (query, limit),
    ).fetchall()


def _exact_literal_rows(db: sqlite3.Connection, literal: str, limit: int) -> list[tuple]:
    """AND-match literal tokens in contentless FTS; verify actual text in ZIP."""
    words = list(dict.fromkeys(
        word.lower() for word in _WORD.findall(literal) if len(word) >= 3
    ))
    if len(words) < 2:
        return []
    # Longer, more distinctive words avoid generic tokens monopolizing the
    # bounded query. AND requires them in the same original source statement.
    chosen = sorted(words, key=lambda word: (-len(word), word))[:7]
    expression = " AND ".join('"' + word + '"' for word in chosen)
    return db.execute(
        "SELECT o.path,e.line,COALESCE(p.name,''),-100000.0 "
        "FROM evidence_fts JOIN evidence e ON e.id=evidence_fts.rowid "
        "JOIN source_objects o ON o.id=e.object_id "
        "LEFT JOIN procedures p ON p.id=e.procedure_id "
        "WHERE evidence_fts MATCH ? LIMIT ?",
        (expression, limit),
    ).fetchall()


def _exact_procedure_rows(db: sqlite3.Connection, tokens: list[str], limit: int) -> list[tuple]:
    """Promote exact procedure identities; no user-provided SQL or business rules."""
    if not tokens:
        return []
    placeholders = ",".join("?" for _ in tokens)
    return db.execute(
        "SELECT o.path,p.line,p.name,-1000.0 FROM procedures p "
        "JOIN source_objects o ON o.id=p.object_id "
        "WHERE p.name COLLATE NOCASE IN (" + placeholders + ") "
        "ORDER BY p.id LIMIT ?",
        (*tokens[:10], limit),
    ).fetchall()


def _semantic_procedure_rows(db: sqlite3.Connection, query: str, limit: int) -> list[tuple]:
    """Discover procedures by generic code vocabulary, no known object IDs."""
    from .semantic_concepts import concepts, _GENERIC_WORDS, _OPERATION_WORDS
    groups = concepts(query)
    # Compound NAV procedure identifiers can contain *all* query concepts
    # (e.g. a user-defined CheckSomethingElse), while broad OR retrieval
    # returns thousands of earlier, only partially related declarations.
    # Search the entire procedure symbol table for joint coverage before
    # spending the bounded budget on single-term semantic alternatives.
    # This is syntax-only ranking, not a domain-specific object mapping.
    # Function words cannot be required to occur in an identifier: a full
    # natural-language question contains words such as "what", "which", or
    # "yang" that no C/AL procedure name will encode.
    original = list(dict.fromkeys(
        term for term in _words(query) if term not in _STOP and len(term) >= 3
    ))[:8]
    joint = []
    if len(original) >= 2:
        # A question often has extra intent words ("rules", "determine",
        # "explain"). Require ANY TWO substantive concepts in one procedure
        # rather than every query word. Rank greater lexical coverage first.
        # This protects an obscure late-declared custom procedure from
        # being buried under broad single-term matches.
        hits = " + ".join(
            "(CASE WHEN LOWER(p.name) LIKE ? THEN 1 ELSE 0 END)"
            for _ in original
        )
        parameters = [f"%{term}%" for term in original]
        joint = db.execute(
            "SELECT o.path,p.line,p.name,-10000.0 FROM procedures p "
            "JOIN source_objects o ON o.id=p.object_id "
            "WHERE (" + hits + ") >= 2 "
            "ORDER BY (" + hits + ") DESC,p.name COLLATE NOCASE,o.path "
            "LIMIT ?",
            (*parameters, *parameters, limit),
        ).fetchall()
    ranked_groups = sorted(
        groups,
        key=lambda group: (group["concept"] in _GENERIC_WORDS | _OPERATION_WORDS,
                           group["concept"]),
    )
    terms = []
    for group in ranked_groups:
        alternatives = [a for a in group["alternatives"] if len(a) >= 4]
        terms.extend(alternatives[:2])
        if len(terms) >= 10:
            break
    terms = list(dict.fromkeys(terms))[:10]
    if not terms:
        return joint
    filters = " OR ".join("LOWER(p.name) LIKE ?" for _ in terms)
    args = [f"%{term.lower()}%" for term in terms]
    partial = db.execute(
        "SELECT o.path,p.line,p.name,-5.0 FROM procedures p "
        "JOIN source_objects o ON o.id=p.object_id "
        "WHERE " + filters + " LIMIT ?",
        (*args, limit),
    ).fetchall()
    # Prefer exact multi-concept matches; avoid duplicates while retaining
    # candidates from other vocabulary routes when capacity remains.
    seen = {(path, line) for path, line, _, _ in joint}
    return (joint + [row for row in partial
                     if (row[0], row[1]) not in seen])[:limit]


def _native_catalog_hints(terms: list[str], limit: int) -> dict:
    """Keep independent native receipts separate from original-source proof.

    A native catalog SHA is not automatically the same hash namespace as the
    original ZIP SHA. Hints can guide follow-up, not certify cross-generation parity.
    """
    try:
        from .native_candidate_catalog import search as search_native
    except ImportError:
        return {"status": "unavailable", "results": []}
    matches = []
    seen = set()
    for term in terms[:5]:
        try:
            page = search_native(term, limit=min(10, limit))
        except (OSError, ValueError, sqlite3.DatabaseError):
            continue
        for item in page.get("results", []):
            key = (item.get("candidate_id"), item.get("section"), item.get("ordinal"))
            if key in seen:
                continue
            seen.add(key)
            matches.append({key: item.get(key) for key in (
                "candidate_id", "section", "ordinal", "name", "context",
                "source_sha", "analysis_fingerprint", "candidate_zip_sha256")})
            if len(matches) >= limit:
                break
        if len(matches) >= limit:
            break
    return {"status": "hints_only" if matches else "unavailable",
            "results": matches, "source_generation_equivalence": "not_verified",
            "runtime_verified": False}


def _graph_hints(evidence: list[dict], data_dir: str, limit: int = 3) -> dict:
    """Bounded graph exploration for distinct source-backed object identities.

    Graph edges are hints, not executable-path or fingerprint-equivalence proof.
    """
    try:
        from .agent_contract import call_tool
    except ImportError:
        return {"status": "unavailable", "results": []}
    candidates = []
    seen = set()
    for item in evidence:
        stem = Path(item["path"]).stem
        found = re.fullmatch(r"([A-Za-z]+)([0-9]+)", stem)
        if not found:
            continue
        target = found.group(1) + " " + found.group(2)
        if target not in seen:
            seen.add(target)
            candidates.append(target)
        if len(candidates) >= limit:
            break
    results = []
    for target in candidates:
        try:
            result = call_tool("find_callees", {"company": "datascrip",
                "target": target, "data_dir": data_dir})
        except (ValueError, OSError, sqlite3.DatabaseError, KeyError):
            continue
        if result.get("status") in ("success", "answered"):
            body = result.get("result") or {}
            edges = body.get("evidence") or []
            results.append({"target": target,
                            "edge_count": len(edges),
                            "edges": [
                                {"node": edge.get("node"), "kind": edge.get("kind"),
                                 "count": edge.get("count")}
                                for edge in edges[:12]
                            ],
                            "edges_truncated": len(edges) > 12,
                            "runtime_verified": False,
                            "source_generation_equivalence": "not_verified"})
    return {"status": "hints_only" if results else "unavailable",
            "results": results, "execution_proven": False}


def _bpr_hints(query: str, results_dir: str, source_zip_sha256: str) -> dict:
    """Retrieve only canonical BPR evidence tied to the exact source ZIP SHA."""
    try:
        from .reconstruction_retrieval import retrieve_business_evidence
        result = retrieve_business_evidence(
            query, results_dir, limit=2, max_chars=1200,
            expected_source_zip_sha256=source_zip_sha256,
        )
    except (OSError, ValueError, KeyError, sqlite3.DatabaseError):
        return {"status": "unavailable", "evidence": []}
    if result.get("status") != "success":
        return {"status": result.get("status", "unavailable"), "evidence": [],
                "source_generation_equivalence": "not_verified"}
    verified = []
    for item in result.get("evidence", [])[:2]:
        if item.get("source_zip_sha256") != source_zip_sha256:
            continue
        verified.append({
            "artifact_id": item["artifact_id"],
            "artifact_sha256": item["artifact_sha256"],
            "analysis_fingerprint": item["analysis_fingerprint"],
            "process": item["process"],
            "coverage_complete": False,
            "sections": item.get("sections", [])[:2],
        })
    return {"status": "hints_only" if verified else "unavailable",
            "evidence": verified, "source_zip_sha256": source_zip_sha256,
            "runtime_verified": False}


def _retrieve_universal_evidence_indexed(
    query: str, data_dir: str = "data", limit: int = 12,
    max_hops: int = 2, max_candidates: int = 160,
    results_dir: str = "reports/datascrip/business_process",
    search_variants: list[str] | None = None,
    include_bpr: bool = False,
) -> dict:
    """Lexical/structural multi-hop retrieval; citations verified from the original ZIP."""
    try:
        plan = plan_query(query, search_variants)
    except ValueError as exc:
        return {"status": "invalid_query", "reason": str(exc), "answer_ready": False}
    if type(limit) is not int or not 1 <= limit <= 50 or type(max_hops) is not int or not 1 <= max_hops <= 3 or type(max_candidates) is not int or not 20 <= max_candidates <= 500:
        return {"status": "invalid_limit", "answer_ready": False}
    index = build_source_index(data_dir)
    if index["status"] != "ready":
        return {"status": "unavailable", "reason": index.get("reason"), "answer_ready": False}
    from .reasoning_evidence import plan_intent, observe_statement
    question_goal = plan_intent(query, plan["expanded_terms"])
    seeds = plan["original_terms"]
    discovered = {}
    searched = []
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    with ZipFile(archive) as raw_source:
        source_cache = {}

        def source_lines(path: str) -> list[str]:
            if path not in source_cache:
                with raw_source.open(path) as stream:
                    source_cache[path] = stream.read().decode("utf-8-sig", "replace").splitlines()
            return source_cache[path]

        with sqlite3.connect(index["index_path"]) as db:
            for hop in range(max_hops):
                terms = seeds if hop == 0 else plan["expanded_terms"]
                if not terms:
                    break
                searched.append(terms)
                rows = (
                    _exact_procedure_rows(db, seeds, max_candidates)
                    + _semantic_procedure_rows(db, query, min(max_candidates, 60))
                    + _search(db, terms, max_candidates)
                )
                literal_rows = {}
                for literal in plan["exact_literal_anchors"]:
                    # Do not trust FTS token coincidence as an exact literal.
                    # Accept only records whose original ZIP statement contains
                    # the same normalized quoted phrase.
                    for path, line, procedure, rank in _exact_literal_rows(
                        db, literal, min(max_candidates, 80)
                    ):
                        lines_for_anchor = source_lines(path)
                        if 1 <= line <= len(lines_for_anchor):
                            statement = re.sub(
                                r"\s+", " ",
                                lines_for_anchor[line - 1].replace("''", "'")
                            ).casefold()
                            needle = re.sub(r"\s+", " ", literal).casefold()
                            if needle in statement:
                                literal_rows[(path, line)] = (
                                    path, line, procedure, rank
                                )
                rows.extend(literal_rows.values())
                # Union separately ranked term searches to avoid common terms
                # monopolizing the top-k across unrelated source objects.
                if hop == max_hops - 1 and (plan["requires_enumeration"] or
                                            question_goal["direction"] != "bidirectional"):
                    from .semantic_concepts import concepts, _GENERIC_WORDS, _OPERATION_WORDS
                    groups = sorted(
                        concepts(query), key=lambda group:
                        (group["concept"] in _GENERIC_WORDS | _OPERATION_WORDS,
                         group["concept"])
                    )
                    priority_terms = []
                    for group in groups:
                        priority_terms.extend(
                            a for a in group["alternatives"] if len(a) >= 3
                        )
                    for term in list(dict.fromkeys(priority_terms))[:12]:
                        rows.extend(_search(db, [term], min(25, max_candidates)))
                for path, line, procedure, rank in rows:
                    lines = source_lines(path)
                    if line < 1 or line > len(lines):
                        continue
                    statement = lines[line - 1]
                    key = (path, line)
                    lexical = sum(1 for token in seeds if token in
                                  _identifier_words(procedure + " " + statement).lower())
                    structural = bool(re.search(
                        r"\b(SETFILTER|SETRANGE|IF|CASE|ERROR|TESTFIELD|INSERT|MODIFY|DELETE|EXIT)\b",
                        statement, re.I,
                    ))
                    observed = observe_statement(statement)
                    objective = ("candidate_value" in question_goal["evidence_requirements"] and
                                 bool(observed["values"])) or (
                                 "value_origin" in question_goal["evidence_requirements"] and
                                 bool(observed.get("assignment"))) or (
                                 question_goal["direction"] == "reverse" and
                                 observed.get("condition_present", False)) or (
                                 question_goal["direction"] == "forward" and any(
                                     edge["kind"] in ("insert", "modify", "delete")
                                     for edge in observed.get("relations", [])))
                    from .semantic_concepts import matched_concepts
                    semantic = matched_concepts(query, procedure + " " + statement)
                    relevant_concepts = len(semantic["matched"])
                    relevance = (lexical * 4 + relevant_concepts * 8 +
                                 int(semantic["grounded"]) * 16 +
                                 int(structural) * 2 + int(objective) * 5 -
                                 float(rank) / 100.0)
                    old = discovered.get(key)
                    if old is None or relevance > old["relevance"]:
                        discovered[key] = {
                            "path": path, "line": line, "procedure": procedure,
                            "statement": statement, "relevance": round(relevance, 4),
                            "hop": hop + 1,
                        }
                if len(discovered) >= limit and hop + 1 >= max_hops:
                    break
            ranked = sorted(discovered.values(), key=lambda x:
                            (-x["relevance"], x["path"], x["line"]))
            selected = []
            per_object = {}
            for item in ranked:
                count = per_object.get(item["path"], 0)
                if count >= max(2, (limit + 2) // 3):
                    continue
                selected.append(item)
                per_object[item["path"]] = count + 1
                if len(selected) >= limit:
                    break
        from .source_fact_extractor import classify_line
        for item in selected:
            lines = source_lines(item["path"])
            radius = 12 if _DECL.search(item["statement"]) else 5
            lo = max(1, item["line"] - radius)
            hi = min(len(lines), item["line"] + radius)
            chosen = set(range(lo, hi + 1))
            # Supplement local context with relevant structural statements from
            # the entire enclosing procedure, not just nearby source lines.
            if item["procedure"]:
                declaration = item["line"] - 1
                while declaration >= 0:
                    found = _DECL.search(lines[declaration])
                    if found and found.group(1).lower() == item["procedure"].lower():
                        break
                    declaration -= 1
                if declaration >= 0:
                    boundary = declaration + 1
                    while boundary < len(lines) and not _DECL.search(lines[boundary]):
                        boundary += 1
                    facts = []
                    for zero in range(declaration, boundary):
                        statement = lines[zero]
                        classified = classify_line(statement)
                        if classified is None:
                            continue
                        tokens = _identifier_words(statement).lower()
                        relevant = sum(1 for token in plan["expanded_terms"] if token in tokens)
                        filter_priority = 3 if classified["kind"] in ("filter", "range", "exit") else 0
                        facts.append((-(relevant * 4 + filter_priority), zero + 1))
                    for _, line_no in sorted(facts)[:16]:
                        chosen.add(line_no)
                    item["procedure_context_complete"] = len(facts) <= 16
            item["context"] = [
                {"line": number, "statement": lines[number - 1]}
                for number in sorted(chosen)
            ]
    # Independently verify selected records; do not trust FTS as authoritative evidence.
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    verified = []
    rejected = 0
    with ZipFile(archive) as original:
        cache = {}
        member_hashes = {}
        for item in selected:
            path = item["path"]
            if path not in cache:
                with original.open(path) as stream:
                    member = stream.read()
                cache[path] = member.decode("utf-8-sig", "replace").splitlines()
                member_hashes[path] = hashlib.sha256(member).hexdigest()
            lines = cache[path]
            if (item["line"] > len(lines) or lines[item["line"] - 1] != item["statement"] or
                    any(line["line"] > len(lines) or lines[line["line"] - 1] != line["statement"]
                        for line in item["context"])):
                rejected += 1
                continue
            item["source_citation"] = "datascrip.zip!/" + path + ":" + str(item["line"])
            item["source_sha256"] = member_hashes[path]
            item["verified"] = True
            verified.append(item)
    from .source_fact_extractor import extract_structural_facts
    from .reasoning_evidence import reason_evidence
    facts = extract_structural_facts(verified)
    reasoning = reason_evidence(query, verified, plan["expanded_terms"])
    from .evidence_synthesis import synthesize_evidence
    from .answer_relevance import assess_evidence
    evidence_relevance = assess_evidence(query, verified, plan["expanded_terms"])
    answer_draft = synthesize_evidence(reasoning, relevance=evidence_relevance)
    from .source_navigation import navigate_from_evidence, expand_related_sources
    with ZipFile(archive) as navigation_source:
        def load_navigation_source(member):
            with navigation_source.open(member) as stream:
                return stream.read().decode("utf-8-sig", "replace").splitlines()
        navigation = navigate_from_evidence(verified, load_navigation_source)
    linked_sources = expand_related_sources(
        navigation, str(archive), index["index_path"], plan["expanded_terms"],
        index["source_sha256"],
    )
    # Coverage is intentionally unknown, even if all returned citations are valid.
    return {
        "status": "success" if verified else "no_evidence",
        "source_evidence_ready": bool(verified), "answer_ready": False, "complete_answer_ready": False,
        "bounded_source_answer_allowed": bool(verified),
        "answer_policy": (
            "Present only propositions independently supported by cited original source. "
            "Explicitly distinguish source filter exclusions, branch possibilities, "
            "runtime activity and exhaustive business membership. Continue retrieval "
            "for missing facts instead of refusing all bounded factual answers."
        ),
        "query_plan": plan, "source_sha256": index["source_sha256"],
        "index_reused": index["reused"], "indexed_statements": index["records"],
        "hops_executed": len(searched), "evidence": verified,
        "structural_facts": facts,
        "question_reasoning": reasoning,
        "grounded_answer_draft": answer_draft,
        "evidence_relevance": evidence_relevance,
        "cross_object_navigation": navigation,
        "related_source_evidence": linked_sources,
        "native_catalog": _native_catalog_hints(plan["expanded_terms"], limit),
        "business_reconstructions": (_bpr_hints(query, results_dir, index["source_sha256"])
                                     if include_bpr else {"status": "not_requested", "evidence": []}),
        "dependency_graph": _graph_hints(verified, data_dir),
        "quality": {"source_statements_verified": len(verified), "source_statements_rejected": rejected,
                    "semantic_correctness": "not_measured", "retrieval_recall": "not_measured",
                    "runtime_verified": False, "exhaustive_coverage": False},
        "limitations": ["Static source evidence, not runtime proof.",
                        "Top-k retrieval is not an exhaustive enumeration.",
                        "Native catalog hints are separately fingerprinted and not merged as source proof.",
                        "Candidate SQLite and BPR evidence are complementary, not replaced."],
    }


def retrieve_universal_evidence(
    query: str, data_dir: str = "data", limit: int = 12,
    max_hops: int = 2, max_candidates: int = 160,
    results_dir: str = "reports/datascrip/business_process",
    search_variants: list[str] | None = None,
    include_bpr: bool = False,
) -> dict:
    """Recover from indexing/database errors using original-source bounded scan."""
    try:
        return _retrieve_universal_evidence_indexed(
            query, data_dir, limit, max_hops, max_candidates,
            results_dir, search_variants, include_bpr,
        )
    except (sqlite3.DatabaseError, OSError, ValueError) as exc:
        try:
            plan = plan_query(query, search_variants)
        except ValueError:
            return {"status": "invalid_query", "answer_ready": False}
        from .retrieval_recovery import archive_fallback
        result = archive_fallback(
            plan, str(Path(data_dir) / "input/datascrip/datascrip.zip"), limit=limit,
        )
        result["primary_failure_class"] = type(exc).__name__
        result["query_plan"] = plan
        return result
