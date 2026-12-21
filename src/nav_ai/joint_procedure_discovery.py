"""Question-agnostic procedure discovery from co-occurring source concepts.

The first retrieval is often fragment-ranked: a procedure whose name is opaque
can still contain all essential business concepts across many lines. Search the
immutable-generation source index *per concept*, aggregate at procedure scope,
then inspect original C/AL. Never encode questions, objects or expected answers.
"""
from __future__ import annotations

import re
import sqlite3

from .semantic_concepts import concepts, _GENERIC_WORDS, _OPERATION_WORDS
from .universal_retrieval import build_source_index

_TERM = re.compile(r"^[a-z][a-z0-9_]{2,50}$", re.I)


def discover_joint_procedures(question: str, *, data_dir: str = "data",
                              limit: int = 16, min_concepts: int = 2) -> dict:
    """Find procedures matching independent concepts across distinct lines.

    A matched concept is a discovery signal, *not* a proof of its business role.
    This uses indexed original source terms only and carries archive provenance.
    """
    if (not isinstance(question, str) or not question.strip() or len(question) > 2000
            or type(limit) is not int or not 1 <= limit <= 30
            or type(min_concepts) is not int or not 1 <= min_concepts <= 5):
        return {"status": "invalid_request", "procedures": []}
    index = build_source_index(data_dir)
    if index.get("status") != "ready":
        return {"status": "source_unavailable", "procedures": []}

    groups = concepts(question)
    # Separate business identity from generic operations and record terminology.
    # Group independence avoids counting alternate spellings multiple times.
    ranked_groups = sorted(groups, key=lambda g: (
        g["concept"] in _OPERATION_WORDS or g["concept"] in _GENERIC_WORDS,
        g["concept"],
    ))
    hits: dict[int, set[str]] = {}
    concept_labels: dict[str, str] = {}
    searched = []
    with sqlite3.connect(index["index_path"]) as db:
        for group in ranked_groups[:12]:
            terms = list(dict.fromkeys(
                term.lower() for term in group["alternatives"]
                if _TERM.fullmatch(term)
            ))[:7]
            if not terms:
                continue
            syntax = " OR ".join('"' + term + '"' for term in terms)
            # DISTINCT in SQLite prevents a large procedure from overwhelming
            # bounded Python memory through repeated statement-level hits.
            rows = db.execute(
                "SELECT DISTINCT e.procedure_id FROM evidence_fts "
                "JOIN evidence e ON e.id=evidence_fts.rowid "
                "WHERE evidence_fts MATCH ? AND e.procedure_id > 0 "
                "LIMIT 40000", (syntax,),
            )
            label = group["concept"]
            concept_labels[label] = (
                "generic" if label in _GENERIC_WORDS else
                "operation" if label in _OPERATION_WORDS else "distinctive"
            )
            for (procedure_id,) in rows:
                hits.setdefault(procedure_id, set()).add(label)
            searched.append(label)
        required = min(min_concepts, len(searched))
        ranked = []
        for pid, matched in hits.items():
            if len(matched) < required:
                continue
            distinctive = sum(concept_labels.get(c) == "distinctive" for c in matched)
            operation = sum(concept_labels.get(c) == "operation" for c in matched)
            generic = len(matched) - distinctive - operation
            # A generic ERROR or TESTFIELD in an unrelated subsystem does not
            # outrank a procedure jointly matching the business entities.
            score = distinctive * 9 + operation * 3 + generic + min(len(matched), 8)
            ranked.append((score, distinctive, len(matched), pid, matched))
        ranked.sort(key=lambda t: (-t[0], -t[1], -t[2], t[3]))
        # Tie break on source identity after fetching bounded high-ranked IDs.
        top = ranked[:max(limit * 6, 90)]
        if not top:
            return {
                "status": "no_joint_procedure",
                "source_archive_sha256": index["source_sha256"],
                "searched_concepts": searched,
                "procedures": [],
            }
        ids = [entry[3] for entry in top]
        placeholders = ",".join("?" for _ in ids)
        records = db.execute(
            "SELECT p.id,o.path,p.name,p.line FROM procedures p "
            "JOIN source_objects o ON o.id=p.object_id "
            "WHERE p.id IN (" + placeholders + ")", ids,
        ).fetchall()
    lookup = {pid: (path, name, line) for pid, path, name, line in records}
    output = []
    for score, distinctive, total, pid, matched in top:
        if pid not in lookup:
            continue
        path, name, line = lookup[pid]
        output.append({
            "path": path, "procedure": name, "declaration_line": line,
            "matched_concepts": sorted(matched),
            "distinctive_concepts": distinctive,
            "concept_count": total,
            "discovery_score": score,
            "procedure_citation": f"datascrip.zip!/{path}:{line}",
            "source_verified": False,
        })
    output.sort(key=lambda row: (-row["discovery_score"], -row["distinctive_concepts"],
                                 row["path"], row["declaration_line"]))
    return {
        "status": "success" if output else "no_joint_procedure",
        "source_archive_sha256": index["source_sha256"],
        "searched_concepts": searched,
        "procedures": output[:limit],
        "candidate_count_before_limit": len(ranked),
        "method": "source_index_concept_cooccurrence_per_procedure",
        "source_verified": False,
        "business_claims_verified": False,
    }
