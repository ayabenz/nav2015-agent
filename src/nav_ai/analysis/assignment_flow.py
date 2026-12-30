"""Conservative path-sensitive local assignment tracking for C/AL.

Tracks only explicit := statements in parsed source. Values are symbolic source
expressions, not evaluated values. Unknown calls invalidate tracked state.
"""
from __future__ import annotations

import re
from copy import deepcopy
from typing import Any


_ASSIGNMENT = re.compile(
    r'^\s*(?P<target>(?:"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_@]*'
    r'(?:\s*\.\s*(?:"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*))?))'
    r'\s*(?P<operator>:=|\+=|-=|\*=|/=)\s*(?P<value>.*?)\s*;?\s*$',
    re.S,
)
_CALL = re.compile(r'\b[A-Za-z_][A-Za-z0-9_@]*\s*\(', re.I)

# C/AL numeric language functions, not business procedures. No user-defined
# function is presumed safe and no numeric result is computed.
_PURE_NUMERIC_FUNCTIONS = frozenset({"ROUND", "ABS", "POWER", "SQRT"})

# Recognize a complete statement only. This is a static effect candidate;
# neither receiver type, trigger execution nor a committed write is proven.
_RECORD_MUTATION = re.compile(
    r'^\s*(?P<receiver>"(?:""|[^"])*"|[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
    r'(?P<operation>INSERT|MODIFY|DELETE|MODIFYALL|DELETEALL|RENAME|VALIDATE|TRANSFERFIELDS)'
    r'\s*(?:\((?P<arguments>[\s\S]*)\))?\s*;\s*$', re.I,
)
_RECORD_PERSISTENCE = frozenset({"INSERT", "MODIFY", "DELETE", "MODIFYALL", "DELETEALL", "RENAME"})


def _record_mutation(source: str, line: int, source_file: str) -> dict[str, Any] | None:
    match = _RECORD_MUTATION.fullmatch(source)
    if match is None:
        return None
    operation = match.group("operation").upper()
    return {
        "kind": "record_mutation_candidate",
        "operation": operation,
        "receiver": match.group("receiver"),
        "arguments": (match.group("arguments") or "").strip(),
        "line": line,
        "source_file": source_file,
        "scope": ("possible_persistent_record_operation"
                  if operation in _RECORD_PERSISTENCE else
                  "possible_record_field_or_buffer_mutation"),
        "receiver_record_type_verified": False,
        "database_write_verified": False,
        "trigger_side_effects_verified": False,
        "runtime_executed": False,
    }

def _contains_possible_mutating_call(expression: str) -> bool:
    """Preserve old values only for exclusively known numeric intrinsics."""
    masked = re.sub(r"'(?:''|[^'])*'", "''", expression)
    for call in _CALL.finditer(masked):
        name = masked[call.start():call.end()].split("(", 1)[0].strip()
        prefix = masked[:call.start()].rstrip()
        if prefix.endswith(".") or name.upper() not in _PURE_NUMERIC_FUNCTIONS:
            return True
    return False

_TERMINATOR = re.compile(
    r"^\s*(?:EXIT|ERROR|FIELDERROR|[A-Za-z_]\w*\s*\.\s*FIELDERROR)"
    r"\s*(?:\(|;|$)", re.I)


def _is_terminal_statement(source: str) -> bool:
    """Only explicit whole-statement terminal operations stop static paths."""
    # C/AL strings may contain terminal keywords but are never executable.
    stripped = re.sub(r"'(?:''|[^'])*'", "''", source.strip())
    return bool(_TERMINATOR.match(stripped))

_IDENTIFIER = re.compile(r'(?<![.])\b[A-Za-z_][A-Za-z0-9_@]*(?:\s*\.\s*(?:"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*))?', re.I)


_NON_MUTATING_RECORD_METHODS = {
    "SETRANGE", "SETFILTER", "RESET", "SETCURRENTKEY",
    "FINDFIRST", "FINDLAST", "FINDSET", "FIND", "GET", "ISEMPTY",
    "COUNT", "CALCFIELDS", "CALCSUMS", "TESTFIELD", "FIELDERROR",
}


def _is_known_record_method_call(source: str) -> bool:
    """Record API calls do not mutate unrelated scalar locals tracked here."""
    methods = "|".join(sorted(_NON_MUTATING_RECORD_METHODS))
    return bool(re.search(
        r"\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:" + methods + r")\s*(?:\(|\b)",
        source,
        re.I,
    ))

_KEYWORDS = {
    "AND", "OR", "NOT", "TRUE", "FALSE", "THEN", "ELSE", "IF", "CASE",
    "OF", "BEGIN", "END", "IN", "MOD", "DIV", "XOR", "EXIT", "ERROR",
    "MESSAGE", "TESTFIELD", "FIELDERROR",
}


