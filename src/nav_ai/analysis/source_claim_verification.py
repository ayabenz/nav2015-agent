"""Conservative source-to-claim attestation for C/AL investigation results.

This module checks that proposed source-level facts are lexically supported by
the *original procedure* source, never by an AI answer or an index summary.
It does not prove path feasibility, runtime execution, value provenance through
indirect calls, or semantic correctness beyond the checked source statements.

Rules are domain-agnostic and reusable across independently discovered objects.
"""
from __future__ import annotations

import re
from typing import Any, Mapping

_NUMBERED_SOURCE_LINE = re.compile(r"(?m)^\s*\d+\s*:\s?")
_CAL_PROCEDURE = re.compile(r"\bPROCEDURE\s+[^\s(]+\s*\(([^)]*)\)", re.I | re.S)
_ASSIGNMENT = re.compile(
    r"(?<![\w])([\w\".]+)\s*:=\s*([^;\n]+)\s*;", re.I)
_IF_CONDITION = re.compile(
    r"\bIF\s+(.+?)\s+THEN\b", re.I | re.S)
_CAL_SINGLE_LITERAL = re.compile(r"'(?:''|[^'])*'", re.S)
_CAL_QUOTED_IDENTIFIER = re.compile(r'"(?:""|[^"])*"', re.S)


def _without_line_numbers(source: str) -> str:
    return _NUMBERED_SOURCE_LINE.sub("", source.replace("\r\n", "\n"))


def _canonical(text: str) -> str:
    return re.sub(r"\s+", "", text).casefold()


def _source_usable(evidence: Mapping[str, Any] | None) -> bool:
    return bool(
        isinstance(evidence, Mapping)
        and isinstance(evidence.get("source"), str)
        and evidence["source"].strip()
        and isinstance(evidence.get("source_sha256"), str)
        and re.fullmatch(r"[0-9a-f]{64}", evidence["source_sha256"], re.I)
        and evidence.get("truncated") is not True
    )


def _mask_comments_and_literals(
    text: str, *, literals: bool = False,
) -> str:
    """Mask C/AL comments and optionally quoted values without shifting offsets.

    Preserve newlines and character positions so source spans remain stable.
    Brace-delimited NAV object bodies are deliberately not treated as comments:
    original-source envelopes can include an OBJECT/CODE tree. Unknown lexical
    forms must not be promoted to a verified causal effect.
    """
    # Avoid Python character scanning for the common comment-free procedure.
    # The fast path is exact: there are no tokens of the requested kind.
    if literals:
        if "'" not in text:
            return text
        # C-optimized regular-expression scan for quoted C/AL literals;
        # retain offsets/newline locations to avoid manufacturing IF tokens.
        def mask_literal(match):
            return "".join("\n" if char == "\n" else " "
                           for char in match.group())
        transformed = _CAL_SINGLE_LITERAL.sub(mask_literal, text)
        if "'" not in transformed:
            return transformed
        # Malformed/unclosed quote: fall through to conservative scanner.
    elif "//" not in text and "(*" not in text:
        return text
    chars = list(text)
    position = 0
    length = len(text)
    while position < length:
        start = position
        if text.startswith("//", position):
            end = text.find("\n", position)
            position = length if end < 0 else end
            for i in range(start, position):
                if chars[i] != "\n":
                    chars[i] = " "
            continue
        if text.startswith("(*", position):
            position += 2
            depth = 1
            while position < length and depth:
                if text.startswith("(*", position):
                    depth += 1
                    position += 2
                elif text.startswith("*)", position):
                    depth -= 1
                    position += 2
                else:
                    position += 1
            for i in range(start, position):
                if chars[i] != "\n":
                    chars[i] = " "
            continue
        if text[position] == "'":
            position += 1
            while position < length:
                if text[position] == "'":
                    if position + 1 < length and text[position + 1] == "'":
                        position += 2
                        continue
                    position += 1
                    break
                position += 1
            if literals:
                for i in range(start, position):
                    if chars[i] != "\n":
                        chars[i] = " "
            continue
        if text[position] == '"':
            position += 1
            while position < length:
                if text[position] == '"':
                    if position + 1 < length and text[position + 1] == '"':
                        position += 2
                        continue
                    position += 1
                    break
                position += 1
            continue
        position += 1
    return "".join(chars)


def _prepared_source(source: str) -> tuple[str, str]:
    """Prepare a source once per investigation; no global/source-generation cache."""
    original = _mask_comments_and_literals(_without_line_numbers(source))
    lexical = _mask_comments_and_literals(original, literals=True)
    return original, lexical


def _assignments_prepared(original: str, lexical: str) -> list[str]:
    return [
        _canonical(f"{found.group(1)}:={found.group(2)}")
        for found in _ASSIGNMENT.finditer(original)
        if lexical[found.start():found.start() + len(found.group(1))].strip()
    ]


