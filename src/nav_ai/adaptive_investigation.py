"""Bounded gap-driven NAV source investigation with resumable original-source evidence.

This service makes source inspections itself: initial retrieval is never treated
as a verified business answer. It exposes unfinished causal obligations instead
of inferring runtime execution from nearby source lines.
"""
from __future__ import annotations

from .investigation_contract import PROTOCOL_VERSION
from .source_evidence_brief import inspect_nav_question
from .source_explorer import explore_source_member
from .source_fact_extractor import classify_line
from .source_graph_walk import walk_original_source_graph
from .joint_procedure_discovery import discover_joint_procedures
from .causal_procedure_trace import trace_procedure_witnesses
from .causal_answer_assembler import synthesize_causal_source_answer
from .entrypoint_investigation import discover_entrypoint_paths, summarize_entrypoint_evidence
from .crossobject_source_calls import expand_typed_codeunit_calls


def investigate_nav_question(
    question: str, *, data_dir: str = "data", max_inspections: int = 3,
    offset: int = 0, expected_source_sha256: str | None = None,
) -> dict:
    """Retrieve, inspect top candidate procedures and plan the next evidence gap.

    Paging is stateless: the caller may resume using next_offset with the
    source-generation fingerprint. No business rule or object identity is fixed.
    """
    if (not isinstance(question, str) or not question.strip() or len(question) > 2000
            or type(max_inspections) is not int or not 1 <= max_inspections <= 8
            or type(offset) is not int or offset < 0 or offset > 200):
        return {"status": "invalid_request", "answer_ready": False}
    brief = inspect_nav_question(
        question, data_dir=data_dir, limit=max_inspections,
        offset=offset, expected_source_sha256=expected_source_sha256,
        evidence_per_procedure=16,
    )
    if brief.get("status") != "success":
        return {"status": brief.get("status", "unavailable"),
                "answer_ready": False,
                "source_archive_sha256": brief.get("actual_source_sha256"),
                "investigation": {"completed": False, "attempts": []}}
    inspected, attempts, gaps = [], [], set()
    graph_edges = []
    causal_witnesses = []
    joint = discover_joint_procedures(question, data_dir=data_dir, limit=24)
    entrypoints = discover_entrypoint_paths(question, data_dir=data_dir,
                                            max_objects=6, max_hops=2)
    typed_calls = expand_typed_codeunit_calls(
        question, data_dir=data_dir,
        entrypoint_paths=entrypoints.get("paths", []),
        max_targets=10,
    )
    for candidate in brief["procedures"]:
        path = candidate["path"]
        hints = candidate["source_statements"]
        # Select the earliest source witness for context, not the entire object.
        line = min((row["line"] for row in hints), default=1)
        start = max(1, line - 3)
        result = explore_source_member(
            path, data_dir=data_dir, mode="read", start_line=start,
            limit=60, expected_sha256=candidate["source_member_sha256"],
        )
        attempt = {"action": "read_original_source", "path": path,
                   "procedure": candidate["procedure"], "start_line": start,
                   "status": result.get("status")}
        attempts.append(attempt)
        if result.get("status") != "success":
            gaps.add("source_read_failed")
            continue
        statements = []
        kinds = set()
        for row in result["results"]:
            fact = classify_line(row["text"])
            if fact:
                kinds.add(fact["kind"])
                statements.append({
                    "line": row["line"], "kind": fact["kind"],
                    "statement": row["text"],
                    "citation": row["citation"],
                })
        inspected.append({
            "path": path, "procedure": candidate["procedure"],
            "source_member_sha256": result["source_member_sha256"],
            "inspected_range": [start, min(start + 59, result["total_lines"])],
            "witnesses": statements[:28],
            "witness_kinds": sorted(kinds),
            "source_more": result["total_lines"] > start + 59,
            "runtime_verified": False,
        })
        if "branch" in kinds or "error" in kinds or "validation" in kinds:
            gaps.add("control_flow_feasibility_unverified")
        if "error" in kinds or "validation" in kinds:
            gaps.add("assignment_and_caller_lineage_unverified")
    # Generic evidence-gap recovery: a procedure may match the *joint* business
    # concepts across several lines while none of its lines ranks in top-k.
    # Open and inspect its original source, including local callers and
    # assignment→ERROR witnesses, rather than paging only fragment retrieval.
    # A short read-only source excerpt is NOT a completed causal trace. Do
    # not suppress full CFG/assignment inspection just because the procedure
    # appeared in the initial retrieval page.
    visited = set()
    for candidate in joint.get("procedures", [])[:max(20, max_inspections * 3)]:
        key = (candidate["path"], candidate["procedure"].casefold())
        if key in visited:
            continue
        witness = trace_procedure_witnesses(
            question, path=candidate["path"],
            declaration_line=candidate["declaration_line"],
            data_dir=data_dir,
            expected_archive_sha256=brief["source_archive_sha256"],
        )
        attempts.append({"action": "inspect_joint_concept_procedure",
                         "path": candidate["path"],
                         "procedure": candidate["procedure"],
                         "status": witness.get("status")})
        if witness.get("status") != "success":
            continue
        visited.add(key)
        causal_witnesses.append({
            **witness, "discovery_score": candidate["discovery_score"],
            "matched_concepts": candidate["matched_concepts"],
        })
        if witness.get("causal_chains"):
            gaps.add("causal_chain_requires_cfg_feasibility")
    # Promote actual entrypoint-reachable procedures into causal inspection.
    # A procedure omitted by the lexical index can be reached from OnRun by a
    # resolved original-source CALL edge. This is generic graph evidence, not
    # a name/ID override for a prior failed question.
    strongest = max((obj.get("matched_distinctive_concepts", 0)
                     for obj in entrypoints.get("paths", [])), default=0)
    for obj in entrypoints.get("paths", [])[:4]:
        if obj.get("matched_distinctive_concepts", 0) < max(1, strongest):
            continue
        for node in obj.get("investigated", [])[:12]:
            if node.get("kind") != "procedure" or not node.get("caller_edge"):
                continue
            key = (obj["path"], node["symbol"].casefold())
            if key in visited:
                continue
            witness = trace_procedure_witnesses(
                question, path=obj["path"],
                declaration_line=node["start_line"],
                data_dir=data_dir,
                expected_archive_sha256=brief["source_archive_sha256"],
            )
            attempts.append({
                "action": "inspect_entrypoint_reachable_procedure",
                "path": obj["path"], "procedure": node["symbol"],
                "status": witness.get("status"),
                "origin": node["caller_edge"]["citation"],
            })
            if witness.get("status") != "success":
                continue
            visited.add(key)
            witness["source_reachable_from_entrypoint"] = True
            witness["entrypoint_call_edge"] = node["caller_edge"]
            witness["discovery_score"] = obj["matched_distinctive_concepts"] * 9
            causal_witnesses.append(witness)
            if witness.get("causal_chains"):
                gaps.add("entrypoint_causal_path_requires_cfg_feasibility")
    # Evidence-driven priority: investigate high-coverage procedures with
    # potential causal effects rather than always the first lexical hit.
    causal_witnesses.sort(key=lambda p: (
        -int(bool(p.get("source_reachable_from_entrypoint"))),
        -int(bool(p["causal_chains"])),
        -max((c["question_alignment"]["coverage"]
              for c in p["causal_chains"]), default=0),
        -p["discovery_score"],
    ))
    source_explanation = synthesize_causal_source_answer(question, causal_witnesses)
    entrypoint_outline = summarize_entrypoint_evidence(entrypoints)
    if entrypoint_outline.get("source_verified"):
        if (not source_explanation.get("source_verified") or
                source_explanation.get("selected_source_path") !=
                entrypoint_outline.get("selected_source_path")):
            # A structurally grounded document entrypoint is stronger for
            # process identification than an unrelated lexical error symptom.
            # We do not assert full causal correctness if the correct entrypoint
            # has not yet yielded a complete conditional chain.
            source_explanation = entrypoint_outline
        else:
            combined = (entrypoint_outline["business_summary"] + "\\n" +
                        source_explanation.get("business_summary", ""))
            source_explanation["business_summary"] = combined
            source_explanation["text"] = (
                entrypoint_outline["text"] + "\\n\\n" +
                source_explanation["text"]
            )
            source_explanation["citations"] = list(dict.fromkeys(
                entrypoint_outline["citations"] +
                source_explanation.get("citations", [])
            ))
    typed_proofs = []
    for call in (typed_calls.get("targets") or [])[:4]:
        relevant = [
            o for o in call.get("observations", [])
            if o["match_count"] > 0
        ][:8]
        if not relevant:
            continue
        typed_proofs.append(
            "Interprocedural typed CALL " + call["call_citation"] +
            " -> " + call["target_citation"] +
            " (" + call["target_procedure"] + ")\n" +
            "\n".join(
                ("Kondisi/validasi source: " + row["text"] +
                 " (" + row["citation"] + ")")
                for row in relevant
            )
        )
    if typed_proofs:
        combined = "\n".join(typed_proofs)
        if source_explanation.get("source_verified"):
            source_explanation["business_summary"] = (
                combined + "\n" + source_explanation.get("business_summary", "")
            )
            source_explanation["text"] = (
                combined + "\n\n" + source_explanation.get("text", "")
            )
        else:
            source_explanation = {
                "status": "typed_interprocedural_source_evidence",
                "text": combined,
                "business_summary": combined,
                "source_verified": True,
                "complete_answer_ready": False,
                "complete_cfg_verified": False,
                "runtime_verified": False,
            }
    if entrypoints.get("status") == "success":
        attempts.append({"action": "inspect_original_entrypoint_and_local_calls",
                         "status": "success",
                         "objects": len(entrypoints.get("paths", []))})
        gaps.add("entrypoint_static_edges_not_runtime_proof")
    # An additional evidence-dependent investigation step, never a substitute
    # for feasible CFG or proven runtime execution. One bounded graph expansion
    # per page prevents whole-archive scans and repeated irrelevant traversals.
    if inspected or entrypoints.get("paths"):
        seed = ((entrypoints["paths"][0]["path"])
                if entrypoints.get("paths") else
                (causal_witnesses[0]["path"] if causal_witnesses
                 else inspected[0]["path"]))
        graph = walk_original_source_graph(
            [seed], data_dir=data_dir,
            source_archive_sha256=brief["source_archive_sha256"],
            max_depth=1, max_objects=6, max_edges=32,
            ranking_query=question,
        )
        attempts.append({"action": "expand_original_source_graph",
                         "path": seed, "status": graph.get("status"),
                         "verified_causal_path": False})
        graph_edges = [{
            key: edge.get(key) for key in (
                "source_path", "source_line", "caller_procedure",
                "target_path", "target_object", "method", "citation",
                "target_method_citation",
            ) if edge.get(key) is not None
        } for edge in graph.get("edges", [])[:32]]
        if graph_edges:
            gaps.add("graph_edges_not_cfg_path_proof")
        if graph.get("truncated"):
            gaps.add("graph_frontier_truncated")
    if not inspected:
        gaps.add("no_verified_procedure_context")
    # There is no validated global CFG/causal proof in this projection.
    gaps.add("claim_semantics_unverified")
    continuation = {
        "source_archive_sha256": brief.get("source_archive_sha256"),
        "next_offset": brief.get("next_offset"),
        "available": brief.get("next_offset") is not None,
    }
    followups = []
    if continuation["available"]:
        followups.append({
            "action": "investigate_nav_question",
            "args": {"question": question, "offset": continuation["next_offset"],
                     "max_inspections": max_inspections,
                     "expected_source_sha256": brief["source_archive_sha256"]},
            "reason": "uninspected_ranked_procedures",
        })
    for item in (causal_witnesses[:2] if causal_witnesses else inspected[:2]):
        followups.append({
            "action": "navigate_nav_dependencies",
            "args": {"path": item["path"], "ranking_query": question,
                     "max_depth": 1, "max_objects": 12, "max_edges": 60},
            "reason": "missing_caller_callee_proof",
        })
    return {
        "status": ("partial_source_evidence" if inspected or
                   source_explanation.get("source_verified") else "insufficient_evidence"),
        "contract_version": PROTOCOL_VERSION,
        "question": question,
        "answer": source_explanation,
        "answer_ready": False,
        "complete_answer_ready": False,
        "source_archive_sha256": brief["source_archive_sha256"],
        "investigation": {
            "completed": False, "attempts": attempts,
            "inspected_procedures": inspected,
            "entrypoint_discovery": entrypoints,
            "typed_interprocedural_evidence": typed_calls,
            "joint_discovery": {
                "status": joint.get("status"),
                "searched_concepts": joint.get("searched_concepts", []),
                "procedure_candidates": joint.get("procedures", []),
            },
            "causal_source_witnesses": causal_witnesses[:8],
            "structural_graph_candidates": graph_edges,
            "verified_source_reads": len(inspected) + len(entrypoints.get("paths", [])),
            "remaining_evidence_gaps": sorted(gaps),
            "next_actions": followups,
            "continuation": continuation,
            "stop_reason": ("bounded_inspection_page" if continuation["available"]
                            else "needs_causal_verification"),
        },
        "claim_policy": "static source observations only; no causal runtime or business conclusion inferred",
        "model_independent": True,
        "runtime_verified": False,
    }
