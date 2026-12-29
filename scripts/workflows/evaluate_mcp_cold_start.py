"""Cold-start cross-model capability evaluator (not a NAV question->tool router).

Input is externally captured JSONL from independent AI sessions. No NAV
question, object ID, business answer or expected golden answer is embedded
in this module. Tool-family labels are evaluation taxonomy only and never
exposed as a runtime tool-selection policy.

Example input record:
{"case_id":"external-case","model":"model-a","split":"holdout",
 "expected_evidence_kinds":["source_statements"],
 "tool_calls":[{"name":"read_nav_procedure_cal_source","status":"success",
                "event_id":"unique-tool-event"}],
 "semantic_score":0.9,"unsupported_claims":0,"answer_complete":true,
 "generation":"matching-generation-hash"}

The independent evaluator must supply semantic_score and gold labels BEFORE
the model sees the case. Existing development probes cannot be relabeled as
untouched holdouts.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
from pathlib import Path

CAPABILITY_TOOLS = {
    "dataset_orientation": {"describe_datascrip_source_inventory"},
    "evidence_sufficiency": {"assess_nav_evidence_sufficiency"},
    "semantic_claims": {"analyze_nav_semantic_claims"},
    "original_source_body_retrieval": {"retrieve_nav_source_body_evidence"},
    "identity_discovery": {"search_nav_source_symbols", "search_nav_object_source_previews",
                           "discover_nav_entrypoint_candidates", "search_native_candidate_catalog"},
    "indexed_metadata": {"lookup_nav_object_metadata", "lookup_nav_procedure_metadata",
                         "inspect_nav_object_structure"},
    "source_statements": {"read_nav_object_cal_source", "read_nav_procedure_cal_source",
                          "search_nav_object_source_previews", "inspect_nav_object_structure"},
    "call_relations": {"find_nav_direct_callers", "find_nav_direct_callees", "trace_nav_bounded_call_paths",
                       "trace_nav_recursive_call_graph", "analyze_nav_entrypoint_call_graph",
                       "trace_nav_transitive_callers"},
    "branch_conditions": {"analyze_nav_procedure_conditions", "read_nav_procedure_cal_source",
                          "trace_nav_recursive_call_graph"},
    "table_usage": {"find_nav_table_references", "analyze_nav_entrypoint_call_graph"},
    "impact_analysis": {"trace_nav_transitive_callers", "find_nav_direct_callers"},
    "reconstruction": {"search_reconstruction_sections",
                       "search_business_knowledge", "retrieve_business_evidence",
                       "orchestrate_business_process",
                       "list_reconstruction_artifacts",
                       "get_reconstruction_artifact", "get_analysis_coverage",
                       "get_business_process_reconstruction"},
    "specialist_agents": {"list_nav_specialist_capabilities", "delegate_nav_source_analysis",
                          "delegate_nav_issue_diagnosis"},
    "candidate_registry": {"list_candidate_analysis_reports", "read_candidate_analysis_report"},
    "candidate_knowledge": {"search_indexed_candidate_evidence",
                            "list_indexed_candidate_sections",
                            "read_indexed_candidate_evidence_by_digest",
                            "list_indexed_candidate_records"},
    "native_candidate_evidence": {"search_native_candidate_catalog",
                                  "list_native_candidate_sections",
                                  "list_native_candidate_records",
                                  "read_native_candidate_evidence_by_ordinal"},
    "traversal_checkpoint": {"inspect_nav_call_graph_checkpoint", "trace_nav_recursive_call_graph"},
}
ALL_TOOLS = set().union(*CAPABILITY_TOOLS.values())

# Internal backend BPR retrieval remains implemented but is intentionally
# unavailable to fresh AI clients. Count attempted hidden calls as unavailable.
HIDDEN_TOOLS = {
    "search_reconstruction_sections", "search_business_knowledge",
    "retrieve_business_evidence", "list_reconstruction_artifacts",
    "get_reconstruction_artifact", "get_analysis_coverage",
    "get_business_process_reconstruction",
    "orchestrate_business_process",
    "list_nav_specialist_capabilities", "delegate_nav_source_analysis",
    "delegate_nav_issue_diagnosis", "trace_nav_bounded_call_paths",
    "inspect_nav_call_graph_checkpoint",
    "search_indexed_candidate_evidence", "list_indexed_candidate_sections",
    "read_indexed_candidate_evidence_by_digest", "list_indexed_candidate_records",
}
VISIBLE_TOOLS = ALL_TOOLS - HIDDEN_TOOLS


def evaluate(records: list[dict]) -> dict:
    """Score *observed* tool use versus independent capability objectives."""
    if not records:
        raise ValueError("at least one completed external model session required")
    by_group = defaultdict(list)
    for record in records:
        for required in ("case_id", "model", "split", "expected_evidence_kinds",
                         "tool_calls", "semantic_score", "unsupported_claims",
                         "answer_complete", "generation"):
            if required not in record:
                raise ValueError("missing externally supplied field: " + required)
        if record["split"] not in ("development", "regression", "holdout"):
            raise ValueError("unknown evaluation split")
        expected = set(record["expected_evidence_kinds"])
        if not expected or not expected.issubset(CAPABILITY_TOOLS):
            raise ValueError("unknown or missing independent evidence requirement")
        calls = record["tool_calls"]
        if not isinstance(calls, list):
            raise ValueError("tool_calls must be a list")
        names = [call.get("name") for call in calls]
        unknown = [name for name in names if name not in VISIBLE_TOOLS]
        observed = {kind for kind, choices in CAPABILITY_TOOLS.items()
                    if any(call.get("name") in choices and call.get("name") in VISIBLE_TOOLS
                           and call.get("status") == "success"
                           for call in calls)}
        matched = expected & observed
        score = record["semantic_score"]
        if type(score) not in (int, float) or not 0 <= score <= 1:
            raise ValueError("semantic_score must be independently assigned between 0 and 1")
        if type(record["unsupported_claims"]) is not int or record["unsupported_claims"] < 0:
            raise ValueError("unsupported_claims must be nonnegative integer")
        if type(record["answer_complete"]) is not bool:
            raise ValueError("answer_complete must be boolean")
        if not isinstance(record["generation"], str) or not record["generation"]:
            raise ValueError("source generation is mandatory for comparable sessions")
        by_group[(record["model"], record["split"])].append({
            "case_id": record["case_id"],
            "tool_family_coverage": len(matched) / len(expected),
            "missing_tool_families": sorted(expected - observed),
            "unknown_tool_names": unknown,
            "failed_tool_calls": sum(c.get("status") != "success" for c in calls),
            "semantic_score": score,
            "unsupported_claims": record["unsupported_claims"],
            "answer_complete": record["answer_complete"],
            "generation": record["generation"],
        })
    # Cross-model comparison is meaningful only with the same external cases,
    # source generation and independently fixed evidence objectives.
    cross_comparison = {}
    for record in records:
        key = record["split"]
        cross_comparison.setdefault(key, {}).setdefault(record["model"], {})[
            record["case_id"]] = (record["generation"], tuple(sorted(
                record["expected_evidence_kinds"])))
    comparison_ready = {}
    for split, model_cases in cross_comparison.items():
        fingerprints = [set(cases.items()) for cases in model_cases.values()]
        comparison_ready[split] = (
            len(model_cases) > 1 and all(cases == fingerprints[0]
                                         for cases in fingerprints[1:]))
    summary = []
    for (model, split), results in sorted(by_group.items()):
        generations = {r["generation"] for r in results}
        summary.append({
            "model": model,
            "split": split,
            "cases": len(results),
            "tool_family_coverage": round(sum(r["tool_family_coverage"] for r in results) / len(results), 4),
            "independent_semantic_accuracy": round(sum(r["semantic_score"] for r in results) / len(results), 4),
            "complete_answer_rate": round(sum(r["answer_complete"] for r in results) / len(results), 4),
            "unsupported_claims": sum(r["unsupported_claims"] for r in results),
            "unknown_tool_calls": sum(len(r["unknown_tool_names"]) for r in results),
            "failed_tool_calls": sum(r["failed_tool_calls"] for r in results),
            "generations": sorted(generations),
            "comparable_with_single_generation": len(generations) == 1,
            "cases_detail": results,
        })
    return {"evaluation_kind": "external_model_tool_use_not_mcp_answer_generation",
            "semantic_gold_source": "supplied_independently_not_generated_by_mcp",
            "tool_family_coverage_is_not_evidence_recall": True,
            "groups": summary,
            "cross_model_same_cases_generation_and_objectives": comparison_ready}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path, help="Externally captured fresh-session model trials")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    records = [json.loads(line) for line in args.jsonl.read_text(encoding="utf-8").splitlines()
               if line.strip()]
    result = json.dumps(evaluate(records), ensure_ascii=False, indent=2)
    if args.out:
        args.out.write_text(result + "\n", encoding="utf-8")
    else:
        print(result)


if __name__ == "__main__":
    main()
