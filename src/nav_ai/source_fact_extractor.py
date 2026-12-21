"""Bounded structural C/AL fact extraction with no runtime claims.

Every fact retains the original source identity and immutable line reference.
Statements are classified, not solved; negated filter operands stay negated.
"""
from __future__ import annotations

import re

_SET_FILTER = re.compile(
    r"""\b(?P<receiver>[A-Za-z_]\w*)\.SETFILTER\(\s*
    (?P<field>"[^"]+"|[A-Za-z_][\w.]*)\s*,\s*
    '(?P<pattern>(?:''|[^'])*)'""", re.I | re.X)
_SET_RANGE = re.compile(
    r"""\b(?P<receiver>[A-Za-z_]\w*)\.SETRANGE\(\s*
    (?P<field>"[^"]+"|[A-Za-z_][\w.]*)\s*(?:,\s*(?P<value>[^)]*))?\)""", re.I | re.X)
_BRANCH = re.compile(r"\b(?:IF|ELSE\s+IF)\s+(.+?)\s+THEN\b", re.I)
_WRITE = re.compile(r"\b(?:INSERT|MODIFY|DELETE|MODIFYALL|DELETEALL|RENAME)\s*(?:\(|;)", re.I)
_VALIDATION = re.compile(r"\b(?:TESTFIELD|VALIDATE)\s*\(", re.I)
_ERRORS = re.compile(r"\b(?:ERROR|FIELDERROR)\s*\(", re.I)
_EXIT = re.compile(r"\bEXIT\s*\(", re.I)


def _unquoted_code(line: str) -> str:
    """Strip quoted C/AL literals to avoid recognizing fake executable tokens."""
    output, i = [], 0
    while i < len(line):
        if line[i:i + 2] == "//":
            break
        if line[i] in ("'", '"'):
            quote = line[i]
            i += 1
            while i < len(line):
                if line[i] == quote:
                    if i + 1 < len(line) and line[i + 1] == quote:
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            output.append(" ")
            continue
        output.append(line[i])
        i += 1
    return "".join(output)


def classify_line(statement: str) -> dict | None:
    """Return only a literal source observation and conservative interpretation."""
    executable = _unquoted_code(statement)
    if not executable.strip():
        return None
    # Filter parsing uses raw C/AL literals but only after verifying executable call.
    if re.search(r"\b[A-Za-z_]\w*\.SETFILTER\s*\(", executable, re.I):
        match = _SET_FILTER.search(statement)
        if match:
            atoms = [part.strip() for part in match["pattern"].split("&")]
            exclusion = bool(atoms) and all(
                atom.startswith("<>") and len(atom) > 2
                for atom in atoms
            )
            return {
                "kind": "filter",
                "receiver": match["receiver"],
                "field": match["field"].strip('"'),
                "expression": match["pattern"],
                "conjunctions": atoms,
                "operator_class": "all_exclusions" if exclusion else "unresolved_filter_expression",
                "meaning": "records_matching_filter_only",
            }
    if re.search(r"\b[A-Za-z_]\w*\.SETRANGE\s*\(", executable, re.I):
        match = _SET_RANGE.search(statement)
        if match:
            return {
                "kind": "range",
                "receiver": match["receiver"],
                "field": match["field"].strip('"'),
                "expression": (match["value"] or "").strip(),
                "meaning": "source_range_only",
            }
    branch = _BRANCH.search(statement) if _BRANCH.search(executable) else None
    if branch:
        return {"kind": "branch", "condition_text": branch.group(1).strip(),
                "meaning": "static_branch_condition_not_feasibility"}
    if _VALIDATION.search(executable):
        return {"kind": "validation", "meaning": "validation_statement_not_execution"}
    if _ERRORS.search(executable):
        return {"kind": "error", "meaning": "error_statement_not_execution"}
    if _EXIT.search(executable):
        return {
            "kind": "exit", "expression": statement.strip(),
            "meaning": "return_expression_in_original_source_not_runtime_result",
        }
    if _WRITE.search(executable):
        return {"kind": "write_token", "meaning": "write_source_token_not_ledger_effect"}
    return None


def extract_structural_facts(evidence: list[dict], limit: int = 40) -> list[dict]:
    """Build unique source-grounded structural facts from retrieved context."""
    output = []
    seen = set()
    for item in evidence:
        path = item["path"]
        for row in item.get("context", []):
            line = row["line"]
            key = (path, line)
            if key in seen:
                continue
            seen.add(key)
            fact = classify_line(row["statement"])
            if fact is None:
                continue
            output.append({
                **fact,
                "source_path": path,
                "source_line": line,
                "source_citation": "datascrip.zip!/" + path + ":" + str(line),
                "source_sha256": item.get("source_sha256"),
                "procedure_hint": item.get("procedure", ""),
                "runtime_verified": False,
                "semantic_execution_verified": False,
            })
            if len(output) >= limit:
                return output
    return output
