"""Model-agnostic NAV Answer Quality contract and proof completeness gate.

The contract distinguishes static evidence from business/runtime semantic
correctness and never claims that a returned citation proves its assertion.
"""
from __future__ import annotations

from collections.abc import Mapping


def evaluate_completeness(plan: Mapping, verification: Mapping,
                          *, enumeration_coverage: Mapping | None = None) -> dict:
    obligations = list(plan.get("requirements", []))
    observed = plan.get("observed", {})
    observations = observed if isinstance(observed, Mapping) else {}
    states = {name: observations.get(name, "unknown") for name in obligations}
    static_verified = [name for name, state in states.items() if state == "verified"]
    conditional = [name for name, state in states.items() if state == "conditional"]
    outstanding = [name for name, state in states.items()
                   if state not in ("verified",)]
    claims = verification.get("claims", [])
    unsupported = [x.get("claim_id") for x in claims
                   if x.get("status") in ("Unknown", "Contradicted")]
    unresolved_claim_statuses = [x.get("claim_id") for x in claims
                                 if x.get("status") != "Verified"]
    runtime_claims = [x.get("claim_id") for x in claims
                      if x.get("scope") == "runtime_effect"]
    cfg_incomplete = bool(verification.get("unresolved_cfg_targets"))
    verification_complete = (
        verification.get("status") == "assessed"
        and isinstance(claims, list) and len(claims) > 0
        and not unresolved_claim_statuses and not cfg_incomplete
        and verification.get("truncated") is False)
    intents = plan.get("understanding", {}).get("intents", [])
    # Enumeration can never be complete merely because some candidates were
    # retrieved. It needs a measured exhaustive search with a source-defined
    # predicate and coverage proof.
    enumeration_ok = "enumeration" not in intents
    if not enumeration_ok and isinstance(enumeration_coverage, Mapping):
        enumeration_ok = bool(
            enumeration_coverage.get("membership_predicate_verified") is True
            and enumeration_coverage.get("search_exhaustive_verified") is True
            and enumeration_coverage.get("source_generation_pinned") is True)
    complete = (bool(obligations) and not outstanding
                and not unsupported and not runtime_claims and enumeration_ok
                and verification_complete)
    return {
        "status": "complete_static_contract" if complete else "partial",
        "static_requirements_verified": static_verified,
        "conditional_requirements": conditional,
        "unmet_requirements": outstanding,
        "unsupported_claim_ids": unsupported,
        "conditional_or_unresolved_claim_ids": unresolved_claim_statuses,
        "cfg_incomplete": cfg_incomplete,
        "claim_verification_complete": verification_complete,
        "runtime_claim_ids_unverified": runtime_claims,
        "enumeration_coverage_verified": enumeration_ok,
        "static_contract_complete": complete,
        "business_answer_semantically_verified": False,
        "runtime_verified": False,
    }


def build_answer_contract(question: str, plan: Mapping,
                          verification: Mapping, completeness: Mapping,
                          *, evidence: Mapping | None = None,
                          source_generation: str | None = None,
                          conditional_findings: Mapping | None = None) -> dict:
    """Stable client-facing proof envelope independent of LLM vendor/style."""
    from .answer_quality_conditional_findings import render_provisional_source_explanation
    provisional = render_provisional_source_explanation(
        conditional_findings or {}, max_items=5)
    claims = list(verification.get("claims", []))
    verified = [x for x in claims if x.get("status") == "Verified"]
    conditional = [x for x in claims if x.get("status") == "Conditional"]
    possible = [x for x in claims if x.get("status") == "Possible"]
    unresolved = [x for x in claims if x.get("status") in ("Unknown", "Contradicted")]
    return {
        "schema_version": "aq-proof-v1",
        "question": question,
        "understood_intent": dict(plan.get("understanding", {})),
        "proof_requirements": list(plan.get("requirements", [])),
        "discovered_entities": list((evidence or {}).get("objects", [])),
        "reasoning_paths": list((evidence or {}).get("cfg_effects", [])),
        "conditional_source_findings": dict(conditional_findings or {}),
        "verified_static_claims": verified,
        "verified_claims": verified,
        "conditional_claims": conditional,
        "possible_claims": possible,
        "contradicted_claims": [x for x in unresolved
                                if x.get("status") == "Contradicted"],
        "unresolved_claims": unresolved,
        "unresolved_questions": [
            {"proof_requirement": key, "reason": "not_independently_verified"}
            for key in completeness.get("unmet_requirements", [])],
        "evidence": dict(evidence or {}),
        "completeness": dict(completeness),
        "provenance": {
            "source_generation": source_generation,
            "generation_verified": False,
            "runtime_verified": False,
        },
        "answer": None,
        "provisional_source_explanation": provisional,
        "provisional_explanation_status": (
            "audited_static_evidence_only" if provisional else "not_available"),
        "answer_status": "requires_independent_semantic_verification",
        "answer_semantically_verified": False,
    }