def _expression_references(expression: str) -> list[str]:
    """Return conservative variable/field references from a simple expression."""
    # Protect qualified quoted Record fields before masking standalone quoted
    # identifiers (for example GETFILTER("Date Filter")) and Option labels.
    qualified_fields: dict[str, str] = {}

    def protect_field(match: re.Match[str]) -> str:
        token = f"NAVFIELDREF{len(qualified_fields)}"
        qualified_fields[token] = (
            f'{match.group("variable")}.{match.group("field")}'
        )
        return token

    masked = re.sub(r"'(?:''|[^'])*'", " ", expression)
    masked = re.sub(
        r'(?P<variable>\b[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
        r'(?P<field>"(?:[^"]|"")*")',
        protect_field,
        masked,
    )
    masked = re.sub(r'"(?:""|[^"])*"', " ", masked)
    refs = []
    for match in _IDENTIFIER.finditer(masked):
        name = match.group(0).strip()
        prefix = masked[:match.start()].rstrip()
        if prefix.endswith("::") or name.upper() in _KEYWORDS:
            continue
        # A call target is not a variable dependency; calls are handled as unknown.
        if masked[match.end():].lstrip().startswith("("):
            continue
        name = qualified_fields.get(name, name)
        if _key(name) not in {_key(x) for x in refs}:
            refs.append(name)
    return refs

def _dependency_chain(assignment: dict[str, Any], values: dict[str, dict[str, Any]],
                      seen: set[str] | None = None) -> list[dict[str, Any]]:
    """Resolve simple assignment-to-assignment provenance without evaluating expressions."""
    seen = set(seen or ())
    key = assignment["target_key"]
    if key in seen:
        return [{"state": "cycle", "target": assignment["target"]}]
    seen.add(key)
    chain = []
    for reference in assignment.get("expression_references", []):
        if (_key(reference) == key and assignment.get("reads_previous_target")):
            prior = assignment.get("previous_target_assignment")
            if prior is None:
                chain.append({"state": "unresolved_previous_value",
                              "reference": reference})
            else:
                chain.append({
                    "state": "resolved_previous_value",
                    "reference": reference,
                    "assignment": prior,
                    "upstream": assignment.get("previous_target_dependency_chain", []),
                })
            continue
        dependency = values.get(_key(reference))
        if dependency is None:
            chain.append({"state": "unresolved", "reference": reference})
            continue
        chain.append({
            "state": "resolved",
            "reference": reference,
            "assignment": {k: v for k, v in dependency.items()
                           if k not in {"expression_references"}},
            "upstream": _dependency_chain(dependency, values, seen),
        })
    return chain


def _key(value: str) -> str:
    return re.sub(r'\s+', '', value).casefold()


def _assignment(source: str, line: int, source_file: str) -> dict[str, Any] | None:
    match = _ASSIGNMENT.match(source)
    if not match:
        return None
    target = match.group("target").strip()
    value = match.group("value").strip().rstrip(";").strip()
    if not target or not value:
        return None
    operator = match.group("operator")
    # NAV's compound operators always read the current target value before
    # updating it. Preserve that dependency instead of treating the RHS as a
    # replacement assignment (and never infer a runtime numeric result).
    expanded = value if operator == ":=" else f"({target}) {operator[0]} ({value})"
    references = _expression_references(expanded)
    # Bare quoted NAV field names are valid assignment targets. They are
    # intentionally masked in generic expression parsing, so add the source
    # target explicitly for compound updates that read the previous value.
    if operator != ":=" and _key(target) not in {_key(ref) for ref in references}:
        references.insert(0, target)
    return {
        "target": target,
        "target_key": _key(target),
        "expression": expanded,
        "rhs_expression": value,
        "assignment_operator": operator,
        "reads_previous_target": operator != ":=",
        "line": line,
        "source_file": source_file,
        "kind": "explicit_assignment",
        "evaluated": False,
        "expression_references": references,
    }


