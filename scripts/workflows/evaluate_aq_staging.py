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



def source_first_orchestrator_gate(token):
    """Regression smoke of source→graph→claims, not semantic answer acceptance.

    Questions are ordinary multi-domain regression examples; semantic accuracy
    remains unmeasured until independent expected answers exist.
    """
    cases = [QUESTIONS[index][1] for index in (0, 2, 5)]
    observations = []
    for sequence, question in enumerate(cases, 700):
        body = {"jsonrpc": "2.0", "id": sequence, "method": "tools/call",
                "params": {"name": "orchestrate_business_process",
                           "arguments": {"query": question, "company": "datascrip",
                                         "max_steps": 6, "max_source_reads": 3}}}
        start = time.monotonic()
        status, packet = request(body, token, timeout=180)
        elapsed = round((time.monotonic() - start) * 1000, 2)
        if status != 200 or packet.get("error") or packet.get("result", {}).get("isError"):
            observations.append({"status": "tool_error", "latency_ms": elapsed})
            continue
        envelope = packet["result"]
        result = envelope.get("structuredContent")
        if result is None:
            try:
                result = json.loads(envelope["content"][0]["text"])
            except (IndexError, KeyError, TypeError, ValueError):
                observations.append({"status": "decode_error", "latency_ms": elapsed})
                continue
        if not isinstance(result, dict):
            observations.append({"status": "invalid_result", "latency_ms": elapsed})
            continue
        graph = result.get("source_graph") or {}
        provenance = result.get("original_source") or {}
        value = result.get("answer")
        answer = value if isinstance(value, dict) else {}
        trusted = set(provenance.get("citations") or [])
        claims = answer.get("claims") or []
        source_observations = answer.get("graph_source_observations") or []
        graph_refs = set()
        for rule in graph.get("local_guarded_effects") or []:
            if rule.get("source_citation"):
                graph_refs.add(rule["source_citation"])
            graph_refs.update(
                item["citation"] for item in rule.get("condition_chain", [])
                if item.get("citation")
            )
        for path in graph.get("transitive_VAR_source_lineage") or []:
            graph_refs.update(path.get("terminal_write_citations") or [])
            for hop in path.get("call_chain") or []:
                if hop.get("call_citation"):
                    graph_refs.add(hop["call_citation"])
                if hop.get("declaration_citation"):
                    graph_refs.add(hop["declaration_citation"])
        observation_support = (
            isinstance(answer.get("graph_observation_count"), int)
            and answer["graph_observation_count"] == len(source_observations)
            and all(
                obs.get("citations")
                and all(ref in graph_refs for ref in obs["citations"])
                and obs.get("execution_proven") is False
                and obs.get("claim_semantically_verified") is False
                for obs in source_observations
            )
        )
        checks = {
            "source_response": result.get("status") == "partial_source_evidence",
            "source_first": result.get("source_first") is True,
            "bpr_disabled": result.get("bpr_dependency") is False,
            "source_generation": provenance.get("source_sha256") == EXPECTED_SOURCE,
            "verified_evidence": provenance.get("verified_evidence_count", 0) > 0,
            "visited_objects": bool(graph.get("visited_objects")),
            "symbol_and_cfg_metadata": (
                isinstance(graph.get("verified_target_procedure_declarations"), int)
                and isinstance(graph.get("static_VAR_bindings"), int)
                and isinstance(graph.get("local_guarded_effect_count"), int)
            ),
            "traversal_status": graph.get("traversal_status") in
                ("partial_static_traversal", "static_traversal_finished"),
            "graph_observation_support": observation_support,
            "supported_claim_citations": all(
                all(ref in trusted for ref in claim.get("citations", []))
                for claim in claims
            ),
            "not_complete": result.get("answer_gate", {}).get("complete_answer_ready") is False,
            "runtime_not_claimed": result.get("runtime_verified") is False,
        }
        valid = all(checks.values())
        observations.append({
            "status": "pass" if valid else "fail",
            "latency_ms": elapsed,
            "failed_checks": [name for name, passed in checks.items() if not passed],
            "verified_source_evidence": provenance.get("verified_evidence_count"),
            "graph_objects": len(graph.get("visited_objects") or []),
            "graph_edges": len(graph.get("edges") or []),
            "answer_claims": len(claims),
            "graph_source_observations": len(source_observations),
            "static_graph_only": graph.get("edges_prove_runtime_execution") is False,
        })
    return {
        "status": "pass" if all(row["status"] == "pass" for row in observations) else "fail",
        "cases": observations,
        "semantic_business_accuracy": "not_measured",
        "runtime_verified": False,
    }




