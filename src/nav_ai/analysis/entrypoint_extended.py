"""Extended NAV entry-point evidence: typed calls, RUN targets, subscribers,
Job Queue contracts, and individual Table field triggers.

All results are static source/configuration evidence, never runtime invocation proof.
"""
from __future__ import annotations

import re
import os
from bisect import bisect_left
from typing import Any

from .entrypoint_intelligence import _source_files
from .control_flow import analyze_control_flow
from .branch_effects import summarize_all_branch_effects
from .semantic_conditions import parse_table_metadata, parse_record_variables, resolve_condition
from .parser import OBJECT_RE, split_objects

# Optional native scanner; Python remains the canonical fallback.
try:
    from _nav_entrypoint_scan import receiver_calls as _native_receiver_calls
except ImportError:
    _native_receiver_calls = None

_RECEIVER_CALL_RE = re.compile(r"\b([A-Za-z_][\w]*)\s*\.\s*([A-Za-z_][\w]*)\s*(?:\(|;)", re.I)


def _receiver_calls(source: str):
    # Explicit backend selector for six-worker Global Analysis. Rust byte
    # offsets match Python character offsets only for ASCII NAV source.
    backend = os.environ.get("NAV_RECEIVER_CALL_SCANNER", "auto").lower()
    if backend not in {"auto", "rust", "python"}:
        raise ValueError(f"Invalid NAV_RECEIVER_CALL_SCANNER: {backend}")
    if backend == "rust" and _native_receiver_calls is None:
        raise RuntimeError("NAV_RECEIVER_CALL_SCANNER=rust requires installed Rust extension")
    if backend != "python" and _native_receiver_calls is not None and source.isascii():
        return _native_receiver_calls(source)
    return [(m.group(1), m.group(2), m.start()) for m in _RECEIVER_CALL_RE.finditer(source)]

SECTION_RE = re.compile(r"^ {2}([A-Z][A-Z0-9 -]*)\s*$")
VAR_RE = re.compile(r'^\s*(?:"([^"]+)"|([A-Za-z_][\w ]*?))(?:@\d+)?\s*:\s*(Codeunit|Page|Report|XMLport|Query|Record)\s+(\d+)\s*;', re.I)
PROC_RE = re.compile(r"^\s*(?:LOCAL\s+)?PROCEDURE\s+([^ (]+)", re.I)
PUBLISHER_RE = re.compile(r"\[(IntegrationEvent|BusinessEvent|InternalEvent)\s*\(", re.I)
EVENT_RE = re.compile(r"""EventSubscriber\s*\(\s*ObjectType\s*::\s*(Codeunit|Page|Table|Report|XMLport)\s*,\s*(?:\1\s*::\s*)?(\d+|"([^"]+)")\s*,\s*'([^']+)'""", re.I)
RUN_START_RE = re.compile(r"\b(CODEUNIT|PAGE|REPORT|XMLPORT)\s*\.\s*RUN(?:MODAL)?\s*\(", re.I)
ASSIGN_VALUE_RE = re.compile(r'\b([A-Za-z_][\w ]*)\s*:=\s*(\d+|[A-Za-z_][\w]*)\s*;', re.I)
FIELD_START_RE = re.compile(r'^\s*\{\s*(\d+)\s*;\s*;\s*([^;]+?)\s*;', re.I)
TRIGGER_LINE_RE = re.compile(r"\b(OnValidate|OnLookup|OnDrillDown|OnAssistEdit)\s*=\s*(.*)$", re.I)

# NAV object-variable platform methods are not all procedure invocations.
BUILTIN_OBJECT_METHODS = {
    "Codeunit": {"RUN"},
    "Page": {"RUN", "RUNMODAL", "SETTABLEVIEW", "SETRECORD", "GETRECORD",
             "LOOKUPMODE", "EDITABLE", "CAPTION", "CLOSE", "ACTIVATE"},
    "Report": {"RUN", "RUNMODAL", "SETTABLEVIEW", "USEREQUESTPAGE", "SAVEASEXCEL"},
    "Query": {"SETRANGE", "SETFILTER", "OPEN", "CLOSE", "READ"},
    "XMLport": {"SETDESTINATION", "SETSOURCE", "SETTABLEVIEW", "IMPORT", "EXPORT"},
}
OBJECT_DISPATCH_METHODS = {
    "Codeunit": {"RUN"},
    "Page": {"RUN", "RUNMODAL"},
    "Report": {"RUN", "RUNMODAL"},
    "Query": {"OPEN"},
    "XMLport": {"IMPORT", "EXPORT"},
}


_NON_NEWLINE_RE = re.compile(r"[^\n]+")


def _blank_preserving_lines(match: re.Match[str]) -> str:
    # C-level regex substitution avoids Python iteration over every character
    # of every comment/string while preserving identical line offsets.
    return _NON_NEWLINE_RE.sub(lambda token: " " * len(token.group(0)), match.group(0))


