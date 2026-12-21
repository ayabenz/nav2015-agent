"""Conservative, provider-neutral NAV causal answer synthesis from original source.

Selection is driven by evidence structure and question concept alignment, not
a known business question, source object ID or procedure name. Outputs source
conditions verbatim with explicit static/conditional qualification.
"""
from __future__ import annotations

from .semantic_concepts import matched_concepts


def _branch_choice(question: str, chain: dict) -> tuple[dict | None, list[dict]]:
    assignments = chain.get("possible_assignments") or []
    branch_groups: dict[int, tuple[dict, list[dict]]] = {}
    for assignment in assignments:
        branch = assignment.get("branch")
        if not branch:
            continue
        entry = branch_groups.setdefault(branch["line"], (branch, []))
        entry[1].append(assignment)
    if not branch_groups:
        return None, assignments
    ranked = []
    for branch, sources in branch_groups.values():
        align = matched_concepts(question, branch["label"])
        ranked.append((len(align["matched"]), align["coverage"],
                       -branch["line"], branch, sources))
    ranked.sort(key=lambda x: (-x[0], -x[1], x[2]))
    top = ranked[0]
    # If a question did not distinguish among CASE branches, do not suppress
    # alternatives or pretend that selecting one branch proves applicability.
    if top[0] == 0 or (len(ranked) > 1 and top[:2] == ranked[1][:2]):
        return None, assignments
    return top[3], top[4]


def _source_row_map(witness: dict) -> dict[int, str]:
    return {
        row["line"]: row["text"] for row in witness.get("procedure_source_lines", [])
    }


def _guards_for_assignment(chain: dict, branch: dict | None,
                           assignment: dict) -> list[dict]:
    """Use only IF guards inside the chosen CASE branch and before assignment."""
    outer = chain.get("possible_branch_guards") or []
    start = branch["line"] if branch else 0
    return [
        item for item in outer
        if start < item["line_start"] < assignment["line"]
    ]


def _caller_guards(call: dict) -> list[dict]:
    at = call.get("call_line", 0)
    return [
        item for item in (call.get("preceding_conditions") or [])
        if item.get("line_end", 0) < at <= item.get("line_end", 0) + 2
    ]