def _source_tool(token, name, args, request_id):
    """Authenticated model-visible MCP call; never print NAV source or tokens."""
    payload = {
        "jsonrpc": "2.0", "id": request_id, "method": "tools/call",
        "params": {"name": name, "arguments": args},
    }
    start = time.monotonic()
    status, packet = request(payload, token, timeout=180)
    elapsed_ms = round((time.monotonic() - start) * 1000, 2)
    result_packet = packet.get("result", {}) if isinstance(packet, dict) else {}
    if status != 200 or packet.get("error") or result_packet.get("isError"):
        return {"_transport_failure": True, "_latency_ms": elapsed_ms}
    result = result_packet.get("structuredContent")
    if result is None:
        try:
            result = json.loads(result_packet["content"][0]["text"])
        except (ValueError, KeyError, TypeError, IndexError):
            return {"_decode_failure": True, "_latency_ms": elapsed_ms}
    if not isinstance(result, dict):
        return {"_decode_failure": True, "_latency_ms": elapsed_ms}
    return result


def model_directed_source_gate(token):
    """Development regression for AI-selectable primitives on real staging.

    Neither a known object identity nor a business classification is passed to
    the discovery request. This known example is NOT untouched holdout proof.
    """
    query = "Daftar gudang yang menggunakan WMS"
    overview = _source_tool(
        token, "discover_nav_objects", {"query": query, "limit": 15}, 1101
    )
    entities = _source_tool(
        token, "discover_nav_objects",
        {"query": "Location", "object_type": "Table", "limit": 10}, 1102
    )
    table = next((row for row in entities.get("objects", [])
                  if row.get("object_name") == "Location"), None)
    related = (
        _source_tool(
            token, "discover_entity_relations",
            {"table": "Table " + str(table["object_id"]), "query": "related",
             "limit": 8, "with_source": False}, 1103,
        )
        if table else {}
    )
    matching = next((
        row for row in overview.get("objects", [])
        if any(e.get("procedure") == "CheckGudangWMS" for e in row.get("evidence", []))
    ), None)
    excerpt = (
        _source_tool(token, "explore_nav_source", {
            "path": matching["path"], "mode": "find",
            "query": "PROCEDURE CheckGudangWMS", "limit": 8,
            "expected_sha256": matching["source_member_sha256"],
        }, 1104) if matching else {}
    )
    first_line = next((entry.get("line") for entry in excerpt.get("results", [])
                       if entry.get("line", 0) > 0), None)
    source = (
        _source_tool(token, "explore_nav_source", {
            "path": matching["path"], "mode": "read",
            "start_line": first_line, "limit": 35,
            "expected_sha256": matching["source_member_sha256"],
        }, 1105)
        if first_line and matching else {}
    )
    statement_text = "\n".join(
        entry.get("text", "") for entry in source.get("results", [])
    )
    retrieved = _source_tool(token, "retrieve_universal_evidence", {
        "query": "Apa saja kode gudang yang termasuk WMS?",
        "limit": 12, "max_hops": 2,
    }, 1106)
    proof = next((
        entry for entry in retrieved.get("evidence", [])
        if matching is not None
        and entry.get("path") == matching["path"]
        and entry.get("procedure") == "CheckGudangWMS"
        and entry.get("verified") is True
    ), None)
    relevant = "\n".join(
        entry.get("statement", "") for entry in (proof or {}).get("context", [])
    )
    compact = _source_tool(token, "inspect_nav_question", {
        "query": query, "limit": 12, "evidence_per_procedure": 16,
    }, 1107)
    compact_match = next((
        row for row in compact.get("procedures", [])
        if row.get("procedure") == "CheckGudangWMS"
    ), None)
    compact_statements = [
        item.get("text", "") for item in
        (compact_match or {}).get("source_statements", [])
    ]
    combined = (
        _source_tool(token, "explore_nav_source", {
            "path": compact_match["path"], "mode": "find_context",
            "query": 'CekPurchLine.SETFILTER("Location Code"',
            "context_before": 2, "context_after": 12, "limit": 2,
            "expected_sha256": compact_match["source_member_sha256"],
        }, 1108) if compact_match else {}
    )
    combined_statements = [
        item.get("text", "") for item in combined.get("results", [])
    ]
    protocol = _source_tool(token, "get_investigation_contract", {}, 1109)
    adaptive = _source_tool(token, "investigate_nav_question", {
        "question": "How does a purchase return document interact with warehouse validation?",
        "max_inspections": 2,
    }, 1110)
    investigation = adaptive.get("investigation") or {}
    verified_reads = investigation.get("inspected_procedures") or []
    attempts = investigation.get("attempts") or []
    checks = {
        "custom_discovery": matching is not None,
        "provider_neutral_contract": protocol.get("provider_independent") is True
                                     and protocol.get("no_question_specific_mapping") is True,
        "adaptive_source_first": adaptive.get("status") == "partial_source_evidence"
                                 and adaptive.get("source_archive_sha256") == EXPECTED_SOURCE,
        "adaptive_actual_source_reads": bool(verified_reads)
                                         and any(row.get("action") == "read_original_source"
                                                 and row.get("status") == "success"
                                                 for row in attempts),
        "adaptive_graph_step": any(row.get("action") == "expand_original_source_graph"
                                   for row in attempts),
        "adaptive_no_false_complete": adaptive.get("answer_ready") is False
                                      and adaptive.get("complete_answer_ready") is False
                                      and bool(investigation.get("remaining_evidence_gaps")),

        "single_call_source_discovery": compact_match is not None,
        "single_call_filter": any('SETFILTER("Location Code"' in line
                                  for line in compact_statements),
        "single_call_return": any("EXIT(CekPurchLine.FINDFIRST)" in line
                                  for line in compact_statements),
        "combined_find_context": combined.get("status") == "success"
                                 and any('SETFILTER("Location Code"' in line
                                         for line in combined_statements)
                                 and any("EXIT(CekPurchLine.FINDFIRST)" in line
                                         for line in combined_statements),

        "entity_discovery": table is not None,
        "reverse_relation_candidates": related.get("status") == "success"
                                       and related.get("total_candidates", 0) > 0,
        "exact_source_witness": source.get("status") == "success"
                                and len(source.get("source_member_sha256", "")) == 64,
        "source_filter_witness": 'SETFILTER("Location Code"' in statement_text,
        "source_return_witness": "EXIT(CekPurchLine.FINDFIRST)" in statement_text,
        "generic_retrieval_cross_check": proof is not None,
        "retrieval_filter_witness": 'SETFILTER("Location Code"' in relevant,
        "retrieval_return_witness": "EXIT(CekPurchLine.FINDFIRST)" in relevant,
        "same_source_member_hash": (
            matching is not None
            and source.get("source_member_sha256") == matching["source_member_sha256"]
        ),
        "archive_sha_verified": retrieved.get("source_sha256") == EXPECTED_SOURCE,
        "source_not_runtime": source.get("runtime_verified") is False
                              and retrieved.get("complete_answer_ready") is False,
    }
    return {
        "status": "pass" if all(checks.values()) else "fail",
        "checks": checks,
        "case_scope": "development_regression_not_untouched_holdout",
        "semantic_business_accuracy": "not_measured",
        "runtime_verified": False,
    }