# Consume whole lexical tokens so an apostrophe inside a // comment cannot
# swallow subsequent executable lines as a string literal.
_MASK_TOKENS = re.compile(r"//[^\n]*|\{[^{}]*\}|'(?:[^']|'')*'|\"(?:[^\"]|\"\")*\"")


def _mask(text: str) -> str:
    return _MASK_TOKENS.sub(
        lambda m: m.group(0) if m.group(0).startswith('"') else _blank_preserving_lines(m), text)


def _mask_comments_preserve_strings(text: str) -> str:
    """Mask comments without losing newlines or consuming quoted object names."""
    return _MASK_TOKENS.sub(
        lambda m: _blank_preserving_lines(m) if m.group(0).startswith(("//", "{")) else m.group(0), text)


def _iter_run_calls(text: str) -> list[tuple[str, list[str], int]]:
    """Return each RUN kind, its balanced argument list, and source offset.

    Parentheses and commas inside quoted object names or nested function calls
    must not terminate the first argument prematurely.
    """
    calls: list[tuple[str, list[str], int]] = []
    for match in RUN_START_RE.finditer(text):
        args: list[str] = []
        arg_start = match.end()
        index = arg_start
        depth = 0
        quote: str | None = None
        closed = False
        while index < len(text):
            char = text[index]
            if quote:
                if char == quote:
                    if index + 1 < len(text) and text[index + 1] == quote:
                        index += 2
                        continue
                    quote = None
                index += 1
                continue
            if char in {"'", '"'}:
                quote = char
            elif char == "(":
                depth += 1
            elif char == ")":
                if depth == 0:
                    argument = text[arg_start:index].strip()
                    if argument or args:
                        args.append(argument)
                    closed = True
                    break
                depth -= 1
            elif char == "," and depth == 0:
                args.append(text[arg_start:index].strip())
                arg_start = index + 1
            index += 1
        if not closed:
            argument = text[arg_start:].strip()
            if argument or args:
                args.append(argument)
        calls.append((match.group(1), args, match.start()))
    return calls


def build_entrypoint_source_catalog(source_items: list[tuple[str, str, str]]) -> tuple[dict[int, dict[str, Any]], dict[int, set[str]]]:
    """Build company-wide metadata once for sharded source processing."""
    table_catalog: dict[int, dict[str, Any]] = {}
    query_catalog: dict[int, set[str]] = {}
    for display, _label, source in source_items:
        for table_match, table_block in split_objects(source):
            table_header = OBJECT_RE.match(table_match.group(0).strip())
            if not table_header:
                continue
            object_type = table_header.group(1).casefold()
            object_id = int(table_header.group(2))
            if object_type == "table":
                try:
                    metadata = parse_table_metadata(table_block, display)
                    table_catalog[metadata["table_id"]] = metadata
                except ValueError:
                    continue
            elif object_type == "query":
                in_elements = False
                columns: set[str] = set()
                for query_line in table_block.splitlines():
                    section_match = SECTION_RE.match(query_line)
                    if section_match:
                        in_elements = section_match.group(1).strip().upper() == "ELEMENTS"
                        continue
                    if in_elements:
                        # NAV TXT: { id ; indentation ; Column ; explicit name ;
                        parts = query_line.strip().lstrip("{").split(";")
                        if len(parts) >= 5 and parts[0].strip().isdigit():
                            name = ""
                            if parts[2].strip().casefold() == "column":
                                name = parts[3].strip().strip('"')
                            elif parts[3].strip().casefold() == "column":
                                # Preserve the previously supported named export layout.
                                name = parts[2].strip().strip('"')
                            if name:
                                columns.add(name.casefold())
                query_catalog[object_id] = columns
    return table_catalog, query_catalog


