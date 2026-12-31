"""Sound, bounded contradiction checks for *simple* C/AL numeric IF guards.

This is not a C/AL evaluator. Only conjunctions of direct numeric comparisons
on the same syntactic symbol are considered. Unknown syntax, arithmetic,
Option, dynamic values, OR, and all runtime data remain Unknown. Contradicted
may be emitted only when simple constraints have no shared numeric value.
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
import re
from typing import Any

_COMPARE = re.compile(
    r'^\s*(?P<field>(?:"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)'
    r'(?:\s*\.\s*(?:"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*))?)'
    r'\s*(?P<op><=|>=|<>|=|<|>)\s*(?P<number>-?\d+(?:\.\d+)?)\s*$',
    re.I,
)
_NEGATE = {"<": ">=", "<=": ">", ">": "<=", ">=": "<", "=": "<>", "<>": "="}


def check_simple_numeric_guard_path(
    guards: list[dict[str, Any]], *, max_guards: int = 24,
) -> dict[str, Any]:
    """Prove only simple numeric conflicts; NEVER prove runtime reachability."""
    if type(guards) is not list or len(guards) > max_guards:
        return {"status": "Unknown", "reason": "guard_budget_or_shape",
                "runtime_feasibility_verified": False}
    bounds: dict[str, dict] = {}
    unsupported = 0
    for guard in guards:
        if not isinstance(guard, dict):
            unsupported += 1
            continue
        condition = guard.get("condition")
        outcome = guard.get("outcome", True)
        if type(condition) is not str or type(outcome) is not bool:
            unsupported += 1
            continue
        match = _COMPARE.fullmatch(condition)
        if not match:
            unsupported += 1
            continue
        name = re.sub(r"\s+", "", match.group("field")).casefold()
        op = match.group("op") if outcome else _NEGATE[match.group("op")]
        try:
            value = Decimal(match.group("number"))
            if not value.is_finite():
                unsupported += 1
                continue
        except (InvalidOperation, ValueError):
            unsupported += 1
            continue
        record = bounds.setdefault(name, {
            "lower": None, "upper": None,
            "lower_closed": True, "upper_closed": True,
            "excluded": set()})
        equality_conflict = False
        if op == "<>":
            record["excluded"].add(value)
        elif op == "=":
            low_before, high_before = record["lower"], record["upper"]
            equality_conflict = (
                (low_before is not None and (
                    value < low_before or (
                        value == low_before and not record["lower_closed"])))
                or (high_before is not None and (
                    value > high_before or (
                        value == high_before and not record["upper_closed"])))
                or value in record["excluded"]
            )
            record["lower"] = value
            record["upper"] = value
            record["lower_closed"] = record["upper_closed"] = True
        elif op in (">", ">="):
            inclusive = op == ">="
            lower = record["lower"]
            if lower is None or value > lower:
                record["lower"] = value
                record["lower_closed"] = inclusive
            elif value == lower:
                record["lower_closed"] &= inclusive
        elif op in ("<", "<="):
            inclusive = op == "<="
            upper = record["upper"]
            if upper is None or value < upper:
                record["upper"] = value
                record["upper_closed"] = inclusive
            elif value == upper:
                record["upper_closed"] &= inclusive
        low, high = record["lower"], record["upper"]
        conflict = equality_conflict or (
            low is not None and high is not None and (
                low > high or (
                    low == high and (
                        not record["lower_closed"]
                        or not record["upper_closed"]
                        or low in record["excluded"]
                    )
                )
            )
        )
        if conflict:
            return {
                "status": "Contradicted",
                "reason": "incompatible_numeric_guard_conjunction",
                "same_symbol": name,
                "supported_conditions_seen": sum(
                    1 for g in guards if isinstance(g, dict)
                    and isinstance(g.get("condition"), str)),
                "runtime_feasibility_verified": False,
            }
    return {
        "status": "Unknown",
        "reason": ("unsupported_guard_syntax" if unsupported
                   else "numeric_guards_not_proven_contradictory"),
        "unresolved_guards": unsupported,
        "runtime_feasibility_verified": False,
    }