def review_known_purchase_return_question(token):
    """Diagnostic only: reused example is a development regression, never holdout."""
    question = ("Pada posting Purchase Return Order, dalam kondisi apa warehouse "
                "handling wajib dan apa yang membuat posting ditolak?")
    direct_default = _source_tool(token, "orchestrate_business_process", {
        "query": question, "company": "datascrip",
        "max_steps": 6, "max_source_reads": 2,
    }, 2100)
    first = _source_tool(token, "investigate_nav_question", {
        "question": question, "max_inspections": 8,
    }, 2101)
    state = first.get("investigation") or {}
    procedures = state.get("inspected_procedures") or []
    paths = [p.get("path") for p in procedures]
    witnesses = [
        {"path": p.get("path"), "procedure": p.get("procedure"),
         "kinds": p.get("witness_kinds", []),
         "lines": [w.get("line") for w in p.get("witnesses", [])]}
        for p in procedures
    ]
    continuation = state.get("continuation") or {}
    second = {}
    if continuation.get("next_offset") is not None:
        second = _source_tool(token, "investigate_nav_question", {
            "question": question, "max_inspections": 8,
            "offset": continuation["next_offset"],
            "expected_source_sha256": continuation["source_archive_sha256"],
        }, 2102)
    followup = second.get("investigation") or {}
    more_procedures = followup.get("inspected_procedures") or []
    all_paths = paths + [p.get("path") for p in more_procedures]
    first_joint = (state.get("joint_discovery") or {}).get("procedure_candidates") or []
    second_joint = (followup.get("joint_discovery") or {}).get("procedure_candidates") or []
    first_causal = state.get("causal_source_witnesses") or []
    second_causal = followup.get("causal_source_witnesses") or []
    causal = first_causal + second_causal
    target_witnesses = [
        item for item in causal
        if item.get("path") == "codeunit/Codeunit90.txt"
    ]
    target_summary = [
        {
            "procedure": item.get("procedure"),
            "case_labels": [x.get("label") for x in item.get("case_labels", [])],
            "caller_procedures": [x.get("caller_procedure")
                                  for x in item.get("same_object_callers", [])],
            "causal_chains": [
                {"effect_line": x.get("effect", {}).get("line"),
                 "guard_variables": x.get("guard_variables"),
                 "branches": [v.get("label") for v in x.get("case_branches", [])],
                 "conditions": [v.get("predicate") for v in x.get("possible_branch_guards", [])],
                 "assignments": [v.get("line") for v in x.get("possible_assignments", [])]}
                for x in item.get("causal_chains", [])
            ],
        } for item in target_witnesses
    ]
    result = {
        "default_orchestrator_causal": {
            "status": (direct_default.get("causal_answer_draft") or {}).get("status"),
            "selected_procedure": (direct_default.get("causal_answer_draft") or {}).get("selected_procedure"),
            "selected_case_branch": (direct_default.get("causal_answer_draft") or {}).get("selected_case_branch"),
            "business_summary": (direct_default.get("causal_answer_draft") or {}).get("business_summary", "")[:6000],
            "answer_excerpt": (direct_default.get("answer") or {}).get("text", "")[:6500]
                              if isinstance(direct_default.get("answer"), dict) else "",
            "answer_ready": direct_default.get("answer_ready"),
            "complete_answer_ready": direct_default.get("complete_answer_ready"),
        },
        "joint_ranked_first_page": [
            {"path": x.get("path"), "procedure": x.get("procedure"),
             "concepts": x.get("matched_concepts"), "score": x.get("discovery_score")}
            for x in first_joint[:18]
        ],
        "causal_source_paths": [x.get("path") for x in causal],
        "purchase_posting_causal": target_summary,
        "answer_draft_status": (first.get("answer") or {}).get("status"),
        "answer_draft": (first.get("answer") or {}).get("text", "")[:12500],
        "answer_selected_procedure": (first.get("answer") or {}).get("selected_procedure"),
        "answer_selected_case_branch": (first.get("answer") or {}).get("selected_case_branch"),
        "answer_source_verified": (first.get("answer") or {}).get("source_verified"),
        "causal_witness_count": len(causal),
        "question": question,
        "scope": "known_development_regression_not_untouched_holdout",
        "initial_status": first.get("status"),
        "second_status": second.get("status") if second else "not_needed",
        "initial_source_reads": state.get("verified_source_reads"),
        "second_source_reads": followup.get("verified_source_reads", 0),
        "initial_graph_candidates": len(state.get("structural_graph_candidates") or []),
        "first_page": witnesses,
        "second_page": [
            {"path": p.get("path"), "procedure": p.get("procedure"),
             "kinds": p.get("witness_kinds", [])}
            for p in more_procedures
        ],
        "source_paths": all_paths,
        "includes_purchase_posting_source": "codeunit/Codeunit90.txt" in all_paths,
        "answer_ready": first.get("answer_ready"),
        "evidence_gaps": state.get("remaining_evidence_gaps", []),
        "continuation": continuation,
        "semantic_answer_accuracy": "not_measured_by_this_probe",
    }
    return result