def analyze_assignment_flow(
    nodes: list[dict[str, Any]],
    source_file: str = "<memory>",
    call_effects: dict[int, list[dict[str, Any]]] | None = None,
    max_path_states: int = 128,
) -> dict[str, Any]:
    """Attach bounded incoming assignment alternatives without evaluating them.

    C/AL branches can produce exponentially many syntactic paths. When the
    configured limit is exceeded, adjacent paths are conservatively merged:
    only assignments identical on every path in a group survive.
    """
    if max_path_states < 1:
        raise ValueError("max_path_states must be at least 1")
    events: list[dict[str, Any]] = []
    terminated_path_count = 0
    max_observed_states = 1
    compaction_count = 0
    compacted_path_count = 0

    def compact(states: list[dict[str, Any]]) -> list[dict[str, Any]]:
        nonlocal max_observed_states, compaction_count, compacted_path_count
        max_observed_states = max(max_observed_states, len(states))
        if len(states) <= max_path_states:
            return states
        group_size = (len(states) + max_path_states - 1) // max_path_states
        merged_states = []
        for start in range(0, len(states), group_size):
            group = states[start:start + group_size]
            common_values = dict(group[0]["values"])
            for state in group[1:]:
                common_values = {
                    key: value for key, value in common_values.items()
                    if state["values"].get(key) == value
                }
            common_prefix = list(group[0]["path"])
            for state in group[1:]:
                prefix_len = 0
                while (prefix_len < min(len(common_prefix), len(state["path"]))
                       and common_prefix[prefix_len] == state["path"][prefix_len]):
                    prefix_len += 1
                common_prefix = common_prefix[:prefix_len]
            represented_paths = sum(state.get("path_count", 1) for state in group)
            merged_states.append({
                "values": common_values,
                "path": common_prefix + [{
                    "merged_paths": represented_paths,
                    "reason": "path_state_limit",
                }],
                "path_count": represented_paths,
            })
        compaction_count += 1
        compacted_path_count += len(states) - len(merged_states)
        return merged_states

    def fork(state):
        # Assignment facts and path entries are immutable during traversal.
        # Only the containers are modified by subsequent statements.
        return {**state, "values": dict(state["values"]), "path": list(state["path"])}

    def walk(node: Any, states: list[dict[str, Any]]) -> list[dict[str, Any]]:
        nonlocal terminated_path_count
        if node is None:
            return states
        if isinstance(node, list):
            current = states
            for child in node:
                current = walk(child, current)
            return current
        if not isinstance(node, dict):
            return states
        kind = node.get("type")
        if kind == "block":
            return walk(node.get("children", []), states)
        if kind == "loop":
            # A single static walk identifies *possible* assignments and errors
            # inside the body. Do not promote that pass to a post-loop value:
            # zero/multiple iterations, condition changes and VAR side effects
            # cannot be established from syntax alone. Existing assignments
            # are conservatively invalidated across this unknown boundary.
            tagged = []
            for state in states:
                branch = fork(state)
                branch["path"].append({
                    "loop": node.get("loop_kind"),
                    "condition": node.get("condition", ""),
                    "iteration_count_verified": False,
                })
                tagged.append(branch)
            walk(node.get("body"), compact(tagged))
            for state in states:
                invalidated = sorted(state["values"])
                state["values"].clear()
                events.append({
                    "kind": "loop_iteration_invalidation",
                    "line": node.get("line_start", 1),
                    "source_file": source_file,
                    "loop_kind": node.get("loop_kind"),
                    "condition": node.get("condition", ""),
                    "invalidated": invalidated,
                    "path": list(state["path"]),
                    "iteration_count_verified": False,
                    "runtime_executed": False,
                })
            return states
        if kind == "statement":
            statement_line = int(node.get("line_start", 1))
            statement_source = str(node.get("source", ""))
            record_effect = _record_mutation(statement_source, statement_line, source_file)
            if record_effect is not None:
                for state in states:
                    events.append({**record_effect, "path": list(state["path"])})
                    # VALIDATE may execute field triggers; INSERT/MODIFY/DELETE
                    # may execute database triggers and mutate VAR/global state.
                    # Without a resolved trigger CFG, prior tracked values are
                    # not safe to assert after such an operation.
                    invalidated = sorted(state["values"])
                    state["values"].clear()
                    if invalidated:
                        events.append({
                            "kind": "record_trigger_invalidation",
                            "operation": record_effect["operation"],
                            "line": statement_line,
                            "source_file": source_file,
                            "invalidated": invalidated,
                            "path": list(state["path"]),
                            "trigger_side_effects_verified": False,
                        })
                return states
            if _is_terminal_statement(statement_source):
                terminated_path_count += sum(state.get("path_count", 1)
                                             for state in states)
                events.extend({
                    "kind": "terminal_statement",
                    "operation": "EXIT" if statement_source.lstrip().upper().startswith("EXIT")
                                 else "ERROR_OR_FIELDERROR",
                    "line": statement_line, "source_file": source_file,
                    "path": list(state["path"]), "runtime_executed": False,
                } for state in states)
                # No successor can inherit assignment values on a path that
                # unconditionally exits/errors. The IF false/ELSE path survives
                # independently in the enclosing branch walker.
                return []

            mapped_effects = (call_effects or {}).get(statement_line, [])
            has_call = bool(_CALL.search(statement_source))
            explicit_assignment = _assignment(statement_source, statement_line, source_file)
            known_record_call = has_call and _is_known_record_method_call(statement_source)
            for state in states:
                if mapped_effects and has_call:
                    # A recognized call may mutate VAR arguments. Invalidate prior
                    # facts first, then restore only the explicit effects mapped from
                    # the selected callee; all other state remains unknown.
                    invalidated = list(state["values"])
                    state["values"].clear()
                    if invalidated:
                        events.append({
                            "kind": "interprocedural_call_invalidation",
                            "line": statement_line,
                            "source": statement_source,
                            "invalidated": invalidated,
                            "path": list(state["path"]),
                            "source_file": source_file,
                        })
                    for effect in mapped_effects:
                        target = str(effect.get("target", "")).strip()
                        expression = str(effect.get("expression", "")).strip()
                        if not target or not expression:
                            continue
                        assignment = {
                            "target": target,
                            "target_key": _key(target),
                            "expression": expression,
                            "line": statement_line,
                            "source_file": effect.get("callee_source_file", "<callee>"),
                            "kind": "explicit_assignment",
                            "evaluated": False,
                            "expression_references": _expression_references(expression),
                            "interprocedural": True,
                            "callee_line": effect.get("callee_line"),
                            "callee_parameter": effect.get("callee_parameter"),
                            "mapping": effect.get("mapping"),
                        }
                        state["values"][assignment["target_key"]] = assignment
                        events.append({
                            **assignment,
                            "kind": "interprocedural_var_mutation",
                            "path": list(state["path"]),
                        })
                    continue
                assignment = dict(explicit_assignment) if explicit_assignment else None
                if assignment:
                    if _contains_possible_mutating_call(assignment["expression"]):
                        invalidated = list(state["values"])
                        state["values"].clear()
                        if invalidated:
                            events.append({
                                "kind": "unknown_call_invalidation",
                                "line": node.get("line_start", 1),
                                "source": node.get("source", ""),
                                "invalidated": invalidated,
                                "path": list(state["path"]),
                                "source_file": source_file,
                            })
                    if assignment["reads_previous_target"]:
                        previous = state["values"].get(assignment["target_key"])
                        assignment["previous_target_assignment"] = (
                            {k: v for k, v in previous.items()
                             if k not in {"expression_references", "previous_target_assignment"}}
                            if previous else None)
                        assignment["previous_target_dependency_chain"] = (
                            _dependency_chain(previous, state["values"])
                            if previous else [])
                        assignment["value_change"] = {
                            "operator": assignment["assignment_operator"],
                            "operand": assignment["rhs_expression"],
                            "previous_value_required": True,
                            "operand_value_known": False,
                            "runtime_result_verified": False,
                        }
                    state["values"][assignment["target_key"]] = assignment
                    events.append({**assignment, "path": list(state["path"])})
                elif has_call:
                    statement_source = str(node.get("source", ""))
                    # Built-in Record methods do not mutate unrelated scalar locals.
                    # Unknown/custom procedure calls remain conservative invalidators.
                    if known_record_call:
                        continue
                    # C/AL procedures can mutate VAR parameters; without signatures,
                    # invalidate all known values rather than preserve stale facts.
                    invalidated = list(state["values"])
                    state["values"].clear()
                    if invalidated:
                        events.append({
                            "kind": "unknown_call_invalidation",
                            "line": node.get("line_start", 1),
                            "source": node.get("source", ""),
                            "invalidated": invalidated,
                            "path": list(state["path"]),
                            "source_file": source_file,
                        })
            return states
        if kind == "if":
            alternatives = []
            condition = str(node.get("condition", ""))
            condition_references = _expression_references(condition)
            for state in states:
                refs = []
                for name in condition_references:
                    key = _key(name)
                    value = state["values"].get(key)
                    if value and all(x["target_key"] != key for x in refs):
                        refs.append({**value, "referenced_as": name,
                                      "dependency_chain": _dependency_chain(value, state["values"])})
                alternatives.append({
                    "path": list(state["path"]),
                    "known_assignments": refs,
                    "unresolved_references": [
                        name for name in condition_references
                        if _key(name) not in state["values"]
                    ],
                })
            node["assignment_context"] = {
                "alternatives": alternatives,
                "state": "path_specific" if len(alternatives) == 1 else "multiple_incoming_paths",
                "runtime_evaluated": False,
                "meaning": "latest explicit assignments visible on each static source path; expressions are not evaluated",
            }
            true_states, false_states = [], []
            for state in states:
                t, f = fork(state), fork(state)
                t["path"].append({"if": node.get("condition", ""), "outcome": True})
                f["path"].append({"if": node.get("condition", ""), "outcome": False})
                true_states.append(t)
                false_states.append(f)
            after_true = walk(node.get("true_branch"), true_states)
            after_false = walk(node.get("false_branch"), false_states) if node.get("false_branch") is not None else false_states
            return compact(after_true + after_false)
        if kind == "case":
            arms = [(f'{node.get("expression", "")} IN ({a.get("labels", "")})', a.get("body"))
                    for a in node.get("arms", [])]
            if node.get("default") is not None:
                arms.append((f'{node.get("expression", "")} unmatched', node.get("default")))
            elif arms:
                arms.append((f'{node.get("expression", "")} unmatched', None))
            branched = []
            for state in states:
                for predicate, body in arms:
                    branch = fork(state)
                    branch["path"].append({"case": predicate})
                    branched.extend(walk(body, [branch]))
            return compact(branched or states)
        return states

    final_states = walk(nodes, [{"values": {}, "path": [], "path_count": 1}])
    return {
        "analysis": "path_sensitive_static_assignment_flow",
        "runtime_evaluated": False,
        "events": events,
        "final_path_count": sum(state.get("path_count", 1) for state in final_states),
        "terminated_path_count": terminated_path_count,
        "retained_path_state_count": len(final_states),
        "max_path_states": max_path_states,
        "max_observed_path_states": max_observed_states,
        "path_compaction_count": compaction_count,
        "compacted_path_count": compacted_path_count,
        "record_mutation_candidate_count": sum(
            event.get("kind") == "record_mutation_candidate"
            for event in events),
        "record_database_effects_verified": False,
        "loop_unknown_iteration_count": sum(
            event.get("kind") == "loop_iteration_invalidation"
            for event in events),
        "loop_postcondition_verified": not any(
            event.get("kind") == "loop_iteration_invalidation"
            for event in events),
        "limitations": [
            "Simple explicit := and compound +=, -=, *=, /= assignments are tracked symbolically; no numeric result is inferred.",
            "Assignment expressions are preserved symbolically and are never evaluated.",
            "Unknown procedure calls invalidate all tracked values because VAR mutation cannot be ruled out; recognized calls restore only explicitly mapped VAR effects.",
            "Only built-in numeric functions are treated as nonmutating inside assignments; user-defined or unresolved functions still invalidate tracked prior values.",
            "Interprocedural parameter/return flow, WITH scope, implicit database changes and trigger side effects are not modeled.",
            "A static path is a syntactic possibility, not proof that NAV executed it.",
            "REPEAT, WHILE and FOR loops are inspected for possible effects; unknown iteration counts invalidate post-loop assignments, never proving final values.",
            "Unconditional EXIT/ERROR/FIELDERROR terminate only their syntactically reached static path; runtime predicate values remain unknown.",
            "When path counts exceed max_path_states, groups of paths are merged and only assignments common to every path in a group are retained.",
        ],
    }
