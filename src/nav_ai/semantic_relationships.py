"""Source-backed, domain-neutral predicate and claim semantics.

A record filter is a selection predicate, not a classification of the
record/field's business meaning.  Only a small, explicit subset of C/AL
predicate syntax is interpreted; unsupported expressions remain Unknown.
"""
from __future__ import annotations

import re
from pathlib import Path
from collections.abc import Mapping

# This module deliberately contains no business values, object IDs or domain
# special cases. The supported operators are language syntax, not answer rules.
_LINE = re.compile(r"^\s*(\d+):\s?(.*)$")
_CALL = re.compile(
    r'\b(?P<record>[A-Za-z_][\w]*)\.(?P<operation>SETFILTER|SETRANGE)'
    r'\s*\(\s*(?P<field>"(?:[^"]|"")*"|[A-Za-z_][\w.]*)\s*,\s*'
    r"(?P<expr>'(?:[^']|'')*'|[^;)]+?)\s*\)\s*;",
    re.IGNORECASE,
)
_FIND = re.compile(
    r'\b(?P<record>[A-Za-z_][\w]*)\.(?P<operation>FINDFIRST|FINDLAST|FINDSET|FIND|ISEMPTY|COUNT)\b',
    re.IGNORECASE,
)
_EXIT_FIND = re.compile(
    r'\bEXIT\s*\(\s*(?P<record>[A-Za-z_][\w]*)\.'
    r'(?P<operation>FINDFIRST|FINDLAST|FINDSET|FIND|ISEMPTY)\s*\)\s*;',
    re.IGNORECASE,
)
_IF_CALL = re.compile(r'\bIF\s+(?P<negative>NOT\s+)?(?P<call>[A-Za-z_][\w.]*)\s*\([^;]*\)\s+THEN\b',
                      re.IGNORECASE)
_ASSIGNMENT = re.compile(r'(?P<field>"[^"]+"|[A-Za-z_][\w.]*)\s*:=\s*(?P<rhs>[^;]+);')
_ATOM = re.compile(r'(?P<op><>|<=|>=|=|<|>)?\s*(?P<value>.*?)\s*$')
_MAX_EVENTS = 64
_MAX_CLAIMS = 24


def _lines(source: str):
    for text in source.splitlines():
        m = _LINE.match(text)
        if m:
            yield int(m.group(1)), m.group(2)


def _sanitized_lines(source: str):
    """Preserve source line IDs while removing C/AL single-line comments.

    In procedure source (not whole OBJECT exports), standalone braces are
    C/AL block comments. Whole object exports use braces as structural
    delimiters, so never guess their meaning from an isolated brace.
    """
    original = list(_lines(source))
    procedure_scope = any(
        re.search(r"\b(?:LOCAL\s+)?PROCEDURE\b", text, re.IGNORECASE)
        for _, text in original[:4]
    ) and not any(text.lstrip().startswith("OBJECT ") for _, text in original[:4])
    block_depth = 0
    output = []
    for line, text in original:
        result, index, in_string = [], 0, False
        while index < len(text):
            ch = text[index]
            if block_depth:
                if ch == "{" and procedure_scope:
                    block_depth += 1
                elif ch == "}" and procedure_scope:
                    block_depth -= 1
                index += 1
                continue
            if ch == "'":
                if in_string and index + 1 < len(text) and text[index + 1] == "'":
                    result.extend(("'", "'"))
                    index += 2
                    continue
                in_string = not in_string
            if not in_string and text[index:index + 2] == "//":
                break
            if not in_string and procedure_scope and ch == "{":
                block_depth += 1
                index += 1
                continue
            result.append(ch)
            index += 1
        output.append((line, "".join(result)))
    return output


