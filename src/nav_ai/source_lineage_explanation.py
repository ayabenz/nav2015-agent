"""Optional source-backed explanation evidence for NAV procedure investigations.

Composes existing CFG, assignment flow, CALL binding and static causal evidence.
The AI owns question interpretation, tool sequence, completeness and synthesis.
All origins, calls and effects are static possibilities, never runtime facts.
"""
from __future__ import annotations

from pathlib import Path
import re
from typing import Any

from .object_resolver import canonical_nav_identity
from .source_audit import _resolve_object
from .analysis.control_flow import analyze_control_flow
from .analysis.assignment_flow import analyze_assignment_flow
from .analysis.static_causal_evidence import summarize_static_causal_evidence
from .analysis.interprocedural import (
    _calls, _record_types, analyze_direct_call_bindings,
    _annotate_callsite_cfg_guards,
)

_DECL = re.compile(r"^[A-Za-z_][A-Za-z_0-9@]*(?:\s*\.\s*(?:\w+|\"[^\"]+\"))?$")
_LIMIT = 12


def _origin_category(expression: str, parameters: list[dict]) -> str:
    """Conservative, domain-neutral syntactic source category."""
    expr = expression.strip()
    if (re.fullmatch(r"'(?:''|[^'])*'", expr) or
        re.fullmatch(r"-?\d+(?:\.\d+)?", expr) or
        expr.upper() in {"TRUE", "FALSE"}):
        return "literal"
    if re.fullmatch(r'(?i)[A-Za-z_]\w*\s*\.\s*(?:"[^"]+"|[A-Za-z_]\w*)', expr):
        return "record_field_or_qualified_symbol"
    if re.fullmatch(r'[A-Za-z_]\w*', expr):
        if any(expr.casefold() == str(p.get("name", "")).casefold()
               for p in parameters):
            return "formal_parameter"
        return "unresolved_local_or_global_symbol"
    return "symbolic_expression_or_call"