, re.I,
)
_RECORD_PERSISTENCE = frozenset({
    "INSERT", "MODIFY", "DELETE", "MODIFYALL", "DELETEALL", "RENAME",
})


def _record_mutation(source: str, line: int, source_file: str) -> dict[str, Any] | None:
    match = _RECORD_MUTATION.fullmatch(source)
    if match is None:
        return None
    operation = match.group("operation").upper()
    return {
        "kind": "record_mutation_candidate",
        "operation": operation,
        "receiver": match.group("receiver"),
        "arguments": (match.group("arguments") or "").strip(),
        "line": line,
        "source_file": source_file,
        "scope": ("possible_persistent_record_operation"
                  if operation in _RECORD_PERSISTENCE else
                  "possible_record_field_or_buffer_mutation"),
        "receiver_record_type_verified": False,
        "database_write_verified": False,
        "trigger_side_effects_verified": False,
        "runtime_executed": False,
    }



def _contains_possible_mutating_call(expression: str) -> bool:
    """Preserve old values only for exclusively known numeric intrinsics."""
    masked = re.sub(r"'(?:''|[^'])*'", "''", expression)
    for call in _CALL.finditer(masked):
        name = masked[call.start():call.end()].split("(", 1)[0].strip()
        prefix = masked[:call.start()].rstrip()
        if prefix.endswith(".") or name.upper() not in _PURE_NUMERIC_FUNCTIONS:
            return True
    return False

