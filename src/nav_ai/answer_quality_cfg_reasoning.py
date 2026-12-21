"""Generic static CFG/effect interpretation over NAV analyze_nav_procedure_conditions evidence.

Only source-backed syntactic relationships are emitted. No runtime state,
path feasibility, transitive VAR effects or business claim is inferred.
"""
from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping

_EFFECT = re.compile(
    r'(?i)(?<![\w"])(?:[A-Za-z_][\w]*\.)?'
    r'(ERROR|FIELDERROR|TESTFIELD|VALIDATE|INSERT|MODIFY|DELETE|DELETEALL|COMMIT|EXIT)'
    r'\b(?=\s*(?:\(|;|$))'
)
# Plain NAV C/AL record methods frequently omit parentheses:
#   GLEntry.MODIFY;  CurrPage.UPDATE;  COMMIT;
# A method-like token inside a string literal must not become an effect.
_ASSIGN = re.compile(r"(?s)^\s*(?P<lhs>(?:[A-Za-z_][\w]*\.)?(?:\"[^\"]+\"|[A-Za-z_][\w]*))\s*:=\s*(?P<rhs>.+?)\s*;?\s*$")
_SOURCE = re.compile(r"(?m)^\s*(\d+)\s*:")
_SHA = re.compile(r"^[0-9a-f]{64}$")
_LOOP_STATEMENT = re.compile(r"(?i)^\s*(?:FOR|WHILE|REPEAT|UNTIL)\b")
_RECORD_FILTER = re.compile(
    r'(?i)\b(?P<record>[A-Za-z_][\w]*)\s*\.\s*'
    r'(?P<method>SETRANGE|SETFILTER)\s*\(')
_NAMED_REF = re.compile(r'(?:[A-Za-z_][\w]*\.)?"[^"]+"')
_WORD_REF = re.compile(r"\b[A-Za-z_][\w]*(?:\.[A-Za-z_][\w]*)?\b")
_LITERAL = re.compile(r"'(?:''|[^'])*'")
_RESERVED = frozenset({"TRUE", "FALSE", "NOT", "AND", "OR", "DIV", "MOD",
                       "IN", "IF", "THEN", "ELSE", "BEGIN", "END"})


def symbolic_dependencies(expression: str) -> list[str]:
    """List candidate RHS symbol references without assuming their bindings."""
    scrubbed = _LITERAL.sub(" ", expression)
    named = list(_NAMED_REF.finditer(scrubbed))
    symbols = [m.group() for m in named]
    mutable = list(scrubbed)
    for match in named:
        mutable[match.start():match.end()] = " " * (match.end() - match.start())
    for match in _WORD_REF.finditer("".join(mutable)):
        if match.group().upper() not in _RESERVED:
            symbols.append(match.group())
    return list(dict.fromkeys(symbols))




def _payload(envelope: object) -> Mapping:
    """Normalize native analyze_nav_procedure_conditions's nested evidence CFG contract."""
    if not isinstance(envelope, Mapping):
        return {}
    result = envelope.get("result", envelope)
    if not isinstance(result, Mapping):
        return {}
    if "control_flow" in result:
        return result
    evidence = result.get("evidence")
    if isinstance(evidence, Mapping) and isinstance(
            evidence.get("control_flow"), Mapping):
        return {
            "target": result.get("target"),
            "evidence": evidence,
            "control_flow": evidence["control_flow"],
            "assignment_flow_analysis": evidence.get("assignment_flow_analysis", {}),
        }
    return {}


