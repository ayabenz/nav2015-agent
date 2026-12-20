"""Source-first universal NAV question orchestration.

Always start from the original source generation and symbol-derived CALL
candidates. BPR reports are not input to this pipeline. No object IDs,
questions, business rules or answer strings are hardcoded.
"""
from __future__ import annotations

from .universal_retrieval import retrieve_universal_evidence


def orchestrate_unseen_question(query: str, *, data_dir: str = "data",
                                results_dir: str = "reports/datascrip/business_process",
                                max_steps: int = 8,
                                max_source_reads: int = 2) -> dict:
    """Bounded NAV evidence discovery, typed graph hints, and partial answer draft.

    Returned graph edges are structural candidates, never proof of feasible
    runtime paths; CFG/data-flow verification gates remain separately open.
    """
    source = retrieve_universal_evidence(
        query, data_dir=data_dir, results_dir=results_dir,
        limit=min(24, max(8, max_steps * 2)),
        max_hops=2, max_candidates=min(500, max(160, max_steps * 30)),
        include_bpr=False,
    )
    verified = [item for item in source.get("evidence", [])
                if item.get("verified") is True]
    navigation = source.get("cross_object_navigation") or {}
    edges = navigation.get("edges") or []
    # Actual bounded traversal of object references from original NAV source.
    # Never equate static graph traversal with runtime execution or feasible CFG.
    from .source_graph_walk import walk_original_source_graph
    graph = walk_original_source_graph(
        [item["path"] for item in verified],
        data_dir=data_dir, source_archive_sha256=source.get("source_sha256"),
        max_depth=2, max_objects=max(4, min(24, max_steps * 2)),
        max_edges=max(30, min(250, max_steps * 20)),
        ranking_query=query,
    ) if verified else {"status": "no_verified_seed", "edges": [], "visited_objects": []}
    related = source.get("related_source_evidence") or {}
    from .semantic_concepts import matched_concepts
    source_rule_candidates = []
    for rule in graph.get("local_guarded_effects", []):
        condition = " ".join(c["condition"] for c in rule["condition_chain"])
        alignment = matched_concepts(
            query, (rule.get("caller_procedure") or "") + " " +
            condition + " " + rule["statement"],
        )
        if not alignment["grounded"]:
            continue
        source_rule_candidates.append({
            **rule,
            "question_alignment": alignment,
            "conditional_not_executed": True,
        })
    source_rule_candidates.sort(
        key=lambda item: (-item["question_alignment"]["coverage"],
                          item["source_path"], item["source_line"])
    )
    claims = (source.get("grounded_answer_draft") or {}).get("claims") or []
    relevant = (source.get("evidence_relevance") or {}).get("rules") or []
    cited = {
        f'datascrip.zip!/{item["path"]}:{span["line"]}'
        for item in verified for span in item.get("context", [])
    }
    allowed = {citation for rule in relevant for citation in rule.get("citations", [])}
    grounded_claims = [
        claim for claim in claims if claim.get("citations")
        and all(ref in cited and ref in allowed for ref in claim["citations"])
    ][:max_steps]
    # Citations supporting emitted claims must survive the bounded source
    # index projection even when an object has thousands of context lines.
    from .graph_answer_synthesis import synthesize_graph_observations
    intent = (source.get("question_reasoning") or {}).get("plan") or {}
    graph_synthesis = synthesize_graph_observations(
        query,
        question_type=intent.get("question_type", "explanation"),
        guarded_effects=source_rule_candidates[:max_steps * 3],
        transitive_var_paths=(
            (graph.get("VAR_transitive_lineage") or {}).get("transitive_paths", [])
        )[:min(max_steps * 2, 16)],
        max_observations=min(5, max_steps),
    )
    claim_refs = list(dict.fromkeys(
        citation for claim in grounded_claims
        for citation in claim.get("citations", [])
    ))
    # A graph observation is only publishable when its entire source-citation
    # chain fits the same bounded citation projection as ordinary claims.
    # Reserve room for accepted claims first; never emit dangling references.
    citation_budget = 120
    visible_refs = list(dict.fromkeys(claim_refs))[:citation_budget]
    visible_ref_set = set(visible_refs)
    supported_observations = []
    for observation in graph_synthesis["observations"]:
        refs = observation.get("citations") or []
        if not refs or any(not isinstance(ref, str) or not ref.startswith(
            "datascrip.zip!/"
        ) for ref in refs):
            continue
        missing = [ref for ref in dict.fromkeys(refs) if ref not in visible_ref_set]
        if len(visible_refs) + len(missing) > citation_budget:
            continue
        visible_refs.extend(missing)
        visible_ref_set.update(missing)
        supported_observations.append(observation)
    graph_synthesis["observations"] = supported_observations
    graph_synthesis["text"] = "\\n".join(
        item["text"] for item in supported_observations
    )
    visible_refs.extend(
        citation for citation in sorted(cited)
        if citation not in visible_ref_set
    )
    visible_refs = visible_refs[:citation_budget]
    status = ("partial_source_evidence" if verified else
              source.get("status", "unresolved"))
    return {
        "status": status, "query": query,
        "source_first": True, "bpr_dependency": False,
        "reasoning_pipeline": (
            "question_intent", "original_source_retrieval", "symbol_navigation",
            "related_source_expansion", "static_facts", "claim_grounding"
        ),
        "question_intent": (source.get("question_reasoning") or {}).get("plan"),
        "original_source": {
            "source_sha256": source.get("source_sha256"),
            "citations": visible_refs,
            "verified_evidence_count": len(verified),
        },
        "source_graph": {
            "discovery": "typed_static_graph_candidates",
            "edges": graph.get("edges") or edges[:max(20, max_steps * 10)],
            "traversal_status": graph.get("status"),
            "visited_objects": graph.get("visited_objects", []),
            "source_generation_sha256": graph.get("source_archive_sha256"),
            "traversal_truncated": graph.get("truncated"),
            "verified_target_procedure_declarations": graph.get("typed_target_method_proven", 0),
            "static_VAR_bindings": graph.get("VAR_bindings_observed", 0),
            "possible_VAR_writes": graph.get("VAR_possible_write_witnesses", 0),
            "possible_transitive_VAR_paths": graph.get("VAR_transitive_possible_path_count", 0),
            "transitive_VAR_source_lineage": (
                (graph.get("VAR_transitive_lineage") or {}).get("transitive_paths", [])
            )[:min(max_steps * 2, 16)],
            "transitive_VAR_runtime_verified": False,
            "local_guarded_effect_count": graph.get("local_guarded_effect_count", 0),
            "local_guarded_effects": source_rule_candidates[:max_steps * 3],
            "related_source_evidence": related,
            "edges_prove_runtime_execution": False,
            "interprocedural_path_verified": False,
        },
        "source_rules": relevant[:max_steps * 2],
        "graph_condition_candidates": source_rule_candidates[:max_steps * 3],
        "answer": {
            "text": (
                (source.get("grounded_answer_draft") or {}).get("intro", "")
                + ("\n" + graph_synthesis["text"] if graph_synthesis["text"] else "")
            ).strip(),
            "graph_source_observations": graph_synthesis["observations"],
            "graph_observation_count": len(graph_synthesis["observations"]),
            "graph_observations_semantically_verified": False,
            "claims": grounded_claims,
            "claim_count": len(grounded_claims),
            "conditional_source_candidates": len(source_rule_candidates),
            "complete_causal_path_verified": False,
            "citation_verification": "original_source_span_verified",
            "semantically_complete": False,
            "runtime_verified": False,
        },
        "answer_ready": False, "complete_answer_ready": False,
        "answer_gate": {
            "ready": False,
            "status": "partial_static_source" if verified else "insufficient_evidence",
            "claims_semantically_verified": 0,
            "complete_answer_ready": False,
            "runtime_verified": False,
            "unresolved_reasons": [
                "cfg_branch_feasibility_not_verified",
                "transitive_var_and_field_lineage_not_verified",
                "complete_semantic_answer_not_independently_verified",
            ],
        },
        "trace_executed": bool(graph.get("visited_objects")),
        "runtime_verified": False,
        "evidence_completeness": "partial" if verified else "unresolved",
        "quality": {
            "semantic_answer_accuracy": "not_measured",
            "complete_process_coverage": False,
            "question_specific_answer_mapping": False,
        },
        "source_retrieval_diagnostics": source.get("quality"),
    }
