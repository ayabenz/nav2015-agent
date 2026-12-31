"""Conservative direct-call argument binding for NAV C/AL source exports.

This module reports syntactic call-site bindings only. It does not execute code,
resolve dynamic dispatch, or infer runtime values.
"""
from __future__ import annotations

import re
import sqlite3
from functools import lru_cache
from typing import Any

from .parser import parse_nav_text, split_objects


_CALL = re.compile(
    r'(?P<receiver>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
    r'(?P<procedure>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)\s*\(',
    re.I,
)

_CALL_NO_ARGS = re.compile(
    r'(?P<receiver>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)\s*\.\s*'
    r'(?P<procedure>"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)'
    r'(?=\s*(?:[;,\)\]\r\n]|$|THEN\b|ELSE\b|DO\b))',
    re.I,
)
_VAR = re.compile(
    r'(?m)^\s*(?:"(?P<quoted>[^"]+)"|(?P<name>[A-Za-z_][A-Za-z0-9_ ./-]*?))'
    r'(?:@\d+)?\s*:\s*(?P<type>Record\s+\d+|Boolean|Integer|Codeunit\s+\d+)\s*;',
    re.I,
)


def _split_args(value: str) -> list[str]:
    args, current = [], []
    depth, quoted = 0, False
    i = 0
    while i < len(value):
        ch = value[i]
        if ch == "'":
            if quoted and i + 1 < len(value) and value[i + 1] == "'":
                current.extend([ch, value[i + 1]])
                i += 2
                continue
            quoted = not quoted
        elif not quoted:
            if ch in "([{":
                depth += 1
            elif ch in ")]}":
                depth = max(0, depth - 1)
            elif ch == "," and depth == 0:
                args.append("".join(current).strip())
                current = []
                i += 1
                continue
        current.append(ch)
        i += 1
    if current or value.strip():
        args.append("".join(current).strip())
    return args


def _mask_non_code(source: str) -> str:
    """Mask C/AL strings and comments, preserving structural NAV braces and offsets."""
    chars = list(source)
    for pattern in (r"'(?:''|[^'])*'", r"//[^\n]*", r"\{[^{}]*\}"):
        for match in re.finditer(pattern, source):
            if pattern.startswith(r"\{"):
                start_line = source.rfind("\n", 0, match.start()) + 1
                end_line = source.find("\n", match.end())
                if end_line < 0:
                    end_line = len(source)
                structural = (
                    "\n" in match.group(0)
                    and not source[start_line:match.start()].strip()
                    and not source[match.end():end_line].strip()
                )
                if structural:
                    continue
            for pos in range(match.start(), match.end()):
                if chars[pos] != "\n":
                    chars[pos] = " "
    return "".join(chars)


def _calls(source: str):
    """Yield qualified calls, including NAV no-argument calls without parentheses."""
    masked = _mask_non_code(source)
    qualified_spans: set[tuple[int, int]] = set()
    for match in _CALL.finditer(masked):
        depth, i = 1, match.end()
        while i < len(masked) and depth:
            if masked[i] == "(":
                depth += 1
            elif masked[i] == ")":
                depth -= 1
            i += 1
        if depth == 0:
            qualified_spans.add((match.start(), match.end()))
            yield match, _split_args(source[match.end():i - 1])
    # Qualified and no-argument patterns begin at receiver boundaries.
    # Preserve overlapping-span exclusion using a sorted interval sweep.
    spans = sorted(qualified_spans)
    span_index = 0
    span_end = -1
    for match in _CALL_NO_ARGS.finditer(masked):
        while span_index < len(spans) and spans[span_index][0] <= match.start():
            span_end = max(span_end, spans[span_index][1])
            span_index += 1
        if match.start() < span_end:
            continue
        yield match, []


def _object(source: str, source_file: str) -> tuple[dict[str, Any], str]:
    objects = split_objects(source)
    if len(objects) != 1:
        raise ValueError(f"{source_file}: expected exactly one NAV object, found {len(objects)}")
    _, block = objects[0]
    # Normalize object section headers in indented snippets. The OBJECT header
    # itself is often unindented, so textwrap.dedent cannot detect this layout.
    block = re.sub(
        r"(?m)^[ \t]+(OBJECT-PROPERTIES|PROPERTIES|FIELDS|KEYS|FIELDGROUPS|CONTROLS|ACTIONS|CODE|REQUESTPAGE|DATAITEMS|ELEMENTS)\s*$",
        r"  \1",
        block,
    )
    return parse_nav_text(block, source_file), block


