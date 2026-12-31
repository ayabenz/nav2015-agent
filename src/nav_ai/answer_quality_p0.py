"""P0: grounded business entity discovery before any NAV control-flow analysis.

The output is a source-backed *target plan*, not a business answer or proof of
execution. No NAV object IDs or business question/answer mappings are embedded.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

WORD = re.compile(r"[\w]+", re.UNICODE)
TITLE = re.compile(r"\b(?:[A-Z][A-Za-z0-9_'/-]*\s+){1,5}[A-Z][A-Za-z0-9_'/-]*\b")
START = frozenset({"apa", "apakah", "bagaimana", "mengapa", "kenapa", "ketika",
    "jika", "bila", "saat", "kapan", "why", "what", "when", "which", "how",
    "the", "a", "an", "dari", "untuk", "pada", "tunjukkan", "jelaskan",
    "cari", "temukan", "periksa", "cek", "lihat", "telusuri",
    "identifikasi", "analisis", "tampilkan", "show", "find",
    "inspect", "trace", "check", "explain", "analyze", "analyse"})
STOP = START | frozenset({"yang", "dengan", "dan", "atau", "oleh", "di", "ke",
    "ini", "itu", "tersebut", "adalah", "dalam", "setelah", "sebelum",
    "agar", "terhadap", "saja", "semua", "seluruh", "akan", "bisa",
    "dapat", "tidak", "ada", "suatu", "where", "does", "did",
    "from", "with", "after", "before", "then", "is", "are", "of", "in", "to", "for"})
TRIGGER_VERBS = {
    "OnDelete": ("hapus", "dihapus", "menghapus", "penghapusan",
                 "delete", "deleted", "deletion", "remove", "removed"),
    "OnInsert": ("tambah", "ditambah", "menambah", "buat", "dibuat",
                 "insert", "inserted", "create", "created"),
    "OnModify": ("ubah", "diubah", "mengubah", "perubahan", "modifikasi",
                 "modify", "modified", "change", "changed", "update"),
    "OnRename": ("ganti", "diganti", "mengganti", "rename", "renamed"),
    "OnValidate": ("validasi", "divalidasi", "memvalidasi", "validate", "validated"),
}
OBJECT = re.compile(r"(?i)^(table|page|codeunit|report|query|xmlport)\s*(\d+)$")
EXPLICIT = re.compile(r"(?i)\b(table|page|codeunit|report|query|xmlport)\s*[-#:]?\s*(\d{1,8})\b")


def normalize(value: str) -> str:
    return " ".join(WORD.findall(str(value).casefold()))


def tokens(value: str) -> list[str]:
    verbs = {w for group in TRIGGER_VERBS.values() for w in group}
    return [word for word in WORD.findall(value.casefold())
            if len(word) > 1 and word not in STOP and word not in verbs
            and word not in {trigger.casefold() for trigger in TRIGGER_VERBS}]


def requested_triggers(question: str) -> list[str]:
    words = set(WORD.findall(question.casefold()))
    # General task-grammar stemming, not NAV business-domain aliases.
    stems = {
        "OnDelete": ("hapus", "delete", "remov"),
        "OnInsert": ("tambah", "buat", "insert", "creat"),
        "OnModify": ("ubah", "modif", "chang", "updat"),
        "OnRename": ("ganti", "renam"),
        "OnValidate": ("valid",),
    }
    return [name for name, verbs in TRIGGER_VERBS.items()
            if words.intersection(verbs) or name.casefold() in words
            or any(root in word for root in stems[name] for word in words)]


def entity_mentions(question: str, *, limit: int = 8) -> list[dict]:
    if type(limit) is not int or not 0 <= limit <= 20:
        raise ValueError("invalid mention limit")
    found = {}
    def add(value: str, position: int, origin: str, strength: int) -> None:
        terms = value.split()
        while terms and terms[0].casefold() in START:
            terms.pop(0)
        while terms and terms[-1].casefold() in STOP:
            terms.pop()
        if len(terms) > 2 and terms[0].casefold() in (
                "table", "page", "codeunit", "report", "query"):
            add(" ".join(terms[1:]), position,
                origin + "_without_object_type", strength + 2)
        phrase = " ".join(terms)
        key = normalize(phrase)
        if not key or len(phrase) < 3 or key in {
                trigger.casefold() for trigger in TRIGGER_VERBS}:
            return
        candidate = {"phrase": phrase, "normalized": key, "origin": origin,
                     "strength": strength + min(4, len(key.split())),
                     "position": position}
        if key not in found or candidate["strength"] > found[key]["strength"]:
            found[key] = candidate
    for match in re.finditer(r'["“]([^"”]{3,100})["”]', question):
        add(match.group(1), match.start(), "quoted", 12)
    for match in TITLE.finditer(question):
        parts = match.group().split()
        while parts and parts[0].casefold() in START:
            parts.pop(0)
        if len(parts) >= 2:
            add(" ".join(parts), match.start(), "capitalized_phrase", 10)
    for match in re.finditer(r"\b[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]+)+\b", question):
        add(match.group(), match.start(), "camel_identifier", 10)
    return sorted(found.values(), key=lambda item: (
        -item["strength"], item["position"]))[:limit]


def lookup_queries(question: str, *, limit: int = 8) -> list[dict]:
    if type(limit) is not int or not 0 <= limit <= 16:
        raise ValueError("invalid lookup budget")
    queries = [{"query": mention["phrase"], "anchored": True,
                "origin": mention["origin"]}
               for mention in entity_mentions(question, limit=limit)]
    queries += [{"query": word, "anchored": False, "origin": "content_term"}
                for word in dict.fromkeys(tokens(question)) if len(word) >= 4]
    seen, result = set(), []
    for query in queries:
        key = normalize(query["query"])
        if key not in seen:
            seen.add(key)
            result.append(query)
        if len(result) >= limit:
            break
    return result


def _rank_hit(question: str, hit: Mapping, mentions: list[dict],
              retrieval_query: str) -> dict | None:
    kind, identifier = hit.get("object_type"), hit.get("object_id")
    if not isinstance(kind, str) or type(identifier) is not int or identifier < 1:
        return None
    if not OBJECT.fullmatch(f"{kind} {identifier}"):
        return None
    target = f"{kind.capitalize()} {identifier}"
    name = str(hit.get("name") or "")
    object_name = str(hit.get("object_name") or name)
    obj, symbol = normalize(object_name), normalize(name)
    strength, classification, phrase = 0.0, "provider_only_unverified", None
    # An original source object title embedded as a complete phrase is a
    # grounded identity even when the user writes it in lowercase. A single
    # common token is insufficient; token boundaries prevent partial matches.
    normalized_question = normalize(question)
    if (hit.get("kind") == "object" and len(obj.split()) >= 2 and
            f" {obj} " in f" {normalized_question} "):
        strength, classification, phrase = (
            108 + len(obj.split()), "source_title_in_question", object_name)
    for mention in mentions:
        key = mention["normalized"]
        if key == obj:
            score, category = 110 + len(key.split()), "exact_object_phrase"
        elif key == symbol and hit.get("kind") == "object":
            score, category = 106 + len(key.split()), "exact_symbol_phrase"
        elif (len(key.split()) > 1 and
                (obj.startswith(key + " ") or obj.endswith(" " + key))):
            score, category = 88, "contained_object_phrase"
        else:
            continue
        if score > strength:
            strength, classification, phrase = score, category, mention["phrase"]
    # Source-index structural correlation is an inspection hypothesis, not
    # a named entity or semantic proof. It needs at least two independent
    # question concepts, including one in the containing object's own title.
    structural_terms = hit.get("structural_query_terms")
    title_terms = hit.get("structural_title_terms")
    indirect = bool(
        hit.get("kind") == "object" and
        isinstance(structural_terms, list) and len(set(structural_terms)) >= 2 and
        isinstance(title_terms, list) and title_terms
    )
    if indirect and not strength:
        strength, classification = 64 + min(8, len(set(structural_terms))), (
            "structural_source_hypothesis")
    overlaps = set(tokens(question)) & (
        set(tokens(name)) | set(tokens(object_name)))
    if not strength and overlaps:
        object_tokens = set(tokens(object_name))
        strength = (22 * len(overlaps) / max(1, len(object_tokens))
                    if len(overlaps) > 1 else 10)
        classification = "lexical_unanchored"
    symbol_kind = str(hit.get("kind") or "object").casefold()
    score = strength + (8 if symbol_kind == "object" else
                        1 if symbol_kind == "procedure" else -5)
    triggers = requested_triggers(question)
    # NAV record lifecycle triggers belong to Table. When a Page title
    # exactly matches a business entity while the source Table uses a Header
    # or Line suffix, lifecycle questions must prioritize Table candidates.
    if triggers and kind.casefold() == "table":
        score += 26
    if triggers and kind.casefold() == "page":
        score -= 12
    types = [word for word in WORD.findall(question.casefold())
             if word in {"table", "page", "codeunit", "report"}]
    if types:
        score += 20 if kind.casefold() == types[0] else -20
    return {
        "target": target, "symbol": name, "symbol_kind": symbol_kind,
        "object_name": object_name, "source_file": hit.get("source_file"),
        "source_sha256": hit.get("source_sha256"),
        "line_start": hit.get("line") or hit.get("object_line_start"),
        "line_end": hit.get("line_end"),
        "object_line_start": hit.get("object_line_start"),
        "rank_score": round(score, 4),
        "match_class": classification, "entity_phrase": phrase,
        "strong_entity_anchor": strength >= 80,
        "structural_source_hypothesis": indirect and strength < 80,
        "structural_query_terms": hit.get("structural_query_terms", []),
        "structural_source_symbols": hit.get("structural_source_symbols", []),
        "eligible_for_target_inspection": strength >= 80 or indirect or (
            strength >= 20 and not mentions),
        "retrieval_query": retrieval_query,
        "source_retrieved": True, "source_statement_verified": False,
        "semantic_claim_verified": False, "causal_claim_verified": False,
        "runtime_verified": False,
    }


def rank_entity_hits(question: str, batches: list[Mapping],
                     *, limit: int = 6) -> dict:
    if type(limit) is not int or not 1 <= limit <= 20:
        raise ValueError("invalid candidate budget")
    mentions, chosen = entity_mentions(question), {}
    for batch in batches:
        for position, hit in enumerate(batch.get("evidence") or []):
            if not isinstance(hit, Mapping):
                continue
            item = _rank_hit(question, hit, mentions, str(batch.get("query") or ""))
            if item is None:
                continue
            item["provider_result_rank"] = position
            key = (item["target"], item["symbol_kind"], item["symbol"])
            if key not in chosen or item["rank_score"] > chosen[key]["rank_score"]:
                chosen[key] = item
    for match in EXPLICIT.finditer(question):
        target = match.group(1).capitalize() + " " + str(int(match.group(2)))
        if not any(item["target"] == target for item in chosen.values()):
            chosen[(target, "explicit", target)] = {
                "target": target, "object_name": None, "symbol": target,
                "symbol_kind": "explicit_object", "source_file": None,
                "source_sha256": None, "line_start": None,
                "object_line_start": None, "rank_score": 140,
                "provider_result_rank": 0, "entity_phrase": match.group(0),
                "match_class": "user_supplied_identifier",
                "strong_entity_anchor": True,
                "eligible_for_target_inspection": True,
                "source_retrieved": False, "source_statement_verified": False,
                "semantic_claim_verified": False, "causal_claim_verified": False,
                "runtime_verified": False}
    ordered = sorted(chosen.values(), key=lambda item: (
        -item["rank_score"], item["provider_result_rank"], item["target"]))
    eligible = [item for item in ordered
                if item["eligible_for_target_inspection"]]
    # Equal scores alone do not make a multi-entity question ambiguous.
    # Ambiguity is competing original objects for the SAME grounded mention;
    # two distinct source titles explicitly named in the question represent
    # separate entities to investigate, not alternative identities.
    def _anchor(item: Mapping) -> str:
        if not item.get("strong_entity_anchor"):
            return ""
        return normalize(item.get("entity_phrase") or "")
    ambiguous = bool(
        len(eligible) >= 2 and
        eligible[0]["target"] != eligible[1]["target"] and
        abs(eligible[0]["rank_score"] - eligible[1]["rank_score"]) < 5 and
        _anchor(eligible[0]) == _anchor(eligible[1])
    )
    distinct_anchors = sorted({
        _anchor(item) for item in eligible if _anchor(item)
    })
    return {
        "status": "candidates_found" if eligible else "insufficient_entity_evidence",
        "candidates": eligible[:limit],
        "weak_candidates": ordered[:limit], "eligible_count": len(eligible),
        "total_ranked": len(ordered), "ambiguous_object_identity": ambiguous,
        "distinct_grounded_entity_count": len(distinct_anchors),
        "multi_entity_question": len(distinct_anchors) >= 2,
        "entity_mentions": mentions,
        "required_trigger_names": requested_triggers(question),
        "verified_claims": 0, "semantic_answer_verified": False,
        "runtime_verified": False,
    }


def confirm_indexed_target(candidate: Mapping, audit: Mapping,
                           *, requested_trigger_names: list[str] | None = None) -> dict:
    response = audit.get("result", audit)
    if not isinstance(response, Mapping):
        response = {}
    source = response.get("source")
    target = candidate.get("target")
    if (not isinstance(target, str) or not isinstance(source, Mapping)
            or normalize(target) != normalize(response.get("target") or "")
            or not isinstance(source.get("file"), str)
            or not isinstance(source.get("sha256"), str)
            or not re.fullmatch(r"[0-9a-fA-F]{64}", source["sha256"])):
        return {"status": "unresolved", "target": target,
                "reason": "source_identity_not_audited", "semantic_verified": False}
    filename = candidate.get("source_file")
    if (filename and not source["file"].replace("\\", "/").casefold().endswith(
            str(filename).replace("\\", "/").casefold())):
        return {"status": "unresolved", "target": target,
                "reason": "source_file_mismatch", "semantic_verified": False}
    triggers = [item for item in response.get("triggers", [])
                if isinstance(item, Mapping)]
    requested = requested_trigger_names or []
    selected = [dict(item) for item in triggers
                if item.get("name") in requested]
    matched_names = {item.get("name") for item in selected}
    return {
        "status": "source_identity_audited", "target": target,
        "object_name": candidate.get("object_name"),
        "source_file": source["file"], "source_sha256": source["sha256"],
        "requested_trigger_names": requested, "matched_triggers": selected,
        "missing_triggers": [t for t in requested if t not in matched_names],
        "object_identity_verified": True, "trigger_declarations_verified": bool(selected),
        "trigger_body_verified": False, "effects_verified": False,
        "semantic_verified": False, "runtime_verified": False,
    }


def scan_original_symbol_index(question: str, *, data_dir: str = "data",
                               company: str = "datascrip",
                               max_objects: int = 50000,
                               max_candidates: int = 120) -> dict:
    """Read-only complete NAV object-title lookup beyond a tool's top-N cap.

    No original-source execution is inferred. Every candidate still requires
    original source identity and trigger attestation before claim promotion.
    """
    import sqlite3
    from pathlib import Path
    if (not isinstance(company, str) or not re.fullmatch(
            r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", company)
            or company in (".", "..") or type(max_objects) is not int
            or not 1 <= max_objects <= 200000
            or type(max_candidates) is not int
            or not 1 <= max_candidates <= 500):
        raise ValueError("invalid source-index scan request")
    path = Path(data_dir) / "search" / company / "search.db"
    if not path.is_file():
        return {"status": "index_missing", "evidence": [], "scanned": 0,
                "full_scan_complete": False, "source_verified": False}
    query = normalize(question)
    anchors = [m["normalized"] for m in entity_mentions(question)]
    # Selection is bounded, but the object scan must continue after the first
    # max_candidates matches. Otherwise provider ordering still hides later
    # exact identities (typically after numerous similarly named Pages).
    import heapq
    selected, scanned, matched, scan_truncated = [], 0, 0, False
    lifecycle = bool(requested_triggers(question))
    uri = "file:" + path.resolve().as_posix() + "?mode=ro"
    try:
        with sqlite3.connect(uri, uri=True) as db:
            db.execute("PRAGMA query_only=ON")
            cursor = db.execute(
                "SELECT kind,name,object_type,object_id,object_name,"
                "source_file,line,line_end FROM symbols "
                "WHERE kind='object' ORDER BY object_type,object_id")
            for (kind, name, obj_type, object_id, obj_name,
                 source_file, line, line_end) in cursor:
                if scanned >= max_objects:
                    scan_truncated = True
                    break
                scanned += 1
                title = normalize(obj_name or name or "")
                if not title:
                    continue
                full = len(title.split()) >= 2 and (
                    f" {title} " in f" {query} ")
                exact_anchor = any(title == anchor for anchor in anchors)
                partial_anchor = any(
                    title.startswith(anchor + " ") or
                    title.endswith(" " + anchor) for anchor in anchors)
                if not (full or exact_anchor or partial_anchor):
                    continue
                matched += 1
                # Grounded exact identity dominates expanded title matches;
                # Table is only a tie-breaker for requested record lifecycle.
                rank = (int(exact_anchor), int(full),
                        int(lifecycle and str(obj_type).casefold() == "table"),
                        -abs(len(title.split()) - min(
                            (len(a.split()) for a in anchors),
                            default=len(title.split()))))
                row = {"kind": kind, "name": name,
                       "object_type": obj_type, "object_id": object_id,
                       "object_name": obj_name, "source_file": source_file,
                       "line": line, "line_end": line_end}
                # Monotonic index makes equal-priority output deterministic.
                priority = (rank, -scanned)
                item = (priority, row)
                if len(selected) < max_candidates:
                    heapq.heappush(selected, item)
                elif priority > selected[0][0]:
                    heapq.heapreplace(selected, item)
    except sqlite3.Error:
        return {"status": "index_error", "evidence": [],
                "scanned": scanned, "full_scan_complete": False,
                "source_verified": False}
    evidence = [row for _, row in sorted(selected, reverse=True)]
    return {
        "status": "found" if evidence else "no_object_title_match",
        "evidence": evidence, "scanned": scanned,
        "matched": matched, "candidate_results_truncated": matched > max_candidates,
        "full_scan_complete": not scan_truncated,
        "source_verified": False, "semantic_verified": False}


def scan_structural_symbol_index(question: str, *, data_dir: str = "data",
                                 company: str = "datascrip",
                                 max_symbols: int = 200000,
                                 max_candidates: int = 12) -> dict:
    """Discover *hypotheses* when titles are not directly named in a question.

    Correlate independent question terms across an indexed object title and
    its own field/procedure declaration. This is generic structural discovery,
    never a translation dictionary, a business answer, or proof of execution.
    A single coincidental source term is intentionally insufficient.
    """
    import sqlite3
    from pathlib import Path
    if (not isinstance(company, str) or not re.fullmatch(
            r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", company)
            or company in (".", "..") or type(max_symbols) is not int
            or not 1 <= max_symbols <= 500000
            or type(max_candidates) is not int
            or not 1 <= max_candidates <= 100):
        raise ValueError("invalid structural source-index scan request")
    path = Path(data_dir) / "search" / company / "search.db"
    if not path.is_file():
        return {"status": "index_missing", "evidence": [], "scanned": 0,
                "full_scan_complete": False, "semantic_verified": False}
    terms = list(dict.fromkeys(t for t in tokens(question) if len(t) >= 3))[:16]
    if len(terms) < 2:
        return {"status": "insufficient_query_concepts", "evidence": [],
                "scanned": 0, "full_scan_complete": False,
                "semantic_verified": False}

    def correlate(value: str) -> set[str]:
        source_tokens = normalize(value).split()
        return {term for term in terms for source in source_tokens
                if term == source or (
                    len(term) >= 6 and len(source) >= 6 and
                    term[:5] == source[:5] and abs(len(term) - len(source)) <= 4)}

    objects: dict[tuple[str, int], dict] = {}
    scanned, truncated = 0, False
    uri = "file:" + path.resolve().as_posix() + "?mode=ro"
    try:
        with sqlite3.connect(uri, uri=True) as db:
            db.execute("PRAGMA query_only=ON")
            cursor = db.execute(
                "SELECT kind,name,object_type,object_id,object_name,"
                "source_file,line,line_end FROM symbols "
                "WHERE kind IN ('object','field','procedure') "
                "ORDER BY object_type,object_id")
            for (kind, name, obj_type, object_id, obj_name,
                 source_file, line, line_end) in cursor:
                if scanned >= max_symbols:
                    truncated = True
                    break
                scanned += 1
                if not isinstance(obj_type, str) or type(object_id) is not int:
                    continue
                title = obj_name or (name if kind == "object" else "")
                title_matches = correlate(title)
                member_matches = correlate(name) if kind != "object" else set()
                if not title_matches and not member_matches:
                    continue
                key = (obj_type, object_id)
                item = objects.setdefault(key, {
                    "kind": "object", "name": title,
                    "object_type": obj_type, "object_id": object_id,
                    "object_name": title, "source_file": source_file,
                    "line": 1, "line_end": line_end,
                    "_title": set(), "_members": set(), "_symbol_names": [],
                })
                item["_title"].update(title_matches)
                item["_members"].update(member_matches)
                if kind == "object":
                    item["source_file"] = source_file
                    item["line"] = line
                    item["line_end"] = line_end
                if member_matches and len(item["_symbol_names"]) < 5:
                    item["_symbol_names"].append({
                        "kind": kind, "name": name,
                        "query_terms": sorted(member_matches),
                        "source_line": line,
                    })
    except sqlite3.Error:
        return {"status": "index_error", "evidence": [],
                "scanned": scanned, "full_scan_complete": False,
                "semantic_verified": False}
    candidates = []
    for item in objects.values():
        matched = item["_title"] | item["_members"]
        if not item["_title"] or len(matched) < 2:
            continue
        item["structural_query_terms"] = sorted(matched)
        item["structural_title_terms"] = sorted(item["_title"])
        item["structural_source_symbols"] = item.pop("_symbol_names")
        item["_rank"] = (len(item["_title"]), len(matched),
                         len(item["structural_source_symbols"]))
        del item["_title"], item["_members"]
        candidates.append(item)
    candidates.sort(key=lambda row: (
        -row["_rank"][0], -row["_rank"][1], -row["_rank"][2],
        row["object_type"], row["object_id"]))
    selected = candidates[:max_candidates]
    for row in selected:
        row.pop("_rank", None)
    return {
        "status": "hypotheses_found" if selected else "no_structural_match",
        "evidence": selected, "scanned": scanned,
        "matched_objects": len(candidates),
        "candidate_results_truncated": len(candidates) > max_candidates,
        "full_scan_complete": not truncated,
        "source_verified": False, "semantic_verified": False,
    }