_TERMINATOR = re.compile(
    r"^\s*(?:EXIT|ERROR|FIELDERROR|[A-Za-z_]\w*\s*\.\s*FIELDERROR)"
    r"\s*(?:\(|;|$)", re.I)


def _is_terminal_statement(source: str) -> bool:
    """Only explicit whole-statement terminal operations stop static paths."""
    # C/AL strings may contain terminal keywords but are never executable.
    stripped = re.sub(r"'(?:''|[^'])*'", "''", source.strip())
    return bool(_TERMINATOR.match(stripped))

_IDENTIFIER = re.compile(r'(?<![.])\b[A-Za-z_][A-Za-z0-9_@]*(?:\s*\.\s*(?:"(?:[^"]|"")*"|[A-Za-z_][A-Za-z0-9_ ]*))?', re.I)


_NON_MUTATING_RECORD_METHODS = {
    "SETRANGE", "SETFILTER", "RESET", "SETCURRENTKEY",
    "FINDFIRST", "FINDLAST", "FINDSET", "FIND", "GET", "ISEMPTY",
    "COUNT", "CALCFIELDS", "CALCSUMS", "TESTFIELD", "FIELDERROR",
}


def _is_known_record_method_call(source: str) -> bool:
    """Record API calls do not mutate unrelated scalar locals tracked here."""
    methods = "|".join(sorted(_NON_MUTATING_RECORD_METHODS))
    return bool(re.search(
        r"\b[A-Za-z_][A-Za-z0-9_@]*\s*\.\s*(?:" + methods + r")\s*(?:\(|\b)",
        source,
        re.I,
    ))

_KEYWORDS = {
    "AND", "OR", "NOT", "TRUE", "FALSE", "THEN", "ELSE", "IF", "CASE",
    "OF", "BEGIN", "END", "IN", "MOD", "DIV", "XOR", "EXIT", "ERROR",
    "MESSAGE", "TESTFIELD", "FIELDERROR",
}