def _filter_calls(lines: list[tuple[int, str]]):
    """Recognize a call spanning several physical source lines.

    Only calls closed within the bounded scan are emitted as verified
    predicates; malformed/unreadable forms return an explicit gap.
    """
    entry = re.compile(
        r"\b[A-Za-z_]\w*\.(?:SETFILTER|SETRANGE)\s*\(",
        re.IGNORECASE,
    )
    calls, gaps = [], []
    for index, (line, text) in enumerate(lines):
        for match in entry.finditer(text):
            window = "\n".join(
                item[1] for item in lines[index:index + 12]
            )
            text_from_call = window[match.start():]
            parsed = _CALL.match(text_from_call)
            if parsed is None:
                gaps.append({
                    "line": line, "reason": "unparsed_or_incomplete_filter_call"
                })
            else:
                calls.append((line, parsed))
    return calls, gaps


def _literal(expression: str) -> str | None:
    expression = expression.strip()
    if len(expression) >= 2 and expression[0] == expression[-1] == "'":
        return expression[1:-1].replace("''", "'")
    return None


def _predicate(expression: str) -> dict:
    """Parse static C/AL filter syntax as OR-of-AND; unknown syntax fails closed."""
    lit = _literal(expression)
    if lit is None:
        return {"status": "Unknown", "reason": "nonliteral_filter_expression",
                "source_expression": expression}
    groups = []
    for alternative in lit.split("|"):
        clauses = []
        for part in alternative.split("&"):
            m = _ATOM.fullmatch(part.strip())
            if not m or not m.group("value") or any(c in m.group("value") for c in "*?@()%"):
                return {"status": "Unknown", "reason": "unsupported_filter_pattern",
                        "source_expression": expression}
            op, value = m.group("op") or "=", m.group("value").strip()
            if ".." in value:
                return {"status": "Unknown", "reason": "range_or_complex_filter_not_interpreted",
                        "source_expression": expression}
            if op not in ("=", "<>"):
                return {"status": "Unknown", "reason": "non_equality_comparison_not_interpreted",
                        "source_expression": expression}
            clauses.append({"operator": "not_equal" if op == "<>" else "equal",
                            "value": value.upper()})
        groups.append(clauses)
    return {"status": "Verified", "representation": "or_of_and",
            "alternatives": groups, "source_expression": expression}


def _range_predicate(expression: str) -> dict:
    lit = _literal(expression)
    if "," in expression:
        return {"status": "Unknown", "reason": "setrange_multiple_bounds_not_interpreted",
                "source_expression": expression}
    if lit is None:
        return {"status": "Unknown", "reason": "dynamic_setrange_value",
                "source_expression": expression}
    return {"status": "Verified", "representation": "or_of_and",
            "alternatives": [[{"operator": "equal", "value": lit.upper()}]],
            "source_expression": expression}


def _match(predicate: Mapping, value: str) -> bool | None:
    if predicate.get("status") != "Verified" or not isinstance(value, str):
        return None
    norm = value.upper()
    return any(all((norm == atom["value"]) if atom["operator"] == "equal"
                   else (norm != atom["value"]) for atom in group)
               for group in predicate["alternatives"])