def _record_types(parsed: dict[str, Any], block: str,
                  line: int | None = None) -> dict[str, str]:
    """Resolve global and active local C/AL types without procedure leakage."""
    from .parser import VAR_RE, _parse_parameters
    procedures = parsed.get("procedures", [])
    first_proc = min((int(p["line_start"]) for p in procedures), default=2**31 - 1)
    types: dict[str, str] = {}

    def normalize(value: str) -> str:
        m = re.fullmatch(r"\s*Record\s+(\d+)\s*", value, re.I)
        return f"Table {m.group(1)}" if m else value.strip().title()

    for item in parsed.get("variables", []):
        if int(item.get("line", 2**31 - 1)) < first_proc:
            types[str(item["name"]).casefold()] = normalize(str(item.get("data_type", "")))

    current = [p for p in procedures if line is not None
               and int(p["line_start"]) <= line <= int(p["line_end"])]
    if len(current) == 1:
        proc = current[0]
        signature = next((s for s in proc["raw"].splitlines()
                          if re.match(r"^\s*(?:LOCAL\s+)?PROCEDURE\b", s, re.I)), "")
        for item in proc.get("parameters") or _parse_parameters(signature):
            types[str(item["name"]).casefold()] = normalize(str(item.get("data_type", "")))
        for decl_line in proc["raw"].split("BEGIN", 1)[0].splitlines():
            m = VAR_RE.match(decl_line)
            if m:
                name = (m.group(1) or m.group(2) or "").strip()
                if name:
                    types[name.casefold()] = normalize(m.group(4))
    elif line is not None:
        prefix = "\n".join(block.splitlines()[:line])
        triggers = list(re.finditer(r"\bOn[A-Za-z0-9]+\s*=", prefix, re.I))
        if triggers:
            region = prefix[triggers[-1].start():].split("BEGIN", 1)[0]
            for decl_line in region.splitlines():
                m = VAR_RE.match(decl_line)
                if m:
                    name = (m.group(1) or m.group(2) or "").strip()
                    if name:
                        types[name.casefold()] = normalize(m.group(4))

    table_no = re.search(r"\bTableNo\s*=\s*(\d+)", block, re.I)
    if table_no:
        types.setdefault("rec", f"Table {table_no.group(1)}")
    if parsed.get("object", {}).get("type", "").casefold() == "table":
        types.setdefault("rec", f"Table {parsed['object']['id']}")
    return types

@lru_cache(maxsize=16)
def _cached_mask(source: str) -> str:
    return _mask_non_code(source)


def _unqualified_procedure_calls(source: str, procedure_name: str) -> list[dict[str, Any]]:
    """Find exact unqualified calls to a same-object C/AL procedure."""
    token = procedure_name.strip('"')
    pattern = re.compile(
        rf'(?<![\w.@"])("?{re.escape(token)}"?) (?![\w@"])'.replace(" ", ""),
        re.I,
    )
    masked = _cached_mask(source)
    results: list[dict[str, Any]] = []
    for match in pattern.finditer(masked):
        line_start = masked.rfind("\n", 0, match.start()) + 1
        prefix = masked[line_start:match.start()]
        if re.search(r"\b(?:LOCAL\s+)?PROCEDURE\s*$", prefix, re.I):
            continue
        cursor = match.end()
        while cursor < len(masked) and masked[cursor].isspace():
            cursor += 1
        actuals: list[str] = []
        if cursor < len(masked) and masked[cursor] == "(":
            depth, index = 1, cursor + 1
            while index < len(masked) and depth:
                if masked[index] == "(":
                    depth += 1
                elif masked[index] == ")":
                    depth -= 1
                index += 1
            if depth:
                continue
            actuals = _split_args(source[cursor + 1:index - 1])
        else:
            tail = masked[cursor:cursor + 16]
            if not (
                cursor == len(masked)
                or masked[cursor] in ";\r\n"
                or re.match(r"(?:THEN|ELSE|DO)\b", tail, re.I)
            ):
                continue
        results.append({
            "procedure": token,
            "receiver": None,
            "actuals": actuals,
            "start": match.start(),
            "evidence": "same_object_unqualified_call_syntax",
        })
    return results


