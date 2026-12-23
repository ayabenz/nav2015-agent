"""Source-index-first business process discovery, independent of candidate fingerprints."""
from __future__ import annotations

import hashlib
import sqlite3
from pathlib import Path

from .candidate_results import CandidateResultError, _load_manifest


from .object_resolver import discover, normalize
from .hybrid_retrieval_recovery import recover_indexed_symbols, matched_query_tokens



_BEHAVIOR = {
    "wms": {"warehouse", "shipment", "wms"},
    "warehouse": {"warehouse", "shipment"},
    "posting": {"post", "posting"},
    "post": {"post", "posting"},
    "shipment": {"shipment", "ship"},
    "inventory": {"inventory", "item", "stock"},
    "journal": {"journal", "ledger"},
    "document": {"document", "shipment", "receipt", "invoice"},
    "event": {"event", "onbefore", "onafter", "publish", "subscribe"},
    "sales": {"sales", "customer"},
    "purchase": {"purchase", "vendor"},
    "validation": {"validate", "validation"},
    "validate": {"validate", "validation"},
    "insert": {"insert"},
    "modify": {"modify"},
    "delete": {"delete"},
    "rename": {"rename"},
    "write": {"write"},
    "read": {"read"},
}



def discovery_index_fingerprint(company: str, data_dir: str = "data") -> dict:
    """Independent, content-derived discovery identity; never candidate fingerprint.

    Hashes only the existing source symbol and dependency graph SQLite files.
    A source/indexer change must rebuild those upstream indexes before this
    read-only discovery fingerprint can reflect its semantic effects.
    """
    root = Path(data_dir)
    artifacts = {
        "symbols": root / "search" / company / "search.db",
        "dependency_graph": root / "depgraph" / company / "depgraph.db",
    }
    identities = {}
    for label, path in artifacts.items():
        if not path.is_file():
            identities[label] = None
            continue
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        identities[label] = digest.hexdigest()
    combined = hashlib.sha256()
    for label, digest in sorted(identities.items()):
        combined.update(f"{label}:{digest or 'missing'}\\n".encode("ascii"))
    return {
        "fingerprint": combined.hexdigest(),
        "artifacts": identities,
        "scope": company,
        "policy": "discovery_indexes_only",
        "candidate_fingerprint_modified": False,
    }


_DISCOVERY_STOPWORDS = frozenset({
    "a", "an", "and", "apa", "apakah", "bagaimana", "before", "dalam",
    "dan", "dari", "di", "does", "for", "how", "if", "ini", "is",
    "kapan", "ke", "ketika", "mana", "mengapa", "of", "on", "or",
    "pada", "proses", "process", "sebelum", "setelah", "the", "to",
    "untuk", "what", "when", "which", "who", "why", "yang",
})
_GENERIC_BEHAVIOR_TERMS = frozenset({
    "post", "posting", "check", "validate", "validation", "read",
    "write", "insert", "modify", "delete", "rename", "call",
    "code", "procedure", "function", "document", "data",
})


def _semantic_terms(query: str) -> set[str]:
    """Extract domain-bearing query terms without mapping questions to objects."""
    return {
        token for token in normalize(query).split()
        if len(token) >= 4 and token not in _DISCOVERY_STOPWORDS
        and token not in _GENERIC_BEHAVIOR_TERMS
    }


def _behavior_relevance(query_terms: set[str], candidate: dict,
                        operation_terms: set[str] | None = None) -> int:
    """Rank independent domain and operation evidence without question mappings.

    Domain-bearing terms are required for multi-intent queries. Posting,
    validation, and similar generic verbs provide secondary intent evidence,
    never sufficient evidence of which business process was selected.
    """
    evidence = candidate.get("behavior_evidence") or {}
    names = normalize(" ".join(str(candidate.get(key) or "") for key in
                               ("name", "object_name"))).replace(" ", "")
    destination = normalize(str(evidence.get("destination") or "")).replace(" ", "")
    relevance = 0
    for token in query_terms:
        stem = token[:max(4, len(token) - 2)]
        if token in names or stem in names:
            relevance += 3
        elif token in destination or stem in destination:
            relevance += 1
    if query_terms and not relevance:
        return 0
    for token in operation_terms or ():
        stem = token[:max(4, len(token) - 3)]
        if token in names or stem in names:
            relevance += 4
        elif token in destination or stem in destination:
            relevance += 1
    return relevance