def explain_nav_procedure_lineage(
    company: str, target: str, data_dir: str | Path = "data", *,
    focus_symbol: str | None = None, caller_target: str | None = None,
    max_calls: int = 6,
) -> dict[str, Any]:
    """Explain bounded original-source relations, with explicit proof boundaries.

    A CALL candidate requires source identity and argument binding to be
    promoted to a source-bound static call. Missing sources are preserved as
    gaps, never silently resolved using names or invented targets.
    """
    target = canonical_nav_identity(target)
    if not target or "." not in target or ".@" in target:
        raise ValueError("A canonical named Object.Procedure identity is required")
    if focus_symbol is not None and (not _DECL.fullmatch(focus_symbol)
                                     or len(focus_symbol) > 96):
        raise ValueError("Invalid bounded source variable/field symbol")
    if not 0 <= max_calls <= _LIMIT:
        raise ValueError("Invalid maximum source CALL budget")
    # Per-investigation memoization only: no cross-generation shared cache.
    # Object identity is resolved once against this invocation's private root.
    resolved_sources = {}
    def resolve(identity: str):
        canonical = canonical_nav_identity(identity)
        if canonical not in resolved_sources:
            resolved_sources[canonical] = _resolve_object(
                Path(data_dir), company, canonical)
        return resolved_sources[canonical]

    source = resolve(target)
    obj, proc_name = target.split(".", 1)
    procedures = [p for p in source["parsed"]["procedures"]
                  if p["name"].casefold() == proc_name.casefold()]
    if len(procedures) != 1:
        raise ValueError("Exact original-source procedure not resolved")
    proc = procedures[0]
    offset = source["object_line_start"] - 1
    absolute_line = offset + int(proc["line_start"])
    cfg = analyze_control_flow(proc["raw"], procedure=proc_name,
                               source_file=source["source_file"],
                               line_offset=absolute_line - 1)
    flow = analyze_assignment_flow(cfg["nodes"], source_file=source["source_file"],
                                   max_path_states=64)
    causal = summarize_static_causal_evidence(
        flow, source_file=source["source_file"],
        source_sha256=source["source_sha256"], cfg_diagnostics=cfg["diagnostics"],
        max_chains=32)
    wanted = focus_symbol.replace(" ", "").casefold() if focus_symbol else None
    events = [
        {"kind": event.get("kind"), "target": event.get("target"),
         "expression": event.get("expression"),
         "source_category": _origin_category(
             str(event.get("expression") or ""), proc.get("parameters", [])),
         "runtime_value_verified": False,
         "line": event.get("line"), "path": event.get("path", []),
         "expression_references": event.get("expression_references", []),
         "dependency_chain": event.get("dependency_chain", []),
         "interprocedural": event.get("interprocedural", False),
         "runtime_verified": False}
        for event in flow["events"]
        if event.get("kind") in {"explicit_assignment", "interprocedural_var_mutation"}
        and (wanted is None or
             str(event.get("target", "")).replace(" ", "").casefold() == wanted or
             any(str(ref).replace(" ", "").casefold() == wanted
                 for ref in event.get("expression_references", [])))
    ]
    origin_total = len(events)
    events = events[:32]

    # Call expressions are not proof of dispatch. Resolve receiver types from
    # original declaration scope, then verify the unique callee's source.
    original_calls = list(_calls(proc["raw"]))
    calls = []
    unresolved = []
    callee_analyses = {}
    callee_cache_hits = 0
    for match, args in original_calls[:max_calls]:
        receiver = match.group("receiver").strip('"')
        callee = match.group("procedure").strip('"')
        local_line = int(proc["line_start"]) + proc["raw"].count(
            "\n", 0, match.start())
        abs_line = offset + local_line
        receiver_types = _record_types(source["parsed"], source["object_text"],
                                       local_line)
        resolved_obj = receiver_types.get(receiver.casefold())
        if not resolved_obj and not receiver:
            resolved_obj = obj
        if resolved_obj and not canonical_nav_identity(resolved_obj):
            resolved_obj = None
        item = {"callsite_line": abs_line, "receiver": receiver,
                "procedure": callee, "arguments": args,
                "candidate_target": (resolved_obj + "." + callee)
                                    if resolved_obj else None,
                "source_bound": False, "runtime_verified": False,
                "binding": [], "caller_guards": [],
                "status": "Unknown"}
        if resolved_obj:
            try:
                callee_source = resolve(resolved_obj)
                exact = [p for p in callee_source["parsed"]["procedures"]
                         if p["name"].casefold() == callee.casefold()]
                if len(exact) == 1:
                    binding = analyze_direct_call_bindings(
                        source["object_text"], callee_source["object_text"], callee,
                        source["source_file"], callee_source["source_file"])
                    matches = [x for x in binding["call_sites"]
                               if int(x.get("line", -1)) == local_line and
                               x.get("argument_count_valid") is True]
                    if len(matches) == 1:
                        site = matches[0]
                        _annotate_callsite_cfg_guards(proc, [site])
                        item["source_bound"] = True
                        item["status"] = "Possible"
                        item["binding"] = site.get("arguments", [])
                        item["caller_guards"] = site.get("caller_cfg_guards", [])
                        item["callee_source_sha256"] = callee_source["source_sha256"]
                        item["callee_source_file"] = callee_source["source_file"]
                        item["callee_line_start"] = (
                            callee_source["object_line_start"] +
                            int(exact[0]["line_start"]) - 1)
                        # Explain what the source-bound callee *may* do, not
                        # merely its name. Reuse the same CFG/data-flow/causal
                        # engine as the direct procedure analysis.
                        cache_key = (item["candidate_target"],
                                     callee_source["source_sha256"])
                        if cache_key not in callee_analyses:
                            callee_cfg = analyze_control_flow(
                                exact[0]["raw"], procedure=callee,
                                source_file=callee_source["source_file"],
                                line_offset=item["callee_line_start"] - 1)
                            callee_flow = analyze_assignment_flow(
                                callee_cfg["nodes"],
                                source_file=callee_source["source_file"],
                                max_path_states=32)
                            callee_effects = summarize_static_causal_evidence(
                                callee_flow,
                                source_file=callee_source["source_file"],
                                source_sha256=callee_source["source_sha256"],
                                cfg_diagnostics=callee_cfg["diagnostics"],
                                max_chains=12)
                            callee_analyses[cache_key] = (
                                callee_cfg, callee_flow, callee_effects)
                        else:
                            callee_cache_hits += 1
                        callee_cfg, callee_flow, callee_effects = (
                            callee_analyses[cache_key])
                        item["callee_possible_effects"] = callee_effects["chains"][:6]
                        item["callee_effects_total"] = callee_effects[
                            "total_effect_candidates"]
                        item["callee_effects_truncated"] = (
                            callee_effects["total_effect_candidates"] > 6)
                        item["callee_formal_parameters"] = exact[0].get(
                            "parameters", [])
                        # A callee assignment to a by-reference formal is a
                        # *possible* mutation reaching the caller. Guards and
                        # early termination are preserved, never assumed feasible.
                        bound_var_names = {
                            str(arg.get("parameter", "")).casefold()
                            for arg in item["binding"]
                            if arg.get("by_reference") is True
                        }
                        var_candidates = [
                            {"formal_parameter": event.get("target"),
                             "expression": event.get("expression"),
                             "line": event.get("line"),
                             "path": event.get("path", []),
                             "status": "Possible",
                             "runtime_verified": False,
                             "caller_value_mutated_verified": False}
                            for event in callee_flow["events"]
                            if event.get("kind") == "explicit_assignment"
                            and str(event.get("target", "")).casefold()
                            in bound_var_names
                        ]
                        item["callee_var_mutation_candidates"] = var_candidates[:12]
                        item["callee_var_mutations_total"] = len(var_candidates)
                        item["callee_var_mutations_truncated"] = len(var_candidates) > 12
                        item["parameter_lineage_joint_path_feasibility_verified"] = False
                        item["callee_cfg_diagnostics"] = callee_cfg["diagnostics"]
                        item["related_tool_arguments"] = {
                            "read_nav_procedure_cal_source": {
                                "company": company, "target": item["candidate_target"]},
                            "trace_nav_recursive_call_graph": {
                                "company": company, "target": item["candidate_target"],
                                "max_depth": 2, "max_nodes": 50,
                                "include_var_effects": True},
                        }
            except (ValueError, OSError, FileNotFoundError, KeyError):
                pass
        if not item["source_bound"]:
            unresolved.append({"line": abs_line, "reason":
                               "call_target_or_arity_or_scope_not_source_bound"})
        calls.append(item)
    if len(original_calls) > max_calls:
        unresolved.append({"reason": "call_budget_exhausted",
                           "omitted": len(original_calls) - max_calls})

    inbound = {"status": "not_requested", "caller_target": None}
    if caller_target is not None:
        caller = canonical_nav_identity(caller_target)
        if not caller or "." not in caller:
            raise ValueError("Canonical caller Object.Procedure identity required")
        inbound = {"status": "Unknown", "caller_target": caller,
                   "runtime_verified": False, "sites": []}
        try:
            caller_source = resolve(caller)
            caller_name = caller.split(".", 1)[1]
            caller_procs = [p for p in caller_source["parsed"]["procedures"]
                            if p["name"].casefold() == caller_name.casefold()]
            if len(caller_procs) == 1:
                binding = analyze_direct_call_bindings(
                    caller_source["object_text"], source["object_text"], proc_name,
                    caller_source["source_file"], source["source_file"])
                sites = [site for site in binding["call_sites"]
                         if int(caller_procs[0]["line_start"]) <= site["line"]
                         <= int(caller_procs[0]["line_end"])
                         and site["argument_count_valid"]]
                _annotate_callsite_cfg_guards(caller_procs[0], sites)
                inbound = {
                    "status": "Possible" if sites else "Unknown",
                    "caller_target": caller, "sites": [
                        {"line": caller_source["object_line_start"] + site["line"] - 1,
                         "arguments": site["arguments"],
                         "guards": site.get("caller_cfg_guards", []),
                         "runtime_verified": False}
                        for site in sites[:_LIMIT]],
                    "caller_source_sha256": caller_source["source_sha256"],
                    "runtime_verified": False,
                }
        except (ValueError, FileNotFoundError, OSError, KeyError):
            pass

    return {
        "analysis": "bounded_original_source_explanation_evidence_v1",
        "target": target, "focus_symbol": focus_symbol,
        "source_file": source["source_file"],
        "source_sha256": source["source_sha256"],
        "procedure_line_start": absolute_line,
        "formal_parameters": proc.get("parameters", []),
        "variable_origin_candidates": events,
        "variable_origin_candidates_total": origin_total,
        "variable_origins_truncated": origin_total > len(events),
        "calls": calls, "unresolved_calls": unresolved,
        "investigation_coverage": {
            "source_procedure_verified": True,
            "original_source_sha256_verified": bool(source["source_sha256"]),
            "calls_in_source": len(original_calls),
            "calls_scanned": min(len(original_calls), max_calls),
            "calls_resolved": sum(bool(item["source_bound"]) for item in calls),
            "calls_unresolved": len(unresolved),
            "variable_origin_candidates_total": origin_total,
            "variable_origin_candidates_returned": len(events),
            "path_compactions": flow.get("path_compaction_count", 0),
            "unknown_call_invalidations": sum(
                event.get("kind") == "unknown_call_invalidation"
                for event in flow["events"]),
            "loop_invalidations": flow.get("loop_unknown_iteration_count", 0),
            "truncated": (len(original_calls) > max_calls
                          or origin_total > len(events)),
            "runtime_execution_verified": False,
            "complete_interprocedural_reasoning_verified": False,
        },
        "investigation_continuation": {
            "available": bool(unresolved or origin_total > len(events)
                              or cfg.get("diagnostics")),
            "unresolved_reasons": sorted({
                str(x.get("reason")) for x in unresolved if x.get("reason")}),
            "suggested_evidence_tools": [
                "read_nav_procedure_cal_source",
                "trace_nav_recursive_call_graph",
                "assess_nav_evidence_sufficiency",
            ],
            "model_controls_next_action": True,
        },
        "per_request_callee_analysis_cache": {
            "unique_callees_analyzed": len(callee_analyses),
            "callee_analysis_reuse": callee_cache_hits,
            "global_or_cross_generation_cache": False,
        },
        "inbound_parameter_lineage": inbound,
        "possible_effects": causal["chains"],
        "cfg_diagnostics": cfg["diagnostics"],
        "runtime_verified": False, "business_answer_verified": False,
        "source_relationships_are_static_candidates": True,
        "limitations": [
            "A local assignment is not necessarily the runtime reaching definition.",
            "Unknown/dynamic CALL and WITH scope are not resolved by guessing.",
            "Caller guards and callee guards have not been jointly proven feasible.",
            "An INSERT/MODIFY/ERROR statement is not proof that it ran.",
            "An absent relation in bounded output does not imply it cannot exist.",
        ],
    }
