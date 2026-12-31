"""Independent-of-model static claim evaluation over source-backed NAV evidence.

Verified denotes a narrowly scoped *static structural* observation only.
It never asserts that a NAV runtime path executed or a business configuration
was active. Unknown provenance and unresolved branch feasibility fail closed.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

_STATUSES = frozenset({"Verified", "Conditional", "Possible", "Unknown", "Contradicted"})
_SHA = re.compile(r"^[0-9a-f]{64}$")
_OPERATIONS = frozenset({
    "ERROR", "FIELDERROR", "TESTFIELD", "VALIDATE", "INSERT", "MODIFY",
    "DELETE", "DELETEALL", "COMMIT", "EXIT", "ASSIGN",
})


def _event_key(event: Mapping) -> tuple:
    return (event.get("source_file"), event.get("source_sha256"),
            event.get("line"), event.get("operation"),
            tuple((p.get("condition"), p.get("required_branch"))
                  for p in event.get("path_predicates", [])
                  if isinstance(p, Mapping)))


def verify_static_claims(claims: list[Mapping], cfg: list[Mapping],
                         *, max_claims: int = 80) -> dict:
    """Verify exact event identity; refuse unsupported or broad causal claims.

    A claim can assert a source-level statement, conditional branch occurrence,
    or actual runtime effect. Evidence suffices only for the first two. It is
    never safe to equate code presence with runtime behavior.
    """
    if type(max_claims) is not int or not 0 <= max_claims <= 200:
        raise ValueError("invalid claim budget")
    events, blocked = {}, set()
    for result in cfg:
        if not isinstance(result, Mapping):
            continue
        if result.get("status") not in ("static_observations", "no_supported_events"):
            blocked.add(str(result.get("target", "")))
            continue
        for event in result.get("events", []):
            if not isinstance(event, Mapping):
                continue
            key = _event_key(event)
            if key[0] and isinstance(key[1], str) and _SHA.fullmatch(key[1]):
                events[key] = event
    results = []
    for claim in claims[:max_claims]:
        if not isinstance(claim, Mapping):
            continue
        claim_id = str(claim.get("claim_id", "")).strip()
        scope = claim.get("scope")
        operation = claim.get("operation")
        identity = _event_key(claim)
        exact = events.get(identity)
        reasons = []
        if not claim_id:
            reasons.append("claim_id_missing")
        if scope not in ("source_statement", "branch_effect", "runtime_effect"):
            reasons.append("unsupported_claim_scope")
        if operation not in _OPERATIONS:
            reasons.append("unsupported_operation")
        if not isinstance(identity[1], str) or not _SHA.fullmatch(identity[1]):
            reasons.append("missing_source_sha256")
        if not isinstance(identity[2], int) or identity[2] < 1:
            reasons.append("missing_source_line")
        if reasons:
            status = "Unknown"
        elif exact is None:
            status = "Unknown"
            reasons.append("exact_event_not_observed")
        elif exact.get("source_line_verified") is not True:
            status = "Unknown"
            reasons.append("original_source_line_not_independently_attested")
        elif scope == "runtime_effect":
            status = "Possible"
            reasons.append("runtime_path_not_observed")
        elif (scope == "branch_effect" or exact.get("path_predicates")):
            status = "Conditional"
            reasons.append("branch_feasibility_not_verified")
        else:
            status = "Verified"
            reasons.append("source_level_static_statement_only")
        results.append({
            "claim_id": claim_id, "status": status, "scope": scope,
            "source_file": identity[0], "source_sha256": identity[1],
            "line": identity[2], "operation": operation,
            "path_predicates": claim.get("path_predicates", []),
            "reasons": reasons,
            "static_structure_supported": exact is not None,
            "original_source_line_verified": bool(
                exact is not None and exact.get("source_line_verified") is True),
            "runtime_verified": False,
        })
    # Contradiction must originate from independently established incompatible
    # evidence, never simply from a missing keyword or an opposing branch.
    return {
        "status": "partial" if len(claims) > max_claims or blocked else "assessed",
        "claims": results,
        "truncated": len(claims) > max_claims,
        "unresolved_cfg_targets": sorted(blocked),
        "counts": {state: sum(row["status"] == state for row in results)
                   for state in sorted(_STATUSES)},
        "semantic_answer_verified": False,
        "runtime_verified": False,
    }