def _expression_references(expression: str) -> list[str]:
    """Return conservative variable/field references from a simple expression."""
    # Protect qualified quoted Record fields before masking standalone quoted
    # identifiers (for example GETFILTER("Date Filter")) and Option labels.
    qualified_fields: dict[str, str] = {}

    def protect_field(match: re.Match[str]) -> str:
        token = f"NAVFIELDREF{len(qualified_fields)}"
        qualified_fields[token] = (
            f'{match.group("variable")}.{match.group("field")}'
        )
        return token

    masked = re.sub(r"'(?:''|[^'])*'", " ", expression)
    masked = re.sub(
        r'(?P<variable>\b[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
        r'(?P<field>"(?:[^"]|"")*")',
        protect_field,
        masked,
    )
    masked = re.sub(r'"(?:""|[^"])*"', " ", masked)
    refs = []
    for match in _IDENTIFIER.finditer(masked):
        name = match.group(0).strip()
        prefix = masked[:match.start()].rstrip()
        if prefix.endswith("::") or name.upper() in _KEYWORDS:
            continue
        # A call target is not a variable dependency; calls are handled as unknown.
        if masked[match.end():].lstrip().startswith("("):
            continue
        name = qualified_fields.get(name, name)
        if _key(name) not in {_key(x) for x in refs}:
            refs.append(name)
    return refs

def _dependency_chain(assignment: dict[str, Any], values: dict[str, dict[str, Any]],
                      seen: set[str] | None = None) -> list[dict[str, Any]]:
    """Resolve simple assignment-to-assignment provenance without evaluating expressions."""
    seen = set(seen or ())
    key = assignment["target_key"]
    if key in seen:
        return [{"state": "cycle", "target": assignment["target"]}]
    seen.add(key)
    chain = []
    for reference in assignment.get("expression_references", []):
        if (_key(reference) == key and assignment.get("reads_previous_target")):
            prior = assignment.get("previous_target_assignment")
            if prior is None:
                chain.append({"state": "unresolved_previous_value",
                              "reference": reference})
            else:
                chain.append({
                    "state": "resolved_previous_value",
                    "reference": reference,
                    "assignment": prior,
                    "upstream": assignment.get("previous_target_dependency_chain", []),
                })
            continue
        dependency = values.get(_key(reference))
        if dependency is None:
            chain.append({"state": "unresolved", "reference": reference})
            continue
        chain.append({
            "state": "resolved",
            "reference": reference,
            "assignment": {k: v for k, v in dependency.items()
                           if k not in {"expression_references"}},
            "upstream": _dependency_chain(dependency, values, seen),
        })
    return chain


def _key(value: str) -> str:
    return re.sub(r'\s+', '', value).casefold()


def _assignment(source: str, line: int, source_file: str) -> dict[str, Any] | None:
    match = _ASSIGNMENT.match(source)
    if not match:
        return None
    target = match.group("target").strip()
    value = match.group("value").strip().rstrip(";").strip()
    if not target or not value:
        return None
    operator = match.group("operator")
    # NAV's compound operators always read the current target value before
    # updating it. Preserve that dependency instead of treating the RHS as a
    # replacement assignment (and never infer a runtime numeric result).
    expanded = value if operator == ":=" else f"({target}) {operator[0]} ({value})"
    references = _expression_references(expanded)
    # Bare quoted NAV field names are valid assignment targets. They are
    # intentionally masked in generic expression parsing, so add the source
    # target explicitly for compound updates that read the previous value.
    if operator != ":=" and _key(target) not in {_key(ref) for ref in references}:
        references.insert(0, target)
    return {
        "target": target,
        "target_key": _key(target),
        "expression": expanded,
        "rhs_expression": value,
        "assignment_operator": operator,
        "reads_previous_target": operator != ":=",
        "line": line,
        "source_file": source_file,
        "kind": "explicit_assignment",
        "evaluated": False,
        "expression_references": references,
    }