def review_new_transfer_shipment_question(token):
    """First-use diagnostic: no expected object/answer is given to the MCP."""
    question = ("Pada posting Transfer Order, dalam kondisi apa transfer shipment "
                "harus melalui warehouse handling, dan apa yang menyebabkan "
                "posting shipment ditolak?")
    default = _source_tool(token, "orchestrate_business_process", {
        "query": question, "company": "datascrip",
        "max_steps": 8, "max_source_reads": 2,
    }, 2301)
    adaptive = _source_tool(token, "investigate_nav_question", {
        "question": question, "max_inspections": 8,
    }, 2302)
    progress = adaptive.get("investigation") or {}
    causal = progress.get("causal_source_witnesses") or []
    draft = adaptive.get("answer") or {}
    orchestrator_draft = default.get("causal_answer_draft") or {}
    return {
        "question": question,
        "test_scope": "new_independent_review_first_use_no_expected_mapping",
        "default_status": default.get("status"),
        "default_answer": (default.get("answer") or {}).get("text", "")[:11500]
                          if isinstance(default.get("answer"), dict) else "",
        "default_causal_status": orchestrator_draft.get("status"),
        "default_causal_summary": orchestrator_draft.get("business_summary", "")[:8500],
        "default_causal_procedure": orchestrator_draft.get("selected_procedure"),
        "default_causal_source_path": orchestrator_draft.get("selected_source_path"),
        "default_complete_answer_ready": (default.get("answer_contract") or {}).get("complete_answer_ready"),
        "adaptive_status": adaptive.get("status"),
        "adaptive_summary": draft.get("business_summary", "")[:10000],
        "adaptive_source_path": draft.get("selected_source_path"),
        "adaptive_procedure": draft.get("selected_procedure"),
        "adaptive_causal_candidates": [
            {"path": x.get("path"), "procedure": x.get("procedure"),
             "chains": len(x.get("causal_chains") or []),
             "same_object_callers": len(x.get("same_object_callers") or [])}
            for x in causal[:12]
        ],
        "joint_candidates": [
            {"path": x.get("path"), "procedure": x.get("procedure"),
             "concepts": x.get("matched_concepts")}
            for x in ((progress.get("joint_discovery") or {}).get("procedure_candidates") or [])[:20]
        ],
        "verified_source_reads": progress.get("verified_source_reads"),
        "unresolved_gaps": progress.get("remaining_evidence_gaps", []),
        "semantic_accuracy": "requires_independent_original_source_review",
    }


