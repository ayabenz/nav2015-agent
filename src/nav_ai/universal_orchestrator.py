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
    related = source.get("related_source_evidence") or {}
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
            "citations": sorted(cited)[:120],
            "verified_evidence_count": len(verified),
        },
        "source_graph": {
            "discovery": "typed_static_graph_candidates",
            "edges": edges[:max(20, max_steps * 10)],
            "related_source_evidence": related,
            "edges_prove_runtime_execution": False,
            "interprocedural_path_verified": False,
        },
        "source_rules": relevant[:max_steps * 2],
        "answer": {
            "text": (source.get("grounded_answer_draft") or {}).get("intro", ""),
            "claims": grounded_claims,
            "claim_count": len(grounded_claims),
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
        "trace_executed": False,
        "runtime_verified": False,
        "evidence_completeness": "partial" if verified else "unresolved",
        "quality": {
            "semantic_answer_accuracy": "not_measured",
            "complete_process_coverage": False,
            "question_specific_answer_mapping": False,
        },
        "source_retrieval_diagnostics": source.get("quality"),
    }