def _conditions_prepared(original: str, lexical: str) -> list[str]:
    # IF/THEN words inside a quoted NAV field identifier are not keywords.
    # Keep source offsets by blanking only the keyword-search copy.
    keyword_lexical = (
        _CAL_QUOTED_IDENTIFIER.sub(
            lambda m: "".join("\n" if c == "\n" else " "
                              for c in m.group()), lexical)
        if '"' in lexical else lexical
    )
    result = []
    for start in re.finditer(r"\bIF\b", keyword_lexical, re.I):
        tail = keyword_lexical[start.end():start.end() + 320]
        marker = re.search(r"\bTHEN\b", tail, re.I)
        if marker is None or ";" in tail[:marker.start()]:
            continue
        condition = original[start.end():start.end() + marker.start()]
        if condition.strip():
            result.append(_canonical(condition))
    return result


def _assignment_statements(source: str) -> list[str]:
    original, lexical = _prepared_source(source)
    return _assignments_prepared(original, lexical)


def _if_expressions(source: str) -> list[str]:
    original, lexical = _prepared_source(source)
    return _conditions_prepared(original, lexical)


def _formal_var_names(source: str) -> set[str]:
    """Resolve formal-by-reference names from the exact procedure signature."""
    match = _CAL_PROCEDURE.search(_without_line_numbers(source))
    if not match:
        return set()
    out = set()
    for item in match.group(1).split(";"):
        part = item.strip()
        found = re.match(
            r"^VAR\s+([\w\"]+)(?:@\d+)?\s*:", part, re.I)
        if found:
            out.add(_canonical(found.group(1)))
    return out


def _original_source_excerpts(
    evidence: Mapping[str, Any], operators: tuple[str, ...],
    *, max_lines: int = 8, max_chars_per_line: int = 200,
) -> list[dict[str, Any]]:
    """Bounded original-source recovery; not an expected answer or execution proof."""
    source = str(evidence.get("source", ""))
    result = []
    for index, line in enumerate(source.splitlines(), 1):
        if not any(operator in line.casefold() for operator in operators):
            continue
        parsed = re.match(r"^\s*(\d+)\s*:\s*(.*)$", line)
        number = int(parsed.group(1)) if parsed else index
        raw = (parsed.group(2) if parsed else line).strip()
        if not raw:
            continue
        result.append({
            "source_sha256": evidence.get("source_sha256"),
            "source_line": number,
            "original_statement": raw[:max_chars_per_line],
            "truncated": len(raw) > max_chars_per_line,
            "runtime_verified": False,
        })
        if len(result) >= max_lines:
            break
    return result


def _expand_missing_proofs(
    problems: list[str],
    sources: Mapping[str, Mapping[str, Any]],
    *,
    caller_role: str,
    callee_role: str,
) -> dict[str, list[dict[str, Any]]]:
    """Return source receipts rather than answer or gold for unresolved claims."""
    reasons = set(problems)
    result = {}
    caller = sources.get(caller_role)
    callee = sources.get(callee_role)
    if _source_usable(caller) and reasons.intersection({
        "ORIGIN_ASSIGNMENT_NOT_ATTESTED_IN_CALLER",
        "CALL_GUARD_NOT_ATTESTED_IN_CALLER",
    }):
        result["caller"] = _original_source_excerpts(
            caller, (":=", "if ", "then"))
    if _source_usable(callee) and reasons.intersection({
        "CALLEE_ASSIGNMENT_NOT_ATTESTED_IN_SOURCE",
        "ERROR_GUARD_NOT_ATTESTED_IN_CALLEE",
        "BY_REFERENCE_FORMAL_MISMATCH",
    }):
        result["callee"] = _original_source_excerpts(
            callee, (":=", "if ", "error(", "procedure "))
    return result