def review_new_receipt_question(token):
    """First-use cross-domain probe, not a training or tuning mapping."""
    question = ("Pada proses posting Transfer Receipt, validasi apa saja yang "
                "bisa menghentikan proses sebelum receipt dibuat, dan bagaimana "
                "pemeriksaan stok dilakukan?")
    answer = _source_tool(token, "orchestrate_business_process", {
        "query": question, "company": "datascrip", "max_steps": 8,
        "max_source_reads": 2,
    }, 3101)
    investigation = _source_tool(token, "investigate_nav_question", {
        "question": question, "max_inspections": 8,
    }, 3102)
    entrypoints = (investigation.get("investigation") or {}).get("entrypoint_discovery") or {}
    return {
        "question": question,
        "scope": "first_use_new_question_no_expected_object_mapping",
        "default_answer": (answer.get("answer") or {}).get("text", "")[:9500],
        "default_causal": answer.get("causal_answer_draft"),
        "default_ready": (answer.get("answer_contract") or {}).get("complete_answer_ready"),
        "entrypoint_status": entrypoints.get("status"),
        "entrypoint_paths": [
            {"path": x.get("path"), "object_name": x.get("object_name"),
             "matching_concepts": x.get("matched_distinctive_concepts"),
             "chain": [
                 {"symbol": n.get("symbol"), "kind": n.get("kind"),
                  "callees": [v.get("callee") for v in n.get("callees", [])[:12]],
                  "effects": n.get("effects", [])[:8],
                  "citation": n.get("citation")}
                 for n in x.get("investigated", [])[:12]
             ]}
            for x in entrypoints.get("paths", [])[:5]
        ],
        "adaptive_causal_draft": (investigation.get("answer") or {}).get("business_summary", "")[:7000],
        "adaptive_causal_path": (investigation.get("answer") or {}).get("selected_source_path"),
        "source_reads": (investigation.get("investigation") or {}).get("verified_source_reads"),
        "semantic_score": "pending_independent_original_source_review",
    }


def review_new_questions_round2(token):
    """Fresh predeclared questions: no expected object IDs or scoring hooks."""
    questions = [
        "Pada posting Warehouse Receipt, validasi apa yang dapat menghentikan proses sebelum penerimaan diposting, dan bagaimana jalur procedure-nya?",
        "Pada posting output Production Order, kondisi apa yang dapat menyebabkan output ditolak karena warehouse handling, dan bagaimana pemeriksaannya dipanggil?",
    ]
    cases = []
    for i, question in enumerate(questions):
        default = _source_tool(token, "orchestrate_business_process", {
            "query": question, "company": "datascrip",
            "max_steps": 8, "max_source_reads": 2,
        }, 3400 + 2 * i)
        inv = _source_tool(token, "investigate_nav_question", {
            "question": question, "max_inspections": 8,
        }, 3401 + 2 * i)
        draft = default.get("causal_answer_draft") or {}
        state = inv.get("investigation") or {}
        entry = state.get("entrypoint_discovery") or {}
        cases.append({
            "question": question,
            "status": default.get("status"),
            "default_answer": (default.get("answer") or {}).get("text", "")[:15000],
            "default_causal_summary": draft.get("business_summary", "")[:8000],
            "default_causal_path": draft.get("selected_source_path"),
            "default_causal_procedure": draft.get("selected_procedure"),
            "default_ready": (default.get("answer_contract") or {}).get("complete_answer_ready"),
            "adaptive_answer": (inv.get("answer") or {}).get("text", "")[:10000],
            "adaptive_status": (inv.get("answer") or {}).get("status"),
            "entrypoint_candidates": [
                {"path": ob.get("path"), "name": ob.get("object_name"),
                 "matched_concepts": ob.get("matched_distinctive_concepts"),
                 "nodes": [
                     {"symbol": n.get("symbol"),
                      "calls": [e.get("callee") for e in n.get("callees", [])[:8]],
                      "effects": n.get("effects", [])[:5]}
                     for n in ob.get("investigated", [])[:5]]}
                for ob in entry.get("paths", [])[:5]
            ],
            "evidence_gaps": state.get("remaining_evidence_gaps", []),
            "independent_expected": "not_used_for_question_or_routing",
        })
    return cases


def review_new_questions_round3(token):
    """New questions fixed before evaluation; diagnostics have no answer IDs."""
    questions = [
        "Saat posting Warehouse Shipment, validasi mana yang menghentikan posting sebelum shipment dibuat, dan bagaimana pemanggilan antarprocedure?",
        "Pada posting Sales Return Order, kapan lokasi memerlukan warehouse receive atau put-away, dan bagaimana kondisi itu dapat menolak posting?",
    ]
    cases = []
    for i, question in enumerate(questions):
        default = _source_tool(token, "orchestrate_business_process", {
            "query": question, "company": "datascrip",
            "max_steps": 8, "max_source_reads": 2,
        }, 3800 + 2 * i)
        inv = _source_tool(token, "investigate_nav_question", {
            "question": question, "max_inspections": 8,
        }, 3801 + 2 * i)
        draft = default.get("causal_answer_draft") or {}
        state = inv.get("investigation") or {}
        entry = state.get("entrypoint_discovery") or {}
        cases.append({
            "question": question,
            "default_answer": (default.get("answer") or {}).get("text", "")[:12500],
            "default_causal_summary": draft.get("business_summary", "")[:9000],
            "default_selected_path": draft.get("selected_source_path"),
            "default_selected_procedure": draft.get("selected_procedure"),
            "default_complete_answer_ready": (default.get("answer_contract") or {}).get("complete_answer_ready"),
            "adaptive_answer": (inv.get("answer") or {}).get("text", "")[:13000],
            "adaptive_status": (inv.get("answer") or {}).get("status"),
            "adaptive_selected_source_path": (inv.get("answer") or {}).get("selected_source_path"),
            "source_read_count": state.get("verified_source_reads"),
            "entrypoint_candidates": [
                {"name": p.get("object_name"), "path": p.get("path"),
                 "substantial_hits": p.get("matched_distinctive_concepts"),
                 "nodes": [{"symbol": n.get("symbol"),
                            "callees": [e.get("callee") for e in n.get("callees", [])[:8]],
                            "effects": n.get("effects", [])[:6]}
                           for n in p.get("investigated", [])[:4]]}
                for p in entry.get("paths", [])[:5]
            ],
            "unresolved": state.get("remaining_evidence_gaps", []),
            "scope": "first_use_unseen_predeclared_before_source_review",
        })
    return cases