def analyze_assignment_flow(
    nodes: list[dict[str, Any]],
    source_file: str = "<memory>",
    call_effects: dict[int, list[dict[str, Any]]] | None = None,
    max_path_states: int = 128,
) -> dict[str, Any]:
    """Attach bounded incoming assignment alternatives without evaluating them.

    C/AL branches can produce exponentially many syntactic paths. When the
    configured limit is exceeded, adjacent paths are conservatively merged:
    only assignments identical on every path in a group survive.
    """
    if max_path_states < 1:
        raise ValueError("max_path_states must be at least 1")
    events: list[dict[str, Any]] = []
    terminated_path_count = 0
    max_observed_states = 1
    compaction_count = 0
    compacted_path_count = 0

    def compact(states: list[dict[str, Any]]) -> list[dict[str, Any]]:
        nonlocal max_observed_states, compaction_count, compacted_path_count
        max_observed_states = max(max_observed_states, len(states))
        if len(states) <= max_path_states:
            return states
        group_size = (len(states) + max_path_states - 1) // max_path_states
        merged_states = []
        for start in range(0, len(states), group_size):
            group = states[start:start + group_size]
            common_values = dict(group[0]["values"])
            for state in group[1:]:
                common_values = {
                    key: value for key, value in common_values.items()
                    if state["values"].get(key) == value
                }
            common_prefix = list(group[0]["path"])
            for state in group[1:]:
                prefix_len = 0
                while (prefix_len < min(len(common_prefix), len(state["path"]))
                       and common_prefix[prefix_len] == state["path"][prefix_len]):
                    prefix_len += 1
                common_prefix = common_prefix[:prefix_len]
            represented_paths = sum(state.get("path_count", 1) for state in group)
            merged_states.append({
                "values": common_values,
                "path": common_prefix + [{
                    "merged_paths": represented_paths,
                    "reason": "path_state_limit",
                }],
                "path_count": represented_paths,
            })
        compaction_count += 1
        compacted_path_count += len(states) - len(merged_states)
        return merged_states

    def fork(state):
        # Assignment facts and path entries are immutable during traversal.
        # Only the containers are modified by subsequent statements.
        return {**state, "values": dict(state["values"]), "path": list(state["path"])}

    def walk(node: Any, states: list[dict[str, Any]]) -> list[dict[str, Any]]:
        nonlocal terminated_path_count
        if node is None:
            return states
        if isinstance(node, list):
            current = states
            for child in node:
                current = walk(child, current)
            return current
        if not isinstance(node, dict):
            return states
        kind = node.get("type")
        if kind == "block":
            return walk(node.get("children", []), states)
        if kind == "loop":
            # A single static walk identifies *possible* assignments and errors
            # inside the body. Do not promote that pass to a post-loop value:
            # zero/multiple iterations, condition changes and VAR side effects
            # cannot be established from syntax alone. Existing assignments
            # are conservatively invalidated across this unknown boundary.
            tagged = []
            for state in states:
                branch = fork(state)
                branch["path"].append({
                    "loop": node.get("loop_kind"),
                    "condition": node.get("condition", ""),
                    "iteration_count_verified": False,
                })
                tagged.append(branch)
            walk(node.get("body"), compact(tagged))
            for state in states:
                invalidated = sorted(state["values"])
                state["values"].clear()
                events.append({
                    "kind": "loop_iteration_invalidation",
                    "line": node.get("line_start", 1),
                    "source_file": source_file,
                    "loop_kind": node.get("loop_kind"),
                    "condition": node.get("condition", ""),
                    "invalidated": invalidated,
                    "path": list(state["path"]),
                    "iteration_count_verified": False,
                    "runtime_executed": False,
                })
            return states
        if kind == "statement":
            statement_line = int(node.get("line_start", 1))
            statement_source = str(node.get("source", ""))
            if _is_terminal_statement(statement_source):
                terminated_path_count += sum(state.get("path_count", 1)
                                             for state in states)
                events.extend({
                    "kind": "terminal_statement",
                    "operation": "EXIT" if statement_source.lstrip().upper().startswith("EXIT")
                                 else "ERROR_OR_FIELDERROR",
                    "line": statement_line, "source_file": source_file,
                    "path": list(state["path"]), "runtime_executed": False,
                } for state in states)
                # No successor can inherit assignment values on a path that
                # unconditionally exits/errors. The IF false/ELSE path survives
                # independently in the enclosing branch walker.
                return []

            mapped_effects = (call_effects or {}).get(statement_line, [])
            has_call = bool(_CALL.search(statement_source))
            explicit_assignment = _assignment(statement_source, statement_line, source_file)
            known_record_call = has_call and _is_known_record_method_call(statement_source)
            for state in states:
                if mapped_effects and has_call:
                    # A recognized call may mutate VAR arguments. Invalidate prior
                    # facts first, then restore only the explicit effects mapped from
                    # the selected callee; all other state remains unknown.
                    invalidated = list(state["values"])
                    state["values"].clear()
                    if invalidated:
                        events.append({
                            "kind": "interprocedural_call_invalidation",
                            "line": statement_line,
                            "source": statement_source,
                            "invalidated": invalidated,
                            "path": list(state["path"]),
                            "source_file": source_file,
                        })
                    for effect in mapped_effects:
                        target = str(effect.get("target", "")).strip()
                        expression = str(effect.get("expression", "")).strip()
                        if not target or not expression:
                            continue
                        assignment = {
                            "target": target,
                            "target_key": _key(target),
                            "expression": expression,
                            "line": statement_line,
                            "source_file": effect.get("callee_source_file", "<callee>"),
                            "kind": "explicit_assignment",
                            "evaluated": False,
                            "expression_references": _expression_references(expression),
                            "interprocedural": True,
                            "callee_line": effect.get("callee_line"),
                            "callee_parameter": effect.get("callee_parameter"),
                            "mapping": effect.get("mapping"),
                        }
                        state["values"][assignment["target_key"]] = assignment
                        events.append({
                            **assignment,
                            "kind": "interprocedural_var_mutation",
                            "path": list(state["path"]),
                        })
                    continue
                assignment = dict(explicit_assignment) if explicit_assignment else None
                if assignment:
                    if _contains_possible_mutating_call(assignment["expression"]):
                        invalidated = list(state["values"])
                        state["values"].clear()
                        if invalidated:
                            events.append({
                                "kind": "unknown_call_invalidation",
                                "line": node.get("line_start", 1),
                                "source": node.get("source", ""),
                                "invalidated": invalidated,
                                "path": list(state["path"]),
                                "source_file": source_file,
                            })
                    if assignment["reads_previous_target"]:
                        previous = state["values"].get(assignment["target_key"])
                        assignment["previous_target_assignment"] = (
                            {k: v for k, v in previous.items()
                             if k not in {"expression_references", "previous_target_assignment"}}
                            if previous else None)
                        assignment["previous_target_dependency_chain"] = (
                            _dependency_chain(previous, state["values"])
                            if previous else [])
                        assignment["value_change"] = {
                            "operator": assignment["assignment_operator"],
                            "operand": assignment["rhs_expression"],
                            "previous_value_required": True,
                            "operand_value_known": False,
                            "runtime_result_verified": False,
                        }
                    state["values"][assignment["target_key"]] = assignment
                    events.append({**assignment, "path": list(state["path"])})
                elif has_call:
                    statement_source = str(node.get("source", ""))
                    # Built-in Record methods do not mutate unrelated scalar locals.
                    # Unknown/custom procedure calls remain conservative invalidators.
                    if known_record_call:
                        continue
                    # C/AL procedures can mutate VAR parameters; without signatures,
                    # invalidate all known values rather than preserve stale facts.
                    invalidated = list(state["values"])
                    state["values"].clear()
                    if invalidated:
                        events.append({
                            "kind": "unknown_call_invalidation",
                            "line": node.get("line_start", 1),
                            "source": node.get("source", ""),
                            "invalidated": invalidated,
                            "path": list(state["path"]),
                            "source_file": source_file,
                        })
            return states
        if kind == "if":
            alternatives = []
            condition = str(node.get("condition", ""))
            condition_references = _expression_references(condition)
            for state in states:
                refs = []
                for name in condition_references:
                    key = _key(name)
                    value = state["values"].get(key)
                    if value and all(x["target_key"] != key for x in refs):
                        refs.append({**value, "referenced_as": name,
                                      "dependency_chain": _dependency_chain(value, state["values"])})
                alternatives.append({
                    "path": list(state["path"]),
                    "known_assignments": refs,
                    "unresolved_references": [
                        name for name in condition_references
                        if _key(name) not in state["values"]
                    ],
                })
            node["assignment_context"] = {
                "alternatives": alternatives,
                "state": "path_specific" if len(alternatives) == 1 else "multiple_incoming_paths",
                "runtime_evaluated": False,
                "meaning": "latest explicit assignments visible on each static source path; expressions are not evaluated",
            }
            true_states, false_states = [], []
            for state in states:
                t, f = fork(state), fork(state)
                t["path"].append({"if": node.get("condition", ""), "outcome": True})
                f["path"].append({"if": node.get("condition", ""), "outcome": False})
                true_states.append(t)
                false_states.append(f)
            after_true = walk(node.get("true_branch"), true_states)
            after_false = walk(node.get("false_branch"), false_states) if node.get("false_branch") is not None else false_states
            return compact(after_true + after_false)
        if kind == "case":
            arms = [(f'{node.get("expression", "")} IN ({a.get("labels", "")})', a.get("body"))
                    for a in node.get("arms", [])]
            if node.get("default") is not None:
                arms.append((f'{node.get("expression", "")} unmatched', node.get("default")))
            elif arms:
                arms.append((f'{node.get("expression", "")} unmatched', None))
            branched = []
            for state in states:
                for predicate, body in arms:
                    branch = fork(state)
                    branch["path"].append({"case": predicate})
                    branched.extend(walk(body, [branch]))
            return compact(branched or states)
        return states

    final_states = walk(nodes, [{"values": {}, "path": [], "path_count": 1}])
    return {
        "analysis": "path_sensitive_static_assignment_flow",
        "runtime_evaluated": False,
        "events": events,
        "final_path_count": sum(state.get("path_count", 1) for state in final_states),
        "terminated_path_count": terminated_path_count,
        "retained_path_state_count": len(final_states),
        "max_path_states": max_path_states,
        "max_observed_path_states": max_observed_states,
        "path_compaction_count": compaction_count,
        "compacted_path_count": compacted_path_count,
        "loop_unknown_iteration_count": sum(
            event.get("kind") == "loop_iteration_invalidation"
            for event in events),
        "loop_postcondition_verified": not any(
            event.get("kind") == "loop_iteration_invalidation"
            for event in events),
        "limitations": [
            "Simple explicit := and compound +=, -=, *=, /= assignments are tracked symbolically; no numeric result is inferred.",
            "Assignment expressions are preserved symbolically and are never evaluated.",
            "Unknown procedure calls invalidate all tracked values because VAR mutation cannot be ruled out; recognized calls restore only explicitly mapped VAR effects.",
            "Only built-in numeric functions are treated as nonmutating inside assignments; user-defined or unresolved functions still invalidate tracked prior values.",
            "Interprocedural parameter/return flow, WITH scope, implicit database changes and trigger side effects are not modeled.",
            "A static path is a syntactic possibility, not proof that NAV executed it.",
            "REPEAT, WHILE and FOR loops are inspected for possible effects; unknown iteration counts invalidate post-loop assignments, never proving final values.",
            "Unconditional EXIT/ERROR/FIELDERROR terminate only their syntactically reached static path; runtime predicate values remain unknown.",
            "When path counts exceed max_path_states, groups of paths are merged and only assignments common to every path in a group are retained.",
        ],
    }