def analyze_predicate_source(source: str, source_file: str, source_sha256: str,
                             *, truncated: bool = False, caller_source: str | None = None,
                             caller_file: str | None = None, caller_sha256: str | None = None,
                             procedure_name: str | None = None) -> dict:
    """Source-bound relationships, with no claim of runtime or category truth."""
    events, filters, observations = [], {}, []
    sanitized = _sanitized_lines(source)
    filter_calls, scan_gaps = _filter_calls(sanitized)
    calls_by_line = {}
    for line, match in filter_calls:
        calls_by_line.setdefault(line, []).append(match)
    for line, text in sanitized:
        # Process each statement at its original source position. A filter
        # occurring *after* FINDFIRST must not be attributed to that FIND.
        for m in calls_by_line.get(line, []):
            record, op, field, expr = m.group("record", "operation", "field", "expr")
            predicate = _predicate(expr) if op.upper() == "SETFILTER" else _range_predicate(expr)
            if op.upper() == "SETRANGE" and "," in expr and not expr.strip().startswith("'"):
                predicate = {"status": "Unknown", "reason": "setrange_dynamic_bounds",
                             "source_expression": expr}
            field_name = field.strip('"')
            event = {"kind": "record_predicate", "record": record, "field": field_name,
                     "operation": op.upper(), "predicate": predicate,
                     "line": line, "source_citation": f"{source_file}:{line}-{line}",
                     "source_sha256": source_sha256,
                     "relation": "filters_records_not_entity_classification"}
            events.append(event)
            filters.setdefault(record.casefold(), []).append(event)
        match_exit = _EXIT_FIND.search(text)
        if match_exit:
            record, op = match_exit.group("record", "operation")
            observations.append({
                "kind": "boolean_return", "record": record,
                "operation": op.upper(), "line": line,
                "meaning": ("no_matching_record" if op.upper() == "ISEMPTY"
                            else "matching_record_exists"),
                "record_predicate_lines": [e["line"] for e in filters.get(record.casefold(), [])],
                "additional_record_filters_may_apply": True,
                "relation": "record_selection_result_not_entity_classification",
                "source_citation": f"{source_file}:{line}-{line}"})
        elif _FIND.search(text):
            for m in _FIND.finditer(text):
                observations.append({
                    "kind": "record_operation", "record": m.group("record"),
                    "operation": m.group("operation").upper(), "line": line,
                    "predicate_lines": [e["line"] for e in
                                        filters.get(m.group("record").casefold(), [])],
                    "source_citation": f"{source_file}:{line}-{line}"})
        if len(events) + len(observations) >= _MAX_EVENTS:
            truncated = True
            break
    caller_relations = []
    if caller_source:
        lines = _sanitized_lines(caller_source)
        for i, (line, text) in enumerate(lines):
            m = _IF_CALL.search(text)
            if not m or (procedure_name and m.group("call").split(".")[-1].casefold()
                         != procedure_name.casefold()):
                continue
            successor = lines[i+1:i+8]
            assignments = []
            for successor_line, successor_text in successor:
                if re.search(r"\bEND\s*;", successor_text, re.I):
                    break
                a = _ASSIGNMENT.search(successor_text)
                if a:
                    assignments.append({"field": a.group("field"), "expression": a.group("rhs").strip(),
                                        "line": successor_line})
            caller_relations.append({
                "kind": "conditional_caller", "line": line, "call": m.group("call"),
                "required_boolean": False if m.group("negative") else True,
                "effect_assignments_syntactically_nearby": assignments,
                "effect_execution_verified": False,
                "source_sha256": caller_sha256,
                "source_citation": f"{caller_file}:{line}-{line}" if caller_file else None,
                "limitations": ["syntactic_nearby_effect_not_cfg_proven",
                                "caller_identity_and_dispatch_not_resolved"]})
            if len(caller_relations) >= 16:
                break
    return {
        "schema_version": "nav-semantic-relations-v1",
        "status": "partial" if truncated or scan_gaps else "analyzed",
        "predicate_scan_gaps": scan_gaps,
        "source": {"file": source_file, "sha256": source_sha256},
        "predicates": events,
        "record_operations": observations,
        "caller_relations": caller_relations,
        "relation_policy": "process_selection_does_not_imply_entity_classification",
        "truncated": truncated,
        "semantic_answer_verified": False,
        "runtime_verified": False,
    }