def review_new_questions_round4(token):
    """Predeclared first-use Sales, Purchase and Finance questions; not tuned."""
    questions = [
        "Saat posting Sales Order biasa, kombinasi pengaturan lokasi dan Quantity apa yang dapat menolak shipment, dan apa prasyarat pemeriksaan itu?",
        "Pada posting Purchase Order biasa, kapan validasi lokasi mengharuskan warehouse handling dan apa yang bisa menghentikan posting?",
        "Pada posting General Journal, kapan transaksi ditolak karena Posting Date di luar rentang yang diizinkan, dan bagaimana jalur pengecekannya?",
    ]
    results = []
    for i, question in enumerate(questions):
        main = _source_tool(token, "orchestrate_business_process", {
            "query": question, "company": "datascrip", "max_steps": 8,
            "max_source_reads": 2,
        }, 4100 + i * 2)
        extra = _source_tool(token, "investigate_nav_question", {
            "question": question, "max_inspections": 8,
        }, 4101 + i * 2)
        draft = main.get("causal_answer_draft") or {}
        state = extra.get("investigation") or {}
        paths = (state.get("entrypoint_discovery") or {}).get("paths") or []
        results.append({
            "question": question, "scope": "first_use_before_any_source_review",
            "default_answer": (main.get("answer") or {}).get("text", "")[:16000],
            "default_causal": draft,
            "adaptive_answer": (extra.get("answer") or {}).get("text", "")[:11000],
            "adaptive_source": (extra.get("answer") or {}).get("selected_source_path"),
            "adaptive_status": (extra.get("answer") or {}).get("status"),
            "discovered_entrypoints": [
                {"path": p.get("path"), "object": p.get("object_name"),
                 "nodes": [
                     {"name": n.get("symbol"),
                      "calls": [e.get("callee") for e in n.get("callees", [])[:6]],
                      "effects": n.get("effects", [])[:6]}
                     for n in p.get("investigated", [])[:6]]}
                for p in paths[:5]
            ],
            "causal_candidate_paths": [
                {"path": w.get("path"), "procedure": w.get("procedure"),
                 "from_entrypoint": w.get("source_reachable_from_entrypoint")}
                for w in state.get("causal_source_witnesses", [])[:8]
            ],
            "evidence_gaps": state.get("remaining_evidence_gaps", []),
            "semantic_quality": "independent_source_review_pending",
        })
    return results


def review_new_questions_round5(token):
    """New first-use independent questions; no IDs/procedure hints sent to MCP."""
    questions = [
        "Pada posting Sales Invoice, validasi apa yang dapat membatalkan posting sebelum invoice terbentuk, dan bagaimana jalur pemanggilannya?",
        "Saat posting Item Journal, kondisi apa yang membuat baris jurnal ditolak karena tanggal posting atau jumlah kuantitas, dan procedure apa yang memeriksanya?",
    ]
    results = []
    for i, question in enumerate(questions):
        main = _source_tool(token, "orchestrate_business_process", {
            "query": question, "company": "datascrip",
            "max_steps": 8, "max_source_reads": 2,
        }, 5100 + i * 2)
        detail = _source_tool(token, "investigate_nav_question", {
            "question": question, "max_inspections": 8,
        }, 5101 + i * 2)
        draft = main.get("causal_answer_draft") or {}
        state = detail.get("investigation") or {}
        paths = (state.get("entrypoint_discovery") or {}).get("paths") or []
        results.append({
            "question": question,
            "scope": "first_use_predeclared_prior_to_review_and_tuning",
            "default_status": main.get("status"),
            "default_answer": (main.get("answer") or {}).get("text", "")[:14500],
            "default_causal": draft,
            "default_complete_answer_ready": (main.get("answer_contract") or {}).get("complete_answer_ready"),
            "adaptive_answer": (detail.get("answer") or {}).get("text", "")[:10000],
            "adaptive_source": (detail.get("answer") or {}).get("selected_source_path"),
            "adaptive_status": (detail.get("answer") or {}).get("status"),
            "source_paths": [
                {"path": p.get("path"), "name": p.get("object_name"),
                 "role_score": p.get("process_role_score"),
                 "nodes": [
                     {"symbol": n.get("symbol"),
                      "calls": [e.get("callee") for e in n.get("callees", [])[:12]],
                      "effects": n.get("effects", [])[:12]}
                     for n in p.get("investigated", [])[:8]
                 ]}
                for p in paths[:6]
            ],
            "gaps": state.get("remaining_evidence_gaps", []),
            "independent_expected": "not_passed_to_MCP_or_used_for_routing",
        })
    return results