def _behavior_candidates(company: str, query: str, data_dir: str,
                         object_type: str | None, limit: int) -> list[dict]:
    """Bounded, source-anchored read-only CALL fallback for opaque names."""
    words = set(normalize(query).split())
    focus_terms = _semantic_terms(query)
    operation_terms = words & _GENERIC_BEHAVIOR_TERMS
    terms = set()
    for word in words:
        terms.update(_BEHAVIOR.get(word, ()))
    if not terms:
        return []
    root = Path(data_dir)
    search_path = root / "search" / company / "search.db"
    graph_path = root / "depgraph" / company / "depgraph.db"
    if not search_path.is_file() or not graph_path.is_file():
        return []
    def uri(path):
        return "file:" + path.resolve().as_posix() + "?mode=ro"
    try:
        with sqlite3.connect(uri(search_path), uri=True) as db, sqlite3.connect(
            uri(graph_path), uri=True
        ) as graph:
            symbols = db.execute(
                "SELECT kind,name,object_type,object_id,object_name,source_file,line "
                "FROM symbols WHERE kind IN ('object','procedure','trigger') "
                "ORDER BY object_type,object_id,kind,name LIMIT 50000"
            ).fetchall()
            # Filter candidate CALL edges before applying the result budget.
            # ORDER BY/LIMIT on unfiltered graph rows systematically excluded
            # later object IDs and biased discovery toward early G/L objects.
            search_terms = {
                token[:max(4, len(token) - 3)]
                for token in (terms | focus_terms)
                if len(token) >= 4
            }
            predicates = " OR ".join(
                "(instr(lower(src), ?) > 0 OR instr(lower(dst), ?) > 0)"
                for _ in search_terms
            )
            params = [
                item for token in sorted(search_terms) for item in (token, token)
            ]
            edges = graph.execute(
                "SELECT src,dst FROM edges WHERE kind='CALL' AND ("
                + predicates + ") ORDER BY src,dst LIMIT 100000",
                params,
            ).fetchall()
    except sqlite3.DatabaseError:
        return []
    by_identity = {}
    for kind, name, typ, oid, object_name, source_file, line in symbols:
        if object_type and typ.casefold() != object_type.casefold():
            continue
        if not source_file:
            continue
        identity = f"{typ} {oid}" + (f".{name}" if kind == "procedure" else "")
        by_identity[identity] = (kind, name, typ, oid, object_name, source_file, line)
    results = {}
    # READ/WRITE edges from the source dependency index are useful even when
    # custom procedure names contain no recognizable business vocabulary.
    # These are static operations, not proof that a branch executes.
    action = words & {"insert", "modify", "write", "read", "validation", "validate", "delete", "rename"}
    if action:
        try:
            with sqlite3.connect(uri(graph_path), uri=True) as graph:
                operation_aliases = {
                    "validation": "VALIDATE", "validate": "VALIDATE",
                    "delete": "DELETE", "rename": "RENAME",
                    "insert": "INSERT", "modify": "MODIFY",
                    "read": "READ", "write": "WRITE",
                }
                accepted = {operation_aliases[word] for word in action}
                if "write" in action:
                    accepted.update({"INSERT", "MODIFY"})
                placeholders = ",".join("?" for _ in accepted)
                operations = graph.execute(
                    "SELECT src,src_object,table_node,usage,count FROM table_usage "
                    "WHERE upper(usage) IN (" + placeholders + ") "
                    "ORDER BY src,table_node,usage LIMIT 50000",
                    sorted(accepted),
                ).fetchall()
        except sqlite3.DatabaseError:
            operations = []
        for src, obj, table, usage, count in operations:
            if src not in by_identity:
                continue
            operation = str(usage).casefold()
            # A generic WRITE edge cannot establish INSERT, MODIFY or VALIDATE.
            # Require an explicit indexed operation for those precise verbs.
            requested = {"validation": "validate", "validate": "validate", "delete": "delete", "rename": "rename", "insert": "insert",
                         "modify": "modify", "read": "read", "write": "write"}
            if not any(operation == verb or (word == "write" and operation in {"insert", "modify"})
                       for word, verb in requested.items() if word in action):
                continue
            kind, name, typ, oid, obj_name, source_file, line = by_identity[src]
            results.setdefault(src, {
                "identity": src, "object_identity": f"{typ} {oid}",
                "name": name, "object_name": obj_name, "kind": kind,
                "score": 45, "match_reason": "indexed_table_behavior",
                "source_file": source_file, "line": line,
                "behavior_evidence": {"table": table, "operation": usage,
                                      "count": count, "runtime_executed": False,
                                      "operation_specificity": ("generic" if operation in {"read", "write"} else "explicit"),
                                      "evidence_source": "dependency_graph_table_usage"},
                "provenance": {"origin": "indexed_source", "scope": company,
                               "version": "1", "validated": True,
                               "source_file": source_file, "line": line,
                               "alias_origin": "indexed_table_behavior"},
            })
            if len(results) >= limit:
                break
    for src, dst in edges:
        destination = normalize(dst)
        # C/AL procedure identifiers often concatenate verbs and nouns
        # (PostShipment, PostItemJnlLine); require meaningful >=4-char terms.
        if src not in by_identity or not any(
            len(term) >= 4 and term in destination for term in terms
        ):
            continue
        kind, name, typ, oid, obj_name, source_file, line = by_identity[src]
        results.setdefault(src, {
            "identity": src, "object_identity": f"{typ} {oid}",
            "name": name, "object_name": obj_name, "kind": kind,
            "score": 45, "match_reason": "indexed_call_behavior",
            "source_file": source_file, "line": line,
            "behavior_evidence": {"destination": dst, "relation": "CALL",
                                  "runtime_executed": False},
            "provenance": {"origin": "indexed_source", "scope": company,
                           "version": "1", "validated": True,
                           "source_file": source_file, "line": line,
                           "alias_origin": "indexed_call_behavior"},
        })
    scored = []
    for candidate in results.values():
        relevance = _behavior_relevance(focus_terms, candidate, operation_terms)
        if focus_terms and relevance == 0:
            continue
        candidate["score"] += min(relevance * 5, 45)
        candidate["semantic_match_score"] = relevance
        scored.append(candidate)
    scored.sort(key=lambda item: (-item["score"], item["identity"]))
    return scored[:limit]