def _unsupported_nodes(node: object) -> list[str]:
    """Track constructs that our bounded static effect walker cannot expand."""
    if isinstance(node, list):
        return [kind for child in node for kind in _unsupported_nodes(child)]
    if not isinstance(node, Mapping):
        return []
    kind = node.get("type")
    unresolved = ([str(kind)] if kind not in
                  (None, "block", "if", "case", "statement") else [])
    if kind == "statement" and _LOOP_STATEMENT.match(str(node.get("source") or "")):
        unresolved.append("native_loop_statement_not_expanded")
    if kind == "case":
        arms = next((node[k] for k in ("arms", "branches", "cases")
                     if isinstance(node.get(k), list)), None)
        if arms is None:
            unresolved.append("case_schema_unresolved")
        elif any(not isinstance(arm, Mapping) or
                 not isinstance(arm.get("body") or arm.get("statement"), Mapping)
                 for arm in arms):
            unresolved.append("case_arm_schema_unresolved")
    for value in node.values():
        if isinstance(value, (Mapping, list)):
            unresolved.extend(_unsupported_nodes(value))
    return unresolved


def _branches(node: Mapping):
    """Traverse source order, preserving only explicitly visible branch guards."""
    kind = node.get("type")
    if kind == "block":
        for child in node.get("children", []):
            if isinstance(child, Mapping):
                yield from _branches(child)
    elif kind == "if":
        guard = str(node.get("condition") or "").strip()
        true_node = node.get("true_branch")
        false_node = node.get("false_branch")
        if isinstance(true_node, Mapping):
            for path, leaf in _branches(true_node):
                yield ((guard, True),) + path, leaf
        if isinstance(false_node, Mapping):
            for path, leaf in _branches(false_node):
                yield ((guard, False),) + path, leaf
    elif kind == "case":
        # Native CFG exposes arms/labels/body; older schemas may use
        # branches or cases. None of these imply actual path feasibility.
        expression = str(node.get("expression") or "unknown_expression")
        arms = next((node[k] for k in ("arms", "branches", "cases")
                     if isinstance(node.get(k), list)), [])
        for arm in arms:
            if not isinstance(arm, Mapping):
                continue
            arm_node = arm.get("body") or arm.get("statement")
            if not isinstance(arm_node, Mapping):
                continue
            labels = str(arm.get("labels") or arm.get("condition") or
                         "unknown_case_label")
            for path, leaf in _branches(arm_node):
                yield ((f"CASE {expression} OF {labels}", True),) + path, leaf
        default = node.get("default")
        if isinstance(default, Mapping):
            for path, leaf in _branches(default):
                yield ((f"CASE {expression} ELSE", True),) + path, leaf
    elif kind == "statement":
        yield (), node