def discover_extended_entrypoints(
    source_roots: list[str] | None = None,
    graph=None,
    *,
    source_items: list[tuple[str, str, str]] | None = None,
    shared_table_catalog: dict[int, dict[str, Any]] | None = None,
    shared_query_catalog: dict[int, set[str]] | None = None,
    source_items_are_objects: bool = False,
) -> dict[str, Any]:
    typed_calls, dynamic_runs, subscribers, publishers, job_queue, field_triggers = [], [], [], [], [], []
    object_sources: list[dict[str, Any]] = []
    # Cache repeated immutable graph lookups across scopes and NAV objects.
    procedure_lookup_cache: dict[tuple[str, str], str | None] = {}
    named_object_lookup_cache: dict[tuple[str, str], str | None] = {}
    indexed_target_cache: dict[str, bool] = {}

    def unique_procedure(object_node: str, method: str) -> str | None:
        key = (object_node.casefold(), method.casefold())
        if key not in procedure_lookup_cache:
            rows = graph.execute(
                "SELECT node FROM procedures WHERE object_node=? COLLATE NOCASE AND name=? COLLATE NOCASE",
                (object_node, method),
            ).fetchall()
            procedure_lookup_cache[key] = str(rows[0][0]) if len(rows) == 1 else None
        return procedure_lookup_cache[key]

    if source_items is None:
        source_items = [
            (display, label, source)
            for root in (source_roots or [])
            for display, label, source in _source_files(root)
        ]
    if shared_table_catalog is None or shared_query_catalog is None:
        table_catalog, query_catalog = build_entrypoint_source_catalog(source_items)
    else:
        table_catalog, query_catalog = shared_table_catalog, shared_query_catalog
    for display, label, source in source_items:
        object_blocks = ([(OBJECT_RE.match(source), source)] if source_items_are_objects else split_objects(source))
        for match, block in object_blocks:
                if match is None:
                    raise ValueError('Expected a single NAV object with a valid header')
                hm = OBJECT_RE.match(match.group(0).strip())
                if not hm:
                    continue
                typ, oid, name = hm.group(1).title(), int(hm.group(2)), hm.group(3).strip()
                node = f"{typ} {oid}"
                offset = source.count("\n", 0, match.start())
                lines = block.splitlines()
                table_metadata = parse_table_metadata(block, display) if typ == "Table" else None
                table_record_vars = parse_record_variables(block) if typ == "Table" else None
                if table_record_vars is not None:
                    table_record_vars.update({"rec": oid, "xrec": oid})
                table_field_catalog = list(table_metadata["fields"].values()) if table_metadata else []
                section = ""
                vars_by_name: dict[str, dict[str, Any]] = {}
                current_proc = "<object>"
                pending_publisher = None
                pending_subscribers: list[dict[str, Any]] = []
                proc_vars_by_scope: dict[str, dict[str, Any]] = {}
                procedure_positions = []
                for i, line in enumerate(lines):
                    sm = SECTION_RE.match(line)
                    if sm:
                        section = sm.group(1).strip()
                    publisher_match = PUBLISHER_RE.search(line)
                    if publisher_match:
                        pending_publisher = publisher_match.group(1)
                    pm = PROC_RE.match(line)
                    if pm:
                        current_proc = pm.group(1).strip('"')
                        procedure_positions.append((i, current_proc))
                        proc_vars_by_scope.setdefault(current_proc, {})
                        if pending_publisher:
                            publishers.append({
                                "publisher_object": node, "publisher_object_type": typ,
                                "publisher_object_id": oid, "event_name": current_proc,
                                "event_kind": pending_publisher, "source": display,
                                "line": i + 1 + offset, "evidence": "event_publisher_attribute",
                                "runtime_raised": False,
                            })
                            pending_publisher = None
                        for pending_subscriber in pending_subscribers:
                            pending_subscriber["subscriber_procedure"] = current_proc
                        pending_subscribers.clear()
                    vm = VAR_RE.match(line)
                    if vm:
                        vname = (vm.group(1) or vm.group(2)).strip()
                        kind = vm.group(3).title().replace("Xmlport", "XMLport")
                        var = {"name": vname, "type": kind, "object_id": int(vm.group(4)), "line": i + 1 + offset, "scope": current_proc}
                        (proc_vars_by_scope.setdefault(current_proc, {}) if current_proc != "<object>" else vars_by_name)[vname.casefold()] = var
                    # EventSubscriber attributes are commonly in procedure declaration attributes.
                    em = EVENT_RE.search(line)
                    if em:
                        target_type = em.group(1).title()
                        target_id = int(em.group(2)) if em.group(2).isdigit() else None
                        target_name = em.group(3)
                        subscriber = {
                            "subscriber_object": node, "subscriber_procedure": None,
                            "event_object_type": target_type, "event_object_id": target_id,
                            "event_object_name": target_name, "event_name": em.group(4),
                            "source": display, "line": i + 1 + offset,
                            "evidence": "EventSubscriber_attribute", "runtime_invoked": False,
                        }
                        subscribers.append(subscriber)
                        pending_subscribers.append(subscriber)
                    if typ == "Table" and section == "FIELDS":
                        fm = FIELD_START_RE.match(line)
                        if fm:
                            field_id, field_name = int(fm.group(1)), fm.group(2).strip().strip('"')
                            # Scan this field's brace block only; do not absorb other fields.
                            depth, end = 0, i
                            while end < len(lines):
                                depth += lines[end].count("{") - lines[end].count("}")
                                if end > i and depth <= 0:
                                    break
                                end += 1
                            for j in range(i, min(end + 1, len(lines))):
                                tm = TRIGGER_LINE_RE.search(lines[j])
                                if tm:
                                    initial = tm.group(2).strip()
                                    trigger_body = [tm.group(2)] if tm.group(2) else []
                                    k = j + 1
                                    if not initial:
                                        while k <= end and not lines[k].strip():
                                            trigger_body.append(lines[k])
                                            k += 1
                                        if k <= end:
                                            initial = lines[k].strip()
                                            trigger_body.append(lines[k])
                                            k += 1
                                    if re.match(r"^\s*VAR\b", _mask(initial), re.I):
                                        # Table field triggers may declare local variables before BEGIN.
                                        # Keep the VAR block and continue until the executable block starts.
                                        while k <= end:
                                            clean_line = _mask(lines[k]).upper()
                                            trigger_body.append(lines[k])
                                            k += 1
                                            if re.search(r"\b(?:BEGIN|CASE)\b", clean_line):
                                                depth_begin = len(re.findall(r"\b(?:BEGIN|CASE)\b", clean_line))
                                                depth_begin -= len(re.findall(r"\bEND\b", clean_line))
                                                while k <= end and depth_begin > 0:
                                                    trigger_body.append(lines[k])
                                                    clean_line = _mask(lines[k]).upper()
                                                    depth_begin += len(re.findall(r"\b(?:BEGIN|CASE)\b", clean_line))
                                                    depth_begin -= len(re.findall(r"\bEND\b", clean_line))
                                                    k += 1
                                                break
                                    elif re.search(r"\b(?:BEGIN|CASE)\b", _mask(initial).upper()):
                                        depth_begin = len(re.findall(r"\b(?:BEGIN|CASE)\b", _mask(initial).upper()))
                                        depth_begin -= len(re.findall(r"\bEND\b", _mask(initial).upper()))
                                        while k <= end and depth_begin > 0:
                                            trigger_body.append(lines[k])
                                            clean_line = _mask(lines[k]).upper()
                                            depth_begin += len(re.findall(r"\b(?:BEGIN|CASE)\b", clean_line))
                                            depth_begin -= len(re.findall(r"\bEND\b", clean_line))
                                            k += 1
                                    field_entry = {
                                        "entry_id": f"{node}.Field[{field_id}].{tm.group(1)}",
                                        "object": node, "object_name": name, "field_id": field_id,
                                        "field_name": field_name, "trigger": tm.group(1),
                                        "source": display, "line_start": j + 1 + offset,
                                        "line_end": k + offset, "body": "\n".join(trigger_body),
                                        "evidence": "table_field_trigger_body", "runtime_invoked": False,
                                    }
                                    flow = analyze_control_flow(
                                        field_entry["body"], object_type=typ, object_id=oid,
                                        object_name=name, procedure=field_entry["entry_id"],
                                        source_file=display, line_offset=j + offset,
                                    )
                                    field_entry["control_flow"] = flow
                                    field_entry["branch_effects"] = summarize_all_branch_effects(flow.get("nodes", []))
                                    field_info = table_metadata["fields"].get(field_name.casefold(), {}) if table_metadata else {}
                                    field_entry["table_field_metadata"] = field_info or None
                                    field_entry["table_field_catalog"] = table_field_catalog
                                    # Table triggers have implicit Rec/XRec variables. Resolve qualified
                                    # references against the owning Table export and identify unqualified
                                    # field identifiers only when they match a unique field name.
                                    record_vars = table_record_vars
                                    field_refs = []
                                    option_member_refs = []
                                    seen_refs = set()
                                    def collect_condition_refs(nodes):
                                        for node_item in nodes:
                                            if not isinstance(node_item, dict):
                                                continue
                                            condition = node_item.get("condition")
                                            if condition and table_metadata:
                                                resolved = resolve_condition(condition, record_vars, table_catalog)
                                                for ref_item in resolved.get("field_references", []):
                                                    ref_key = (ref_item.get("variable", "").casefold(), ref_item.get("field", "").casefold())
                                                    if ref_key not in seen_refs:
                                                        seen_refs.add(ref_key)
                                                        field_refs.append(ref_item)
                                                option_member_refs.extend(resolved.get("option_members", []))
                                                condition_code = _mask(condition)
                                                for field_meta in table_metadata["fields"].values():
                                                    field_token = field_meta["name"]
                                                    if re.search(r"(?<![A-Za-z0-9_])" + re.escape(field_token) + r"(?![A-Za-z0-9_])", condition_code, re.I):
                                                        ref_key = ("<implicit>", field_token.casefold())
                                                        if ref_key not in seen_refs:
                                                            seen_refs.add(ref_key)
                                                            option_members = [
                                                                (match.group(1) or match.group(2)).strip()
                                                                for match in re.finditer(
                                                                    r'(?<![A-Za-z0-9_])' + re.escape(field_token)
                                                                    + r'\s*::\s*(?:"([^"]+)"|([A-Za-z_][\w ]*))',
                                                                    condition_code, re.I,
                                                                )
                                                            ]
                                                            field_refs.append({
                                                                "variable": "<implicit>", "field": field_token,
                                                                "table_id": oid, "field_id": field_meta["id"],
                                                                "data_type": field_meta["data_type"],
                                                                "option_values": field_meta["option_values"],
                                                                "option_members": option_members,
                                                                "option_members_verified": all(
                                                                    value.casefold() in {v.casefold() for v in field_meta["option_values"]}
                                                                    for value in option_members
                                                                ),
                                                                "resolution": "resolved_table_field",
                                                                "evidence": "owning_table_field_metadata",
                                                            })
                                            for child_key in ("true_branch", "false_branch", "default"):
                                                child = node_item.get(child_key)
                                                if isinstance(child, dict):
                                                    collect_condition_refs([child])
                                            for arm in node_item.get("arms", []):
                                                if isinstance(arm, dict):
                                                    collect_condition_refs([arm])
                                            collect_condition_refs(node_item.get("children", []))
                                    collect_condition_refs(flow.get("nodes", []))
                                    field_entry["condition_field_references"] = field_refs
                                    field_entry["condition_option_members"] = option_member_refs
                                    field_triggers.append(field_entry)
                object_sources.append({"node": node, "name": name, "source": display, "text": block,
                                       "object_vars": vars_by_name})
                # Resolve calls and RUN expressions in their actual declaration scope.
                # Global object variables are inherited; procedure-local variables shadow them.
                scope_specs = []
                first_procedure_line = procedure_positions[0][0] if procedure_positions else len(lines)
                scope_specs.append(("<object>", "\n".join(lines[:first_procedure_line]), vars_by_name, 0))
                for position_index, (start_line, scope_name) in enumerate(procedure_positions):
                    end_line = procedure_positions[position_index + 1][0] if position_index + 1 < len(procedure_positions) else len(lines)
                    scoped_vars = dict(vars_by_name)
                    scoped_vars.update(proc_vars_by_scope.get(scope_name, {}))
                    scope_specs.append((scope_name, "\n".join(lines[start_line:end_line]), scoped_vars, start_line))
                for scope_name, scope_source, scope_vars, scope_start_line in scope_specs:
                    clean = _mask(scope_source)
                    newline_offsets = [match.start() for match in re.finditer('\n', scope_source)]
                    run_source = _mask_comments_preserve_strings(scope_source)
                    # Mask and scan assignments once per scope. Re-masking every
                    # prefix for every RUN call is quadratic in scope length.
                    assignment_iter = iter(ASSIGN_VALUE_RE.finditer(clean))
                    next_assignment = next(assignment_iter, None)
                    assignment_values: dict[str, set[str]] = {}
                    for run_kind, run_arguments, run_start in _iter_run_calls(run_source):
                        if not run_arguments:
                            continue
                        while next_assignment is not None and next_assignment.end() <= run_start:
                            assignment_values.setdefault(next_assignment.group(1).strip().casefold(), set()).add(next_assignment.group(2).strip())
                            next_assignment = next(assignment_iter, None)
                        def resolve_numeric_alias(value: str, seen: set[str] | None = None) -> int | None:
                            value = value.strip()
                            if value.isdigit():
                                return int(value)
                            key = value.casefold()
                            seen = set() if seen is None else seen
                            if key in seen:
                                return None
                            candidates = assignment_values.get(key, set())
                            if len(candidates) != 1:
                                return None
                            seen.add(key)
                            return resolve_numeric_alias(next(iter(candidates)), seen)
                        kind = run_kind.title().replace("Xmlport", "XMLport")
                        expr = run_arguments[0].strip()
                        explicit_object_qualifier = bool(
                            re.match(r"^(?:CODEUNIT|PAGE|REPORT|XMLPORT)\s*::", expr, re.I)
                        )
                        normalized_expr = re.sub(r"^(?:CODEUNIT|PAGE|REPORT|XMLPORT)\s*::\s*", "", expr, flags=re.I).strip()
                        variable_name = normalized_expr.strip('"')
                        var = scope_vars.get(variable_name.casefold())
                        value = resolve_numeric_alias(normalized_expr)
                        resolved = None
                        reason = None
                        if var and var["type"] == kind:
                            resolved = f"{kind} {var['object_id']}"
                            evidence = "typed_variable_object_reference"
                        elif value is not None:
                            resolved = f"{kind} {value}"
                            evidence = "constant_or_assigned_numeric_run_target"
                        elif graph is not None and (
                            (normalized_expr.startswith('"') and normalized_expr.endswith('"'))
                            or (explicit_object_qualifier and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", normalized_expr))
                        ):
                            lookup_key = (kind.casefold(), variable_name.casefold())
                            if lookup_key not in named_object_lookup_cache:
                                object_rows = graph.execute(
                                    "SELECT node FROM objects WHERE type=? COLLATE NOCASE AND name=? COLLATE NOCASE",
                                    (kind, variable_name),
                                ).fetchall()
                                named_object_lookup_cache[lookup_key] = str(object_rows[0][0]) if len(object_rows) == 1 else None
                            if named_object_lookup_cache[lookup_key] is not None:
                                resolved = named_object_lookup_cache[lookup_key]
                                evidence = "explicit_named_object_reference"
                            else:
                                reason = "Named RUN target is not unique in graph metadata"
                                evidence = "unresolved_dynamic_run"
                        else:
                            reason = "RUN target is variable/expression without a unique static numeric or typed-object resolution"
                            evidence = "unresolved_dynamic_run"
                        dynamic_runs.append({
                            "caller_object": node, "caller_scope": scope_name, "run_kind": kind,
                            "expression": expr, "arguments": run_arguments,
                            "argument_count": len(run_arguments),
                            "line": offset + scope_start_line + bisect_left(newline_offsets, run_start) + 1,
                            "resolved_target": resolved,
                            "resolution_evidence": evidence, "unresolved_reason": reason,
                            "source": display, "runtime_executed": False,
                        })
                    receiver_calls = {}
                    for receiver_name, method_name, call_offset in _receiver_calls(clean):
                        receiver_calls.setdefault(receiver_name.casefold(), []).append((method_name, call_offset))
                    for receiver, var in scope_vars.items():
                        if var["type"] not in {"Codeunit", "Page", "Report", "XMLport", "Query"}:
                            continue
                        for method, call_offset in receiver_calls.get(receiver.casefold(), ()):
                            target = f"{var['type']} {var['object_id']}"
                            target_node = unique_procedure(target, method) if graph is not None else None
                            method_key = method.upper()
                            if target_node:
                                resolution = "unique_typed_procedure"
                                method_semantics = "procedure_call"
                            elif method_key in BUILTIN_OBJECT_METHODS.get(var["type"], set()):
                                resolution = "typed_object_builtin_method"
                                method_semantics = (
                                    "object_dispatch"
                                    if method_key in OBJECT_DISPATCH_METHODS.get(var["type"], set())
                                    else "platform_api"
                                )
                            elif var["type"] == "Query":
                                if method.casefold() in query_catalog.get(var["object_id"], set()):
                                    # Resolve only members confirmed by the target Query's ELEMENTS metadata.
                                    resolution = "typed_query_column_reference"
                                    method_semantics = "query_column_reference"
                                else:
                                    # Query objects expose columns, not user-defined C/AL procedures.
                                    # Keep unmatched members explicit without falsely reporting a procedure miss.
                                    resolution = "typed_query_member_unverified"
                                    method_semantics = "query_member_reference_unverified"
                            else:
                                resolution = "typed_object_resolved_procedure_unresolved"
                                method_semantics = "unresolved_procedure"
                            typed_calls.append({
                                "caller_object": node, "caller_scope": scope_name,
                                "receiver": var["name"], "receiver_type": var["type"],
                                "target_object": target, "method": method,
                                "target_procedure": target_node,
                                "resolution": resolution, "method_semantics": method_semantics,
                                "source": display,
                                "line": offset + scope_start_line + bisect_left(newline_offsets, call_offset) + 1,
                                "runtime_executed": False,
                            })
                # Job Queue contracts: identify standard Job Queue Entry consumers and
                # explicit object fields/dispatcher references, not live configured rows.
                if typ == "Table" and oid == 472:
                    job_queue.append({"kind": "standard_job_queue_entry_table", "object": node,
                                      "source": display, "evidence": "Table 472 source export",
                                      "runtime_configured": False})
                if re.search(r"\bJob\s*Queue\s*Entry\b|\bJobQueueEntry\b", block, re.I) or re.search(r"\bCODEUNIT\s*::\s*448\b", block, re.I):
                    job_queue.append({"kind": "job_queue_source_consumer_candidate", "object": node,
                                      "source": display, "evidence": "Job Queue Entry / Codeunit 448 source reference",
                                      "runtime_configured": False})
    # Map calls independently inside each IF/ELSE and CASE arm of each field trigger.
    if graph is not None:
        from .entrypoint_call_mapping import (
            build_entrypoint_call_index,
            map_entrypoint_calls,
        )
        shared_branch_call_index = None

        def branch_source_fragments(node_item):
            fragments = []
            if isinstance(node_item, dict):
                if node_item.get("source"):
                    fragments.append(str(node_item["source"]))
                for child_key in ("children", "true_branch", "false_branch", "default"):
                    fragments.extend(branch_source_fragments(node_item.get(child_key)))
                for arm_item in node_item.get("arms", []):
                    fragments.extend(branch_source_fragments(arm_item))
            elif isinstance(node_item, list):
                for child_item in node_item:
                    fragments.extend(branch_source_fragments(child_item))
            return fragments

        for field_entry in field_triggers:
            branch_entries = []
            branch_metadata = []
            def collect_branches(nodes, parent_path):
                for flow_node in nodes:
                    if not isinstance(flow_node, dict):
                        continue
                    flow_type = flow_node.get("type")
                    line_number = flow_node.get("line_start")
                    if flow_type == "if":
                        for branch_label, branch_key in (("THEN", "true_branch"), ("ELSE", "false_branch")):
                            branch_node = flow_node.get(branch_key)
                            if branch_node is None:
                                continue
                            body = "\n".join(branch_source_fragments(branch_node))
                            branch_id = f"{field_entry['entry_id']}.IF@{line_number}.{branch_label}"
                            branch_path = parent_path + [f"IF@{line_number} {branch_label}"]
                            branch_entries.append({
                                "entry_id": branch_id, "object": field_entry["object"],
                                "entry_kind": "table_field_trigger_branch",
                                "line_start": flow_node.get("line_start"),
                                "line_end": flow_node.get("line_end"), "body": body,
                            })
                            branch_metadata.append({
                                "entry_id": branch_id, "branch_path": branch_path,
                                "condition": flow_node.get("condition"), "branch": branch_label,
                            })
                            collect_branches([branch_node], branch_path)
                    elif flow_type == "case":
                        for arm_index, arm_item in enumerate(flow_node.get("arms", [])):
                            body = "\n".join(branch_source_fragments(arm_item))
                            branch_id = f"{field_entry['entry_id']}.CASE@{line_number}.ARM[{arm_index}]"
                            branch_path = parent_path + [f"CASE@{line_number} {arm_item.get('labels', '')}"]
                            branch_entries.append({
                                "entry_id": branch_id, "object": field_entry["object"],
                                "entry_kind": "table_field_trigger_case_arm",
                                "line_start": flow_node.get("line_start"),
                                "line_end": flow_node.get("line_end"), "body": body,
                            })
                            branch_metadata.append({
                                "entry_id": branch_id, "branch_path": branch_path,
                                "condition": flow_node.get("expression"), "branch": "CASE_ARM",
                                "labels": arm_item.get("labels"),
                            })
                            collect_branches([arm_item], branch_path)
                        default_node = flow_node.get("default")
                        if default_node is not None:
                            body = "\n".join(branch_source_fragments(default_node))
                            branch_id = f"{field_entry['entry_id']}.CASE@{line_number}.DEFAULT"
                            branch_path = parent_path + [f"CASE@{line_number} DEFAULT"]
                            branch_entries.append({
                                "entry_id": branch_id, "object": field_entry["object"],
                                "entry_kind": "table_field_trigger_case_default",
                                "line_start": flow_node.get("line_start"),
                                "line_end": flow_node.get("line_end"), "body": body,
                            })
                            branch_metadata.append({
                                "entry_id": branch_id, "branch_path": branch_path,
                                "condition": flow_node.get("expression"), "branch": "CASE_DEFAULT",
                            })
                            collect_branches([default_node], branch_path)
                    else:
                        collect_branches(flow_node.get("children", []), parent_path)
            collect_branches(field_entry.get("control_flow", {}).get("nodes", []), [])
            if branch_entries:
                # Hundreds of table-field branches share the same immutable
                # graph. Building one index per branch was the dominant
                # worker bottleneck (509 separate full graph reads).
                if shared_branch_call_index is None:
                    shared_branch_call_index = build_entrypoint_call_index(graph)
                branch_mapping = map_entrypoint_calls(
                    graph, {"entries": branch_entries},
                    precomputed_index=shared_branch_call_index,
                )
            else:
                branch_mapping = {"entries": []}
            metadata_by_id = {item["entry_id"]: item for item in branch_metadata}
            for mapped_branch in branch_mapping["entries"]:
                mapped_branch.update(metadata_by_id.get(mapped_branch.get("entry_id"), {}))
            field_entry["branch_call_mapping"] = branch_mapping["entries"]
            field_entry["branch_call_mapping_semantics"] = {
                "runtime_executed": False,
                "branch_path_specific": True,
                "downstream_table_usage_is_possible_static_effect": True,
            }

    # Attach static graph callers to publisher procedures as candidate call sites.
    for publisher in publishers:
        publisher_node = None
        if graph is not None:
            publisher_node = unique_procedure(publisher["publisher_object"], publisher["event_name"])
        callers = []
        if publisher_node:
            callers = [
                str(row[0]) for row in graph.execute(
                    "SELECT src FROM edges WHERE dst=? COLLATE NOCASE AND kind='CALL' ORDER BY src",
                    (publisher_node,),
                ).fetchall()
            ]
        publisher["procedure_node"] = publisher_node
        publisher["static_callers"] = callers
        publisher["call_site_evidence"] = "dependency_graph_CALL_edge" if callers else "no_indexed_CALL_callers"
        publisher["runtime_invoked"] = False
    # Link subscriber attributes to matching publisher declarations where identity is unique.
    for subscriber in subscribers:
        target_id = subscriber.get("event_object_id")
        target_name = subscriber.get("event_object_name")
        target_type = subscriber.get("event_object_type")
        if target_id is None and target_name and graph is not None:
            rows = graph.execute(
                "SELECT id FROM objects WHERE type=? COLLATE NOCASE AND name=? COLLATE NOCASE",
                (target_type, target_name),
            ).fetchall()
            if len(rows) == 1:
                target_id = int(rows[0][0])
        matches = [
            publisher for publisher in publishers
            if publisher["publisher_object_type"].casefold() == str(target_type).casefold()
            and publisher["publisher_object_id"] == target_id
            and publisher["event_name"].casefold() == str(subscriber["event_name"]).casefold()
        ]
        subscriber["publisher_matches"] = matches
        subscriber["publisher_declaration_found"] = bool(matches)
        subscriber["publisher_invocation_proven"] = False
    # Attach graph existence to statically resolved RUN object targets.
    for item in dynamic_runs:
        if item["resolved_target"] and graph is not None:
            target_key = item["resolved_target"].casefold()
            if target_key not in indexed_target_cache:
                rows = graph.execute("SELECT node FROM objects WHERE node=? COLLATE NOCASE", (item["resolved_target"],)).fetchall()
                indexed_target_cache[target_key] = len(rows) == 1
            item["target_indexed"] = indexed_target_cache[target_key]
        else:
            item["target_indexed"] = None
    return {
        "typed_variable_calls": typed_calls,
        "dynamic_run_targets": dynamic_runs,
        "event_subscribers": subscribers,
        "event_publishers": publishers,
        "job_queue_evidence": job_queue,
        "table_field_triggers": field_triggers,
        "counts": {"typed_variable_calls": len(typed_calls), "dynamic_run_targets": len(dynamic_runs),
                   "event_subscribers": len(subscribers), "event_publishers": len(publishers), "job_queue_evidence": len(job_queue),
                   "table_field_triggers": len(field_triggers)},
        "semantics": {"runtime_executed": False, "job_queue_runtime_configured": False,
                      "limitations": [
                          "Typed variable resolution requires explicit object-ID declarations; aliases and dynamic object IDs remain unresolved.",
                          "EventSubscriber attributes prove subscription declarations, not event publication or invocation.",
                          "Job Queue source references do not enumerate configured Job Queue Entry records or prove scheduling.",
                          "Table field trigger bodies are source declarations; field validation/invocation depends on NAV execution path.",
                          "Procedure-local variable parsing is conservative and currently recognizes declarations visible in the containing object text."
                      ]}
    }

def map_job_queue_snapshot(snapshot: dict[str, Any], graph) -> dict[str, Any]:
    """Map an explicitly supplied Job Queue Entry configuration snapshot to NAV objects.

    Expected input: {"snapshot_at": "...", "entries": [{"entry_no": "...",
    "object_type": "Codeunit", "object_id": 50000, ...}]}. Parameter String is
    deliberately redacted; this is configuration evidence, not execution telemetry.
    """
    if not isinstance(snapshot, dict) or not isinstance(snapshot.get("entries"), list):
        raise ValueError("Job Queue snapshot must be an object with an entries array")
    mapped = []
    for index, row in enumerate(snapshot["entries"]):
        if not isinstance(row, dict):
            mapped.append({"row_index": index, "resolution": "invalid_row"})
            continue
        raw_type = str(row.get("object_type", row.get("Object Type to Run", row.get("Object Type", "")))).strip()
        raw_id = row.get("object_id", row.get("Object ID to Run", row.get("Object ID")))
        try:
            object_id = int(raw_id)
        except (TypeError, ValueError):
            object_id = None
        target_type = raw_type.title().replace("Xmlport", "XMLport")
        target = f"{target_type} {object_id}" if object_id is not None else None
        valid_types = {"Codeunit", "Page", "Report", "XMLport"}
        target_rows = graph.execute(
            "SELECT node FROM objects WHERE type=? COLLATE NOCASE AND id=?",
            (target_type, object_id),
        ).fetchall() if target and target_type in valid_types else []
        target_node = str(target_rows[0][0]) if len(target_rows) == 1 else None
        procedure_count = 0
        if target_node:
            procedure_count = graph.execute(
                "SELECT COUNT(*) FROM procedures WHERE object_node=? COLLATE NOCASE",
                (target_node,),
            ).fetchone()[0]
        parameter = row.get("parameter_string", row.get("Parameter String"))
        mapped.append({
            "row_index": index,
            "entry_no": row.get("entry_no", row.get("Entry No.")),
            "object_type": target_type,
            "object_id": object_id,
            "target_object": target_node,
            "target_indexed": bool(target_node),
            "target_procedure_count": int(procedure_count),
            "status": row.get("status", row.get("Status")),
            "earliest_start_datetime": row.get("earliest_start_datetime", row.get("Earliest Start Date/Time")),
            "next_run_datetime": row.get("next_run_datetime", row.get("Next Run Date/Time")),
            "recurring": row.get("recurring", row.get("Recurring Job")),
            "parameter_string_present": bool(parameter),
            "parameter_string_length": len(str(parameter)) if parameter is not None else 0,
            "resolution": "unique_object_match" if target_node else "unresolved_or_missing_target",
            "configuration_snapshot_only": True,
            "runtime_executed": False,
        })
    return {
        "snapshot_at": snapshot.get("snapshot_at"),
        "company": snapshot.get("company"),
        "entry_count": len(mapped),
        "entries": mapped,
        "semantics": {
            "configuration_snapshot_only": True,
            "runtime_executed": False,
            "limitations": [
                "A configured or enabled Job Queue Entry does not prove that its next run occurred or completed.",
                "Parameter String values are intentionally redacted; only presence and length are retained.",
                "Historical execution requires separate Job Queue Log / telemetry evidence.",
                "The supplied snapshot must be exported from the intended NAV company and time window."
            ]
        }
    }