def _candidate_inventory(company: str, results_dir: str | None) -> tuple[dict, dict]:
    """Read validated candidate metadata; never trust a partial manifest."""
    if not results_dir or company.casefold() not in {"datascrip", "pt datascrip"}:
        return {}, {"status": "not_configured"}
    try:
        _, manifest = _load_manifest(Path(results_dir))
    except (CandidateResultError, OSError):
        return {}, {"status": "unavailable"}
    total = manifest["total_candidate_count"]
    completed = manifest["completed_candidate_count"]
    if completed != total or manifest["remaining_candidate_count"]:
        return {}, {"status": "incomplete", "completed": completed, "total": total}
    return manifest["candidates"], {
        "status": "validated", "total": total,
        "source_sha": manifest.get("source_sha"),
        "analysis_fingerprint": manifest.get("analysis_fingerprint"),
        "global_analysis_fingerprint": manifest.get("global_analysis_fingerprint"),
    }


def discover_nav_entrypoint_candidates(company: str, query: str, data_dir: str = "data",
                              limit: int = 10, object_type: str | None = None,
                              candidate_results_dir: str | None = None) -> dict:
    """Discover source-backed entrypoints and their graph relationships.

    No source ZIP scan or mutable index is required. Rebuilding the existing
    search/depgraph artifacts invalidates results automatically.
    """
    limit = max(1, min(int(limit), 50))
    index_identity = discovery_index_fingerprint(company, data_dir)
    inventory, inventory_status = _candidate_inventory(company, candidate_results_dir)
    matches = discover(company, query, data_dir=data_dir, limit=200, object_type=object_type)
    behavior = _behavior_candidates(company, query, data_dir, object_type, 50)
    recovery = recover_indexed_symbols(
        company, query, data_dir=data_dir,
        ignored_terms=_DISCOVERY_STOPWORDS | _GENERIC_BEHAVIOR_TERMS,
        object_type=object_type, limit=120,
    )
    recovered = recovery["candidates"]
    if matches["status"] != "found" and not behavior and not recovered:
        return {"status": matches["status"], "query": query, "candidates": [],
                "evidence_policy": "indexed_source_only",
                "discovery_index": index_identity}
    known = {item["identity"] for item in matches.get("candidates", [])}
    merged = list(matches.get("candidates", []))
    # Preserve the resolver's name ranking, but attach independently indexed
    # behavior evidence when both retrieval paths identify the same symbol.
    for item in behavior:
        if item["identity"] in known:
            existing = next(row for row in merged if row["identity"] == item["identity"])
            existing.setdefault("behavior_evidence", item["behavior_evidence"])
        else:
            merged.append(item)
            known.add(item["identity"])
    # Source-backed alternate retrieval is not tied to candidate answer values.
    # It can rescue a useful procedure whose inflected name was omitted by
    # the primary resolver, without overriding exact indexed identities.
    for item in recovered:
        if item["identity"] in known:
            existing = next(row for row in merged if row["identity"] == item["identity"])
            existing.setdefault("recovery_evidence", item["recovery_evidence"])
        else:
            merged.append(item)
            known.add(item["identity"])
    # Filter generic graph-only matches by domain-bearing terms. A posting CALL
    # is insufficient evidence of a named domain, regardless of which domain.
    query_focus = _semantic_terms(query)
    if query_focus:
        merged = [
            item for item in merged
            if item.get("match_reason") != "indexed_call_behavior"
            or _behavior_relevance(query_focus, item) > 0
        ]
    if not merged:
        return {
            "status": "insufficient_evidence", "query": query,
            "ambiguous": False, "candidates": [],
            "limitations": "Indexed edges do not supply domain-matched source evidence.",
            "evidence_policy": "indexed_source_only",
            "discovery_index": index_identity,
        }
    # Explicit C/AL operation evidence is stronger than a generic graph edge
    # for action-only requests, even when procedure names are opaque.
    # Precise mutation edges take precedence only for operation-only queries.
    # Mentioning a validation within a named business workflow does not make
    # every unrelated VALIDATE operation more relevant than the workflow itself.
    action_only = (not query_focus and bool(set(normalize(query).split()) & {
        "insert", "modify", "delete", "rename", "validate", "validation", "read", "write"
    }))
    # Rank actual source labels before interpreting graph-only relationships.
    # A domain-bearing subject should outweigh a generic Post/Receipt edge.
    # Query terms are derived from the input, never mapped to known object IDs.
    focus_order = list(dict.fromkeys(
        token for token in normalize(query).split() if token in query_focus
    ))
    operation_terms = set(normalize(query).split()) & _GENERIC_BEHAVIOR_TERMS
    from collections import Counter
    from math import log1p
    def matched_tokens(label: str) -> set[str]:
        return matched_query_tokens(label, query_focus)
    def source_label(item: dict) -> str:
        return str(item.get("name") or "") + " " + str(item.get("object_name") or "")
    # Inverse document frequency is calculated only from source-indexed
    # candidates for this request. Broad terms (Item, Code, Location) are
    # weaker than a specific multi-term business process label.
    def signature_hits(item: dict) -> set[str]:
        return set((item.get("recovery_evidence") or {}).get("signature_match", ())) & query_focus
    frequency = Counter(
        token for item in merged
        for token in (matched_tokens(source_label(item)) | signature_hits(item))
    )
    population = max(1, len(merged))
    def contextual(item: dict) -> int:
        label = source_label(item)
        hits = matched_tokens(label) | signature_hits(item)
        evidence = item.get("behavior_evidence") or {}
        destination_hits = matched_tokens(str(evidence.get("destination") or "")) - hits
        relevance = sum(
            10 + min(25, round(10 * log1p(population / (1 + frequency[token]))))
            for token in hits
        )
        relevance += 2 * len(destination_hits)
        # Independent term coverage outweighs a coincidence on one very
        # frequent noun. Multiword source labels provide stronger identity.
        relevance += 10 * max(0, len(hits) - 1)
        # Contiguous source names count only when the same contiguous phrase
        # appears in the ORIGINAL query. Filtering out intermediate words
        # manufactured false phrases (e.g. two separate workflow clauses).
        source_tokens = normalize(label).split()
        query_tokens = normalize(query).split()
        def same_token(left: str, right: str) -> bool:
            return left == right or (
                len(left) >= 6 and len(right) >= 6
                and left[:6] == right[:6]
            )
        longest = 0
        for qpos in range(len(query_tokens)):
            for spos in range(len(source_tokens)):
                length = 0
                while (qpos + length < len(query_tokens)
                       and spos + length < len(source_tokens)
                       and same_token(query_tokens[qpos + length],
                                      source_tokens[spos + length])):
                    length += 1
                longest = max(longest, length)
        relevance += 18 * max(0, longest - 1) ** 2
        # Reversing/cancelling is a distinct action; do not confuse it
        # with the positive workflow merely because both mention receipt.
        first_word = normalize(str(item.get("object_name") or "")).split()
        if first_word and first_word[0] in {
            "undo", "reverse", "cancel", "correct", "reopen", "return"
        } and first_word[0] not in normalize(query).split():
            relevance -= 15
        process_intent = bool(operation_terms & {
            "post", "posting", "validate", "validation",
            "insert", "modify", "delete", "write",
        })
        object_kind = str(item.get("object_identity") or "").split(" ", 1)[0].casefold()
        # Prefer executable procedures for posting when source evidence is
        # comparable, but never let a role prior replace strong lexical proof.
        if process_intent:
            relevance += {
                "codeunit": 5, "table": 1, "report": 0, "page": 0,
            }.get(object_kind, 0)
            if item.get("kind") == "procedure":
                relevance += 3
        if item.get("kind") == "object":
            relevance += 5
        return relevance + min(int(item.get("score", 0)), 100) // 10
    def rank(item: dict) -> tuple:
        evidence = item.get("behavior_evidence", {})
        specificity = evidence.get("operation_specificity")
        item["contextual_match_score"] = contextual(item)
        return (-int(action_only and specificity == "explicit"),
                -item["contextual_match_score"],
                -int(item["score"]), item["identity"])
    merged.sort(key=rank)
    total_ranked = len(merged)
    # Discovery should surface independent entrypoint hypotheses rather than
    # filling the result budget with dozens of procedures from one object.
    selected = []
    per_object = {}
    for item in merged:
        key = item["object_identity"]
        if per_object.get(key, 0) >= 3:
            continue
        selected.append(item)
        per_object[key] = per_object.get(key, 0) + 1
        if len(selected) >= max(50, limit * 4):
            break
    matches = {
        "status": "found", "candidates": selected,
        "ambiguous": len(selected) > 1
        and selected[0]["contextual_match_score"] == selected[1]["contextual_match_score"],
    }
    path = Path(data_dir) / "depgraph" / company / "depgraph.db"
    graph_available = path.is_file()
    graph = None
    if graph_available:
        try:
            graph = sqlite3.connect(f"file:{path.resolve().as_posix()}?mode=ro", uri=True)
            graph.execute("SELECT 1 FROM edges LIMIT 1")
            graph.execute("SELECT 1 FROM table_usage LIMIT 1")
        except sqlite3.DatabaseError:
            if graph:
                graph.close()
            graph = None
    # One-hop cross-object graph expansion. Every related object must have an
    # independently indexed source row; graph-only nodes are never presented
    # as verified Datascrip objects.
    related_source = {}
    if graph:
        source_path = Path(data_dir) / "search" / company / "search.db"
        try:
            with sqlite3.connect(f"file:{source_path.resolve().as_posix()}?mode=ro", uri=True) as source_db:
                for typ, oid, name, file, line in source_db.execute(
                    "SELECT object_type,object_id,object_name,source_file,line "
                    "FROM symbols WHERE kind='object' AND source_file IS NOT NULL"
                ):
                    related_source[f"{typ} {oid}"] = {
                        "object_identity": f"{typ} {oid}", "name": name,
                        "source_file": file, "line": line,
                    }
        except sqlite3.DatabaseError:
            related_source = {}
    candidates = []
    try:
        for item in matches["candidates"]:
            node = item["identity"]
            obj = item["object_identity"]
            # Candidate identity similarity is not evidence that the candidate
            # explains the question's condition or effect. Expose lexical
            # coverage independently of name/graph confidence; never promote
            # an index hit to a verified causal answer.
            label_hits = matched_tokens(source_label(item))
            behavior_label = str((item.get("behavior_evidence") or {}).get("destination") or "")
            behavior_hits = matched_tokens(behavior_label)
            indexed_signature_hits = signature_hits(item)
            covered_terms = sorted(label_hits | behavior_hits | indexed_signature_hits)
            unmatched_terms = sorted(query_focus - set(covered_terms))
            coverage_fraction = (
                round(len(covered_terms) / len(query_focus), 4)
                if query_focus else None
            )
            record = {
                **item,
                "source_evidence": {"file": item["source_file"], "line": item["line"]},
                "entrypoint": item["kind"] in {"procedure", "trigger"},
                "callers": [], "callees": [], "table_usage": [], "related_objects": [],
                "graph_status": "available" if graph else ("unavailable" if graph_available else "missing"),
                "question_relevance": {
                    "scope": "indexed_identity_signature_and_adjacent_graph_only",
                    "matched_query_terms": covered_terms,
                    "unmatched_query_terms": unmatched_terms,
                    "query_term_coverage": coverage_fraction,
                    "causal_answer_verified": False,
                    "complete_question_answer_verified": False,
                    "next_investigation": (
                        "expand_source_and_resolve_unmatched_question_terms"
                        if unmatched_terms else
                        "inspect_original_source_cfg_dataflow_and_business_effect"
                    ),
                },
            }
            if graph:
                for direction, key in (("dst", "callers"), ("src", "callees")):
                    other = "src" if direction == "dst" else "dst"
                    rows = graph.execute(
                        f"SELECT {other},kind,count FROM edges WHERE {direction}=? "
                        f"ORDER BY {other},kind LIMIT 25", (node,),
                    ).fetchall()
                    record[key] = [{"node": n, "kind": k, "count": count} for n, k, count in rows]
                rows = graph.execute(
                    "SELECT table_node,usage,count FROM table_usage "
                    "WHERE src=? OR src_object=? ORDER BY table_node,usage LIMIT 25",
                    (node, obj),
                ).fetchall()
                record["table_usage"] = [{"table": n, "operation": usage, "count": count}
                                         for n, usage, count in rows]
                # CALL edges can target procedures or objects. Normalize to
                # the canonical object identity before checking source proof.
                relations = []
                seen_related = set()
                for direction, items in (("calls", record["callees"]),
                                         ("called_by", record["callers"])):
                    for edge in items:
                        if edge["kind"] != "CALL":
                            continue
                        target = edge["node"].split(".", 1)[0]
                        if target == obj or target not in related_source:
                            continue
                        key = (direction, target)
                        if key in seen_related:
                            continue
                        seen_related.add(key)
                        relations.append({
                            **related_source[target], "relation": direction,
                            "via": edge["node"], "runtime_executed": False,
                            "evidence_source": "indexed_call_edge",
                        })
                record["related_objects"] = relations[:20]
                record["entrypoint"] = record["entrypoint"] and not record["callers"]
            # Confidence reflects evidence quality, not execution probability.
            # A missing graph cannot justify high-confidence flow claims.
            score = int(item["score"])
            has_graph_evidence = bool(record["callers"] or record["callees"] or record["table_usage"] or item.get("behavior_evidence"))
            record["confidence"] = (
                "high" if score >= 90 and has_graph_evidence
                else "medium" if score >= 75 or has_graph_evidence
                else "low"
            )
            record["confidence_basis"] = {
                "name_score": score,
                "source_indexed": True,
                "graph_evidence": has_graph_evidence,
                "runtime_executed": False,
                "causal_relevance_verified": False,
                "query_term_coverage": coverage_fraction,
            }
            candidate = inventory.get(obj)
            if candidate and candidate.get("status") in {"completed", "completed_with_gaps"}:
                record["candidate_evidence"] = {
                    "candidate_id": obj, "status": candidate["status"],
                    "domain": candidate.get("domain"),
                    "role_hint": candidate.get("role_hint"),
                    "evidence_class": candidate.get("evidence_class"),
                    "source_sha": candidate.get("source_sha"),
                    "runtime_executed": False,
                }
            candidates.append(record)
    finally:
        if graph:
            graph.close()
    return {
        "status": "found", "query": query, "ambiguous": matches["ambiguous"],
        "candidates": candidates[:limit], "total_ranked": total_ranked,
        "graph_status": "available" if graph else ("unavailable" if graph_available else "missing"),
        "evidence_policy": "indexed_source_only",
        "question_answer_verified": False,
        "next_investigation": "select_and_audit_original_source_and_causal_path",
        "alternate_retrieval": {
            "method": recovery["method"],
            "status": recovery["status"],
            "truncated": recovery["truncated"],
            "introduced_candidates": sum(
                1 for candidate in candidates[:limit]
                if candidate.get("match_reason") == "indexed_morphology_recovery"),
            "causal_answer_verified": False,
        },
        "candidate_inventory": inventory_status,
        "discovery_index": index_identity,
        "limitations": "Static references only; graph edges do not prove runtime execution.",
    }