def analyze_static_cfg(envelope: object, *, expected_target: str | None = None,
                       source_sha256: str | None = None,
                       max_events: int = 40) -> dict:
    """Preserve branch/effect co-location and symbolic assignments.

    Unresolved/unsupported constructs are explicitly represented; absence of
    events is NOT evidence that an effect cannot occur.
    """
    if type(max_events) is not int or not 0 <= max_events <= 200:
        raise ValueError("invalid CFG event budget")
    body = _payload(envelope)
    target = body.get("target")
    control = body.get("control_flow")
    evidence = body.get("evidence")
    if (not isinstance(target, str)
            or expected_target is not None and target.replace(" ", "").casefold()
               != expected_target.replace(" ", "").casefold()
            or not isinstance(control, Mapping)):
        return {"status": "unresolved", "reason": "missing_or_mismatched_cfg",
                "events": [], "semantic_verified": False, "runtime_verified": False}
    if control.get("runtime_evaluated") is True:
        # A static consumer may not safely relabel simulated runtime values.
        return {"status": "unresolved", "reason": "unexpected_runtime_claim",
                "events": [], "semantic_verified": False, "runtime_verified": False}
    if source_sha256 is not None and not _SHA.fullmatch(source_sha256):
        return {"status": "unresolved", "reason": "invalid_source_hash",
                "events": [], "semantic_verified": False, "runtime_verified": False}
    if not isinstance(evidence, Mapping) or not isinstance(evidence.get("source_file"), str):
        return {"status": "unresolved", "reason": "missing_original_source_identity",
                "events": [], "semantic_verified": False, "runtime_verified": False}
    nodes = control.get("nodes")
    if not isinstance(nodes, list):
        return {"status": "unresolved", "reason": "missing_cfg_nodes",
                "events": [], "semantic_verified": False, "runtime_verified": False}
    unparsed_nodes = _unsupported_nodes(nodes)
    events = []
    record_filters = []
    truncated = False
    for node in nodes:
        if not isinstance(node, Mapping):
            continue
        for guards, leaf in _branches(node):
            if len(events) >= max_events:
                truncated = True
                break
            statement = str(leaf.get("source") or "").strip()
            # Strip quoted C/AL literals before scanning for operations;
            # offsets remain stable so a literal containing ERROR( cannot
            # masquerade as a control-flow effect.
            effect_statement = re.sub(r"'(?:''|[^'])*'", lambda m: " " * len(m.group()), statement)
            effect = _EFFECT.search(effect_statement)
            assign = _ASSIGN.match(statement)
            filter_call = _RECORD_FILTER.search(effect_statement)
            line = leaf.get("line_start")
            if type(line) is not int or line < 1:
                continue
            if filter_call:
                record_filters.append({
                    "record": filter_call.group("record"),
                    "operation": filter_call.group("method").upper(),
                    "line": line, "statement": statement[:500],
                    "source_file": evidence["source_file"],
                    "source_sha256": source_sha256,
                    "path_predicates": [
                        {"condition": expr, "required_branch": branch}
                        for expr, branch in guards],
                    "source_line_verified": False,
                    "runtime_verified": False,
                })
            if not effect and not assign:
                continue
            event = {"kind": "effect" if effect else "assignment",
                     "operation": effect.group(1).upper() if effect else "ASSIGN",
                     "line": line,
                     "statement": statement[:500],
                     "path_predicates": [{"condition": expr, "required_branch": branch}
                                         for expr, branch in guards],
                     "source_file": evidence["source_file"],
                     "source_sha256": source_sha256,
                     "control_flow_structure_verified": True,
                     "branch_feasibility_verified": False,
                     "execution_verified": False,
                     "semantic_claim_verified": False}
            if assign:
                event["assignment"] = {"target": assign.group("lhs"),
                                       "expression": assign.group("rhs").rstrip(";")}
            events.append(event)
        if truncated:
            break
    lineage = []
    for event in events:
        if event["operation"] != "ASSIGN":
            continue
        assignment = event["assignment"]
        lineage.append({
            "target": assignment["target"],
            "symbolic_origin_expression": assignment["expression"],
            "candidate_source_symbols": symbolic_dependencies(
                assignment["expression"]),
            "path_predicates": event["path_predicates"],
            "line": event["line"],
            "source_sha256": source_sha256,
            "scope_and_field_resolution_verified": False,
            "interprocedural_VAR_verified": False,
            "execution_verified": False,
        })
    flow = body.get("assignment_flow_analysis") or {}
    limitations = flow.get("limitations", []) if isinstance(flow, Mapping) else []
    return {"status": "partial_unparsed" if unparsed_nodes
                    else "static_observations" if events else "no_supported_events",
            "target": target,
            "unparsed_node_types": sorted(set(unparsed_nodes)),
            "static_completeness": "partial" if truncated or unparsed_nodes
                                   else "observed_constructs_only",
            "events": events, "record_filters": record_filters,
            "symbolic_lineage": lineage,
            "truncated": truncated,
            "diagnostics": control.get("diagnostics", []),
            "path_analysis": {"kind": flow.get("analysis") if isinstance(flow, Mapping) else None,
                              "final_path_count": flow.get("final_path_count")
                                   if isinstance(flow, Mapping) else None,
                              "limitations": limitations},
            "source_file": evidence["source_file"],
            "source_sha256": source_sha256,
            "static_structure_verified": True,
            "branch_feasibility_verified": False,
            "transitive_VAR_verified": False,
            "semantic_verified": False, "runtime_verified": False}
