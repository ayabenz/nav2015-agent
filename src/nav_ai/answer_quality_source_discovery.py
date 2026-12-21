"""Source-first candidate grounding from native NAV symbol/search tool outputs.

Never turns lexical overlap, retrieved lines, or a successful tool call into a
verified business claim. Candidate identity and original-source hash are kept.
No business object identifiers, procedures, or question strings are embedded.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

_TOKEN = re.compile(r"[\w]+", re.UNICODE)
_STOP = frozenset({
    "apa", "apakah", "yang", "dari", "dengan", "ketika", "saat", "jika",
    "bila", "di", "ke", "dan", "atau", "oleh", "pada", "untuk", "sebuah",
    "masih", "bagaimana", "mengapa", "kenapa", "mana", "saja", "bisa",
    "akan", "harus", "apa", "terjadi", "sebelum", "sesudah", "dapat",
    "the", "what", "which", "when", "why", "how", "does", "with", "from",
    "before", "after", "is", "are", "that", "into", "be", "a", "an",
})


def _tokens(value: str) -> set[str]:
    return set(_TOKEN.findall(value.casefold())) - _STOP


def _inner(payload: object) -> Mapping:
    if not isinstance(payload, Mapping):
        return {}
    result = payload.get("result")
    return result if isinstance(result, Mapping) else payload


def rank_source_candidates(question: str, observations: Mapping,
                           *, limit: int = 4) -> dict:
    """Rank source identities across heterogeneous tool result envelopes.

    The ranked candidates require original source inspection. A source search
    may contain search-result snippets, not control-flow execution evidence.
    """
    if not 1 <= limit <= 20:
        raise ValueError("limit must be between 1 and 20")
    query_terms = _tokens(question)
    items = {}
    failures = []
    for tool_name in ("search_nav_source_symbols", "search_nav_object_source_previews"):
        envelope = observations.get(tool_name, {})
        envelope = envelope.get("result", envelope) if isinstance(envelope, Mapping) else {}
        record = _inner(envelope)
        if not record:
            failures.append(tool_name)
            continue
        candidates = record.get("evidence") if tool_name == "search_nav_source_symbols" else record.get("matches")
        if not isinstance(candidates, list):
            failures.append(tool_name)
            continue
        for provider_rank, hit in enumerate(candidates):
            if not isinstance(hit, Mapping):
                continue
            kind = hit.get("object_type")
            number = hit.get("object_id")
            object_name = hit.get("object_name")
            if not kind or type(number) is not int or number < 1:
                object_label = hit.get("object")
                match = re.fullmatch(r"(?i)(codeunit|table|page|report|xmlport|query)\s*(\d+)",
                                     object_label or "")
                if not match:
                    continue
                kind, number = match.group(1), int(match.group(2))
                object_name = object_label
            target = f"{kind.capitalize()} {number}"
            name = hit.get("name") or object_name or ""
            name_terms = _tokens(str(name))
            object_terms = _tokens(str(object_name or name))
            matched = query_terms & (name_terms | object_terms)
            # Indexed NAV object names are often compound English identifiers.
            # The original question may be Indonesian. A returned search hit
            # must not be discarded merely because no exact whitespace token
            # overlaps. Preserve it as LOW-confidence discovery evidence.
            partial = {q for q in query_terms for name_token in
                       (name_terms | object_terms)
                       if len(q) >= 5 and len(name_token) >= 5 and
                       (q in name_token or name_token in q)}
            relevant_terms = matched | partial
            coverage = len(relevant_terms) / max(1, len(name_terms or object_terms))
            specificity = min(1.0, len(relevant_terms) / 3)
            phrase = str(name).casefold().strip()
            phrase_boost = 1.0 if phrase and phrase in question.casefold() else 0.0
            # Provider ordering is only a retrieval hint, NEVER evidence
            # for a causal/business claim or proof of completeness.
            provider_hint = round(0.2 / (provider_rank + 1), 4)
            score = round(coverage * 3 + specificity + phrase_boost
                          + provider_hint, 4)
            source_line = hit.get("line") or hit.get("object_line_start")
            key = (target, name, source_line)
            item = {
                "target": target,
                "symbol": name,
                "symbol_kind": hit.get("kind", "object"),
                "object_name": object_name,
                "source_file": hit.get("source_file"),
                "source_sha256": hit.get("source_sha256"),
                "line_start": source_line,
                "object_line_start": hit.get("object_line_start"),
                "line_end": hit.get("line_end", source_line),
                "source_citation": hit.get("source_citation"),
                "rank_score": score,
                "matched_terms": sorted(matched),
                "partial_token_matches": sorted(partial),
                "provider_result_rank": provider_rank,
                "retrieval_relevance": ("lexical_grounded" if matched
                    else "compound_name_hint" if partial
                    else "provider_only_unverified"),
                "source_retrieved": True,
                "source_statement_verified": False,
                "causal_claim_verified": False,
                "runtime_verified": False,
            }
            if key not in items or score > items[key]["rank_score"]:
                items[key] = item
    ranked = sorted(items.values(), key=lambda v: (-v["rank_score"], v["target"], str(v["symbol"])))
    return {
        "status": "candidates_found" if ranked else "unresolved",
        "candidates": ranked[:limit],
        "total_ranked": len(ranked),
        "source_tools_failed_or_empty": failures,
        "verified_claims": 0,
        "semantic_answer_verified": False,
        "runtime_verified": False,
    }


# Grammar/segmentation cues are domain-independent, not business answer maps.
_QUESTION_CUES = frozenset({
    "mengapa", "kenapa", "bagaimana", "apakah", "kenapa", "why", "how",
    "when", "what", "which", "siapa", "apa", "kapan", "dimana",
    "jelaskan", "tunjukkan", "temukan", "cari", "daftar", "list",
})


def query_variants(question: str, *, max_variants: int = 2) -> list[str]:
    """Prepare bounded follow-up lookup keys without assuming business IDs.

    Prefer quoted expressions and contiguous title-case names from the
    question; if absent, use significant trailing terms as retrieval hints.
    No candidate is ever promoted to a verified symbol by this function.
    """
    if type(max_variants) is not int or not 0 <= max_variants <= 8:
        raise ValueError("invalid retrieval expansion budget")
    variants = []
    for item in re.findall(r'["“]([^"”]{3,90})["”]', question):
        phrase = " ".join(item.split())
        if phrase:
            variants.append(phrase)
    # Capitalized multi-token identifiers often denote an object, field or
    # business concept; this heuristic does not assume any NAV ID.
    for match in re.finditer(r"\b(?:[A-Z][A-Za-z0-9.-]*\s+){1,5}[A-Z][A-Za-z0-9.-]*\b",
                             question):
        value = match.group().strip()
        if value.split()[0].casefold() not in _QUESTION_CUES:
            variants.append(value)
    tokens = [word for word in _TOKEN.findall(question)
              if word.casefold() not in _STOP and
              word.casefold() not in _QUESTION_CUES]
    if len(tokens) >= 2:
        variants.append(" ".join(tokens[-min(4, len(tokens)):]))
    # A full natural-language question often matches no NAV symbol index.
    # Probe the most informative lexical tokens from ALL clauses, rather than
    # only the final phrase. No business aliases, object IDs or answer maps.
    tokens = list(dict.fromkeys(
        token.casefold() for token in tokens if len(token) >= 4))
    variants.extend(sorted(tokens, key=lambda term: (-len(term), term)))
    seen, output = set(), []
    for item in variants:
        key = item.casefold()
        if key not in seen and key != question.casefold().strip():
            seen.add(key)
            output.append(item)
        if len(output) >= max_variants:
            break
    return output


def merge_ranked_sources(primary: Mapping, additions: list[Mapping],
                         *, limit: int = 4) -> dict:
    """Deduplicate grounded source identities across independent retrievals."""
    if type(limit) is not int or not 1 <= limit <= 20:
        raise ValueError("invalid merge limit")
    chosen = {}
    for batch in [primary, *additions]:
        for item in batch.get("candidates", []):
            if not isinstance(item, Mapping):
                continue
            target = item.get("target")
            if not isinstance(target, str):
                continue
            key = (target, item.get("symbol"), item.get("line_start"))
            if key not in chosen or item.get("rank_score", 0) > chosen[key].get("rank_score", 0):
                chosen[key] = dict(item)
    ordered = sorted(chosen.values(), key=lambda x: (-x.get("rank_score", 0),
                      x["target"], str(x.get("symbol", ""))))
    return {"status": "candidates_found" if ordered else "unresolved",
            "candidates": ordered[:limit], "total_ranked": len(ordered),
            "retrieval_batches": 1 + len(additions),
            "full_search_coverage_verified": False,
            "semantic_answer_verified": False, "runtime_verified": False}
