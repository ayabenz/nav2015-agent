"""Evidence-grounded NAV name resolution using the existing symbol SQLite index.

This module is deliberately read-only and does not affect analyzer fingerprints.
"""
from __future__ import annotations

import re
import sqlite3
from difflib import SequenceMatcher
from pathlib import Path

ABBREVIATIONS = {
    "gen": "general", "jnl": "journal", "whse": "warehouse",
    "purch": "purchase", "cust": "customer", "vend": "vendor",
    "qty": "quantity", "no": "number", "inv": "invoice",
    "rcpt": "receipt", "shpt": "shipment",
    "appln": "application", "mgt": "management", "doc": "document",
    "prod": "production",
}
# Shared syntax contract for NAV object/procedure tool targets.
CANONICAL = re.compile(
    r"^(Table|Page|Codeunit|Report|Query|XMLport|MenuSuite|Form|Dataport)\s*"
    r"(\d+)(?:\s*\.\s*(@?[A-Za-z_][A-Za-z0-9_]*(?::[A-Za-z0-9_]+)?))?$",
    re.I,
)
NAV_OBJECT_TYPES = {
    kind.casefold(): kind for kind in
    ("Table", "Page", "Codeunit", "Report", "Query", "XMLport",
     "MenuSuite", "Form", "Dataport")
}


def canonical_nav_identity(value: str) -> str | None:
    """Normalize identity syntax only; never infer NAV object from a name."""
    if not isinstance(value, str):
        return None
    match = CANONICAL.fullmatch(value.strip())
    if match is None:
        return None
    kind, number, procedure = match.groups()
    identity = f"{NAV_OBJECT_TYPES[kind.casefold()]} {int(number)}"
    return f"{identity}.{procedure}" if procedure is not None else identity


def normalize(value: str) -> str:
    """Tokenize C/AL CamelCase, punctuation and standard NAV abbreviations.

    The original source identifier is never modified. Splitting CamelCase
    allows domain-independent retrieval of concatenated symbols such as
    PostItemJnlLine without requiring per-procedure aliases.
    """
    separated = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])", " ", value)
    tokens = re.findall(r"[a-z0-9]+", separated.casefold())
    # Generic Indonesian action vocabulary, not process/object mappings.
    # This permits an Indonesian passive question to match English C/AL
    # operation names without changing the source identifier or evidence.
    action_words = {
        "diposting": "posting", "memposting": "posting",
        "divalidasi": "validation", "memvalidasi": "validation",
        "diperiksa": "check", "memeriksa": "check",
        "dicek": "check", "mengecek": "check",
    }
    return " ".join(ABBREVIATIONS.get(action_words.get(token, token),
                                      action_words.get(token, token)) for token in tokens)


# Business synonyms are query-side hints only. They cannot manufacture an object.
BUSINESS_ALIASES = {
    "sales posting": ("sales post",),
    "purchase posting": ("purchase post", "purch post"),
    "general journal posting": ("general journal post", "gen jnl post"),
    "warehouse shipment": ("whse shipment",),
    "warehouse posting": ("warehouse post", "whse post"),
    "sales shipment posting": ("sales shipment post", "sales post"),
    "purchase receipt posting": ("purchase receipt post", "purchase post"),
    "item journal posting": ("item journal post", "item jnl post"),
}
STOP_WORDS = {"the", "a", "an", "for", "of", "in", "to"}
ALIAS_CONTRACT_VERSION = "1"
CURATED_ALIAS_PROVENANCE = {
    key: {"origin": "curated", "scope": "NAV", "version": ALIAS_CONTRACT_VERSION, "validated": True}
    for key in BUSINESS_ALIASES
}


def _fuzzy_score(name: str, query: str) -> tuple[int, str] | None:
    """Conservative typo fallback; never outrank normalized exact evidence."""
    candidate = normalize(name)
    if len(query) < 5 or abs(len(candidate) - len(query)) > 3:
        return None
    ratio = SequenceMatcher(None, candidate, query, autojunk=False).ratio()
    if ratio < 0.86:
        return None
    return (int(40 * ratio), "bounded_fuzzy_name")


def _intent_boost(kind: str, name: str, object_type: str, query: str) -> int:
    """Small intent boost; do not claim graph evidence."""
    words = set(query.split())
    if "posting" in words or "post" in words:
        return 4 if "post" in normalize(name).split() and kind == "procedure" else 0
    if "journal" in words and "page" in words:
        return 4 if object_type.casefold() == "page" else 0
    return 0



