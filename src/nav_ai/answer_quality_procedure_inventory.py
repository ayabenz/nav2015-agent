"""Generic NAV procedure discovery from original object audit evidence.

This recovers procedure identities when a CALL-only frontier is empty.
Declared NAV procedures are candidates, not evidence that they execute.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

_IDENT = re.compile(r"(?i)^(table|page|codeunit|report|query|xmlport)\s+\d+$")
_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
_CAMEL = re.compile(r"[A-Z]+(?=[A-Z][a-z]|$)|[A-Z]?[a-z]+|\d+")


def _terms(text: str) -> list[str]:
    return [x.casefold() for x in re.findall(r"\w+", text)
            if len(x) >= 4]


def _parts(name: str) -> list[str]:
    return [x.casefold() for x in _CAMEL.findall(name)] or [name.casefold()]


def rank_audited_procedures(question: str, object_target: str,
                            audit_response: Mapping, *,
                            intents: list[str] | None = None,
                            limit: int = 4) -> dict:
    if type(limit) is not int or not 0 <= limit <= 20:
        raise ValueError("invalid procedure inventory budget")
    response = audit_response.get("result", audit_response)
    if not isinstance(response, Mapping):
        response = {}
    if not isinstance(object_target, str) or not _IDENT.fullmatch(object_target):
        return {"status": "unresolved", "reason": "invalid_object_identity",
                "procedures": [], "semantic_verified": False}
    if (str(response.get("target") or "").replace(" ", "").casefold()
            != object_target.replace(" ", "").casefold()):
        return {"status": "unresolved", "reason": "audit_target_mismatch",
                "procedures": [], "semantic_verified": False}
    source = response.get("source") or {}
    if not isinstance(source, Mapping) or not isinstance(
            source.get("file"), str):
        return {"status": "unresolved", "reason": "missing_original_audit_source",
                "procedures": [], "semantic_verified": False}
    procedures = response.get("procedures")
    if not isinstance(procedures, list):
        return {"status": "unresolved", "reason": "procedure_inventory_unavailable",
                "procedures": [], "semantic_verified": False}
    question_terms = _terms(question)
    signal_words = {
        "reverse_reasoning": frozenset(("check", "test", "validate", "verify", "block")),
        "conditional": frozenset(("check", "test", "validate", "verify", "block")),
        "forward_reasoning": frozenset(("update", "apply", "insert", "modify", "post")),
        "impact": frozenset(("update", "apply", "insert", "modify", "post")),
    }
    operations = set().union(*(signal_words.get(intent, frozenset())
                               for intent in (intents or [])))
    selected = []
    for item in procedures:
        if not isinstance(item, Mapping):
            continue
        name = item.get("name")
        if not isinstance(name, str) or not _NAME.fullmatch(name):
            continue
        line = item.get("line_start")
        if type(line) is not int or line < 1:
            continue
        parts = _parts(name)
        matches = {q for q in question_terms for p in parts
                   if len(p) >= 4 and (q == p or q in p or p in q)}
        # A question about validations or downstream changes should inspect
        # procedures whose declared *operation role* matches that intent.
        # A generic GET function with incidental domain-word overlap must not
        # systematically exhaust the limited condition budget.
        operation_matches = sum(
            1 for part in parts if any(
                part == signal or (len(signal) >= 4
                    and part.startswith(signal)) for signal in operations))
        score = len(matches) * 2 + 2.0 * operation_matches
        selected.append({
            "target": object_target + "." + name,
            "procedure_name": name,
            "line_start": line,
            "line_end": item.get("line_end"),
            "source_file": source["file"],
            "source_sha256": source.get("sha256"),
            "score": round(score, 4),
            "matched_query_terms": sorted(matches),
            "origin": "original_object_audit",
            "branch_feasibility_verified": False,
            "semantic_verified": False, "runtime_verified": False,
        })
    selected.sort(key=lambda x: (-x["score"], x["line_start"], x["target"]))
    return {
        "status": "indexed_candidates" if selected else "unresolved",
        "procedures": selected[:limit], "total_procedures": len(selected),
        "truncated": len(selected) > limit,
        "source_file": source["file"],
        "source_sha256": source.get("sha256"),
        "semantic_verified": False, "runtime_verified": False,
    }
