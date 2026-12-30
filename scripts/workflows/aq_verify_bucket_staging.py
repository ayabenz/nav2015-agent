"""Read-only authenticated remote MCP E2E for private Railway Bucket evidence.

Business answer quality is evaluated independently on untouched questions.
This smoke verifies only source, lexical/semantic, native SQLite and graph tool usage.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from aq_verify_remote_semantic import call


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    args = parser.parse_args()
    token = os.environ["NAV_MCP_BEARER_TOKEN"]
    serial = 0
    def query(name, params):
        nonlocal serial
        serial += 1
        return call(args.url, token, name, params, serial)

    lexical = query("retrieve_nav_source_body_evidence",
                    {"company": "datascrip", "query": "posting", "limit": 5, "max_objects": 12})
    scope = lexical.get("index_coverage") or {}
    assert scope.get("index_source_sha256_verified") is True, (
        "Original NAV source index not verified by MCP"
    )
    assert scope.get("semantic_index_status") == "ready", (
        "Semantic index not consumed through source-backed MCP tool"
    )
    assert int(scope.get("semantic_candidates_returned", 0)) > 0, (
        "Semantic vectors missing from MCP retrieval evidence"
    )
    # P0/P2 contract: source-attested retrieval must explain context ranking
    # without treating text overlap as verified NAV business semantics.
    matches = lexical.get("matches") or []
    assert matches, "No original NAV source candidates for bounded retrieval"
    assert all("context_coherence" in item and
               item.get("claim_status") == "Unknown" and
               item.get("evidence_gaps") and
               item.get("causal_answer_verified") is False
               for item in matches), "Source retrieval concealed unresolved claim gaps"

    # P1 contract: dynamically follow an actual source-resolved procedure,
    # never a business ID/procedure mapping selected by this test script.
    candidate = next(
        (item for item in matches
         if (item.get("next_tool_arguments") or {}).get(
             "analyze_nav_procedure_conditions")), None)
    assert candidate is not None, "No source-resolved procedure for CFG validation"
    cfg = query("analyze_nav_procedure_conditions",
                candidate["next_tool_arguments"]["analyze_nav_procedure_conditions"])
    structural = ((cfg.get("result") or {}).get("evidence") or {}).get("control_flow") or {}
    assert cfg.get("status") == "answered" and structural.get("nodes"), (
        "MCP failed to use original-source CFG on a retrieved procedure"
    )
    symbol_resolution = structural.get("record_symbol_resolution") or {}
    lexical = symbol_resolution.get("record_scope") or {}
    assert lexical.get("source_scope") == (
        "NAV_global_prefix_and_exact_procedure_signature"
    ), "Actual MCP condition handler did not use global/local Record scope resolution"
    assert isinstance(lexical.get("global_records_resolved"), int)
    assert lexical.get("runtime_values_verified") is False
    assert structural.get("runtime_evaluated") is False, (
        "Static CFG was incorrectly presented as runtime evidence"
    )
    # P1 must expose possible Record writes on real, dynamically discovered
    # source procedures. No object/procedure ID is embedded in this contract.
    mutation_hits = query("retrieve_nav_source_body_evidence", {
        "company": "datascrip", "query": "record MODIFY database update",
        "search_terms": ["MODIFY"], "limit": 10, "max_objects": 12,
    })
    selected_record_effect = None
    for candidate in (mutation_hits.get("matches") or [])[:6]:
        arguments = (candidate.get("next_tool_arguments") or {}).get(
            "analyze_nav_procedure_conditions")
        if not arguments:
            continue
        analyzed = query("analyze_nav_procedure_conditions", arguments)
        if analyzed.get("status") != "answered":
            continue
        original_evidence = ((analyzed.get("result") or {}).get("evidence") or {})
        flow = original_evidence.get("assignment_flow_analysis") or {}
        operations = [x for x in flow.get("events", [])
                      if x.get("kind") == "record_mutation_candidate"]
        if not operations:
            continue
        causal = original_evidence.get("static_causal_evidence") or {}
        assert causal.get("analysis") == (
            "bounded_original_source_static_causal_hypotheses"
        ), "MCP source condition-to-effect reasoning missing"
        assert causal.get("source_sha256") == original_evidence.get("source_sha256")
        assert causal.get("causal_answer_verified") is False
        assert any(chain.get("possible_effect", {}).get("kind")
                   == "record_mutation_candidate"
                   and chain.get("database_write_verified") is False
                   and chain.get("causal_runtime_verified") is False
                   for chain in causal.get("chains", [])), (
            "Source-attested Record mutation was not linked to static causal evidence"
        )
        trigger_report = original_evidence.get("record_trigger_source_lineage") or {}
        assert trigger_report.get("analysis") == (
            "bounded_original_table_trigger_source_lineage"
        ), "Actual MCP handler did not consume original Table trigger evidence"
        assert trigger_report.get("record_operations") == len(operations)
        assert trigger_report.get("trigger_effects_semantically_verified") is False
        assert all(
            isinstance(op.get("record_trigger_lineage"), dict)
            and op["record_trigger_lineage"]["trigger_code_execution_verified"] is False
            and op["record_trigger_lineage"]["database_write_verified"] is False
            and op["record_trigger_lineage"]["status"] not in {"unresolved", None}
            for op in operations
        ), "RunTrigger/OnValidate semantics absent or incorrectly claimed"
        for op in operations:
            lineage = op["record_trigger_lineage"]
            candidate_trigger = lineage.get("candidate")
            if candidate_trigger:
                assert candidate_trigger.get("source_sha256")
                assert candidate_trigger.get("source_file")
                assert candidate_trigger.get("runtime_invoked") is False
        assert flow.get("record_mutation_candidate_count", 0) >= len(operations)
        assert all(x.get("database_write_verified") is False
                   and x.get("runtime_executed") is False
                   and x.get("trigger_side_effects_verified") is False
                   for x in operations), (
            "Static NAV database operation was misrepresented as executed"
        )
        selected_record_effect = candidate["identity"]
        break
    assert selected_record_effect, (
        "No actual original-source Record mutation was recognized by MCP"
    )
    # Existing, source-backed regression probe (NOT an untouched holdout):
    # exercise the public multi-hop VAR option on an actual NAV procedure.
    recursive = query("trace_nav_recursive_call_graph", {
        "company": "datascrip", "target": "Codeunit 11.RunCheck",
        "max_depth": 2, "max_nodes": 16, "max_chars": 16000,
        "timeout_seconds": 45, "include_var_effects": True,
        "reuse_checkpoint": True,
    })
    assert recursive.get("status") == "success", (
        "Authenticated NAV recursive source VAR trace is unavailable"
    )
    bound_trace = recursive.get("result") or {}
    var_trace = bound_trace.get("source_bound_var_lineage") or {}
    assert var_trace.get("analysis") == (
        "original_nav_source_transitive_VAR_candidate_lineage"
    ), "MCP failed to expose original-source VAR graph analysis"
    assert var_trace.get("selected_edges", 0) > 0, (
        "No real NAV source CALL edges selected for VAR analysis"
    )
    assert var_trace.get("resolved_edge_count", 0) > 0, (
        "No source-verified CALL edges in optional VAR evidence"
    )
    assert var_trace.get("causal_claim_verified") is False
    assert var_trace.get("runtime_evaluated") is False
    assert all(edge.get("runtime_evaluated") is False
               and edge.get("causal_claim_verified") is False
               for edge in var_trace.get("edges", []))
    # Source-discovered indirect RUN sites (not hardcoded object IDs).
    # This is an existing integration regression, not independent answer gold.
    import re
    dispatch_hits = query("retrieve_nav_source_body_evidence", {
        "company": "datascrip",
        "query": "C/AL indirect CODEUNIT.RUN or REPORT.EXECUTE dispatch",
        "search_terms": ["CODEUNIT.RUN", "REPORT.EXECUTE"],
        "limit": 12, "max_objects": 18,
    })
    inspected_dispatch_targets = set()
    selected_dispatch = None
    for hit in (dispatch_hits.get("matches") or [])[:9]:
        identity = str(hit.get("identity", ""))
        object_name = identity.split(".", 1)[0]
        if not re.fullmatch(r"(?:Table|Codeunit|Report|Page|XMLport|Query) \d+",
                            object_name, re.I):
            continue
        if object_name in inspected_dispatch_targets:
            continue
        inspected_dispatch_targets.add(object_name)
        observed = query("trace_nav_recursive_call_graph", {
            "company": "datascrip", "target": object_name,
            "max_depth": 1, "max_nodes": 16, "max_chars": 16000,
            "timeout_seconds": 45, "include_dynamic_calls": True,
            "reuse_checkpoint": True,
        })
        if observed.get("status") != "success":
            continue
        dispatch = (observed.get("result") or {}).get(
            "source_bound_dynamic_dispatch") or {}
        if dispatch.get("candidate_count", 0) < 1:
            continue
        assert dispatch.get("analysis") == (
            "bounded_original_source_dynamic_dispatch_candidates"
        )
        assert dispatch.get("runtime_evaluated") is False
        assert dispatch.get("indirect_calls_executed_verified") is False
        assert all(
            entry.get("source_file") and entry.get("source_sha256")
            and entry.get("candidate_executed") is False
            and entry.get("target_invocation_verified") is False
            for entry in dispatch.get("candidates", [])
        ), "Indirect dynamic RUN was promoted beyond source-only status"
        record_id_origins = [
            item["runtime_record_field_origin"]
            for item in dispatch.get("candidates", [])
            if isinstance(item.get("runtime_record_field_origin"), dict)
        ]
        if not record_id_origins:
            continue
        assert all(origin.get("source_sha256")
                   and origin.get("source_file")
                   and isinstance(origin.get("field_id"), int)
                   and origin.get("runtime_value_known") is False
                   and origin.get("runtime_dispatch_verified") is False
                   for origin in record_id_origins), (
            "Dynamic RUN runtime field origin lacks independent Table evidence"
        )
        selected_dispatch = {
            "record_field_origins_attested": len(record_id_origins),
            "object": object_name,
            "source_bound_candidates": dispatch["candidate_count"],
            "unresolved_candidates": len(dispatch.get("unresolved", [])),
            "coverage_gaps": dispatch.get("coverage_gaps", []),
        }
        break
    assert selected_dispatch is not None, (
        "MCP did not expose any original-source dynamic RUN candidate"
    )
    catalog = query("search_native_candidate_catalog", {"query": "posting", "limit": 5})
    assert catalog.get("status") == "ok" and catalog.get("results"), (
        "MCP Native SQLite catalog search failed"
    )
    selected = catalog["results"][0]
    identifier = selected["candidate_id"]
    sections = query("list_native_candidate_sections", {"candidate_id": identifier})
    assert sections.get("status") == "ok" and sections.get("sections"), (
        "Native SQLite candidate file unavailable"
    )
    section = selected["section"]
    records = query("list_native_candidate_records",
                    {"candidate_id": identifier, "section": section,
                     "offset": selected["ordinal"], "limit": 1})
    assert records.get("status") == "ok" and records.get("records"), (
        "Native SQLite section records unavailable"
    )
    row = records["records"][0]
    assert row["ordinal"] == selected["ordinal"]
    evidence = query("read_native_candidate_evidence_by_ordinal",
                     {"candidate_id": identifier, "section": section,
                      "ordinal": row["ordinal"], "expected_sha256": row["evidence_sha256"],
                      "max_chars": 16000})
    assert evidence.get("status") == "ok" and evidence.get("evidence_sha256") == row["evidence_sha256"], (
        "SHA-bound Native SQLite payload could not be read through MCP"
    )
    assert evidence.get("payload_chunk") and evidence.get("source_sha"), (
        "Native SQLite evidence/provenance missing"
    )
    source = query("read_nav_object_cal_source",
                   {"company": "datascrip", "target": identifier,
                    "start_line": 1, "max_chars": 2000})
    assert source.get("status") == "success" and (source.get("result") or {}).get("source"), (
        "MCP original C/AL source reader not operational"
    )
    graph = query("find_nav_direct_callees", {"company": "datascrip", "target": identifier})
    assert graph.get("status") == "answered", (
        "MCP dependency graph tool failed"
    )
    print(json.dumps({
        "status": "RAILWAY_STAGING_BUCKET_MCP_EVIDENCE_VERIFIED",
        "semantic_index_status": scope.get("semantic_index_status"),
        "indexed_units": scope.get("indexed_units"),
        "semantic_candidates": scope.get("semantic_candidates_returned"),
        "native_catalog_mode": (catalog.get("catalog_provenance") or {}).get("storage_mode"),
        "native_evidence_sha256": evidence["evidence_sha256"],
        "native_source_sha": evidence["source_sha"],
        "graph_tool_operational": True,
        "source_sha256_verified": True,
        "business_answer_quality": "NOT_SCORED",
        "source_context_proof_gaps": True,
        "source_resolved_cfg_traversal": True,
        "source_record_global_scope_checked": True,
        "source_resolved_record_effects": True,
        "source_conditional_causal_chains": True,
        "original_table_trigger_lineage_checked": True,
        "dynamic_record_effect_target": selected_record_effect,
        "recursive_var_source_bound_edges": var_trace.get("resolved_edge_count", 0),
        "recursive_var_coverage_gaps": var_trace.get("coverage_gaps", []),
        "recursive_var_business_accuracy": "NOT_SCORED",
        "source_bound_indirect_dispatch": selected_dispatch,
        "indirect_dispatch_business_accuracy": "NOT_SCORED",
        "source_indirect_runtime_record_field_verified": True,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