def _graph_evidence(company: str, data_dir: str, candidates: list[dict], query: str) -> None:
    """Read-only static graph hints for business intent; never imply execution."""
    intent = set(query.split()) & {"post", "posting", "journal", "warehouse", "shipment"}
    if not intent or not candidates:
        return
    path = Path(data_dir) / "depgraph" / company / "depgraph.db"
    if not path.is_file():
        return
    uri = f"file:{path.resolve().as_posix()}?mode=ro"
    try:
        with sqlite3.connect(uri, uri=True) as db:
            for candidate in candidates[:50]:
                node = candidate["identity"]
                obj = candidate["object_identity"]
                rows = db.execute(
                    "SELECT kind, SUM(count) FROM edges "
                    "WHERE src IN (?,?) OR dst IN (?,?) "
                    "GROUP BY kind ORDER BY kind LIMIT 8",
                    (node, obj, node, obj),
                ).fetchall()
                relevant = [(kind, int(total)) for kind, total in rows
                            if kind in {"CALL", "READ", "WRITE"} and total and total > 0]
                if not relevant:
                    continue
                boost = min(3, sum(1 for kind, _ in relevant if kind == "CALL") * 2
                            + sum(1 for kind, _ in relevant if kind in {"READ", "WRITE"}))
                candidate["score"] += boost
                candidate["graph_evidence"] = {
                    "policy": "static_index_only", "graph": "depgraph.db",
                    "relations": [{"kind": kind, "count": total} for kind, total in relevant],
                    "score_boost": boost, "runtime_executed": False,
                }
    except sqlite3.DatabaseError:
        return


def _query_variants(query: str) -> list[str]:
    normalized = normalize(query)
    variants = [normalized]
    for alias in BUSINESS_ALIASES.get(normalized, ()):
        expanded = normalize(alias)
        if expanded not in variants:
            variants.append(expanded)
    return variants


def _score(name: str, object_name: str, variants: list[str]) -> tuple[int, str] | None:
    norm_name, norm_object = normalize(name), normalize(object_name or "")
    best = None
    for index, query in enumerate(variants):
        tokens = [t for t in query.split() if t not in STOP_WORDS]
        if not tokens:
            continue
        words = set(tokens)
        name_tokens, object_tokens = set(norm_name.split()), set(norm_object.split())
        if norm_name == query:
            score, reason = 100, "exact_normalized_name"
        elif norm_object == query:
            score, reason = 90, "exact_normalized_object_name"
        elif words.issubset(name_tokens):
            score, reason = 75, "all_tokens_in_name"
        elif words.issubset(object_tokens):
            score, reason = 65, "all_tokens_in_object_name"
        elif query in norm_name:
            score, reason = 60, "name_phrase"
        elif query in norm_object:
            score, reason = 55, "object_name_phrase"
        else:
            # Natural-language questions contain several process and condition
            # terms that will never all occur in one NAV symbol. Rank partial
            # evidence instead of incorrectly concluding that no entity exists.
            # A lexical hit remains a hypothesis, never proof of behavior.
            significant = [
                token for token in words
                if len(token) >= 4 and token not in {
                    "what", "when", "which", "where", "how", "does", "before",
                    "after", "dalam", "proses", "bagaimana", "kapan", "yang",
                    "dengan", "sebelum", "setelah", "untuk", "terhadap",
                    "dibuat", "menentukan", "apakah", "dari", "pada",
                }
            ]
            def overlap(haystack: str) -> int:
                compact = haystack.replace(" ", "")
                # Prefix comparison supports abbreviated source identifiers
                # (Reclass vs Reclassification) without curated mappings.
                # One generic word must not tie a three-term process name.
                return sum(
                    1 for token in significant
                    if token in compact
                    or token[:min(len(token), 6)] in compact
                )
            name_matches = overlap(norm_name)
            object_matches = overlap(norm_object)
            coverage = max(name_matches, object_matches)
            if not coverage:
                continue
            # Partial matches rank beneath exact/all-token matches and
            # reward independent terms rather than one generic posting verb.
            score = min(74, 18 + coverage * 12 + (7 if name_matches >= 2 else 0))
            reason = "partial_query_token_coverage"
        if index:
            score -= 10
            reason = "business_alias:" + reason
        if best is None or score > best[0]:
            best = (score, reason)
    return best