def review_new_questions_round6(token):
    """First-use Service and Fixed Asset domains: no expected IDs to MCP."""
    questions = [
        "Pada posting Service Order, validasi apa yang dapat menggagalkan Service Shipment sebelum dokumen diposting, dan bagaimana alur pemanggilnya?",
        "Pada posting Fixed Asset Journal, kapan transaksi ditolak karena Posting Date atau Fixed Asset tidak memenuhi validasi, dan siapa yang memeriksanya?",
    ]
    responses = []
    for i, question in enumerate(questions):
        direct = _source_tool(token, "orchestrate_business_process", {
            "query": question, "company": "datascrip",
            "max_steps": 8, "max_source_reads": 2,
        }, 6200 + i * 2)
        deep = _source_tool(token, "investigate_nav_question", {
            "question": question, "max_inspections": 8,
        }, 6201 + i * 2)
        summary = direct.get("causal_answer_draft") or {}
        state = deep.get("investigation") or {}
        typed = (state.get("typed_interprocedural_evidence") or {}).get("targets") or []
        responses.append({
            "question": question,
            "scope": "first_use_new_domain_no_question_or_object_mapping",
            "default_transport_failure": bool(direct.get("_transport_failure")),
            "adaptive_transport_failure": bool(deep.get("_transport_failure")),
            "default_decode_failure": bool(direct.get("_decode_failure")),
            "adaptive_decode_failure": bool(deep.get("_decode_failure")),
            "default_latency_ms": direct.get("_latency_ms"),
            "adaptive_latency_ms": deep.get("_latency_ms"),
            "default_answer": (direct.get("answer") or {}).get("text", "")[:12000],
            "default_causal": summary,
            "default_ready": (direct.get("answer_contract") or {}).get("complete_answer_ready"),
            "adaptive_answer": (deep.get("answer") or {}).get("text", "")[:10000],
            "adaptive_source": (deep.get("answer") or {}).get("selected_source_path"),
            "adaptive_status": (deep.get("answer") or {}).get("status"),
            "entrypoint_candidates": [
                {"path": e.get("path"), "name": e.get("object_name"),
                 "role": e.get("process_role_score"),
                 "nodes": [{
                     "symbol": n.get("symbol"),
                     "effects": n.get("effects", [])[:8],
                     "calls": n.get("callees", [])[:8]}
                     for n in e.get("investigated", [])[:5]]}
                for e in ((state.get("entrypoint_discovery") or {}).get("paths") or [])[:5]
            ],
            "resolved_crossobject_edges": [
                {"caller": t.get("caller_path"), "target": t.get("target_path"),
                 "method": t.get("target_procedure"),
                 "matched_conditions": t.get("observations", [])[:8]}
                for t in typed[:8]
            ],
            "unresolved": state.get("remaining_evidence_gaps", []),
            "semantic_evaluation": "independent_review_required",
        })
    return responses