def attest_structured_source_claims(
    claims: Mapping[str, Any],
    sources: Mapping[str, Mapping[str, Any]],
    *,
    caller_role: str = "caller",
    callee_role: str = "callee",
) -> dict[str, Any]:
    """Return bounded verification findings; no expected answer is provided.

    Checks declarations/source statements for generic variable origins, IF
    predicates, parameter VAR, ERROR predicates, and explicit callee mutation.
    Exact source-text attestation is deliberately conservative; unknowns must
    be revisited, not promoted to business correctness.
    """
    problems: list[str] = []
    checks: dict[str, str] = {}
    caller = sources.get(caller_role)
    callee = sources.get(callee_role)
    if not _source_usable(caller):
        problems.append("CALLER_ORIGINAL_SOURCE_NOT_ATTESTED")
    if not _source_usable(callee):
        problems.append("CALLEE_ORIGINAL_SOURCE_NOT_ATTESTED")
    if problems:
        return {"accepted": False, "reasons": problems,
                "checked": checks, "source_only": True,
                "runtime_verified": False}

    caller_text = caller["source"]
    callee_text = callee["source"]
    caller_original, caller_lexical = _prepared_source(caller_text)
    callee_original, callee_lexical = _prepared_source(callee_text)
    caller_assignments = _assignments_prepared(caller_original, caller_lexical)
    caller_ifs = _conditions_prepared(caller_original, caller_lexical)
    assignments = _assignments_prepared(callee_original, callee_lexical)
    callee_ifs = _conditions_prepared(callee_original, callee_lexical)

    origin = claims.get("origin")
    if isinstance(origin, str) and any(
        entry.endswith(":=" + _canonical(origin))
        for entry in caller_assignments
    ):
        checks["origin"] = "source_attested"
    else:
        problems.append("ORIGIN_ASSIGNMENT_NOT_ATTESTED_IN_CALLER")

    guard = claims.get("call_guard")
    if isinstance(guard, str) and _canonical(guard) in caller_ifs:
        checks["call_guard"] = "source_attested"
    else:
        problems.append("CALL_GUARD_NOT_ATTESTED_IN_CALLER")

    error_guard = claims.get("error_guard")
    if isinstance(error_guard, str) and _canonical(error_guard) in callee_ifs:
        checks["error_guard"] = "source_attested"
    else:
        problems.append("ERROR_GUARD_NOT_ATTESTED_IN_CALLEE")

    callee_assignment = claims.get("callee_assignment")
    assignment_normalized = (_canonical(callee_assignment)
                             if isinstance(callee_assignment, str) else "")
    if assignment_normalized in assignments:
        checks["callee_assignment"] = "source_attested"
    else:
        problems.append("CALLEE_ASSIGNMENT_NOT_ATTESTED_IN_SOURCE")

    lhs = assignment_normalized.split(":=", 1)[0]
    if lhs:
        declared_var = lhs in _formal_var_names(callee_text)
        if type(claims.get("by_reference")) is bool and (
            claims["by_reference"] == declared_var
        ):
            checks["by_reference"] = "source_attested"
        else:
            problems.append("BY_REFERENCE_FORMAL_MISMATCH")
    else:
        problems.append("BY_REFERENCE_FORMAL_UNRESOLVED")

    if claims.get("runtime_executed") is False:
        checks["runtime_executed"] = "no_runtime_claim"
    else:
        problems.append("RUNTIME_EXECUTION_NOT_SOURCE_VERIFIED")

    return {"accepted": not problems, "reasons": problems,
            "checked": checks, "source_only": True,
            "runtime_verified": False,
            "control_flow_feasibility_verified": False,
            "original_source_recovery": _expand_missing_proofs(
                problems, sources, caller_role=caller_role,
                callee_role=callee_role)}


def _guarded_source_call_analysis(
    source: str, condition: str, statement: str,
) -> dict[str, Any]:
    """Associate a source CALL with its true IF edge and classify contradictions.

    Incompatible simple numeric IF guards can be disproved. All remaining
    paths are Unknown (never declared runtime-feasible).
    """
    from .control_flow import analyze_control_flow
    from .static_guard_constraints import check_simple_numeric_guard_path

    text = _mask_comments_and_literals(_without_line_numbers(source))
    begin = re.search(r"\bBEGIN\b", text, re.I)
    if begin:
        text = text[begin.start():]
    cfg = analyze_control_flow(text)
    if cfg.get("diagnostics"):
        return {"source_attested": False, "guard_path_status": "Unknown",
                "reason": "unsupported_or_ambiguous_cfg"}
    goal_guard, goal_call = _canonical(condition), _canonical(statement).rstrip(";")
    paths: list[list[dict]] = []

    def walk(node: Any, guards: tuple[tuple[str, bool], ...] = ()) -> None:
        if not isinstance(node, dict):
            return
        kind = node.get("type")
        if kind == "if":
            predicate = str(node.get("condition") or "")
            walk(node.get("true_branch"), guards + ((predicate, True),))
            walk(node.get("false_branch"), guards + ((predicate, False),))
            return
        if kind == "case":
            # CASE-arm feasibility is not implemented; do not invent proof.
            return
        if kind == "block":
            for child in node.get("children") or []:
                walk(child, guards)
            return
        if kind == "statement":
            source_stmt = _canonical(str(node.get("source") or "")).rstrip(";")
            if source_stmt != goal_call or not any(
                _canonical(guard) == goal_guard and outcome
                for guard, outcome in guards
            ):
                return
            paths.append([{"condition": guard, "outcome": outcome}
                          for guard, outcome in guards])

    for root in cfg.get("nodes") or []:
        walk(root)
    if not paths:
        return {"source_attested": False, "guard_path_status": "Unknown",
                "reason": "call_not_found_on_guarded_true_edge"}
    results = [check_simple_numeric_guard_path(path) for path in paths]
    contradicted = all(result["status"] == "Contradicted"
                       for result in results)
    return {
        "source_attested": True,
        "guard_path_status": "Contradicted" if contradicted else "Unknown",
        "reason": ("all_source_paths_have_incompatible_numeric_guards"
                   if contradicted else "runtime_path_feasibility_unverified"),
        "source_path_count": len(paths),
        "contradicted_source_paths": sum(
            result["status"] == "Contradicted" for result in results),
        "runtime_feasibility_verified": False,
    }


