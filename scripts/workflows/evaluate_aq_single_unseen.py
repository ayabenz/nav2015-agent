"""One previously unseen, cross-domain NAV question against authenticated staging.

Output metadata only, never source statements, private code, or bearer tokens.
Pass means relevant source-grounded claims exist, not independent business truth.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from evaluate_aq_staging import request, tool, EXPECTED_SOURCE

QUESTION = "Mengapa posting Item Journal dapat gagal karena dimensi wajib belum diisi?"
INTENT = "reverse_cause"
RECEIPT = Path("aq-single-unseen-question-metadata.json")


def main():
    token = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
    if len(token) < 24:
        raise SystemExit("STAGING_AUTH_NOT_CONFIGURED")
    anonymous, _ = request()
    if anonymous != 401:
        raise SystemExit("STAGING_OAUTH_ANONYMOUS_GATE_FAILED")
    authorized, health = request(token=token, timeout=30)
    if authorized != 200 or health.get("status") != "ok":
        raise SystemExit("STAGING_HEALTH_AUTH_GATE_FAILED")
    result = tool(token, QUESTION, 9001, INTENT)
    data = {
        "question": QUESTION,
        "expected_intent": INTENT,
        "result": result,
        "semantic_answer_truth_independently_verified": False,
        "source_generation": EXPECTED_SOURCE,
    }
    RECEIPT.write_text(json.dumps(data, sort_keys=True, indent=2), encoding="utf-8")
    print("AQ_SINGLE_QUESTION", QUESTION)
    for key in ("status", "intent_observed", "evidence_count", "relevant_rules",
                "answer_claims", "claims_cited_and_relevant", "candidate_value_count",
                "cross_object_links", "related_source_count", "latency_ms"):
        print("AQ_SINGLE", key, result.get(key))
    if result.get("status") != "pass":
        raise SystemExit("AQ_SINGLE_UNSEEN_QUESTION_GATE_FAILED")


if __name__ == "__main__":
    main()
