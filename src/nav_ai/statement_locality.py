"""Statement-local retrieval scoring only; never proof of NAV control flow.

This algorithm is business-domain independent and reads independently attested
source statement rows. The score is a bounded retrieval signal, not evidence
that adjacent lines execute on the same CFG path.
"""
from __future__ import annotations

from collections import defaultdict


def statement_locality(rows: list[dict], *, span: int = 6) -> dict:
    """Rank overlapping source terms in a small statement neighborhood.

    Source lines are absolute C/AL lines. Never join rows from different
    procedures; the caller must supply rows for exactly one source unit.
    """
    if not isinstance(span, int) or span < 1 or span > 32:
        raise ValueError("span must be between 1 and 32")
    ordered = sorted(
        (r for r in rows if isinstance(r.get("line"), int)),
        key=lambda r: r["line"],
    )
    best = {"score": 0, "line_start": None, "line_end": None,
            "matched_terms": [], "kinds": [], "condition_effect_near": False}
    for first in ordered:
        nearby = [r for r in ordered
                  if first["line"] <= r["line"] <= first["line"] + span]
        terms = {t for row in nearby for t in row.get("matched_query_terms", [])}
        kinds = {row.get("kind", "operation") for row in nearby}
        # A single keyword, repeated many times, must never outrank diverse
        # evidence solely by repetition or presence near a source statement.
        score = 4 * min(len(terms), 6)
        paired = "condition" in kinds and "effect" in kinds
        if paired and len(terms) > 1:
            score += 5
        if score > best["score"]:
            best = {"score": score, "line_start": first["line"],
                    "line_end": max(r["line"] for r in nearby),
                    "matched_terms": sorted(terms), "kinds": sorted(kinds),
                    "condition_effect_near": paired}
    return {
        **best,
        "cfg_path_verified": False,
        "data_flow_verified": False,
        "interprocedural_effect_verified": False,
        "causal_answer_verified": False,
        "scope": "source_statement_locality_only",
    }