def review_new_questions_round7(token):
    """Next fresh batch spanning Finance, Manufacturing and Resources."""
    questions = [
        "Pada posting Bank Reconciliation, pemeriksaan apa yang menyebabkan statement ditolak bila saldo tidak cocok, dan bagaimana alur pemanggilannya?",
        "Pada posting Assembly Order, kapan output atau consumption ditolak karena Quantity atau lokasi, dan procedure mana yang memeriksanya?",
        "Saat posting Resource Journal, dalam kondisi apa Posting Date atau Resource No. menyebabkan error, dan bagaimana validasi dipanggil?",
    ]
    out = []
    for i, question in enumerate(questions):
        direct = _source_tool(token, "orchestrate_business_process", {
            "query": question, "company": "datascrip",
            "max_steps": 8, "max_source_reads": 2,
        }, 7300 + 2 * i)
        inv = _source_tool(token, "investigate_nav_question", {
            "question": question, "max_inspections": 8,
        }, 7301 + 2 * i)
        state = inv.get("investigation") or {}
        draft = direct.get("causal_answer_draft") or {}
        out.append({
            "question": question,
            "scope": "first_use_predeclared_before_any_engine_review",
            "default_transport_failure": bool(direct.get("_transport_failure")),
            "adaptive_transport_failure": bool(inv.get("_transport_failure")),
            "default_decode_failure": bool(direct.get("_decode_failure")),
            "adaptive_decode_failure": bool(inv.get("_decode_failure")),
            "default_answer": (direct.get("answer") or {}).get("text", "")[:12000],
            "default_causal": draft,
            "adaptive_source": (inv.get("answer") or {}).get("selected_source_path"),
            "adaptive_answer": (inv.get("answer") or {}).get("text", "")[:10000],
            "entrypoints": [
                {"path": x.get("path"), "name": x.get("object_name"),
                 "entity_anchor": x.get("entity_anchor"),
                 "entity_anchor_hit": x.get("entity_anchor_hit"),
                 "effects": [e for n in x.get("investigated", [])[:5]
                             for e in n.get("effects", [])[:6]]}
                for x in ((state.get("entrypoint_discovery") or {}).get("paths") or [])[:4]
            ],
            "crossobject": [
                {"caller": x.get("caller_path"), "target": x.get("target_path"),
                 "procedure": x.get("target_procedure"),
                 "observations": x.get("observations", [])[:6]}
                for x in ((state.get("typed_interprocedural_evidence") or {}).get("targets") or [])[:5]
            ],
            "semantic_accuracy": "requires_independent_original_source_review",
        })
    return out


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
    if os.environ.get("NAV_AQ_PROBE_SCOPE") == "fresh":
        latest = review_new_questions_round7(secret)
        OUT.write_text(json.dumps({"fresh_first_use": latest}, indent=2, sort_keys=True))
        print("AQ_FRESH_FIRST_USE", json.dumps(latest, sort_keys=True), flush=True)
        failures = [
            row["question"] for row in latest
            if row.get("default_transport_failure")
            or row.get("adaptive_transport_failure")
            or row.get("default_decode_failure")
            or row.get("adaptive_decode_failure")
            or not row.get("default_answer")
        ]
        if failures:
            print("AQ_FRESH_FAILURE_COUNT", len(failures), flush=True)
            raise SystemExit("AQ_FRESH_TOOL_INVOCATION_UNVERIFIED")
        print("AQ_FRESH_CALLS_VERIFIED", len(latest), flush=True)
        return
    cases = [tool(secret, question, number + 101, intent)
             for number, (intent, question) in enumerate(QUESTIONS)]
    source_first = source_first_orchestrator_gate(secret)
    model_directed = model_directed_source_gate(secret)
    purchase_review = review_known_purchase_return_question(secret)
    transfer_review = review_new_transfer_shipment_question(secret)
    receipt_review = review_new_receipt_question(secret)
    new_round = review_new_questions_round2(secret)
    round3 = review_new_questions_round3(secret)
    round4 = review_new_questions_round4(secret)
    round5 = review_new_questions_round5(secret)
    round6 = review_new_questions_round6(secret)
    summary = {
        "model_directed_source": model_directed,
        "purchase_return_diagnostic": purchase_review,
        "new_transfer_shipment_diagnostic": transfer_review,
        "new_receipt_first_use": receipt_review,
        "new_unseen_round2": new_round,
        "new_unseen_round3": round3,
        "new_unseen_round4": round4,
        "new_unseen_round5": round5,
        "new_unseen_round6": round6,
        "source_first_orchestrator": source_first,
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
    print("AQ_SOURCE_GRAPH_ORCHESTRATOR", source_first["status"],
          [(x.get("graph_objects"), x.get("graph_edges")) for x in source_first["cases"]])
    print("AQ_SOURCE_GRAPH_FAILED_CHECKS",
          [case.get("failed_checks") for case in source_first["cases"]])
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
    if source_first["status"] != "pass":
        raise SystemExit("AQ_SOURCE_FIRST_GENERALIZATION_SMOKE_FAILURE")
    print("AQ_PURCHASE_RETURN_DIAGNOSTIC", json.dumps(purchase_review, sort_keys=True), flush=True)
    print("AQ_NEW_TRANSFER_SHIPMENT_DIAGNOSTIC", json.dumps(transfer_review, sort_keys=True), flush=True)
    print("AQ_NEW_RECEIPT_FIRST_USE", json.dumps(receipt_review, sort_keys=True), flush=True)
    print("AQ_NEW_UNSEEN_ROUND2", json.dumps(new_round, sort_keys=True), flush=True)
    print("AQ_NEW_UNSEEN_ROUND3", json.dumps(round3, sort_keys=True), flush=True)
    print("AQ_NEW_UNSEEN_ROUND4", json.dumps(round4, sort_keys=True), flush=True)
    print("AQ_NEW_UNSEEN_ROUND5", json.dumps(round5, sort_keys=True), flush=True)
    print("AQ_NEW_UNSEEN_ROUND6", json.dumps(round6, sort_keys=True), flush=True)
    print("AQ_MODEL_DIRECTED_SOURCE", model_directed["status"],
          [key for key, value in model_directed["checks"].items() if not value])
    if model_directed["status"] != "pass":
        raise SystemExit("AQ_MODEL_DIRECTED_SOURCE_STAGING_GATE_FAILURE")


if __name__ == "__main__":
    main()
