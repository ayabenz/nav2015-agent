"""Authenticated read-only staging smoke for optional original NAV claim verification.

Never prints or exports identifiers, original C/AL source, source SHA, paths or
tokens. Dynamically discovers a procedure from the live source retrieval tool.
"""
from __future__ import annotations

import argparse
import json
import os
from aq_verify_remote_semantic import call


def verify(url: str, token: str) -> dict:
    query = call(url, token, "retrieve_nav_source_body_evidence", {
        "company": "datascrip", "query": "record MODIFY database update",
        "search_terms": ["MODIFY"], "limit": 10, "max_objects": 12,
    }, 1)
    candidates = [
        (row.get("next_tool_arguments") or {}).get(
            "analyze_nav_procedure_conditions")
        for row in query.get("matches") or []
    ]
    candidates = [row for row in candidates if isinstance(row, dict)
                  and row.get("target")]
    if not candidates:
        raise AssertionError("Original-source procedure discovery unavailable")
    # The intentionally impossible assignment is a NEGATIVE control, not a
    # question answer, object-specific special-case, or runtime value.
    arguments = {**candidates[0], "source_claims": [{
        "source_role": "callee", "claim_kind": "assignment",
        "expression": "__AQ_NEVER_DECLARED__:=__AQ_NO_SOURCE__+999999999",
    }]}
    response = call(url, token, "analyze_nav_procedure_conditions", arguments, 2)
    if response.get("status") not in {"answered", "success"}:
        raise AssertionError("Staging source conditions not available")
    proof = (response.get("result") or {}).get("original_source_claim_review")
    if not isinstance(proof, dict):
        raise AssertionError("New optional source-claim review not installed")
    if (proof.get("total_claims") != 1
            or proof.get("verified_original_statements") != 0
            or (proof.get("claims") or [{}])[0].get("status") != "Unknown"
            or proof.get("runtime_verified") is not False
            or proof.get("causal_path_feasibility_verified") is not False
            or proof.get("business_semantic_correctness_verified") is not False):
        raise AssertionError("Staging source attestation crossed evidence boundary")
    return {
        "status": "STAGING_SOURCE_CLAIMS_NEGATIVE_CONTROL_VERIFIED",
        "source_discovered_procedures": len(candidates),
        "claims_checked": 1, "unknown_claims": 1,
        "runtime_execution_verified": False,
        "causal_path_feasibility_verified": False,
        "original_source_or_identity_exported": False,
        "semantic_answer_accuracy": "NOT_SCORED",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    args = parser.parse_args()
    token = os.getenv("NAV_MCP_BEARER_TOKEN")
    if not token:
        raise ValueError("MCP staging bearer secret missing")
    print(json.dumps(verify(args.url, token), sort_keys=True))


if __name__ == "__main__":
    main()
