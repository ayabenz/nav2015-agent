"""Authenticated staging E2E for arbitrary source-grounded NAV retrieval.

All public outputs are metadata only. No private source excerpt or bearer token
may be written to GitHub Actions logs or artifacts.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

ENDPOINT = "https://nav2015-agent-staging.up.railway.app/"
EXPECTED_SOURCE = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
QUESTIONS = (
    ("explanation", "Bagaimana pemeriksaan jumlah persediaan saat transaksi?"),
    ("enumeration", "Apa saja kondisi yang memblokir dokumen pembelian?"),
    ("explanation", "Jelaskan validasi lokasi untuk pengiriman barang"),
    ("enumeration", "Daftar kode lokasi gudang yang terkait WMS"),
    ("reverse_cause", "Mengapa Sales Order gagal diposting?"),
    ("forward_effect", "Apa dampak perubahan jumlah pada Transfer Order?"),
    ("explanation", "Bagaimana status Purchase Order divalidasi?"),
)
OUT = Path("aq-staging-e2e-metadata.json")


def request(payload=None, token=None, timeout=180):
    headers = {"Accept": "application/json", "x-nav-mcp-health-check": "1"}
    if token is not None:
        headers["Authorization"] = "Bearer " + token
    if payload is not None:
        headers["Content-Type"] = "application/json"
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(ENDPOINT, data=data, headers=headers,
                                 method="POST" if payload is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, json.load(resp)
    except urllib.error.HTTPError as exc:
        return exc.code, {"error": "http_" + str(exc.code)}


def tool(token, query, request_id, expected_intent):
    body = {"jsonrpc": "2.0", "id": request_id, "method": "tools/call",
            "params": {"name": "retrieve_universal_evidence",
                       "arguments": {"query": query, "limit": 12, "max_hops": 2}}}
    start = time.monotonic()
    status, packet = request(body, token)
    elapsed = round(1000 * (time.monotonic() - start), 2)
    if status != 200 or packet.get("error") or packet.get("result", {}).get("isError"):
        # Only error-class metadata is recorded, never private source or bearer.
        raw = str(packet.get("result", {}).get("content", []))[:4000]
        error_classes = ("OperationalError", "IntegrityError", "ProgrammingError",
                         "TypeError", "KeyError", "AttributeError", "ValueError",
                         "RuntimeError", "ToolContractError", "InvalidArgument")
        category = next((kind for kind in error_classes if kind in raw), "unclassified")
        return {"status": "tool_error", "http_status": status,
                "error_class": category, "rpc_error": bool(packet.get("error")),
                "mcp_is_error": bool(packet.get("result", {}).get("isError")),
                "latency_ms": elapsed}
    response = packet["result"]
    result = response.get("structuredContent")
    if result is None:
        try:
            result = json.loads(response["content"][0]["text"])
        except (KeyError, IndexError, TypeError, ValueError):
            return {"status": "decode_error", "latency_ms": elapsed}
    if not isinstance(result, dict):
        return {"status": "invalid_result", "latency_ms": elapsed}
    evidence = result.get("evidence") or []
    result_sha = result.get("source_sha256")
    intent = (result.get("question_reasoning") or {}).get("plan", {}).get("question_type")
    related_rules = (result.get("evidence_relevance") or {}).get("rules") or []
    answer = result.get("grounded_answer_draft") or {}
    claim_rows = answer.get("claims") or []
    verified_citations = {
        "datascrip.zip!/" + item["path"] + ":" + str(entry["line"])
        for item in evidence if item.get("verified")
        for entry in item.get("context", [])
    }
    allowed_citations = {
        citation for rule in related_rules
        for citation in rule.get("citations", [])
    }
    supported_claims = bool(claim_rows) and all(
        row.get("citations") and
        all(ref in verified_citations and ref in allowed_citations
            for ref in row.get("citations", []))
        for row in claim_rows
    )
    valid = (
        intent == expected_intent
        and supported_claims
        and result.get("status") == "success"
        and result_sha == EXPECTED_SOURCE
        and len(evidence) > 0
        and result.get("answer_ready") is False
        and result.get("complete_answer_ready") is False
        and all(isinstance(e, dict) and e.get("verified") is True and
                e.get("source_citation", "").startswith("datascrip.zip!/") and
                isinstance(e.get("line"), int) and e.get("line") > 0 and
                len(e.get("source_sha256", "")) == 64 for e in evidence)
    )
    return {"status": "pass" if valid else "fail",
            "intent_expected": expected_intent, "intent_observed": intent,
            "latency_ms": elapsed, "evidence_count": len(evidence),
            "structural_facts_count": len(result.get("structural_facts") or []),
            "cross_object_links": len((result.get("cross_object_navigation") or {}).get("edges") or []),
            "related_source_count": len((result.get("related_source_evidence") or {}).get("evidence") or []),
            "question_facts_count": len((result.get("question_reasoning") or {}).get("facts") or []),
            "relevant_rules": len(related_rules), "answer_claims": len(claim_rows),
            "claims_cited_and_relevant": supported_claims,
            "answer_claims_not_complete": answer.get("full_answer_verified") is False,
            "candidate_value_count": len((result.get("question_reasoning") or {}).get("candidate_values") or []),
            "index_reused": result.get("index_reused"),
            "index_rows": result.get("indexed_statements"),
            "source_provenance_valid": result_sha == EXPECTED_SOURCE,
            "no_overclaimed_completeness": result.get("complete_answer_ready") is False,
            "source_verification_rejections": (result.get("quality") or {}).get(
                "source_statements_rejected"),
            "native_hint_status": (result.get("native_catalog") or {}).get("status"),
            "bpr_hint_status": (result.get("business_reconstructions") or {}).get("status")}



def stocktake_orchestrator_gate(token):
    """Exact previously failing question, with source-bound temporal assertions."""
    body = {"jsonrpc": "2.0", "id": 777, "method": "tools/call",
            "params": {"name": "orchestrate_business_process",
                       "arguments": {"query": "kapan pengecekan stocktake dilakukan?",
                                     "company": "datascrip", "max_steps": 6,
                                     "max_source_reads": 3}}}
    start = time.monotonic()
    status, packet = request(body, token, timeout=180)
    elapsed = round((time.monotonic() - start) * 1000, 2)
    if status != 200 or packet.get("error") or packet.get("result", {}).get("isError"):
        return {"status": "tool_error", "latency_ms": elapsed}
    envelope = packet["result"]
    result = envelope.get("structuredContent")
    if result is None:
        try:
            result = json.loads(envelope["content"][0]["text"])
        except (IndexError, TypeError, KeyError, ValueError):
            return {"status": "decode_error", "latency_ms": elapsed}
    if not isinstance(result, dict):
        return {"status": "invalid_result", "latency_ms": elapsed}
    answer = result.get("source_answer") or {}
    temporal = answer.get("conditional_time_evidence") or []
    fields = {r.get("field", "").casefold() for r in temporal}
    refs = answer.get("citations") or []
    valid = (
        result.get("status") == "partial_source_evidence"
        and result.get("fallback", {}).get("used") is True
        and result.get("answer_ready") is False
        and result.get("answer_gate", {}).get("complete_answer_ready") is False
        and answer.get("source_generation_sha256") == EXPECTED_SOURCE
        and {"start date", "end date"}.issubset(fields)
        and all(r.get("source_citation") in refs
                and r.get("source_sha256") and not r.get("execution_verified", True)
                for r in temporal)
        and all(ref.startswith("datascrip.zip!/") for ref in refs)
        and bool(answer.get("text"))
    )
    return {"status": "pass" if valid else "fail",
            "latency_ms": elapsed, "temporal_filter_count": len(temporal),
            "temporal_fields": sorted(fields), "citation_count": len(refs),
            "source_generation_verified": answer.get("source_generation_sha256") == EXPECTED_SOURCE,
            "runtime_verified": result.get("runtime_verified")}



def main():
    secret = os.environ.get("NAV_MCP_BEARER_TOKEN", "")
    if len(secret) < 24:
        raise SystemExit("STAGING_AUTH_NOT_CONFIGURED")
    anonymous, _ = request()
    if anonymous != 401:
        raise SystemExit("ANONYMOUS_AUTH_FAIL")
    authorized, health = 0, {}
    for attempt in range(16):
        authorized, health = request(token=secret, timeout=30)
        if authorized == 200 and health.get("status") == "ok":
            break
        if attempt < 15:
            time.sleep(15)
    if authorized != 200 or health.get("status") != "ok":
        raise SystemExit("STAGING_KNOWLEDGE_RECOVERY_NOT_READY")
    cases = [tool(secret, question, number + 101, intent)
             for number, (intent, question) in enumerate(QUESTIONS)]
    stocktake = stocktake_orchestrator_gate(secret)
    summary = {
        "stocktake_orchestrator": stocktake,
        "anonymous_status": anonymous, "authorized_status": authorized,
        "question_count": len(cases), "source_sha256": EXPECTED_SOURCE,
        "results": cases, "verified_count": sum(c["status"] == "pass" for c in cases),
        "semantic_business_accuracy": "not_measured",
        "runtime_verified": False, "complete_process_coverage": False,
    }
    OUT.write_text(json.dumps(summary, indent=2, sort_keys=True))
    for position, row in enumerate(cases):
        print("AQ_LIVE_CASE", position, row["status"], row.get("intent_observed"),
              row.get("error_class"), row.get("http_status"), flush=True)
    print("AQ_STOCKTAKE_ORCHESTRATOR", stocktake["status"], stocktake.get("temporal_filter_count"))
    print("AQ_LIVE_STAGING_VERIFIED_CASES", summary["verified_count"], "/", len(cases))
    print("AQ_LIVE_STAGING_LATENCIES_MS", [c["latency_ms"] for c in cases])
    print("AQ_LIVE_STAGING_RETRIEVAL_ROWS", [c.get("index_rows") for c in cases])
    print("AQ_LIVE_RELEVANT_RULES", [c.get("relevant_rules") for c in cases])
    print("AQ_LIVE_SUPPORTED_CLAIMS", [c.get("answer_claims") for c in cases])
    print("AQ_LIVE_CLAIMS_CITED", [c.get("claims_cited_and_relevant") for c in cases])
    if any(c.get("status") == "pass" and c.get("answer_claims") and
           not c.get("claims_cited_and_relevant") for c in cases):
        raise SystemExit("AQ_UNSUPPORTED_ANSWER_CLAIM_DETECTED")

    if summary["verified_count"] != len(cases):
        raise SystemExit("AQ_STAGING_SOURCE_EVIDENCE_GATE_FAILURE")
    if stocktake["status"] != "pass":
        raise SystemExit("AQ_STOCKTAKE_CANONICAL_MISS_RECOVERY_GATE_FAILURE")


if __name__ == "__main__":
    main()