def analyze_direct_call_bindings(
    caller_source: str,
    callee_source: str,
    callee_procedure: str,
    caller_file: str = "<caller>",
    callee_file: str = "<callee>",
    _parsed_cache: dict[tuple[str, int], tuple[dict[str, Any], str]] | None = None,
    _calls_cache: dict[tuple[str, int], list[tuple[re.Match, list[str]]]] | None = None,
) -> dict[str, Any]:
    """Bind caller actual arguments to one callee procedure's formal parameters."""
    parsed_cache = _parsed_cache if _parsed_cache is not None else {}
    caller_key = (caller_file, hash(caller_source))
    callee_key = (callee_file, hash(callee_source))
    if caller_key not in parsed_cache:
        parsed_cache[caller_key] = _object(caller_source, caller_file)
    if callee_key not in parsed_cache:
        parsed_cache[callee_key] = _object(callee_source, callee_file)
    caller, caller_block = parsed_cache[caller_key]
    callee, _ = parsed_cache[callee_key]
    targets = [p for p in callee.get("procedures", [])
               if p["name"].casefold() == callee_procedure.casefold()]
    if len(targets) != 1:
        raise ValueError(f"Expected one callee procedure {callee_procedure!r}; found {len(targets)}")
    target = targets[0]
    target_object = f"{callee['object']['type']} {callee['object']['id']}"
    bindings = []
    calls_cache = _calls_cache if _calls_cache is not None else {}
    calls_key = (caller_file, hash(caller_block))
    if calls_key not in calls_cache:
        calls_cache[calls_key] = list(_calls(caller_block))
    call_candidates = [
        {
            "procedure": match.group("procedure").strip('"'),
            "receiver": match.group("receiver").strip('"'),
            "actuals": actuals,
            "start": match.start(),
            "evidence": "direct_static_call_syntax",
        }
        for match, actuals in calls_cache[calls_key]
    ]
    # NAV C/AL permits unqualified calls to procedures in the same object,
    # including no-parentheses statements such as GetLocation;.
    # Cross-object unqualified/WITH calls are deliberately not inferred.
    same_object = (
        caller["object"]["type"].casefold() == callee["object"]["type"].casefold()
        and int(caller["object"]["id"]) == int(callee["object"]["id"])
    )
    if same_object:
        call_candidates.extend(_unqualified_procedure_calls(caller_block, callee_procedure))

    for candidate in call_candidates:
        if candidate["procedure"].casefold() != callee_procedure.casefold():
            continue
        site_line = caller_block.count("\n", 0, candidate["start"]) + 1
        receiver_types = _record_types(caller, caller_block, site_line)
        receiver = candidate.get("receiver")
        if receiver:
            receiver_type = receiver_types.get(receiver.casefold())
            if receiver_type != target_object:
                continue
        elif not same_object:
            continue
        actuals = candidate["actuals"]
        formals = target.get("parameters", [])
        # A syntactically found CALL is not an executable argument binding
        # when its arity contradicts the callee declaration.
        valid_arity = len(actuals) == len(formals)
        mapped = []
        for index, formal in enumerate(formals):
            if index >= len(actuals):
                mapped.append({
                    "parameter": formal["name"], "state": "missing_argument",
                    "formal_type": formal["data_type"], "by_reference": formal["by_reference"],
                })
                continue
            actual = actuals[index]
            declared_type = receiver_types.get(actual.strip('"').casefold())
            record_type = (declared_type if declared_type and
                           declared_type.startswith("Table ") else None)
            literal = actual.upper() in {"TRUE", "FALSE"}
            formal_record = re.search(r"\bRecord\s+(\d+)", formal["data_type"], re.I)
            mapped.append({
                "parameter": formal["name"],
                "formal_type": formal["data_type"],
                "by_reference": formal["by_reference"],
                "argument": actual,
                "argument_record_type": record_type,
                "argument_declared_type": declared_type,
                "type_match": (
                    declared_type == f"Table {formal_record.group(1)}"
                    if formal_record and declared_type
                    else ("compatible_literal" if literal and formal["data_type"].casefold() == "boolean"
                          else (declared_type == formal["data_type"].strip().title()
                                if declared_type else "unresolved"))
                ),
                "binding_kind": "record_variable" if record_type else (
                    "boolean_literal" if literal else "symbolic_expression"
                ),
                "runtime_value_known": False,
            })
        bindings.append({
            "caller_object": f"{caller['object']['type']} {caller['object']['id']}",
            "caller_object_name": caller["object"]["name"],
            "callee_procedure": target["name"],
            "receiver": receiver,
            "line": site_line,
            "arguments": mapped,
            "argument_count_valid": valid_arity,
            "source_file": caller_file,
            "evidence": candidate["evidence"],
            "runtime_evaluated": False,
        })
    return {
        "analysis": "direct_interprocedural_argument_binding",
        "callee": f"{callee['object']['type']} {callee['object']['id']}.{target['name']}",
        "formal_parameters": target.get("parameters", []),
        "call_sites": bindings,
        "runtime_evaluated": False,
        "limitations": [
            "Direct receiver.Procedure(...) calls, qualified no-argument calls, and same-object unqualified procedure calls are recognized.",
            "Cross-object WITH-scoped or unqualified calls, dynamic dispatch and indirect callbacks are not resolved.",
            "Argument expressions are preserved symbolically; no runtime value is inferred.",
            "VAR parameters are marked by-reference; conditional and nested side effects are not fully propagated.",
            "Source line numbers are relative to the supplied caller export.",
        ],
    }



@lru_cache(maxsize=8192)
def _simple_boolean_condition(condition: str, formal: str) -> bool | None:
    """Return True for a positive formal predicate, False for its negation."""
    text = re.sub(r"\s+", "", condition).casefold()
    name = re.escape(re.sub(r"\s+", "", formal).casefold())
    positive = [
        rf"^{name}$", rf"^{name}=true$", rf"^{name}<>false$",
        rf"^true={name}$", rf"^false<>{name}$",
    ]
    negative = [
        rf"^not{name}$", rf"^{name}=false$", rf"^{name}<>true$",
        rf"^false={name}$", rf"^true<>{name}$",
    ]
    if any(re.fullmatch(pattern, text) for pattern in positive):
        return True
    if any(re.fullmatch(pattern, text) for pattern in negative):
        return False
    return None


