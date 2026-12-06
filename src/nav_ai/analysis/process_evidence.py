"""Evidence-qualified reconstruction of NAV process paths from static and snapshot data."""
from __future__ import annotations

from copy import deepcopy
from typing import Any

from .branch_effects import summarize_branch_effects
from .snapshot_evaluator import evaluate_control_flow_snapshot


def reconstruct_process_evidence(
    trace: dict[str, Any],
    *,
    snapshots_by_procedure: dict[str, dict[str, Any]] | None = None,
    tables: dict[int, dict[str, Any]] | None = None,
    entrypoint_evidence: dict[str, Any] | None = None,
    sql_chain: dict[str, Any] | None = None,
    snapshot_record_bindings: dict[str, list[str]] | None = None,
) -> dict[str, Any]:
    """Build an evidence ledger; never convert static reachability into runtime claims.

    Snapshots are explicitly keyed by exact procedure node to avoid accidentally
    sharing same-named Record variables across unrelated procedures.
    """
    snapshots_by_procedure = dict(snapshots_by_procedure or {})
    snapshot_record_bindings = snapshot_record_bindings or {}
    tables = tables or {}
    procedures = deepcopy(trace.get("procedures", []))
    ledger: list[dict[str, Any]] = []

    def collect_effects(value: Any, certainty: str = "procedure_reachable_not_runtime_proven") -> list[dict[str, Any]]:
        effects: list[dict[str, Any]] = []
        if isinstance(value, list):
            for child in value:
                effects.extend(collect_effects(child, certainty))
        elif isinstance(value, dict):
            kind = value.get("type")
            if kind == "statement":
                effects.extend(summarize_branch_effects(value, certainty))
            elif kind == "block":
                effects.extend(collect_effects(value.get("children", []), certainty))
            elif kind == "if":
                result = value.get("snapshot_evaluation", {}).get("result")
                if result is True:
                    effects.extend(collect_effects(value.get("true_branch"), "selected_by_snapshot"))
                elif result is False:
                    effects.extend(collect_effects(value.get("false_branch"), "selected_by_snapshot"))
                else:
                    effects.extend(collect_effects(value.get("true_branch"), "possible_true_branch"))
                    effects.extend(collect_effects(value.get("false_branch"), "possible_false_branch"))
            elif kind == "case":
                for arm in value.get("arms", []):
                    effects.extend(collect_effects(arm.get("body"), "nested_case_not_evaluated"))
                effects.extend(collect_effects(value.get("default"), "nested_case_not_evaluated"))
        return effects
    condition_counts = {"then": 0, "else": 0, "unknown": 0}
    effect_counts: dict[str, int] = {}
    unresolved_procedures: list[str] = []

    for procedure in procedures:
        node = str(procedure.get("node", ""))
        analysis = procedure.get("condition_analysis", {})
        source = procedure.get("source", {})
        item: dict[str, Any] = {
            "procedure": node,
            "depth": procedure.get("depth"),
            "call_path": deepcopy(procedure.get("call_path", [])),
            "source_status": source.get("status"),
            "source_path": source.get("source_path"),
            "condition_analysis_status": analysis.get("status", "not_requested"),
            "runtime_executed": False,
        }
        if analysis.get("status") != "analyzed":
            unresolved_procedures.append(node)
            item.update({"status": "source_or_condition_analysis_unavailable", "conditions": [], "effects": []})
            ledger.append(item)
            continue

        snapshot = snapshots_by_procedure.get(node)
        snapshot_binding_names = snapshot_record_bindings.get(node, [])
        if snapshot is None and sql_chain is not None and snapshot_binding_names:
            chain_snapshots = sql_chain.get("snapshots", {})
            missing_bound_records = [
                name for name in snapshot_binding_names
                if name not in chain_snapshots or not isinstance(chain_snapshots.get(name), dict)
            ]
            if not missing_bound_records:
                snapshot = {
                    name: deepcopy(chain_snapshots[name])
                    for name in snapshot_binding_names
                }
        nodes = analysis.get("nodes", [])
        if snapshot is not None:
            resolution = analysis.get("semantic_resolution", {})
            variables = resolution.get("record_variables", {})
            default_table_id = resolution.get("default_source_table_id")
            evaluate_control_flow_snapshot(
                nodes, snapshot, variables, tables, default_table_id
            )

        conditions: list[dict[str, Any]] = []
        def walk(value: Any) -> None:
            if isinstance(value, list):
                for child in value:
                    walk(child)
            elif isinstance(value, dict):
                kind = value.get("type")
                if kind == "if":
                    evaluation = value.get("snapshot_evaluation", {})
                    selected = evaluation.get("selected_branch", "UNKNOWN")
                    conditions.append({
                        "expression": value.get("condition"),
                        "line": value.get("condition_span", {}).get("line_start", value.get("line_start")),
                        "selected_branch": selected,
                        "result": evaluation.get("result"),
                        "explanation": deepcopy(evaluation.get("explanation", [])),
                        "runtime_executed": False,
                    })
                    condition_counts[{"THEN": "then", "ELSE": "else"}.get(selected, "unknown")] += 1
                for child in value.values():
                    if isinstance(child, (dict, list)):
                        walk(child)
        walk(nodes)

        effects = collect_effects(nodes)
        for effect in effects:
            action = effect["action"]
            effect_counts[action] = effect_counts.get(action, 0) + 1
        item.update({
            "status": "snapshot_evaluated" if snapshot is not None else "static_only",
            "snapshot_supplied": snapshot is not None,
            "snapshot_record_bindings": list(snapshot_binding_names),
            "conditions": conditions,
            "effects": effects,
            "table_usage": deepcopy(procedure.get("table_usage", [])),
            "runtime_executed": False,
        })
        ledger.append(item)

    edge_evidence = []
    for edge in trace.get("call_edges", []):
        edge_evidence.append({
            "source": edge.get("src"),
            "target": edge.get("dst"),
            "evidence": "dependency_graph_CALL_edge",
            "source_depth": edge.get("src_depth"),
            "target_depth": edge.get("dst_depth"),
            "tree_edge": edge.get("tree_edge"),
            "runtime_invoked": False,
            "execution_order_proven": False,
        })

    return {
        "analysis": "nav_process_evidence_reconstruction",
        "start": trace.get("start"),
        "scope": {
            "procedure_count": len(procedures),
            "call_edge_count": len(edge_evidence),
            "snapshot_procedure_count": sum(
                item.get("snapshot_supplied", False) for item in ledger
            ),
            "entrypoint_evidence_supplied": entrypoint_evidence is not None,
            "sql_chain_supplied": sql_chain is not None,
            "truncated": bool(trace.get("truncated", False)),
        },
        "entrypoint_evidence": deepcopy(entrypoint_evidence),
        "sql_chain_summary": ({
            "query_count": sql_chain.get("query_count"),
            "hop_count": sql_chain.get("hop_count"),
            "failure_count": len(sql_chain.get("failures", [])),
            "unresolved_count": len(sql_chain.get("unresolved", [])),
            "truncated": sql_chain.get("truncated", False),
            "runtime_evaluated": False,
        } if sql_chain is not None else None),
        "procedure_ledger": ledger,
        "call_edge_evidence": edge_evidence,
        "summary": {
            "conditions": condition_counts,
            "source_effects": dict(sorted(effect_counts.items())),
            "unresolved_procedures": unresolved_procedures,
            "unresolved_call_targets": deepcopy(trace.get("unresolved_call_targets", [])),
            "traversal_truncated": bool(trace.get("truncated", False)),
        },
        "evidence_semantics": {
            "static_source": "procedure bodies, condition expressions, source effects and dependency graph CALL edges",
            "snapshot": "only caller-supplied SQL or record snapshots; selected branches mean condition outcome for those supplied values",
            "runtime": "not established; no event invocation, execution ordering, commit or business outcome is inferred",
            "source_order": "source line positions are references, not proof of runtime temporal order",
            "unknown": "missing, ambiguous or unsupported values remain UNKNOWN and both branch possibilities are retained",
        },
        "runtime_evaluated": False,
    }