def synthesize_causal_source_answer(question: str, witnesses: list[dict]) -> dict:
    """Render one strongest supported static causal explanation, with limits."""
    candidates = []
    for witness in witnesses:
        for chain in witness.get("causal_chains") or []:
            if not chain.get("guard_variables") or not chain.get("possible_assignments"):
                continue
            branch, assignments = _branch_choice(question, chain)
            if not assignments:
                continue
            effect = chain.get("effect") or {}
            if "ERROR" not in str(effect.get("statement", "")).upper() and "FIELDERROR" not in str(effect.get("statement", "")).upper():
                continue
            align = matched_concepts(
                question, witness["procedure"] + " " +
                (branch["label"] if branch else "") + " " +
                " ".join(g.get("predicate", "") for g in chain.get("possible_branch_guards", [])),
            )
            score = (
                len(align["matched"]) * 10
                + (25 if branch else 0)
                + (18 if witness.get("same_object_callers") else 0)
                + (15 if any(_caller_guards(c) for c in witness.get("same_object_callers") or []) else 0)
                + min(len(assignments), 5) * 2
            )
            candidates.append((score, witness, chain, branch, assignments))
    if not candidates:
        return {
            "status": "insufficient_causal_evidence",
            "text": "",
            "source_verified": False,
            "complete_answer_ready": False,
        }
    candidates.sort(key=lambda item: (-item[0], item[1]["path"],
                                      item[2]["effect"]["line"]))
    _, witness, chain, branch, assignments = candidates[0]
    path = witness["path"]
    refs = [witness["procedure_citation"]]
    lines = []
    qualification = (
        "Analisis kondisional berdasarkan source C/AL; bukan bukti konfigurasi "
        "aktif atau eksekusi runtime."
    )
    lines.append(
        f"Procedure {witness['procedure']} ({witness['procedure_citation']}) "
        f"memuat jalur validasi dan penolakan."
    )
    if branch:
        lines.append(
            f"Cabang dokumen yang relevan: {branch['label']} "
            f"(datascrip.zip!/{path}:{branch['line']})."
        )
        refs.append(f"datascrip.zip!/{path}:{branch['line']}")
    # Include each distinct condition in original notation. Never merge CASE
    # sibling predicates into one Boolean rule.
    grouped: dict[str, dict] = {}
    for assignment in assignments:
        key = assignment["line"]
        local_guards = _guards_for_assignment(chain, branch, assignment)
        # Separate enclosing location/quantity prerequisite from nested tests.
        if not local_guards:
            continue
        grouped[str(key)] = {"assignment": assignment, "guards": local_guards}
    predicate_map = {}
    for item in grouped.values():
        for guard in item["guards"]:
            predicate_map[guard["line_start"]] = guard
    if predicate_map:
        for guard in sorted(predicate_map.values(), key=lambda x: x["line_start"]):
            predicate = guard["predicate"]
            lines.append(
                f"IF {predicate} THEN "
                f"(datascrip.zip!/{path}:{guard['line_start']}-{guard['line_end']})."
            )
            refs.append(f"datascrip.zip!/{path}:{guard['line_start']}-{guard['line_end']}")
    for assignment in assignments:
        lines.append(
            f"{assignment['target']} := {assignment['value']} "
            f"({assignment['citation']}); berlaku pada jalur kondisional di atas."
        )
        refs.append(assignment["citation"])
    for guard in chain.get("terminal_guards") or []:
        lines.append(f"IF {guard['predicate']} THEN "
                     f"(datascrip.zip!/{path}:{guard['line_start']}).")
        refs.append(f"datascrip.zip!/{path}:{guard['line_start']}")
    lines.append(
        f"Efek: {chain['effect']['statement']} ({chain['effect']['citation']})."
    )
    refs.append(chain["effect"]["citation"])
    # For unnamed object triggers, preserve source line identity rather than
    # inventing a procedure name. Prioritize direct IF guarded calls.
    callers = witness.get("same_object_callers") or []
    scored = []
    for caller in callers:
        original = " ".join(row.get("text", "")
                            for row in caller.get("nearby_original_source", []))
        coverage = matched_concepts(question, original)["coverage"]
        scored.append((coverage, bool(_caller_guards(caller)), caller))
    scored.sort(key=lambda t: (-t[0], -int(t[1]),
                               t[2].get("call_line", 0)))
    if scored:
        caller = scored[0][2]
        caller_name = caller.get("caller_procedure") or "object-level posting/trigger code"
        lines.append(
            f"Pemanggil: {caller_name} memanggil "
            f"{caller['call_statement']} ({caller['citation']})."
        )
        refs.append(caller["citation"])
        for condition in _caller_guards(caller):
            lines.append(
                f"Prasyarat pemanggilan: IF {condition['predicate']} THEN "
                f"(datascrip.zip!/{path}:{condition['line_start']})."
            )
            refs.append(f"datascrip.zip!/{path}:{condition['line_start']}")
        # Show relevant source context for filters that bind the posting scope.
        nearby = caller.get("nearby_original_source") or []
        filters = [
            row for row in nearby
            if any(op in row["text"].upper() for op in ("SETRANGE(", "SETFILTER(", "FIND", "WHSE"))
        ]
        for row in filters[-9:]:
            lines.append(f"Caller context: {row['text'].strip()} ({row['citation']}).")
            refs.append(row["citation"])
    source_lines = _source_row_map(witness)
    prologue = [
        {"line": num, "text": source_lines[num]} for num in sorted(source_lines)
        if num < min((branch or {}).get("line", 999999), chain["effect"]["line"])
        and any(token in source_lines[num].upper()
                for token in ("SETRANGE(", "SETFILTER(", "FINDSET", "EXIT;"))
    ]
    for row in prologue[:8]:
        lines.append(f"Filter/penghentian awal: {row['text'].strip()} "
                     f"(datascrip.zip!/{path}:{row['line']}).")
        refs.append(f"datascrip.zip!/{path}:{row['line']}")
    lines.append(qualification)
    return {
        "status": "conditional_source_explanation",
        "text": "\n".join(lines),
        "selected_procedure": witness["procedure"],
        "selected_source_path": path,
        "selected_case_branch": branch,
        "selected_assignment_count": len(assignments),
        "matched_business_concepts": matched_concepts(question, lines[0])["matched"],
        "citations": list(dict.fromkeys(refs)),
        "source_verified": True,
        "conditional": True,
        "complete_cfg_verified": False,
        "runtime_verified": False,
        "complete_answer_ready": False,
        "claim_policy": "conditional_source_witnesses_no_unsupported_runtime_claims",
    }