def annotate_callsite_boolean_branches(nodes: list[dict[str, Any]],
                                       binding: dict[str, Any]) -> None:
    """Annotate callee IF nodes specialized by Boolean literals at known call sites.

    This does not rewrite or remove branches. It records which outcome is
    compatible with each syntactic call-site literal.
    """
    def walk(value: Any, site: dict[str, Any], bool_args: dict[str, bool]) -> None:
        if isinstance(value, list):
            for item in value:
                walk(item, site, bool_args)
        elif isinstance(value, dict):
            if value.get("type") == "if":
                condition = str(value.get("condition", ""))
                for formal, actual in bool_args.items():
                    polarity = _simple_boolean_condition(condition, formal)
                    if polarity is None:
                        continue
                    selected = actual if polarity else not actual
                    value.setdefault("call_site_specializations", []).append({
                        "caller_object": site.get("caller_object"),
                        "caller_source_file": site.get("source_file"),
                        "call_site_line": site.get("line"),
                        "formal_parameter": formal,
                        "actual_argument": "TRUE" if actual else "FALSE",
                        "condition": condition,
                        "compatible_if_outcome": bool(selected),
                        "incompatible_if_outcome": not bool(selected),
                        "evidence": "direct_call_boolean_literal",
                        "runtime_evaluated": False,
                    })
            for child in value.values():
                if isinstance(child, (dict, list)):
                    walk(child, site, bool_args)

    for site in binding.get("call_sites", []):
        bool_args = {
            arg["parameter"]: arg["argument"].upper() == "TRUE"
            for arg in site.get("arguments", [])
            if arg.get("type_match") == "compatible_literal"
            and arg.get("formal_type", "").casefold() == "boolean"
            and arg.get("argument", "").upper() in {"TRUE", "FALSE"}
        }
        if bool_args:
            walk(nodes, site, bool_args)

def _resolve_boolean_path(path: list[dict[str, Any]],
                          bool_args: dict[str, bool]) -> str:
    """Classify a mutation path against known Boolean call arguments.

    Returns compatible when every predicate is resolved and matches, impossible
    when at least one resolved predicate conflicts, otherwise unresolved.
    """
    unresolved = False
    for step in path:
        condition = step.get("if")
        outcome = step.get("outcome")
        if condition is None or not isinstance(outcome, bool):
            unresolved = True
            continue
        matched = [
            (formal, _simple_boolean_condition(str(condition), formal))
            for formal in bool_args
        ]
        matched = [(formal, polarity) for formal, polarity in matched
                   if polarity is not None]
        if not matched:
            unresolved = True
            continue
        # If multiple formals syntactically match, require all to agree.
        for formal, polarity in matched:
            selected = bool_args[formal] if polarity else not bool_args[formal]
            if selected != outcome:
                return "impossible"
    return "unresolved" if unresolved else "compatible"


