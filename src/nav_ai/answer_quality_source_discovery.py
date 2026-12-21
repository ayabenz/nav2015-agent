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
    for tool_name in ("search_symbols", "search_object_source"):
        envelope = observations.get(tool_name, {})
        envelope = envelope.get("result", envelope) if isinstance(envelope, Mapping) else {}
        record = _inner(envelope)
        if not record:
            failures.append(tool_name)
            continue
        candidates = record.get("evidence") if tool_name == "search_symbols" else record.get("matches")
        if not isinstance(candidates, list):
            failures.append(tool_name)
            continue
        for hit in candidates:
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
            if not matched:
                continue
            # Coverage is normalized to the *identity*, not the whole question.
            # This prevents a generic "posting" keyword from winning over the
            # actual multi-word entity being discussed.
            coverage = len(matched) / max(1, len(name_terms or object_terms))
            specificity = min(1.0, len(matched) / 3)
            phrase = str(name).casefold().strip()
            phrase_boost = 1.0 if phrase and phrase in question.casefold() else 0.0
            score = round(coverage * 3 + specificity + phrase_boost, 4)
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
