"""Conservative direct IF/THEN effect edges in original NAV C/AL source.

Only the exact simple syntax is recognized. This is source-level conditional
control dependency, never an assertion of runtime branch execution or of
interprocedural data flow. Unsupported structures are explicitly skipped.
"""
from __future__ import annotations

import re

from .semantic_relationships import _sanitized_lines

_GUARD = re.compile(r"^\s*IF\s+(.+?)\bTHEN(?:\s+(.*))?\s*$", re.I)
_OPERATION = re.compile(
    r"^(?:(?:[A-Za-z_]\w*|\"[^\"]+\")\.)?"
    r"(?:ERROR|FIELDERROR|TESTFIELD|VALIDATE|INSERT|MODIFY|DELETE|RENAME|EXIT)"
    r"\s*(?:\(|;)", re.I)
_ASSIGN = re.compile(
    r"^(?:[A-Za-z_]\w*(?:\.(?:[A-Za-z_]\w*|\"[^\"]+\"))*|\"[^\"]+\")"
    r"\s*:=", re.I)
_SKIP_NEXT = re.compile(r"^(?:BEGIN|END|ELSE|CASE|IF|REPEAT|UNTIL|WITH)\b", re.I)


def _strip_literals(code: str) -> str:
    """Preserve length outside C/AL quoted text (including doubled quotes)."""
    out, i = [], 0
    while i < len(code):
        if code[i] != "'":
            out.append(code[i])
            i += 1
            continue
        out.append(" ")
        i += 1
        while i < len(code):
            if code[i] == "'" and i + 1 < len(code) and code[i + 1] == "'":
                out.extend("  ")
                i += 2
            elif code[i] == "'":
                out.append(" ")
                i += 1
                break
            else:
                out.append(" ")
                i += 1
    return "".join(out)


def _effect_kind(statement: str) -> str | None:
    text = statement.strip()
    masked = _strip_literals(text)
    if _OPERATION.match(masked):
        return "operation"
    if _ASSIGN.match(masked):
        return "assignment"
    return None


def direct_guarded_effects(
    source: str,
    *,
    source_file: str,
    source_sha256: str,
    max_edges: int = 48,
) -> dict:
    """Discover syntax-proven direct guard edges with exact original line IDs.

    The input is a *single* independently attested procedure/trigger with
    numbered original-source lines. Caller must verify source digest first.
    """
    if not source_file or not source_sha256:
        raise ValueError("original source provenance is required")
    if type(max_edges) is not int or not 1 <= max_edges <= 128:
        raise ValueError("max_edges must be bounded")
    lines = [(number, body.strip()) for number, body in _sanitized_lines(source)
             if body.strip()]
    edges, unsupported = [], 0
    for idx, (lineno, text) in enumerate(lines):
        match = _GUARD.match(_strip_literals(text))
        if match is None:
            continue
        # Recover raw text at exactly the same string offset; masking avoids
        # interpreting THEN inside an error message or quoted condition.
        start, end = match.span(1)
        condition = text[start:end].strip()
        inline = text[match.start(2):match.end(2)].strip() if match.group(2) else ""
        if inline:
            if _SKIP_NEXT.match(_strip_literals(inline)) or not _effect_kind(inline):
                unsupported += 1
                continue
            effect_line, effect = lineno, inline
        elif idx + 1 < len(lines):
            effect_line, effect = lines[idx + 1]
            # A blank/comment-only line is harmless. A new branch or block is
            # not; never interpret it as a direct single-statement IF body.
            if (_SKIP_NEXT.match(_strip_literals(effect))
                    or not _effect_kind(effect)):
                unsupported += 1
                continue
        else:
            unsupported += 1
            continue
        edges.append({
            "condition": condition,
            "effect": effect,
            "condition_line": lineno,
            "effect_line": effect_line,
            "effect_kind": _effect_kind(effect),
            "condition_citation": f"{source_file}:{lineno}-{lineno}",
            "effect_citation": f"{source_file}:{effect_line}-{effect_line}",
            "source_sha256": source_sha256,
            "relation": "direct_if_then_syntactic_guard",
            "source_guard_verified": True,
            "enclosing_path_verified": False,
            "value_origin_verified": False,
            "interprocedural_verified": False,
            "runtime_branch_verified": False,
        })
        if len(edges) == max_edges:
            return {"edges": edges, "truncated": True,
                    "unsupported_guard_count": unsupported,
                    "causal_answer_verified": False}
    return {"edges": edges, "truncated": False,
            "unsupported_guard_count": unsupported,
            "causal_answer_verified": False}


def select_relevant_direct_guards(
    edges: list[dict], terms: set[str], *, limit: int = 8,
) -> dict:
    """Return only question-matching direct source guards, ranked by coverage.

    The caller controls terms (including optional model language expansion);
    source guard proof remains strictly syntactic and not runtime causality.
    """
    from .hybrid_retrieval_recovery import matched_query_tokens
    if type(limit) is not int or not 1 <= limit <= 32:
        raise ValueError("invalid bounded guard evidence limit")
    ranked = []
    for edge in edges:
        matched = matched_query_tokens(
            edge.get("condition", "") + " " + edge.get("effect", ""), terms)
        if not matched:
            continue
        ranked.append({**edge, "matched_query_terms": sorted(matched)})
    ranked.sort(key=lambda row: (
        -len(row["matched_query_terms"]), row["condition_line"], row["effect_line"]))
    return {"edges": ranked[:limit], "total_relevant": len(ranked),
            "truncated": len(ranked) > limit,
            "runtime_verified": False,
            "causal_answer_verified": False}