def build_caller_var_effect_map(binding: dict[str, Any]) -> dict[int, list[dict[str, Any]]]:
    """Map call-site-compatible explicit callee VAR assignments to caller variables.

    Conditional mutations are propagated as definite only when all path predicates
    are resolved by Boolean literals supplied at that exact call site. Paths with
    unknown predicates remain unpropagated; incompatible paths are discarded.
    """
    result: dict[int, list[dict[str, Any]]] = {}
    unresolved_targets: dict[int, set[str]] = {}
    simple_name = re.compile(r'^(?:"[^"]+"|[A-Za-z_][A-Za-z0-9_@]*)$')
    for site in binding.get("call_sites", []):
        line = int(site.get("line", 0))
        if line <= 0 or site.get("argument_count_valid") is False:
            continue
        bool_args = {
            arg["parameter"]: arg["argument"].upper() == "TRUE"
            for arg in site.get("arguments", [])
            if arg.get("type_match") == "compatible_literal"
            and arg.get("formal_type", "").casefold() == "boolean"
            and arg.get("argument", "").upper() in {"TRUE", "FALSE"}
        }
        for effect_group in site.get("var_parameter_effects", []):
            actual = str(effect_group.get("caller_argument", "")).strip()
            # C/AL VAR arguments must denote writable variables, not
            # Boolean literals or special values that happen to be identifiers.
            if (not simple_name.fullmatch(actual)
                    or actual.upper() in {"TRUE", "FALSE"}):
                continue
            bound_arg = next((
                arg for arg in site.get("arguments", [])
                if str(arg.get("parameter", "")).casefold()
                == str(effect_group.get("parameter", "")).casefold()), None)
            # An explicitly mismatching Record type is not a valid VAR alias.
            # Older callers without argument metadata keep their existing
            # conservatively symbolic behavior; they are not runtime proof.
            if bound_arg is not None and (
                bound_arg.get("by_reference") is False
                or (re.search(r"\bRecord\s+\d+", str(bound_arg.get("formal_type", "")), re.I)
                    and bound_arg.get("type_match") is not True)
            ):
                continue
            formal = str(effect_group.get("parameter", "")).strip()
            prefix = formal.casefold()
            for mutation in effect_group.get("mutations", []):
                path = mutation.get("path") or []
                path_state = _resolve_boolean_path(path, bool_args)
                if path_state == "impossible":
                    continue
                target = str(mutation.get("target", "")).strip()
                if target.casefold() == prefix:
                    caller_target, mapping = actual, "var_scalar_argument"
                elif target.casefold().startswith(prefix + "."):
                    caller_target, mapping = actual + target[len(formal):], "var_record_field_argument"
                else:
                    continue
                if path_state != "compatible":
                    # An unresolved callee path can overwrite an otherwise
                    # unconditional assignment. Never retain the earlier
                    # value as definitely surviving that callsite.
                    unresolved_targets.setdefault(line, set()).add(
                        re.sub(r"\s+", "", caller_target).casefold())
                    continue
                result.setdefault(line, []).append({
                    "target": caller_target,
                    "expression": mutation.get("expression", ""),
                    "callee_line": mutation.get("line"),
                    "callee_source_file": mutation.get("source_file"),
                    "callee_parameter": formal,
                    "mapping": mapping,
                    "conditional": False,
                    "path_specialization": "call_site_boolean_arguments" if path else "unconditional",
                    "callee_path": path,
                    "runtime_evaluated": False,
                })
    # One callsite can carry multiple syntactically compatible candidate
    # assignments to the same VAR target. Without complete callee ordering and
    # path feasibility, last-write-wins here fabricates a definite outcome.
    # Keep unambiguous duplicates only, and expose no certainty from conflicts.
    for line, effects in list(result.items()):
        by_target: dict[str, list[dict[str, Any]]] = {}
        for item in effects:
            by_target.setdefault(re.sub(r"\s+", "", item["target"]).casefold(), []).append(item)
        selected = []
        for target_key, group in by_target.items():
            if target_key in unresolved_targets.get(line, set()):
                continue
            expressions = {
                re.sub(r"\s+", "", str(item["expression"])).casefold()
                for item in group
            }
            if len(expressions) == 1:
                selected.append(group[0])
        if selected:
            result[line] = selected
        else:
            del result[line]
    return result

