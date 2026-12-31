"""Bounded retrieval of original C/AL procedure statements by question intent.

Symbol index is used only to select a bounded candidate object pool; original
C/AL procedure bodies are independently read/hashed by source_audit. This is
evidence discovery, not proof of control-flow execution or causal sufficiency.
No object IDs, business values, question mapping or domain-specific routing.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
import sqlite3

from .hybrid_retrieval_recovery import lexical_root, matched_query_tokens
from .object_resolver import normalize
from .source_audit import _resolve_object
from .semantic_relationships import _sanitized_lines

_MAX_SYMBOL_ROWS = 18000
_MAX_OBJECTS = 32
_MAX_PROCEDURES_PER_OBJECT = 160
_MAX_PROCEDURE_LINES = 1200
_MAX_MATCHES = 20
_MAX_SOURCE_LINES = 8
_STOP = frozenset({
    "what", "when", "where", "which", "how", "does", "will", "would", "should",
    "with", "without", "from", "after", "before", "then", "they", "these",
    "that", "this", "into", "have", "has", "been", "were", "are", "was", "and",
    "the", "for", "its", "any", "all", "their", "who", "why",
    "apa", "apakah", "bagaimana", "kapan", "yang", "dengan", "untuk",
    "dari", "dalam", "saat", "ketika", "jika", "maka", "pada", "atau",
    "serta", "akan", "sudah", "belum", "agar", "oleh", "setelah", "sebelum",
    "terjadi", "sistem", "proses",
})
_ACTIONS = re.compile(r"\b(IF|ELSE|CASE|TESTFIELD|FIELDERROR|ERROR|VALIDATE|"
                      r"INSERT|MODIFY|DELETE|RENAME|EXIT|FINDSET|FINDFIRST|"
                      r"FINDLAST|SETRANGE|SETFILTER|BEGIN|END)\b|:=", re.I)
_CONDITION = re.compile(r"\b(IF|ELSE|CASE|TESTFIELD|FIELDERROR|SETRANGE|SETFILTER)\b", re.I)
_EFFECT = re.compile(r":=|\b(VALIDATE|INSERT|MODIFY|DELETE|RENAME|ERROR|EXIT)\b", re.I)


def _query_roots(query: str) -> tuple[set[str], list[str]]:
    tokens = {word for word in normalize(query).split()
              if len(word) >= 4 and word not in _STOP}
    roots = sorted({lexical_root(t) for t in tokens if len(lexical_root(t)) >= 4},
                   key=lambda x: (-len(x), x))
    return tokens, roots[:16]


def _indexed_objects(company: str, query: str, data_dir: str,
                     max_objects: int) -> tuple[list[dict], dict]:
    tokens, roots = _query_roots(query)
    if len(roots) < 2:
        return [], {"status": "insufficient_terms", "truncated": False,
                    "index_rows": 0}
    index = Path(data_dir) / "search" / company / "search.db"
    if not index.is_file():
        return [], {"status": "index_missing", "truncated": False, "index_rows": 0}
    try:
        with sqlite3.connect(f"file:{index.resolve().as_posix()}?mode=ro", uri=True) as db:
            columns = {r[1] for r in db.execute("PRAGMA table_info(symbols)")}
            if not {"kind", "name", "object_type", "object_id", "object_name",
                    "source_file", "line"}.issubset(columns):
                return [], {"status": "unsupported_index", "truncated": False,
                            "index_rows": 0}
            text_columns = ["name", "object_name"]
            if "detail" in columns:
                text_columns.append("detail")
            text_match = " OR ".join("(" + " OR ".join(
                "instr(lower(coalesce(" + field + ",'')),?)>0"
                for field in text_columns) + ")" for _ in roots)
            detail = "detail" if "detail" in columns else "''"
            parameters = [root for root in roots for _ in text_columns]
            rows = db.execute(
                "SELECT kind,name,object_type,object_id,object_name,"
                + detail + ",source_file,line FROM symbols WHERE "
                "source_file IS NOT NULL AND (" + text_match + ") "
                "ORDER BY object_type,object_id,kind,name LIMIT ?",
                [*parameters, _MAX_SYMBOL_ROWS + 1],
            ).fetchall()
    except (sqlite3.DatabaseError, OSError):
        return [], {"status": "index_unavailable", "truncated": False,
                    "index_rows": 0}
    # Fail closed rather than silently treating an arbitrarily sorted prefix
    # of the symbol index as a complete source coverage search.
    if len(rows) > _MAX_SYMBOL_ROWS:
        return [], {"status": "index_budget_exceeded", "truncated": True,
                    "index_rows": len(rows)}
    grouped = {}
    for kind, name, typ, oid, objname, signature, file, line in rows:
        if not typ or oid is None:
            continue
        matched = matched_query_tokens(
            " ".join(str(v or "")[:2048] for v in (name, objname, signature)), tokens)
        if len({lexical_root(t) for t in matched}) < 2:
            continue
        key = f"{typ} {int(oid)}"
        entry = grouped.setdefault(key, {
            "object_identity": key, "indexed_terms": set(),
            "indexed_symbols": set(), "procedure_terms": set(),
            "source_file_index": file,
        })
        entry["indexed_terms"].update(matched)
        if kind == "procedure":
            entry["indexed_symbols"].add(str(name))
            entry["procedure_terms"].update(matched_query_tokens(str(name), tokens))
    freq = Counter(term for entry in grouped.values() for term in entry["indexed_terms"])
    total = max(1, len(grouped))
    for entry in grouped.values():
        entry["index_score"] = sum(
            5 + round(12 * total / (total + freq[t]))
            for t in entry["indexed_terms"])
        entry["index_score"] += 3 * len(entry["procedure_terms"])
    ranked = sorted(grouped.values(), key=lambda x: (
        -x["index_score"], -len(x["indexed_terms"]), x["object_identity"]))
    for entry in ranked:
        entry["indexed_terms"] = sorted(entry["indexed_terms"])
        entry["indexed_symbols"] = sorted(entry["indexed_symbols"])[:12]
        entry["procedure_terms"] = sorted(entry["procedure_terms"])
    return ranked[:max_objects], {
        "status": "candidate_pool_ready",
        "index_rows": len(rows), "candidate_objects": len(ranked),
        "selected_objects": min(len(ranked), max_objects),
        "truncated": len(ranked) > max_objects,
        "selection": "ranked_symbol_field_variable_signature_terms",
    }


def _trigger_bodies(parsed: dict, object_source: str) -> tuple[list[dict], bool]:
    """Bounded lexical extraction of C/AL On* triggers.

    A trigger is only emitted when a BEGIN/CASE/END block closes within the
    original object and scan budget. This avoids treating object declarations
    or comments as executable trigger statements.
    """
    lines = object_source.splitlines()
    triggers, incomplete = [], False
    for trigger in parsed.get("triggers", [])[:128]:
        start = int(trigger["line"]) - 1
        if start < 0 or start >= len(lines):
            incomplete = True
            continue
        depth, started, end = 0, False, None
        boundary = min(len(lines), start + _MAX_PROCEDURE_LINES)
        for idx in range(start, boundary):
            raw = lines[idx]
            # Strip C/AL literals and single-line comments before balancing.
            unquoted = re.sub(r"'(?:[^']|'')*'", "''", raw)
            unquoted = unquoted.split("//", 1)[0]
            for token in re.findall(r"\b(?:BEGIN|CASE|END)\b", unquoted, re.I):
                token = token.upper()
                if token in ("BEGIN", "CASE"):
                    started = True
                    depth += 1
                elif started:
                    depth -= 1
                    if depth == 0:
                        end = idx + 1
                        break
            if end is not None:
                break
            if started and depth < 0:
                break
        if not started or end is None:
            incomplete = True
            continue
        triggers.append({
            "name": trigger["name"], "kind": "trigger",
            "line_start": start + 1, "line_end": end,
            "raw": "\n".join(lines[start:end]),
        })
    if len(parsed.get("triggers", [])) > 128:
        incomplete = True
    return triggers, incomplete


def retrieve_nav_source_body_evidence(
    company: str, query: str, data_dir: str = "data",
    max_objects: int = 24, limit: int = 10,
    search_terms: list[str] | None = None,
    candidate_offset: int = 0,
) -> dict:
    """Read indexed candidate object bodies and return exact matching source spans."""
    if not isinstance(company, str) or not re.fullmatch(
            r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", company) or company in (".", ".."):
        raise ValueError("invalid company")
    if not isinstance(query, str) or not 1 <= len(query.strip()) <= 256:
        raise ValueError("query must contain 1 to 256 characters")
    if type(max_objects) is not int or not 1 <= max_objects <= _MAX_OBJECTS:
        raise ValueError("max_objects outside bounded budget")
    if type(limit) is not int or not 1 <= limit <= _MAX_MATCHES:
        raise ValueError("limit outside bounded budget")
    if type(candidate_offset) is not int or not 0 <= candidate_offset <= 4096:
        raise ValueError("candidate_offset outside bounded budget")
    from .source_body_index import search_source_body_index
    indexed = search_source_body_index(
        company, query, data_dir, limit=limit, search_terms=search_terms,
        candidate_offset=candidate_offset)
    if indexed is not None:
        return indexed
    if candidate_offset:
        return {"status": "legacy_index_pagination_unavailable", "matches": [],
                "source_scan": {"candidate_offset": candidate_offset,
                                "next_candidate_offset": None},
                "question_answer_verified": False, "runtime_verified": False}
    # Explicitly degraded legacy path for local fixture directories without
    # a prebuilt original-source body index. Never label it full-source search.
    candidates, index = _indexed_objects(company, query, data_dir, max_objects)
    tokens, _ = _query_roots(query)
    if index["status"] != "candidate_pool_ready":
        return {"status": index["status"], "query": query, "matches": [],
                "index_coverage": index, "source_scan": {"objects_scanned": 0},
                "question_answer_verified": False, "runtime_verified": False}
    matches = []
    failures = []
    scanned = 0
    procedure_budget_hit = False
    truncated_source = False
    trigger_scan_incomplete = False
    for candidate in candidates:
        identity = candidate["object_identity"]
        try:
            src = _resolve_object(Path(data_dir), company, identity)
        except (FileNotFoundError, ValueError, OSError, KeyError) as exc:
            failures.append({"identity": identity, "reason": type(exc).__name__})
            continue
        scanned += 1
        trigger_bodies, incomplete_triggers = _trigger_bodies(
            src["parsed"], src["object_text"])
        trigger_scan_incomplete = trigger_scan_incomplete or incomplete_triggers
        procedures = [
            {**proc, "kind": "procedure"}
            for proc in src["parsed"].get("procedures", [])
        ] + trigger_bodies
        if len(procedures) > _MAX_PROCEDURES_PER_OBJECT:
            procedure_budget_hit = True
        for proc in procedures[:_MAX_PROCEDURES_PER_OBJECT]:
            line0 = int(src["object_line_start"]) + int(proc["line_start"]) - 1
            prefixed = "\n".join(
                f"{line0 + i}: {line}"
                for i, line in enumerate(str(proc["raw"]).splitlines()[:_MAX_PROCEDURE_LINES]))
            if len(str(proc["raw"]).splitlines()) > _MAX_PROCEDURE_LINES:
                truncated_source = True
            original = dict(_sanitized_lines(prefixed))
            observed_terms = set()
            evidence_lines = []
            condition_terms, effect_terms = set(), set()
            for number, stmt in original.items():
                if not stmt.strip() or not _ACTIONS.search(stmt):
                    continue
                hits = matched_query_tokens(stmt, tokens)
                if not hits:
                    continue
                observed_terms.update(hits)
                kind = ("condition" if _CONDITION.search(stmt) else
                        "effect" if _EFFECT.search(stmt) else "operation")
                if kind == "condition":
                    condition_terms.update(hits)
                if kind == "effect":
                    effect_terms.update(hits)
                evidence_lines.append({
                    "line": number, "statement": stmt.strip()[:360],
                    "kind": kind, "matched_query_terms": sorted(hits),
                    "source_citation": f"{src['source_file']}:{number}-{number}",
                })
            if len({lexical_root(t) for t in observed_terms}) < 2:
                continue
            score = (14 * len(observed_terms) +
                     5 * len(condition_terms) + 5 * len(effect_terms) +
                     min(12, int(candidate["index_score"]) // 5))
            matches.append({
                "identity": identity + "." + proc["name"],
                "object_identity": identity,
                "procedure_name": proc["name"],
                "source_unit_kind": proc.get("kind", "procedure"),
                "source_file": src["source_file"],
                "source_sha256": src["source_sha256"],
                "source_citation": (
                    f"{src['source_file']}:{line0}-{line0 + min(len(str(proc['raw']).splitlines()), _MAX_PROCEDURE_LINES) - 1}"),
                "body_evidence": evidence_lines[:_MAX_SOURCE_LINES],
                "body_evidence_truncated": len(evidence_lines) > _MAX_SOURCE_LINES,
                "observed_body_terms": sorted(observed_terms),
                "unmatched_query_terms": sorted(tokens - observed_terms),
                "observed_condition_terms": sorted(condition_terms),
                "observed_effect_terms": sorted(effect_terms),
                "retrieval_score": score,
                "source_line_independently_attested": True,
                "cfg_path_verified": False,
                "causal_answer_verified": False,
                "runtime_verified": False,
                "next_investigation": "inspect_full_procedure_cfg_dataflow_and_callers",
            })
    matches.sort(key=lambda item: (
        -item["retrieval_score"], -len(item["observed_body_terms"]),
        item["identity"]))
    scan_partial = (index["truncated"] or bool(failures) or
                    procedure_budget_hit or truncated_source or
                    trigger_scan_incomplete)
    return {
        "status": ("partial" if scan_partial else
                   "found" if matches else "no_statement_overlap"),
        "query": query,
        "matches": matches[:limit],
        "index_coverage": index,
        "source_scan": {
            "objects_scanned": scanned, "failed_objects": failures[:16],
            "procedure_budget_exceeded": procedure_budget_hit,
            "long_procedures_truncated": truncated_source,
            "trigger_scan_incomplete": trigger_scan_incomplete,
            "returned_matches": min(len(matches), limit),
            "total_observed_matches": len(matches),
            "matches_truncated": len(matches) > limit,
            "complete_corpus_coverage": not scan_partial and
            not index["truncated"] and scanned == index["candidate_objects"],
        },
        "question_answer_verified": False,
        "runtime_verified": False,
        "limitations": [
            "index-selected bounded source pool, not exhaustive full archive search",
            "source statement overlap is not verified branch execution or causality",
            "read exact procedure CFG/dataflow and CALL graph before business answer",
        ],
    }