def verify_relationship_claims(analysis: Mapping, claims: list[dict]) -> dict:
    """Verify narrowly defined, source-attested selection claims.

    Classification claims cannot be established by a process filter. This
    method neither guesses a reverse classification nor trusts client labels.
    """
    if not isinstance(claims, list) or len(claims) > _MAX_CLAIMS:
        raise ValueError("claims must be a list of at most 24")
    results = []
    for c in claims:
        if not isinstance(c, Mapping):
            raise ValueError("invalid claim")
        kind, field, value = c.get("kind"), c.get("field"), c.get("value")
        at_line = c.get("line")
        matching = [p for p in analysis.get("predicates", [])
                    if p["field"].casefold() == str(field).casefold()
                    and (at_line is None or p["line"] == at_line)
                    and (c.get("record") is None or
                         p["record"].casefold() == str(c["record"]).casefold())]
        match = matching[0] if len(matching) == 1 else None
        reasons, status = [], "Unknown"
        if kind not in ("selected_by_filter", "excluded_by_filter",
                        "entity_classification", "caller_effect"):
            reasons.append("unsupported_claim_kind")
        elif kind == "entity_classification":
            reasons.append("record_selection_filter_is_not_entity_classification")
        elif kind == "caller_effect":
            reasons.append("syntactic_caller_statement_does_not_prove_runtime_effect")
        elif len(matching) > 1:
            reasons.append("multiple_matching_field_predicates_require_line_or_record")
        elif match is None:
            reasons.append("matching_field_predicate_not_observed")
        elif not isinstance(value, str):
            reasons.append("claim_value_must_be_string")
        else:
            selected = _match(match["predicate"], value)
            if selected is None:
                reasons.append("predicate_not_statically_decidable")
            else:
                expected = kind == "selected_by_filter"
                status = "Verified" if selected == expected else "Contradicted"
                reasons.append("verified_only_for_this_field_predicate_not_complete_record_selection")
        results.append({"claim_id": c.get("claim_id"), "status": status,
                        "kind": kind, "reasons": reasons,
                        "matched_predicate_line": match["line"] if match else None,
                        "predicate_source_sha256": match["source_sha256"] if match else None,
                        "semantic_entity_classification_verified": False,
                        "runtime_verified": False})
    return {"status": "assessed", "claims": results,
            "semantic_answer_verified": False, "runtime_verified": False}


def analyze_nav_semantic_claims(company: str, target: str, claims: list[dict] | None = None,
                                caller_target: str | None = None,
                                data_dir: str = "data") -> dict:
    from .source_audit import read_nav_procedure_cal_source, read_nav_object_cal_source
    from .object_resolver import canonical_nav_identity
    canonical_target = canonical_nav_identity(target)
    canonical_caller = canonical_nav_identity(caller_target) if caller_target else None
    if canonical_target is None or "." not in canonical_target:
        raise ValueError("canonical NAV procedure target required")
    if caller_target and canonical_caller is None:
        raise ValueError("canonical NAV caller object/procedure required")
    root = Path(data_dir)
    source = read_nav_procedure_cal_source(company, canonical_target, root, max_chars=16000)
    caller = None
    if caller_target:
        # A named procedure is a bounded exact source read. An OnRun or object
        # caller requires pagination; do not infer absence from one excerpt.
        if "." in canonical_caller.split(" ", 1)[-1]:
            caller = read_nav_procedure_cal_source(company, canonical_caller, root,
                                                   max_chars=16000)
        else:
            chunks, start, complete = [], 1, False
            for _ in range(48):
                page = read_nav_object_cal_source(
                    company, canonical_caller, root, start_line=start, max_chars=16000)
                chunks.append(page["source"])
                next_line = page.get("next_line")
                if not next_line or next_line <= start:
                    complete = not page.get("truncated", False)
                    break
                start = next_line
            caller = {**page, "source": "\n".join(chunks),
                      "truncated": not complete}
    relations = analyze_predicate_source(
        source["source"], source["source_file"], source["source_sha256"],
        truncated=source.get("truncated", False),
        caller_source=caller["source"] if caller else None,
        caller_file=caller["source_file"] if caller else None,
        caller_sha256=caller["source_sha256"] if caller else None,
        procedure_name=source["procedure"]["name"])
    if caller and caller.get("truncated"):
        relations["status"] = "partial"
        relations["caller_scan_complete"] = False
    elif caller:
        relations["caller_scan_complete"] = True
    relations.update({"target": target, "source_citation": source["source_citation"],
                      "claim_verification": verify_relationship_claims(relations, claims or [])})
    return relations