def _compose_bounded_transitive_var_candidates(
    edges: list[dict[str, Any]], *, max_hops: int = 4, max_effects: int = 64,
) -> dict[str, Any]:
    """Propagate *possible* source-bound VAR field effects across CALL chains.

    Each hop must bind an exact Record VAR formal to a statically typed actual.
    No branch feasibility, trigger execution, or final assignment is asserted.
    Cycles and budgets stay visible rather than silently truncating evidence.
    """
    by_caller: dict[str, list[dict[str, Any]]] = {}
    for edge in edges:
        by_caller.setdefault(str(edge["graph_caller"]).casefold(), []).append(edge)
    gaps: set[str] = set()
    accumulated = 0

    def direct_candidates(edge: dict[str, Any]) -> list[dict[str, Any]]:
        result = edge.get("source_bound_var_effects") or {}
        if result.get("status") != "static_candidates":
            if result.get("status") not in {None, "static_candidates"}:
                gaps.add("callee_effects_" + str(result.get("status")))
            return []
        return [{
            "target": item["target"], "expression": item.get("expression", ""),
            "source_line": item.get("callee_line"),
            "source_file": item.get("callee_source_file"),
            "path": [edge["graph_caller"], edge["graph_callee"]],
            "status": "Possible", "runtime_evaluated": False,
            "final_value_verified": False,
        } for effects in result.get("mapped_effects", {}).values()
          for item in effects if item.get("target")]

    def inherited(parent: dict[str, Any], child: dict[str, Any],
                  candidate: dict[str, Any]) -> list[dict[str, Any]]:
        """Map a child effect on the parent's callee VAR into parent caller."""
        target = str(candidate["target"]).strip()
        matches = []
        for site in parent.get("call_sites", []):
            if site.get("argument_count_valid") is not True:
                gaps.add("invalid_call_arity")
                continue
            for arg in site.get("arguments", []):
                formal = str(arg.get("parameter", "")).strip()
                actual = str(arg.get("argument", "")).strip()
                if not formal or not (target.casefold() == formal.casefold()
                                      or target.casefold().startswith(formal.casefold() + ".")):
                    continue
                # Record fields require an exact Record VAR alias; scalar
                # assignments may cross hops only through an exact typed VAR.
                is_record = bool(re.search(
                    r"\bRecord\s+\d+\b", str(arg.get("formal_type", "")), re.I))
                is_field = target.casefold() != formal.casefold()
                if (arg.get("by_reference") is not True
                        or arg.get("type_match") is not True
                        or (is_field and not is_record)
                        or not re.fullmatch(r'[A-Za-z_][A-Za-z0-9_@]*', actual)):
                    gaps.add("unresolved_transitive_var_alias")
                    continue
                # Keep callsite-specific provenance when the same edge has
                # multiple call sites. Guards are static path hypotheses; they
                # cannot certify runtime feasibility or a definite VAR write.
                matches.append({
                    **candidate,
                    "target": actual + target[len(formal):],
                    "path": [parent["graph_caller"], *candidate["path"]],
                    "caller_callsite_line": site.get("line"),
                    "caller_guard_paths": site.get("caller_cfg_guards", []),
                    "caller_guard_status": site.get(
                        "caller_cfg_guard_status", "unresolved"),
                    "caller_source_file": site.get("source_file"),
                    "guard_lineage": [{
                        "caller": parent["graph_caller"],
                        "callee": parent["graph_callee"],
                        "line": site.get("line"),
                        "paths": site.get("caller_cfg_guards", []),
                        "status": site.get("caller_cfg_guard_status", "unresolved"),
                        "source_file": site.get("source_file"),
                        "runtime_evaluated": False,
                    }, *candidate.get("guard_lineage", [])],
                    "joint_path_feasibility_verified": False,
                    "status": "Possible",
                    "final_value_verified": False,
                    "runtime_evaluated": False,
                })
        return matches

    def descendants(parent: dict[str, Any], ancestry: frozenset[str],
                    hops: int) -> list[dict[str, Any]]:
        nonlocal accumulated
        if hops >= max_hops:
            if by_caller.get(str(parent["graph_callee"]).casefold()):
                gaps.add("transitive_depth_budget")
            return []
        candidates = []
        for child in by_caller.get(str(parent["graph_callee"]).casefold(), []):
            if child["graph_callee"].casefold() in ancestry:
                gaps.add("transitive_cycle")
                continue
            nested = direct_candidates(child)
            nested.extend(descendants(child,
                                      ancestry | {child["graph_callee"].casefold()},
                                      hops + 1))
            for candidate in nested:
                mapped = inherited(parent, child, candidate)
                for item in mapped:
                    if accumulated >= max_effects:
                        gaps.add("transitive_effect_budget")
                        return candidates
                    candidates.append(item)
                    accumulated += 1
        return candidates

    for edge in edges:
        chain = descendants(edge, frozenset({
            edge["graph_caller"].casefold(), edge["graph_callee"].casefold()}), 1)
        # Dedupe identical source lineage; do not collapse differing paths.
        distinct = {}
        for item in chain:
            key = (item["target"].casefold(), item.get("expression"),
                   tuple(item["path"]), item.get("source_line"),
                   item.get("caller_callsite_line"),
                   repr(item.get("guard_lineage")))
            distinct[key] = item
        edge["possible_transitive_var_effects"] = list(distinct.values())
    return {
        "analysis": "bounded_source_bound_transitive_var_candidates",
        "effect_count": sum(len(e["possible_transitive_var_effects"]) for e in edges),
        "max_hops": max_hops,
        "max_effects": max_effects,
        "coverage_gaps": sorted(gaps),
        "causal_claim_verified": False,
        "runtime_evaluated": False,
    }


def _annotate_callsite_cfg_guards(caller_proc: dict[str, Any],
                                  sites: list[dict[str, Any]]) -> None:
    """Attach syntactic IF/CASE/loop guards to source-identified CALL sites.

    The guard is a path hypothesis, not evidence of runtime reachability.
    Incomplete C/AL syntax stays unresolved instead of inventing a path.
    """
    from .control_flow import analyze_control_flow
    raw = str(caller_proc.get("raw", ""))
    lines = raw.splitlines()
    begin = next((i for i, line in enumerate(lines)
                  if re.search(r"\bBEGIN\b", line, re.I)), None)
    if begin is None:
        for site in sites:
            site["caller_cfg_guards"] = []
            site["caller_cfg_guard_status"] = "unresolved_no_BEGIN"
        return
    analyzed = analyze_control_flow(
        "\n".join(lines[begin:]),
        line_offset=int(caller_proc.get("line_start", 1)) + begin - 1,
    )

    def paths(node: Any, line: int, guards: list[dict[str, Any]]) -> list[list[dict[str, Any]]]:
        if isinstance(node, list):
            out = []
            for item in node:
                out.extend(paths(item, line, guards))
            return out
        if not isinstance(node, dict):
            return []
        kind = node.get("type")
        if kind == "statement":
            if int(node.get("line_start", -1)) <= line <= int(node.get("line_end", -1)):
                return [list(guards)]
            return []
        if kind == "block":
            return paths(node.get("children", []), line, guards)
        if kind == "if":
            guard = {"if": node.get("condition", ""),
                     "condition_line": node.get("line_start"),
                     "source_static": True}
            return (paths(node.get("true_branch"), line,
                          [*guards, {**guard, "outcome": True}])
                    + paths(node.get("false_branch"), line,
                            [*guards, {**guard, "outcome": False}]))
        if kind == "case":
            out = []
            for arm in node.get("arms", []):
                out.extend(paths(arm.get("body"), line, [
                    *guards, {"case": node.get("expression", ""),
                              "labels": arm.get("labels"), "source_static": True}]))
            out.extend(paths(node.get("default"), line, [
                *guards, {"case": node.get("expression", ""),
                          "labels": "ELSE", "source_static": True}]))
            return out
        if kind == "loop":
            return paths(node.get("body"), line, [
                *guards, {"loop": node.get("loop_kind"),
                          "condition": node.get("condition"),
                          "iteration_count_verified": False}])
        return []
    for site in sites:
        observed = paths(analyzed["nodes"], int(site["line"]), [])
        site["caller_cfg_guards"] = observed[:8]
        site["caller_cfg_guard_status"] = (
            "static_guard_paths" if observed and not analyzed["diagnostics"]
            else "unresolved_cfg_scope"
        )
        site["caller_execution_verified"] = False
        site["caller_guard_paths_truncated"] = len(observed) > 8