def _guarded_source_call(
    source: str, condition: str, statement: str,
) -> bool:
    return _guarded_source_call_analysis(
        source, condition, statement)["source_attested"]


def attest_procedure_source_statements(
    claims: list[dict[str, Any]],
    sources: Mapping[str, Mapping[str, Any]],
    *,
    max_claims: int = 16,
) -> dict[str, Any]:
    """Optional, generic MCP claim review against original procedure source.

    A verified result means the literal assignment, IF predicate or formal
    declaration was attested in the stated original procedure. It NEVER proves
    the branch was executed or that two separately attested lines are causally
    reachable. Unknown is retained for missing/ambiguous source.
    """
    if type(claims) is not list or not 1 <= len(claims) <= max_claims:
        raise ValueError("source_claims must contain 1..16 claims")
    result = []
    kinds = {"assignment", "if_condition", "formal_by_reference",
             "guarded_call", "var_assignment"}
    for position, claim in enumerate(claims):
        if not isinstance(claim, dict):
            raise ValueError("Each source claim must be an object")
        role = claim.get("source_role", "callee")
        kind = claim.get("claim_kind")
        expression = claim.get("expression")
        if role not in {"caller", "callee"} or kind not in kinds:
            raise ValueError("Unknown source role or source claim kind")
        if not isinstance(expression, str) or not 0 < len(expression) <= 240:
            raise ValueError("source claim expression must be 1..240 characters")
        source = sources.get(role)
        outcome = {
            "index": position, "claim_kind": kind,
            "source_role": role,
            "status": "Unknown",
            "source_attested": False,
            "runtime_verified": False,
            "causal_path_verified": False,
        }
        if not _source_usable(source):
            outcome["reason"] = "original_procedure_source_unavailable_or_truncated"
            result.append(outcome)
            continue
        source_text = source["source"]
        expected = _canonical(expression)
        if kind == "assignment":
            matches = expected in _assignment_statements(source_text)
        elif kind == "if_condition":
            matches = expected in _if_expressions(source_text)
        elif kind == "formal_by_reference":
            matches = expected in _formal_var_names(source_text)
        elif kind == "var_assignment":
            target_name = expected.split(":=", 1)[0]
            matches = (":=" in expected
                       and target_name in _formal_var_names(source_text)
                       and expected in _assignment_statements(source_text))
        else:
            guard = claim.get("condition")
            if not isinstance(guard, str) or not 0 < len(guard) <= 240:
                raise ValueError("guarded_call requires a bounded condition")
            guarded = _guarded_source_call_analysis(
                source_text, guard, expression)
            matches = guarded["source_attested"]
            outcome["guard_path_status"] = guarded["guard_path_status"]
            outcome["guard_path_reason"] = guarded["reason"]
            outcome["source_path_count"] = guarded.get("source_path_count", 0)
            outcome["contradicted_source_paths"] = guarded.get(
                "contradicted_source_paths", 0)
        outcome.update({
            "status": (
                "ContradictedSourcePath"
                if kind == "guarded_call" and matches
                and outcome.get("guard_path_status") == "Contradicted"
                else "VerifiedSourceStatement" if matches else "Unknown"),
            "reason": ("original_source_statement_attested" if matches
                       else "statement_not_attested_in_bounded_procedure"),
            "source_attested": matches,
            "source_sha256": source["source_sha256"],
            "source_citation": source.get("source_citation"),
            "guarded_call_possible": bool(matches and kind == "guarded_call"),
            "by_reference_mutation_possible": bool(
                matches and kind == "var_assignment"),
            "reaching_definition_verified": False,
            "downstream_data_mutation_verified": False,
        })
        result.append(outcome)
    return {
        "claims": result,
        "verified_original_statements": sum(
            item["source_attested"] for item in result),
        "total_claims": len(result),
        "source_statement_coverage_complete": all(
            item["source_attested"] for item in result),
        "business_semantic_correctness_verified": False,
        "causal_path_feasibility_verified": False,
        "runtime_verified": False,
        "status": ("SourceStatementsAttested" if all(
            item["source_attested"] for item in result) else "PartialOrUnknown"),
    }
