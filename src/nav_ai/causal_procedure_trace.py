"""Source-verified causal witnesses from arbitrary C/AL procedures.

This is a conservative lexical/control-structure investigation, not a claim of
full CFG feasibility or runtime execution. Candidate procedure identity comes
from original-source discovery, never from known questions or object IDs.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from zipfile import ZipFile

from .source_fact_extractor import _unquoted_code
from .semantic_concepts import matched_concepts
from .universal_retrieval import _OBJECT, _DECL

_ASSIGN = re.compile(r'^\s*(?P<target>[A-Za-z_]\w*(?:\."[^"]+"|\.\w+)?|\"[^"]+\")\s*:=\s*(?P<value>.+)', re.I)
_IF = re.compile(r'^\s*(?:IF|ELSE\s+IF)\s+(.+)', re.I)
_BRANCH_LABEL = re.compile(r'^\s*(?P<label>.+::(?:"[^"]+"|[A-Za-z_]\w*)(?:\s*,\s*.+)?)\s*:\s*$', re.I)
_ERROR = re.compile(r'\b(?:ERROR|FIELDERROR|TESTFIELD)\s*\(', re.I)
_CALL_EXCLUDE = re.compile(r'^\s*(?:(?:LOCAL\s+)?PROCEDURE|//)', re.I)


def _citation(path: str, start: int, stop: int | None = None) -> str:
    return f"datascrip.zip!/{path}:{start}" + (f"-{stop}" if stop and stop != start else "")


def _if_conditions(lines: list[str], base: int) -> list[dict]:
    """Capture original multi-line IF conditions up to THEN (at most 12 lines)."""
    found = []
    for pos, text in enumerate(lines):
        code = _unquoted_code(text)
        match = _IF.match(code)
        if not match:
            continue
        parts = []
        for part in lines[pos:min(len(lines), pos + 12)]:
            parts.append(part.strip())
            if re.search(r'\bTHEN\b', _unquoted_code(part), re.I):
                break
        else:
            continue
        expression = " ".join(parts)
        if not re.search(r'\bTHEN\b', _unquoted_code(expression), re.I):
            continue
        found.append({
            "line_start": base + pos, "line_end": base + pos + len(parts) - 1,
            "predicate": re.sub(r'^\s*(?:ELSE\s+)?IF\s+', "", re.split(r'\bTHEN\b', expression, 1, flags=re.I)[0], flags=re.I).strip(),
        })
    return found


def trace_procedure_witnesses(
    question: str, *, path: str, declaration_line: int,
    data_dir: str = "data", expected_archive_sha256: str | None = None,
    max_procedure_lines: int = 650,
) -> dict:
    """Read complete bounded procedure, link its conditional effects and calls."""
    if (not isinstance(path, str) or not _OBJECT.fullmatch(path)
            or type(declaration_line) is not int or declaration_line < 1
            or type(max_procedure_lines) is not int or not 40 <= max_procedure_lines <= 1200):
        return {"status": "invalid_request"}
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    if not archive.is_file():
        return {"status": "source_unavailable"}
    with ZipFile(archive) as z:
        try:
            info = z.getinfo(path)
        except KeyError:
            return {"status": "member_not_found"}
        if info.file_size > 15 * 1024 * 1024:
            return {"status": "source_member_too_large"}
        raw = z.read(info)
    sha = hashlib.sha256(raw).hexdigest()
    lines = raw.decode("utf-8-sig", "replace").splitlines()
    if declaration_line > len(lines) or not _DECL.search(lines[declaration_line - 1]):
        return {"status": "invalid_procedure_declaration"}
    name = _DECL.search(lines[declaration_line - 1]).group(1)
    end = declaration_line
    while end < len(lines) and end - declaration_line < max_procedure_lines:
        if _DECL.search(lines[end]):
            break
        end += 1
    truncated = end < len(lines) and not _DECL.search(lines[end])
    start_idx = declaration_line - 1
    scope = lines[start_idx:end]
    guards = _if_conditions(scope, declaration_line)
    case_labels = [{
        "line": declaration_line + pos,
        "label": match["label"].strip(),
        "indent": len(text) - len(text.lstrip()),
    } for pos, text in enumerate(scope) if
        (match := _BRANCH_LABEL.match(text))]

    def branch_for(position: int) -> dict | None:
        preceding = [label for label in case_labels if label["line"] <= position]
        if not preceding:
            return None
        # CASE siblings share indentation. Do not carry an earlier sibling
        # beyond the next label, and avoid asserting branch reachability.
        return preceding[-1]

    assignments = []
    effects = []
    for pos, text in enumerate(scope):
        line_no = declaration_line + pos
        executable = _unquoted_code(text)
        assignment = _ASSIGN.match(text) if ':=' in executable else None
        if assignment:
            assignments.append({
                "line": line_no,
                "target": assignment["target"],
                "value": assignment["value"].strip(),
                "branch": branch_for(line_no),
                "citation": _citation(path, line_no),
            })
        if _ERROR.search(executable):
            effects.append({
                "line": line_no,
                "statement": text.strip(),
                "branch": branch_for(line_no),
                "citation": _citation(path, line_no),
            })
    # Guard at a terminal effect may depend on an earlier assignment in any
    # CASE sibling. Preserve each branch separately and mark syntactic scope.
    causal_chains = []
    for effect in effects[:16]:
        terminal_guards = [
            guard for guard in guards
            if guard["line_end"] < effect["line"] <= guard["line_end"] + 3
        ]
        deps = set()
        for guard in terminal_guards:
            predicate = guard["predicate"].strip()
            if re.fullmatch(r'[A-Za-z_]\w*', predicate):
                deps.add(predicate.casefold())
        value_sources = [
            a for a in assignments if a["target"].casefold() in deps
            and a["line"] < effect["line"]
        ]
        branches = []
        for assignment in value_sources:
            branch = assignment["branch"]
            key = (branch or {}).get("line")
            if key not in {item.get("line") for item in branches}:
                if branch:
                    branches.append(branch)
        conditions = []
        for assignment in value_sources:
            relevant_guards = [
                g for g in guards
                if g["line_start"] < assignment["line"]
                and g["line_end"] >= ((assignment["branch"] or {}).get("line") or declaration_line)
            ]
            # Include broad parent IF and nearby inner IF; preserve source order.
            for guard in relevant_guards[-5:]:
                if guard["line_start"] not in {c["line_start"] for c in conditions}:
                    conditions.append(guard)
        chains_source = [
            _citation(path, item["line_start"], item["line_end"])
            for item in conditions + terminal_guards
        ] + [a["citation"] for a in value_sources] + [effect["citation"]]
        # Lexical chains support inspection but not exact IF/CASE feasibility.
        causal_chains.append({
            "effect": effect,
            "terminal_guards": terminal_guards,
            "guard_variables": sorted(deps),
            "possible_assignments": value_sources[:30],
            "case_branches": branches,
            "possible_branch_guards": conditions[:20],
            "citations": list(dict.fromkeys(chains_source)),
            "proof_scope": "original_source_lexical_guard_and_assignment_candidates",
            "runtime_verified": False,
            "cfg_path_verified": False,
        })
    # Search same member for invocations of this procedure, not just extracted
    # outgoing references. This recovers local calls that graph scanners miss.
    invoke = re.compile(r'\b' + re.escape(name) + r'\s*(?:\(|;)', re.I)
    callers = []
    current_name = ""
    for idx, text in enumerate(lines, 1):
        decl = _DECL.search(text)
        if decl:
            current_name = decl.group(1)
        if idx == declaration_line or _CALL_EXCLUDE.match(text):
            continue
        if not invoke.search(_unquoted_code(text)):
            continue
        preceding = lines[max(0, idx - 55):idx]
        # Infer the closest enclosing IF ... THEN BEGIN block by indentation
        # and source order. Comparing the *local* caller scope prevents a
        # preceding sibling branch from contaminating semantic call ranking.
        call_indent = len(text) - len(text.lstrip())
        possible_blocks = [
            n for n in range(max(0, idx - 56), idx - 1)
            if re.match(r"^\\s*IF\\b", _unquoted_code(lines[n]), re.I)
            and re.search(r"\\bTHEN\\s+BEGIN\\b", _unquoted_code(lines[n]), re.I)
            and len(lines[n]) - len(lines[n].lstrip()) < call_indent
        ]
        scoped_start = possible_blocks[-1] + 1 if possible_blocks else max(1, idx - 18)
        scoped_rows = [
            {"line": ln, "text": lines[ln - 1],
             "citation": _citation(path, ln)}
            for ln in range(scoped_start, idx + 1)
        ]
        relevant_guards = _if_conditions(
            [row["text"] for row in scoped_rows], scoped_start
        )
        callers.append({
            "caller_procedure": current_name,
            "call_line": idx,
            "call_statement": text.strip(),
            "citation": _citation(path, idx),
            "caller_scope_start": scoped_start,
            "caller_scope_source": scoped_rows[:80],
            "preceding_conditions": [
                guard for guard in relevant_guards if guard["line_end"] <= idx
            ][-8:],
            "nearby_original_source": [
                {"line": ln, "text": lines[ln - 1],
                 "citation": _citation(path, ln)}
                for ln in range(max(1, idx - 18), idx + 1)
            ],
            "call_execution_verified": False,
        })
        if len(callers) >= 12:
            break

    # Rank source effect chains by matching the question's business branch.
    for chain in causal_chains:
        context = " ".join(
            [b["label"] for b in chain["case_branches"]]
            + [g["predicate"] for g in chain["possible_branch_guards"]]
            + [a["value"] for a in chain["possible_assignments"]]
        )
        chain["question_alignment"] = matched_concepts(question, context)
    causal_chains.sort(key=lambda c: (
        -c["question_alignment"]["coverage"],
        -len(c["case_branches"]),
        c["effect"]["line"],
    ))
    return {
        "status": "success", "path": path,
        "procedure": name, "declaration_line": declaration_line,
        "source_member_sha256": sha,
        "source_archive_sha256": expected_archive_sha256,
        "procedure_citation": _citation(path, declaration_line, end),
        "procedure_source_lines": [
            {"line": declaration_line + idx, "text": text,
             "citation": _citation(path, declaration_line + idx)}
            for idx, text in enumerate(scope)
        ][:220],
        "procedure_line_count": len(scope),
        "procedure_truncated": truncated or len(scope) > 220,
        "case_labels": case_labels[:30],
        "condition_count": len(guards),
        "causal_chains": causal_chains[:8],
        "same_object_callers": callers,
        "source_verified": True,
        "runtime_verified": False,
        "complete_cfg_verified": False,
    }