def discover_direct_call_bindings_from_graph(
    graph: sqlite3.Connection,
    source_catalog: dict[tuple[str, int], list[dict[str, Any]]],
    start: str,
    max_depth: int = 3,
    max_nodes: int = 1000,
    tables: dict[int, dict[str, Any]] | None = None,
    max_filter_call_depth: int = 2,
) -> dict[str, Any]:
    """Join graph CALL edges to direct bindings and bounded Record-filter effects."""
    from collections import deque

    if max_depth < 0:
        raise ValueError("max_depth must be zero or greater")
    if max_nodes < 1:
        raise ValueError("max_nodes must be at least 1")

    def object_key(node: str) -> tuple[str, int] | None:
        match = re.match(r"^(Table|Codeunit|Page|Report|XMLport|Query) (\d+)(?:\.| TRIGGERS$|$)", node, re.I)
        return (match.group(1).casefold(), int(match.group(2))) if match else None

    def procedure_name(node: str) -> str | None:
        match = re.match(r"^(?:Table|Codeunit|Page|Report|XMLport|Query) \d+\.(.+)$", node, re.I)
        return match.group(1) if match else None

    def unique_source(node: str) -> dict[str, Any] | None:
        key = object_key(node)
        if key is None:
            return None
        candidates = source_catalog.get(key, [])
        return candidates[0] if len(candidates) == 1 else None

    if object_key(start) is None:
        raise ValueError(f"Invalid start object/procedure node: {start}")
    starts = [start]
    if procedure_name(start) is None:
        starts.extend(row[0] for row in graph.execute(
            "SELECT node FROM procedures WHERE object_node=? COLLATE NOCASE ORDER BY node",
            (start,),
        ).fetchall())
        starts.append(f"{start} TRIGGERS")

    adjacency: dict[str, list[str]] = {}
    for src, dst in graph.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
        adjacency.setdefault(str(src), []).append(str(dst))

    queue = deque((node, 0) for node in starts)
    visited = set(starts)
    traversed: list[tuple[str, str, int]] = []
    truncated = False
    while queue:
        node, depth = queue.popleft()
        if depth >= max_depth:
            if adjacency.get(node):
                truncated = True
            continue
        for target in adjacency.get(node, []):
            traversed.append((node, target, depth + 1))
            if target not in visited:
                if len(visited) >= max_nodes:
                    truncated = True
                    continue
                visited.add(target)
                queue.append((target, depth + 1))

    results, unresolved, seen_edges = [], [], set()
    for caller_node, callee_node, depth in traversed:
        caller_proc, callee_proc = procedure_name(caller_node), procedure_name(callee_node)
        if not caller_proc or not callee_proc:
            continue
        edge_key = (caller_node.casefold(), callee_node.casefold())
        if edge_key in seen_edges:
            continue
        seen_edges.add(edge_key)
        caller_source, callee_source = unique_source(caller_node), unique_source(callee_node)
        if caller_source is None or callee_source is None:
            caller_key, callee_key = object_key(caller_node), object_key(callee_node)
            unresolved.append({
                "caller": caller_node, "callee": callee_node, "depth": depth,
                "status": "missing_or_ambiguous_source",
                "caller_candidate_count": len(source_catalog.get(caller_key, [])),
                "callee_candidate_count": len(source_catalog.get(callee_key, [])),
            })
            continue
        caller_parsed, _ = _object(caller_source["raw_block"], caller_source.get("source_path", "<caller>"))
        caller_procs = [p for p in caller_parsed.get("procedures", [])
                        if p["name"].casefold() == caller_proc.casefold()]
        callee_parsed, _ = _object(callee_source["raw_block"], callee_source.get("source_path", "<callee>"))
        callee_exists = any(p["name"].casefold() == callee_proc.casefold()
                            for p in callee_parsed.get("procedures", []))
        if len(caller_procs) != 1 or not callee_exists:
            unresolved.append({
                "caller": caller_node, "callee": callee_node, "depth": depth,
                "status": "procedure_source_not_resolved",
            })
            continue
        binding = analyze_direct_call_bindings(
            caller_source["raw_block"], callee_source["raw_block"], callee_proc,
            caller_source.get("source_path", "<caller>"),
            callee_source.get("source_path", "<callee>"),
        )
        proc = caller_procs[0]
        call_sites = [site for site in binding.get("call_sites", [])
                      if int(proc.get("line_start", 0)) <= int(site.get("line", -1))
                      <= int(proc.get("line_end", -1))]
        if call_sites:
            _annotate_callsite_cfg_guards(proc, call_sites)
            # A graph edge is a candidate. Only attach VAR/Record effects
            # when both sides' exact source and call argument binding exist.
            # Preserve a bounded analysis budget and explicitly disclose
            # missing work instead of implying every traversed edge was
            # causally verified.
            var_result = {"status": "budget_exhausted", "mapped_effects": {},
                          "potential_record_operations": [],
                          "runtime_evaluated": False}
            if len(results) < 32:
                from .var_mutation import analyze_var_parameter_mutations
                try:
                    mutation_summary = analyze_var_parameter_mutations(
                        callee_source["raw_block"], callee_proc,
                        callee_source.get("source_path", "<callee>"),
                        _parsed=callee_parsed,
                    )
                    var_parameters = {
                        item["parameter"].casefold(): item
                        for item in mutation_summary["var_parameters"]
                    }
                    potential_operations = []
                    for site in call_sites:
                        site["var_parameter_effects"] = []
                        if site.get("argument_count_valid") is False:
                            continue
                        for argument in site["arguments"]:
                            if not argument.get("by_reference"):
                                continue
                            item = var_parameters.get(
                                str(argument.get("parameter", "")).casefold())
                            if item is None:
                                continue
                            site["var_parameter_effects"].append({
                                "parameter": argument["parameter"],
                                "caller_argument": argument.get("argument"),
                                "mutation_state": item["mutation_state"],
                                "mutations": item["mutations"],
                                "propagation": "source_bound_symbolic",
                            })
                            if argument.get("type_match") is True:
                                for operation in item.get("potential_record_operations", []):
                                    potential_operations.append({
                                        **operation,
                                        "caller_argument": argument.get("argument"),
                                        "caller": caller_node,
                                        "callee": callee_node,
                                        "source_bound_alias": True,
                                        "runtime_executed": False,
                                    })
                    var_result = {
                        "status": "static_candidates",
                        "mapped_effects": build_caller_var_effect_map(
                            {"call_sites": call_sites}),
                        "potential_record_operations": potential_operations,
                        "runtime_evaluated": False,
                        "causal_claim_verified": False,
                    }
                except (ValueError, KeyError) as exc:
                    var_result = {
                        "status": "unresolved_callee_VAR_source",
                        "error_kind": type(exc).__name__,
                        "mapped_effects": {},
                        "potential_record_operations": [],
                        "runtime_evaluated": False,
                    }
            results.append({
                "graph_caller": caller_node, "graph_callee": callee_node,
                "depth": depth, "call_sites": call_sites,
                "source_bound_var_effects": var_result,
                "evidence": "dependency_graph_CALL_plus_direct_source_call",
                "runtime_evaluated": False,
            })
        else:
            unresolved.append({
                "caller": caller_node, "callee": callee_node, "depth": depth,
                "status": "graph_edge_without_resolved_direct_callsite",
                "evidence": "dependency_graph_CALL_only",
                "runtime_evaluated": False,
            })

    procedure_edges = [
        {"src": src, "dst": dst, "src_depth": depth - 1, "dst_depth": depth,
         "tree_edge": True}
        for src, dst, depth in traversed
        if procedure_name(src) and procedure_name(dst)
    ]
    from .trace_filters import analyze_trace_filter_edges
    filter_analysis = analyze_trace_filter_edges(
        procedure_edges, source_catalog, tables=tables or {},
        max_call_depth=max_filter_call_depth,
    )

    transitive = _compose_bounded_transitive_var_candidates(results)

    return {
        "transitive_var_analysis": transitive,
        "analysis": "graph_discovered_direct_call_bindings_and_filter_lineage",
        "start": start, "max_depth": max_depth, "max_nodes": max_nodes,
        "visited_node_count": len(visited), "call_edge_count": len(traversed),
        "resolved_call_edge_count": len(results), "unresolved_edge_count": len(unresolved),
        "var_effect_analysis_limit": 32,
        "var_effect_analysis_truncated": len(results) > 32,
        "call_edges": results, "unresolved_edges": unresolved,
        "filter_analysis": filter_analysis,
        "truncated": truncated, "runtime_evaluated": False,
        "limitations": [
            "Only indexed CALL edges and direct receiver.Procedure(...) source syntax are joined.",
            "Source exports must resolve uniquely by exact NAV object type and ID.",
            "Call-site matching is restricted to the caller procedure represented by the graph edge.",
            "WITH-scoped, unqualified, dynamic RUN, event, job queue and indirect calls require separate evidence.",
            "A graph edge and matching source call do not prove runtime invocation or execution order.",
        ],
    }

