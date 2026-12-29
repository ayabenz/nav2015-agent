"""Branch-matched authenticated MCP original-source contract smoke.

Runs inside a temporary local container built from this exact commit. It
deliberately checks no business expected answers: private untouched semantic
gold is a separate acceptance gate. Does not contact Railway or production.
"""
from __future__ import annotations

import json
import os
import re

from starlette.testclient import TestClient
from nav_ai.mcp_http import create_http_app


def main() -> None:
    token = os.environ["NAV_MCP_BEARER_TOKEN"]
    headers = {"Authorization": "Bearer " + token, "Accept": "application/json"}
    with TestClient(create_http_app()) as client:
        unauthorized = client.get("/", headers={"x-nav-mcp-health-check": "1"})
        assert unauthorized.status_code == 401, "auth boundary not enforced"
        health = client.get("/", headers={**headers, "x-nav-mcp-health-check": "1"})
        health.raise_for_status()
        attestation = health.json()
        generation = attestation.get("knowledge_generation")
        assert isinstance(generation, str) and re.fullmatch(r"[0-9a-f]{64}", generation)
        init = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2025-03-26",
                       "capabilities": {},
                       "clientInfo": {"name": "aq-isolated-e2e", "version": "1"}}})
        init.raise_for_status()
        assert "error" not in init.json(), "MCP initialization failed"

        listed = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 100, "method": "tools/list", "params": {}})
        listed.raise_for_status()
        advertised = listed.json().get("result", {}).get("tools", [])
        assert len(advertised) == 25, "visible MCP tool inventory changed"
        advertised_names = {item["name"] for item in advertised}
        hidden_bpr = {
            "search_reconstruction_sections", "search_business_knowledge",
            "retrieve_business_evidence", "list_reconstruction_artifacts",
            "get_reconstruction_artifact", "get_analysis_coverage",
            "get_business_process_reconstruction",
            "orchestrate_business_process",
        }
        assert not advertised_names.intersection(hidden_bpr), (
            "BPR-dependent tools leaked into model-visible tools/list")
        internal_only = {
            "list_nav_specialist_capabilities", "delegate_nav_source_analysis",
            "delegate_nav_issue_diagnosis", "trace_nav_bounded_call_paths",
            "inspect_nav_call_graph_checkpoint",
            "search_indexed_candidate_evidence", "list_indexed_candidate_sections",
            "read_indexed_candidate_evidence_by_digest", "list_indexed_candidate_records",
        }
        assert advertised_names.isdisjoint(internal_only), (
            "Internal/unavailable MCP tools leaked into model tool discovery")
        assert {"read_nav_procedure_cal_source", "trace_nav_recursive_call_graph",
                "find_nav_direct_callers", "find_nav_direct_callees"}.issubset(advertised_names)
        assert {"discover_nav_entrypoint_candidates", "analyze_nav_entrypoint_call_graph"}.issubset(advertised_names)
        for item in advertised:
            description = item.get("description") or ""
            assert not re.search(
                r"\b(?:FIRST\s+for|START\s+here|BEFORE\s+(?:source|trac)|"
                r"prefer\s+orchestrate_business_process)\b",
                description, re.IGNORECASE), (
                "MCP tools/list advertises a competing mandatory route",
                item.get("name"))
        descriptions = {item["name"]: item.get("description", "") for item in advertised}
        for name, description in descriptions.items():
            for section in ("Use when:", "Contrast:", "Inputs:",
                            "Returns:", "Evidence boundary:"):
                assert section in description, ("incomplete tool guidance", name, section)
        for metadata, source in (
            ("lookup_nav_object_metadata", "read_nav_object_cal_source"),
            ("lookup_nav_procedure_metadata", "read_nav_procedure_cal_source"),
        ):
            assert source in descriptions[metadata]
            assert metadata in descriptions[source]
        # Entrypoint candidates are ranked source hypotheses, not persisted
        # analysis-candidate artifacts. Validate the two evidence kinds separately.
        for name, description in descriptions.items():
            if "candidate" in name and "entrypoint" not in name:
                assert "internal persisted NAV source-analysis unit" in description
        assert "ranked entrypoint candidate" in descriptions[
            "discover_nav_entrypoint_candidates"]
        for item in advertised:
            props = item.get("inputSchema", {}).get("properties", {})
            if "data_dir" in props:
                assert "data_dir is an optional server-side source/index root" in (
                    descriptions[item["name"]])

        # Composite remains usable only as an internal Python backend helper.
        assert "orchestrate_business_process" not in advertised_names

        # P1: prove two independent tools can be selected and correlated by
        # the AI/client without a server-owned investigation controller.
        cross_tool_events = []
        for seq, tool_name, args in (
            (101, "describe_datascrip_source_inventory", {}),
            (102, "search_nav_source_symbols", {
                "company": "datascrip", "query": "Production Order"}),
            (103, "discover_nav_entrypoint_candidates", {
                "company": "datascrip", "query": "sales order posting"}),
            (104, "analyze_nav_entrypoint_call_graph", {
                "company": "datascrip", "query": "sales order posting",
                "max_depth": 1, "max_nodes": 15, "limit": 2}),
        ):
            sample = client.post("/", headers=headers, json={
                "jsonrpc": "2.0", "id": seq, "method": "tools/call",
                "params": {"name": tool_name, "arguments": args}})
            sample.raise_for_status()
            envelope = sample.json().get("result", {})
            assert not envelope.get("isError"), ("MCP tool error", tool_name)
            item = envelope.get("structuredContent") or json.loads(
                envelope["content"][0]["text"])
            assert item.get("knowledge_generation") == generation
            evidence_meta = item.get("evidence_metadata", {})
            assert evidence_meta.get("schema_version") == "nav-tool-evidence-metadata-v1"
            assert evidence_meta.get("stop_decision") == "model_owned"
            assert evidence_meta.get("answer_semantically_verified") is False
            assert evidence_meta.get("coverage_complete_for_user_question") == "not_assessed"
            if tool_name == "discover_nav_entrypoint_candidates":
                discovery = item.get("result", {})
                assert discovery.get("question_answer_verified") is False
                assert discovery.get("next_investigation") == (
                    "select_and_audit_original_source_and_causal_path")
                recovery = discovery.get("alternate_retrieval", {})
                assert recovery.get("method") == "indexed_morphology_v1"
                assert recovery.get("causal_answer_verified") is False
                assert isinstance(recovery.get("introduced_candidates"), int)
                assert recovery.get("status") in {
                    "found", "no_morphology_match", "budget_exhausted",
                    "not_applicable", "index_missing", "index_unavailable"
                }
                for candidate in discovery.get("candidates", []):
                    relevance = candidate["question_relevance"]
                    assert relevance["scope"] == "indexed_identity_signature_and_adjacent_graph_only"
                    assert relevance["causal_answer_verified"] is False
                    assert relevance["complete_question_answer_verified"] is False
                    assert candidate["confidence_basis"]["causal_relevance_verified"] is False
                    recovery_proof = candidate.get("recovery_evidence")
                    if recovery_proof:
                        assert isinstance(recovery_proof.get("signature_match"), list)
                        assert recovery_proof["causal_claim_verified"] is False
                        assert recovery_proof["signature_source_line_independently_attested"] is False
            if tool_name == "describe_datascrip_source_inventory":
                vocabulary = item.get("terminology", {})
                assert "analysis_candidate" in vocabulary
                assert "not a NAV object type" in vocabulary["analysis_candidate"].lower() or (
                    "not a nav object type" in vocabulary["analysis_candidate"].lower())
                assert item.get("guidance")
            trace = item.get("investigation_trace", {})
            assert trace.get("tool") == tool_name
            assert trace.get("observed_result", {}).get(
                "knowledge_generation") == generation
            assert re.fullmatch(r"[0-9a-f]{32}", trace.get("event_id", ""))
            assert "Production Order" not in json.dumps(trace)
            cross_tool_events.append(trace["event_id"])
        assert len(set(cross_tool_events)) == len(cross_tool_events)

        # End-to-end equivalence of canonical NAV target spellings, not a
        # business-answer fixture. The original source and source digest must
        # agree for both spellings; the resolver must not require fuzzy search.
        def source_by_target(target: str, seq: int) -> dict:
            response = client.post("/", headers=headers, json={
                "jsonrpc": "2.0", "id": seq, "method": "tools/call",
                "params": {"name": "read_nav_object_cal_source",
                           "arguments": {"company": "datascrip",
                                         "target": target,
                                         "max_chars": 16000}}})
            response.raise_for_status()
            envelope = response.json().get("result", {})
            assert not envelope.get("isError"), ("source lookup failed", target)
            payload = envelope.get("structuredContent") or json.loads(
                envelope["content"][0]["text"])
            assert payload.get("status") == "success", (target, payload.get("error"))
            assert payload.get("knowledge_generation") == generation
            outcome = payload.get("tool_outcome", {})
            # A bounded original-source excerpt may be correctly partial.
            expected_state = "partial" if payload["result"].get("truncated") else "success"
            assert outcome.get("state") == expected_state, outcome
            assert outcome.get("business_answer_verified") is False
            assert outcome.get("next_action"), outcome
            evidence_meta = payload.get("evidence_metadata", {})
            assert evidence_meta.get("evidence_kind") == "original_source"
            assert evidence_meta.get("source_reference_present") is True
            assert evidence_meta.get("source_line_independently_attested") is False
            return payload["result"]

        compact_source = source_by_target("Table291", 105)
        spaced_source = source_by_target("Table 291", 106)
        assert compact_source == spaced_source, "NAV identifier variants diverged"
        assert compact_source["source_sha256"]
        assert compact_source["source_citation"]

        # The model must be told why a bad target fails and how to recover;
        # an error may never be interpreted as a NAV business fact.
        missing_request = client.post("/", headers=headers, json={
            "jsonrpc": "2.0", "id": 199, "method": "tools/call",
            "params": {"name": "read_nav_object_cal_source",
                       "arguments": {"company": "datascrip",
                                     "target": "Codeunit 999999"}}})
        missing_request.raise_for_status()
        missing_envelope = missing_request.json().get("result", {})
        assert not missing_envelope.get("isError"), missing_envelope
        missing_payload = missing_envelope.get("structuredContent") or json.loads(
            missing_envelope["content"][0]["text"])
        assert missing_payload["status"] == "error"
        assert missing_payload["tool_outcome"]["state"] == "error"
        assert missing_payload["error"]["code"] == "NAV_SOURCE_UNAVAILABLE"
        assert missing_payload["error"]["cause"]
        assert missing_payload["error"]["remediation"]
        assert missing_payload["tool_outcome"]["business_answer_verified"] is False

        # P0: independently verify a real original C/AL source line via the
        # newly advertised optional MCP audit. This is NOT semantic proof.
        assert "assess_nav_evidence_sufficiency" in advertised_names
        assert "analyze_nav_semantic_claims" in advertised_names
        assert "retrieve_nav_source_body_evidence" in advertised_names
        first_line = compact_source["source"].splitlines()[0]
        line_number, exact_statement = first_line.split(": ", 1)
        def audit_reference(sha: str, seq: int) -> dict:
            request = client.post("/", headers=headers, json={
                "jsonrpc": "2.0", "id": seq, "method": "tools/call",
                "params": {"name": "assess_nav_evidence_sufficiency",
                           "arguments": {
                               "company": "datascrip",
                               "requirements": [
                                   {"id": "source", "evidence_kind": "source_statement"},
                                   {"id": "graph", "evidence_kind": "call_relation"}],
                               "observations": [{
                                   "requirement_id": "source",
                                   "target": "Table291",
                                   "line": int(line_number),
                                   "source_sha256": sha,
                                   "statement": exact_statement[:150]}],
                               "unresolved": [{
                                   "requirement_id": "graph",
                                   "reason": "no caller graph was supplied"}]}}})
            request.raise_for_status()
            payload = request.json().get("result", {})
            assert not payload.get("isError"), ("P0 audit MCP error", payload)
            audit = payload.get("structuredContent") or json.loads(
                payload["content"][0]["text"])
            assert audit.get("knowledge_generation") == generation
            return audit
        actual_audit = audit_reference(compact_source["source_sha256"], 107)
        assert actual_audit["source_reference_coverage"] == 0.5
        assert actual_audit["observations"][0]["status"] == "source_location_attested"
        assert actual_audit["status"] == "partial"
        assert actual_audit["independent_semantic_answer_verified"] is False
        assert actual_audit["stop_decision"] == "model_owned"
        tampered_audit = audit_reference("0" * 64, 108)
        assert tampered_audit["source_reference_coverage"] == 0
        assert tampered_audit["observations"][0]["status"] == "not_attested"

        # Semantic-source regression is not an untouched holdout or business gold.
        # Query the *deployed MCP* with original source and verify polarity, not
        # that the excluded codes have any particular business classification.
        def semantic_call(tool_name, arguments, seq):
            reply = client.post("/", headers=headers, json={
                "jsonrpc": "2.0", "id": seq, "method": "tools/call",
                "params": {"name": tool_name, "arguments": arguments}})
            reply.raise_for_status()
            envelope = reply.json().get("result", {})
            assert not envelope.get("isError"), (tool_name, envelope)
            payload = envelope.get("structuredContent") or json.loads(envelope["content"][0]["text"])
            assert payload.get("knowledge_generation") == generation
            return payload
        # Catalog -> candidate section -> exact original native SQLite member.
        # Each next_tool_arguments object is used unchanged as the RPC input;
        # no candidate ID, source procedure, or ordinal is guessed by the client.
        catalog_hits = semantic_call("search_native_candidate_catalog", {
            "query": "PostItemJnlLine", "limit": 12}, 350)
        if catalog_hits["status"] == "unavailable":
            # Isolated source-only image has no mounted sealed candidate ZIP.
            # This cannot count as a Native SQLite integration pass.
            assert not catalog_hits.get("results")
            print(json.dumps({"native_catalog_chain": "NOT_TESTED",
                              "reason": "Native candidate artifact is not mounted in isolated image"}))
        else:
            assert catalog_hits["status"] == "ok"
            assert catalog_hits.get("results"), "Native catalog produced no candidates"
            hit = next(item for item in catalog_hits["results"]
                       if item.get("next_tool_arguments"))
            next_tools = hit["next_tool_arguments"]
            assert next_tools["list_native_candidate_sections"]["candidate_id"] == hit["candidate_id"]
            assert next_tools["read_native_candidate_evidence_by_ordinal"] == {
                "candidate_id": hit["candidate_id"], "section": hit["section"],
                "ordinal": hit["ordinal"]}
            native_sections = semantic_call("list_native_candidate_sections",
                                            next_tools["list_native_candidate_sections"], 351)
            assert native_sections["status"] == "ok"
            assert any(row["section"] == hit["section"]
                       for row in native_sections["sections"])
            native_record_page = semantic_call("list_native_candidate_records",
                                               next_tools["list_native_candidate_records"], 352)
            assert native_record_page["status"] == "ok"
            native_record = next(row for row in native_record_page["records"]
                                 if row["ordinal"] == hit["ordinal"])
            detail_args = {
                **next_tools["read_native_candidate_evidence_by_ordinal"],
                "expected_sha256": native_record["evidence_sha256"],
                "max_chars": 2048,
            }
            native_evidence = semantic_call("read_native_candidate_evidence_by_ordinal",
                                            detail_args, 353)
            assert native_evidence["status"] == "ok"
            assert native_evidence["evidence_sha256"] == native_record["evidence_sha256"]
            assert native_evidence["candidate_zip_sha256"] == hit["candidate_zip_sha256"]
            assert native_evidence["source_sha"] == hit["source_sha"]
            assert native_evidence["runtime_verified"] is False
    
            # Generic relaxed search must recover a known term mixed with an
            # unrelated token, not rely on a hardcoded business-question mapping.
            recovered = semantic_call("search_native_candidate_catalog", {
                "query": "PostItemJnlLine unrelatednonexistenttokenxyz", "limit": 5}, 354)
            assert recovered["status"] == "ok" and recovered["results"]
            assert recovered["partial_match_recovery_used"] is True
            assert recovered["results"][0]["match_kind"] == "partial_terms"
    
            # A source target is only emitted when a qualified identity was
            # explicitly found in catalog metadata; it remains a hint until the
            # original C/AL reader independently resolves it.
            source_targets = [row["next_tool_arguments"]["read_nav_procedure_cal_source"]
                              for row in catalog_hits["results"]
                              if "read_nav_procedure_cal_source"
                              in row["next_tool_arguments"]]
            assert source_targets, "Index did not expose any explicit NAV procedure target"
            source_resolved = False
            for source_args in source_targets[:5]:
                source_reply = semantic_call("read_nav_procedure_cal_source", {
                    **source_args, "max_chars": 1000}, 355)
                if source_reply["status"] == "success":
                    source_result = source_reply["result"]
                    assert source_result["source_sha256"] and source_result["source_citation"]
                    source_resolved = True
                    break
            assert source_resolved, "Indexed NAV identities could not resolve to original source"
    

        # The source-body retriever is optional. Do not assert an answer
        # identity or treat lexical statement hits as causal proof.
        body_retrieval = semantic_call("retrieve_nav_source_body_evidence", {
            "company": "datascrip",
            "query": "production consumption journal",
            "max_objects": 4, "limit": 3}, 112)
        assert body_retrieval["question_answer_verified"] is False
        assert body_retrieval["runtime_verified"] is False
        assert body_retrieval["index_coverage"]["status"] == "source_body_fts_ready"
        assert body_retrieval["index_coverage"]["index_source_sha256_verified"] is True
        assert body_retrieval["index_coverage"]["indexed_units"] > 0
        scan = body_retrieval["source_scan"]
        print(json.dumps({
            "source_body_retrieval_diagnostic": {
                "index_status": body_retrieval["index_coverage"]["status"],
                "source_status": body_retrieval["status"],
                "objects_scanned": scan.get("objects_scanned", 0),
                "source_matches": len(body_retrieval["matches"]),
                "failed_objects": scan.get("failed_objects", [])[:8],
                "indexed_units": body_retrieval["index_coverage"].get("indexed_units"),
                "retrieval_candidate_limit_reached": scan.get("retrieval_candidate_limit_reached"),
                "budget_exhausted": (
                    body_retrieval["index_coverage"]["status"] == "index_budget_exceeded"),
                "question_answer_verified": body_retrieval["question_answer_verified"],
            }
        }, sort_keys=True), flush=True)
        assert scan.get("objects_scanned", 0) > 0, (
            "original NAV source body must be read; discovery-only response is not E2E")
        assert scan.get("objects_scanned", 0) <= 120
        assert body_retrieval["matches"], "full-body FTS must yield attested original source spans"
        for finding in body_retrieval["matches"]:
            assert finding["source_sha256"]
            assert finding["source_citation"]
            assert finding["source_line_independently_attested"] is True
            assert finding["causal_answer_verified"] is False
            assert finding["cfg_path_verified"] is False
            for statement in finding["body_evidence"]:
                assert statement["source_citation"]
                assert statement["matched_query_terms"]

        # One-time source-first diagnostic questions. These are spent after
        # execution and must never be counted as untouched holdout again.
        source_first_cases = [
            {
                "domain": "inventory_tracking",
                "question": "Pada item tracking kapan tanggal kedaluwarsa wajib diisi untuk barang masuk atau transfer?",
                "expected": "Codeunit 22.CheckExpirationDate",
            },
            {
                "domain": "manufacturing",
                "question": "Ketika membuat jurnal output produksi, dalam kondisi apa warehouse diperiksa sebelum output quantity dimasukkan?",
                "expected": "Codeunit 5406.InsertOutputJnlLine",
            },
            {
                "domain": "warehouse",
                "question": "Dalam proses gudang kapan informasi lot atau nomor serial yang diblokir divalidasi?",
                "expected": "Codeunit 7307.CheckItemTrackingInfoBlocked",
            },
        ]
        source_first_scores = []
        for i, case in enumerate(source_first_cases):
            result = semantic_call("retrieve_nav_source_body_evidence", {
                "company": "datascrip", "query": case["question"],
                "max_objects": 32, "limit": 20}, 120 + i)
            hits = result["matches"]
            identities = [candidate["identity"] for candidate in hits]
            rank = identities.index(case["expected"]) + 1 if case["expected"] in identities else 0
            source_first_scores.append({
                "domain": case["domain"], "rank": rank,
                "status": result["status"],
                "index_status": result["index_coverage"]["status"],
                "index_pool_size": result["index_coverage"].get("candidate_objects"),
                "selected_objects": result["index_coverage"].get("selected_objects"),
                "objects_scanned": result["source_scan"].get("objects_scanned", 0),
                "matches": len(hits),
                "source_index_budget_exceeded": (
                    result["index_coverage"]["status"] == "index_budget_exceeded"),
            })
            assert result["index_coverage"]["status"] == "source_body_fts_ready"
            assert result["index_coverage"]["index_source_sha256_verified"] is True
            assert result["question_answer_verified"] is False
            assert result["runtime_verified"] is False
            for candidate in hits:
                assert candidate["source_sha256"]
                assert candidate["source_line_independently_attested"] is True
                assert candidate["causal_answer_verified"] is False
        print(json.dumps({
            "source_first_spent_diagnostics": source_first_scores,
            "source_body_recall_at_20": sum(row["rank"] > 0 for row in source_first_scores),
            "source_body_cases": len(source_first_scores),
            "semantic_answer_quality_scored": False,
        }, sort_keys=True), flush=True)

        # Independent source-first questions: expected procedures were fixed
        # from original C/AL before any FTS/ranking evaluation. These become
        # spent evaluation data after this single run and cannot be re-used as
        # untouched holdout to tune the engine.
        independent_cases = [
            ("finance", "Saat mengaplikasikan pembayaran pelanggan, kapan toleransi diskon pembayaran diterima dan entry diubah?",
             "when customer payment discount tolerance accepted and ledger entry modified",
             "Codeunit 426.CheckCustPaymentAmountsForAppliesToDoc"),
            ("purchase_return", "Ketika memproses pengiriman retur pembelian, atribut header apa yang harus cocok dengan dokumen tujuan?",
             "purchase return shipment header vendor posting group currency code validation",
             "Codeunit 6620.CheckFromPurchaseReturnShptHeader"),
            ("manufacturing_cost", "Bagaimana biaya kapasitas aktual dialokasikan ke adjustment inventory, termasuk biaya subcontracting?",
             "actual capacity costs inventory adjustment subcontracting allocation",
             "Codeunit 5896.CalcActualCapacityCosts"),
        ]
        independent_results = []
        for i, (domain, question, translation, expected) in enumerate(independent_cases):
            observed = {"domain": domain}
            for j, (suffix, hints) in enumerate((
                ("indonesian", None),
                ("source_language_expansion", [translation]),
            )):
                args = {"company": "datascrip", "query": question,
                        "limit": 20}
                if hints:
                    args["search_terms"] = hints
                answer = semantic_call(
                    "retrieve_nav_source_body_evidence", args, 150 + i * 2 + j)
                assert answer["index_coverage"]["status"] == "source_body_fts_ready"
                assert answer["question_answer_verified"] is False
                assert answer["runtime_verified"] is False
                identities = [item["identity"] for item in answer["matches"]]
                observed[suffix + "_rank_at_20"] = (
                    identities.index(expected) + 1 if expected in identities else 0)
                observed[suffix + "_matched_count"] = len(identities)
                observed[suffix + "_unmapped_terms"] = len(
                    answer["index_coverage"]["query_terms_not_in_index"])
                for item in answer["matches"]:
                    assert item["source_line_independently_attested"] is True
                    assert item["causal_answer_verified"] is False
            independent_results.append(observed)
        print(json.dumps({
            "first_run_independent_source_body_evaluation": independent_results,
            "new_question_count": len(independent_results),
            "semantic_answer_correctness_not_evaluated": True,
            "gold_defined_before_retrieval": True,
        }, sort_keys=True), flush=True)

        # Separate source-first cross-domain questions, gold fixed by an
        # original C/AL reader before this first evaluation (not from FTS).
        # These are spent immediately after running; never optimize on them
        # while calling them untouched in a later run.
        new_source_first = [
            ("warehouse_tracking",
             "Jika kode item tracking gudang tidak membutuhkan serial atau lot, kapan terjadi error?",
             "warehouse item tracking setup serial lot required show error",
             "Codeunit 6500.CheckWhseItemTrkgSetup"),
            ("service_warranty",
             "Bagaimana tanggal garansi parts dan labor memengaruhi validasi service line yang belum diinvoiced?",
             "service warranty parts labor dates invoiced line validation",
             "Table 5901.CheckWarranty"),
            ("inventory_adjustment",
             "Kapan pemeriksaan cost adjustment menghentikan proses karena masih ada valuation entry yang belum adjusted?",
             "inventory cost is adjusted false valuation date error",
             "Codeunit 5820.CheckCostIsAdjusted"),
        ]
        new_source_first_results = []
        for i, (domain, question, translation, gold) in enumerate(new_source_first):
            row = {"domain": domain}
            for j, (mode, additions) in enumerate((
                ("indonesian", None),
                ("model_english_terms", [translation]),
            )):
                args = {"company": "datascrip", "query": question, "limit": 20}
                if additions:
                    args["search_terms"] = additions
                response = semantic_call("retrieve_nav_source_body_evidence",
                                         args, 170 + i * 2 + j)
                assert response["index_coverage"]["status"] == "source_body_fts_ready"
                assert response["question_answer_verified"] is False
                assert response["runtime_verified"] is False
                candidates = response["matches"]
                rank = next((n + 1 for n, item in enumerate(candidates)
                             if item["identity"] == gold), 0)
                row[mode + "_rank_at_20"] = rank
                row[mode + "_partial"] = response["status"] == "partial"
                row[mode + "_missing_index_terms"] = len(
                    response["index_coverage"].get("query_terms_not_in_index", []))
            new_source_first_results.append(row)
        print(json.dumps({
            "new_source_first_v2_term_selection": new_source_first_results,
            "new_cases": len(new_source_first_results),
            "source_gold_defined_before_query": True,
            "semantic_answer_quality_scored": False,
        }, sort_keys=True), flush=True)

        # Independent source-first verification for the new proximity stage:
        # exact procedure targets read from original C/AL before query design.
        # These diagnostic questions are spent after the first run.
        proximity_source_first = [
            ("inventory_posting_date",
             "Kalau batas tanggal posting item journal kosong, dari mana batas diambil dan kapan tanggal posting ditolak?",
             "item journal allowed posting date user setup general ledger setup field error",
             "Codeunit 21.CheckAllowedPostingDate"),
            ("job_usage_links",
             "Mengapa job planning line tidak dapat dihapus jika masih ada usage link untuk nomor job dan task?",
             "job usage link job no task no line no is empty error",
             "Table 1003.CheckUsageLinkRelations"),
            ("journal_date_validation",
             "Bagaimana tanggal posting yang tidak diperbolehkan diperiksa dan kapan tanggal posting maksimum diperbarui?",
             "posting date not allowed max posting date error",
             "Codeunit 226.CheckPostingDate"),
        ]
        proximity_results = []
        for i, (domain, question, english_terms, target) in enumerate(
                proximity_source_first):
            row = {"domain": domain}
            for j, (label, extra) in enumerate((
                ("original_indonesian", None),
                ("model_source_language", [english_terms]),
            )):
                arguments = {"company": "datascrip", "query": question,
                             "limit": 20}
                if extra:
                    arguments["search_terms"] = extra
                response = semantic_call(
                    "retrieve_nav_source_body_evidence", arguments, 190+i*2+j)
                assert response["index_coverage"]["status"] == "source_body_fts_ready"
                assert response["index_coverage"]["source_proximity_is_causal_proof"] is False
                assert response["question_answer_verified"] is False
                identities = [item["identity"] for item in response["matches"]]
                row[label + "_rank_at_20"] = (
                    identities.index(target) + 1 if target in identities else 0)
            proximity_results.append(row)
        print(json.dumps({
            "independent_first_run_source_proximity_evaluation": proximity_results,
            "expected_source_fixed_before_search": True,
            "semantic_answer_accuracy_scored": False,
        }, sort_keys=True), flush=True)

        original = semantic_call("read_nav_procedure_cal_source", {
            "company": "datascrip", "target": "Codeunit90.CheckGudangWMS"}, 109)
        original_semantics = original["result"]["semantic_relationships"]
        location_filters = [
            p for p in original_semantics["predicates"]
            if p["field"] == "Location Code"
        ]
        assert location_filters and location_filters[0]["predicate"]["status"] == "Verified"
        conditions = location_filters[0]["predicate"]["alternatives"]
        assert len(conditions) == 1 and all(
            atom["operator"] == "not_equal" for atom in conditions[0])
        first_excluded_value = conditions[0][0]["value"]
        checked_claims = semantic_call("analyze_nav_semantic_claims", {
            "company": "datascrip", "target": "Codeunit90.CheckGudangWMS",
            "caller_target": "Codeunit90",
            "claims": [
                {"claim_id": "excluded", "kind": "excluded_by_filter",
                 "field": "Location Code", "value": first_excluded_value},
                {"claim_id": "selected", "kind": "selected_by_filter",
                 "field": "Location Code", "value": first_excluded_value},
                {"claim_id": "business_category", "kind": "entity_classification",
                 "field": "Location Code", "value": first_excluded_value}
            ]}, 110)
        results = checked_claims["claim_verification"]["claims"]
        assert [row["status"] for row in results] == [
            "Verified", "Contradicted", "Unknown"]
        assert checked_claims["caller_relations"]
        assert checked_claims["runtime_verified"] is False
        # No special-case output: business classification must remain Unknown.
        cfg = semantic_call("analyze_nav_procedure_conditions", {
            "company": "datascrip", "target": "Codeunit90.CheckGudangWMS"}, 111)
        assert cfg["result"]["semantic_relationships"]["predicates"]

        # New cross-domain probes are diagnostic, not expected-answer mappings.
        questions = (
            "Mengapa penyesuaian nilai persediaan dapat ditolak setelah perubahan dimensi?",
            "Apa dampak perubahan kondisi pada pemeriksaan pengiriman pembelian?",
            # New once-only diagnostics across unrelated transfer and
            # manufacturing contexts. Do not treat as semantic answer gold.
            "Mengapa transfer antar lokasi gagal ketika lot tidak sesuai?",
            "Bagaimana status production order memengaruhi consumption journal?",
            "Ketika Payment Terms dihapus, apa yang dilakukan trigger OnDelete terhadap data terjemahannya, filter apa yang digunakan, dan apakah trigger itu memeriksa pemakaian oleh customer?",
        )
        diagnostics = []
        observed_event_ids = set(cross_tool_events)
        # Preserve prior original-source diagnostic coverage by calling the
        # private composite BACKEND directly through its immutable snapshot;
        # this is not an MCP tools/call invocation or model-visible capability.
        from nav_ai.knowledge_snapshot import KnowledgeSnapshot
        from nav_ai.business_process_orchestrator import (
            orchestrate_business_process as private_composite)
        snapshot = KnowledgeSnapshot.configured()
        assert snapshot is not None and snapshot.generation == generation
        internal_composite = snapshot.tool(private_composite)
        for index, question in enumerate(questions, 2):
            payload = internal_composite(
                company="datascrip", query=question,
                inspect_source=True, max_steps=8, max_source_reads=2)
            assert payload.get("knowledge_generation") == generation, (
                "MCP response is not bound to authenticated source generation")
            trace = payload.get("investigation_trace", {})
            assert trace.get("schema_version") == "nav-mcp-tool-trace-v1"
            assert trace.get("tool") == "orchestrate_business_process"
            assert re.fullmatch(r"[0-9a-f]{32}", trace.get("event_id", ""))
            assert trace.get("observed_result", {}).get(
                "knowledge_generation") == generation
            assert trace.get("model_decision_rationale") == "not_observed_by_mcp"
            assert trace.get("session_correlation") == "client_managed"
            assert trace.get("trace_persisted") is False
            assert "query" in trace.get("observed_parameters", {}).get(
                "redacted_argument_names", [])
            assert question not in json.dumps(trace)
            assert trace["event_id"] not in observed_event_ids
            observed_event_ids.add(trace["event_id"])
            answer_contract = payload.get("answer_contract", {})
            assert answer_contract.get("schema_version") == "aq-proof-v1", (
                "AQ proof contract was lost at MCP server response boundary")
            # Internal backend exposes native aq-proof-v1. The hidden MCP
            # adapter previously attached a separate legacy client envelope.
            # Do not require that public-only compatibility layer here.
            assert "conditional_source_findings" in answer_contract
            assert "provisional_source_explanation" in answer_contract
            assert answer_contract.get("answer_semantically_verified") is False
            assert answer_contract.get("answer") is None
            # These diagnostic questions previously returned zero source
            # identities. Recovery must discover some candidates, while
            # retaining explicit unknown semantic correctness.
            assert payload.get("ranked_source_candidates", {}).get(
                "total_ranked", 0) > 0, "implicit-entity source discovery exhausted"
            diagnostics.append({
                "case": index - 1,
                "response_status": payload.get("status"),
                "ranked_sources": payload.get("ranked_source_candidates", {}).get(
                    "total_ranked", 0),
                "identity_ambiguous": payload.get(
                    "ranked_source_candidates", {}).get("ambiguous_object_identity"),
                "multi_entity_question": payload.get(
                    "ranked_source_candidates", {}).get("multi_entity_question"),
                "distinct_grounded_entity_count": payload.get(
                    "ranked_source_candidates", {}).get("distinct_grounded_entity_count"),
                "p0_index_status": payload.get("p0_index_discovery", {}).get("status"),
                "structural_status": payload.get(
                    "p0_structural_discovery", {}).get("status"),
                "structural_matched_objects": payload.get(
                    "p0_structural_discovery", {}).get("matched_objects"),
                "structural_scan_complete": payload.get(
                    "p0_structural_discovery", {}).get("full_scan_complete"),
                "candidate_identities": [item.get("target") for item in payload.get("ranked_source_candidates", {}).get("candidates", [])[:5]],
                "candidate_symbol_names": [item.get("symbol") for item in payload.get("ranked_source_candidates", {}).get("candidates", [])[:5]],
                "weak_candidate_hints": [
                    {"target": item.get("target"), "symbol": item.get("symbol"),
                     "object_name": item.get("object_name"),
                     "match_class": item.get("match_class"),
                     "rank_score": item.get("rank_score"),
                     "eligible_for_target_inspection": item.get(
                         "eligible_for_target_inspection")}
                    for item in payload.get("ranked_source_candidates", {}).get(
                        "weak_candidates", [])[:5]],
                "finding_operations": [item.get("operation") for item in payload.get("conditional_source_findings", {}).get("findings", [])[:8]],
                "source_line_citations": [item.get("source_citation") for item in payload.get("conditional_source_findings", {}).get("findings", [])[:6]],
                "proof_obligations": payload.get("reasoning_plan", {}).get("unmet_requirements", [])[:10],
                "source_audited_findings": len(payload.get(
                    "conditional_source_findings", {}).get("findings", [])),
                "procedure_reads": payload.get("source_read_allocation", {}).get(
                    "procedure_reads", 0),
                "procedure_slot_reserved": payload.get(
                    "source_read_allocation", {}).get(
                    "procedure_slot_reserved", False),
                "cfg_statuses": [item.get("status") for item in
                                 payload.get("cfg_reasoning", [])][:6],
                "cfg_reasons": [item.get("reason") for item in
                                payload.get("cfg_reasoning", [])][:6],
                "source_reader_statuses": [item.get("status") for item in
                    payload.get("procedure_source_reads", [])][:6],
                "source_audited_lines": [item.get("source_lines_verified") for item in
                    payload.get("procedure_source_reads", [])][:6],
                "selected_procedures": [
                    p.get("target") for p in
                    payload.get("reasoning_frontier", {}).get("procedures", [])[:3]],
                "frontier_condition_statuses": [
                    p.get("status") for p in payload.get(
                        "reasoning_frontier", {}).get("tool_observations", [])
                    if p.get("tool") == "analyze_nav_procedure_conditions"][:6],
                "frontier_status": payload.get("reasoning_frontier", {}).get("status"),
                "dependency_blocked": len(payload.get(
                    "dependency_task_execution", {}).get("blocked", [])),
                "contract": "aq-proof-v1",
            })
    # E2E attests authenticated visible-tool calls and independent private-backend
    # diagnostics; private composite calls are NOT authenticated MCP tool calls.
    # E2E success only attests auth, source generation and response contracts.
    # Source coverage is diagnostic, not a semantic answer-quality score.
    coverage = {
        "questions": len(diagnostics),
        "with_selected_source_targets": sum(bool(item["candidate_identities"])
                                            for item in diagnostics),
        "with_procedure_reads": sum(item["procedure_reads"] > 0
                                    for item in diagnostics),
        "with_source_audited_lines": sum(
            any(isinstance(n, int) and n > 0 for n in item["source_audited_lines"])
            for item in diagnostics),
        "with_conditional_source_findings": sum(
            item["source_audited_findings"] > 0 for item in diagnostics),
    }
    print(json.dumps({
        "status": "contract_passed",
        "answer_quality_acceptance": "NOT_ACCEPTED",
        "scope": "isolated_branch_matched_authenticated_original_source",
        "generation_sha256": generation,
        "probes": diagnostics,
        "investigation_trace_diagnostic": {
            "independent_tool_calls": len(cross_tool_events),
            "private_backend_composite_calls": len(diagnostics),
            "total_distinct_tool_events": len(observed_event_ids),
            "client_managed_correlation": True,
            "trace_persisted": False,
        },
        "source_coverage_diagnostic": coverage,
        "semantic_answer_accuracy": "not_scored",
        "staging_deployed": False,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