def discover(company: str, query: str, data_dir: str = "data", limit: int = 20,
             object_type: str | None = None, kind: str | None = None) -> dict:
    """Rank source-backed candidates, optionally filtered by NAV object type/kind."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", company) or company in {".", ".."}:
        raise ValueError("Invalid company identifier")
    if not isinstance(query, str) or not query.strip() or len(query) > 256:
        raise ValueError("Query must contain 1 to 256 characters")
    if object_type is not None and not re.fullmatch(r"[A-Za-z]+", object_type):
        raise ValueError("Invalid object type")
    if kind is not None and kind not in {"object", "procedure", "trigger"}:
        raise ValueError("Invalid symbol kind")
    # Callers may request a larger bounded pool for cross-object reranking.
    # The public discovery output remains independently paged and capped.
    limit = max(1, min(int(limit), 250))
    canonical_query = canonical_nav_identity(query)
    if canonical_query is not None:
        query = canonical_query
    match = CANONICAL.fullmatch(query.strip())
    # A qualified canonical procedure must not be silently resolved to its
    # parent object. Its symbol is an independent indexed identity.
    qualified_procedure = match.group(3) if match else None
    if qualified_procedure and kind == "object":
        return {"status": "not_found", "query": query,
                "normalized_query": normalize(query), "candidates": [],
                "ambiguous": False}
    variants = _query_variants(qualified_procedure if qualified_procedure else query)
    path = Path(data_dir) / "search" / company / "search.db"
    if not path.is_file():
        return {"status": "index_missing", "query": query, "candidates": []}
    uri = f"file:{path.resolve().as_posix()}?mode=ro"
    with sqlite3.connect(uri, uri=True) as db:
        where = ["kind IN ('object','procedure','trigger')"]
        args = []
        if object_type:
            where.append("object_type=? COLLATE NOCASE")
            args.append(object_type)
        if kind:
            where.append("kind=?")
            args.append(kind)
        if match:
            where.extend(["kind=?" if qualified_procedure else "kind='object'",
                          "object_type=? COLLATE NOCASE", "object_id=?"])
            if qualified_procedure:
                args.append("procedure")
                where.append("lower(name)=lower(?)")
                args.extend([match.group(1), int(match.group(2)), qualified_procedure])
            else:
                args.extend([match.group(1), int(match.group(2))])
        else:
            # Every candidate must contain at least one full query token.
            # Keep SQL prefilter broad enough for NAV abbreviations and aliases.
            leading = {variant.split()[0] for variant in variants if variant.split()}
            tokens = leading | {abbr for abbr, expanded in ABBREVIATIONS.items() if expanded in leading}
            predicates = " OR ".join(
                "(instr(lower(name), ?) > 0 OR instr(lower(object_name), ?) > 0)"
                for _ in tokens
            )
            if len(variants[0]) < 5:
                where.append("(" + predicates + ")")
                args.extend(value for token in sorted(tokens) for value in (token, token))
        rows = db.execute(
            "SELECT kind,name,object_type,object_id,object_name,source_file,line "
            "FROM symbols WHERE " + " AND ".join(where) +
            " ORDER BY object_type,object_id,kind,name", args,
        ).fetchall()
    candidates = []
    for symbol_kind, name, typ, oid, object_name, source_file, line in rows:
        scored = (100, "canonical_id") if match else _score(name, object_name, variants)
        if scored is None and not match:
            scored = _fuzzy_score(name, variants[0])
        if scored is None:
            continue
        score, reason = scored
        score += _intent_boost(symbol_kind, name, typ, variants[0])
        identity = f"{typ} {oid}" + (f".{name}" if symbol_kind == "procedure" else "")
        candidates.append({
            "identity": identity, "object_identity": f"{typ} {oid}",
            "name": name, "object_name": object_name, "kind": symbol_kind,
            "score": score, "match_reason": reason,
            "source_file": source_file, "line": line,
            "provenance": {"origin": "indexed_source", "scope": company,
                           "version": ALIAS_CONTRACT_VERSION, "validated": True,
                           "source_file": source_file, "line": line,
                           "alias_origin": "curated" if reason.startswith("business_alias:") else "source_name"},
        })
    # SQL symbol indexes may contain duplicate declarations of the same
    # object/procedure. Deduplicate identity before ambiguity assessment.
    unique = {}
    for candidate in candidates:
        unique.setdefault(candidate["identity"], candidate)
    candidates = list(unique.values())
    _graph_evidence(company, data_dir, candidates, variants[0])
    candidates.sort(key=lambda item: (-item["score"], item["kind"] != "object", item["identity"]))
    ambiguous = len(candidates) > 1 and candidates[0]["score"] == candidates[1]["score"]
    return {
        "status": "found" if candidates else "not_found",
        "query": query, "normalized_query": normalize(query),
        "candidates": candidates[:limit], "ambiguous": ambiguous,
    }


def resolve_unique(company: str, target: str, data_dir: str = "data",
                   kind: str | None = None, object_type: str | None = None) -> str:
    """Resolve only a unique highest-ranked identity; reject ties."""
    match = CANONICAL.fullmatch(target.strip())
    if match:
        if object_type and match.group(1).casefold() != object_type.casefold():
            raise ValueError(f"Expected {object_type} target")
        if kind == "procedure" and not match.group(3):
            raise ValueError("Expected procedure target")
        if kind == "object" and match.group(3):
            raise ValueError("Expected object target")
        return target.strip()
    result = discover(company, target, data_dir=data_dir, kind=kind, object_type=object_type)
    candidates = result["candidates"]
    if not candidates:
        raise ValueError(f"NAV target {target!r} not found in indexed source ({result['status']})")
    top = candidates[0]
    if len(candidates) > 1 and candidates[1]["score"] == top["score"]:
        options = ", ".join(f"{item['identity']} ({item['name']})" for item in candidates[:5])
        raise ValueError(f"Ambiguous NAV target {target!r}; candidates: {options}")
    return top["identity"]
