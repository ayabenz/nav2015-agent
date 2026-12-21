"""Conservative, provider-neutral NAV causal answer synthesis from original source.

Selection is driven by evidence structure and question concept alignment, not
a known business question, source object ID or procedure name. Outputs source
conditions verbatim with explicit static/conditional qualification.
"""
from __future__ import annotations

from .semantic_concepts import matched_concepts, _GENERIC_WORDS, _OPERATION_WORDS
from .reasoning_evidence import split_identifiers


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
        # Compare CASE *option values*, not the Record variable/type prefix.
        # Prefer the most specific option supported by the question. Avoid
        # matching a generic option to a more specific sibling by mere prefix.
        variants = [piece.strip(' "')
                    for piece in branch["label"].split("::")[1:]]
        variant_tokens = set().union(*[
            split_identifiers(value) for value in variants
        ]) if variants else set()
        asked = split_identifiers(question)
        direct_hits = len(variant_tokens & asked)
        extraneous = len(variant_tokens - asked)
        align = matched_concepts(question, branch["label"])
        ranked.append((direct_hits, -extraneous,
                       len(align["matched"]), -branch["line"],
                       branch, sources))
    ranked.sort(key=lambda x: (-x[0], -x[1], -x[2], x[3]))
    top = ranked[0]
    if top[0] == 0 or (len(ranked) > 1 and top[:3] == ranked[1][:3]):
        return None, assignments
    return top[4], top[5]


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
                + (80 if witness.get('source_reachable_from_entrypoint') else 0)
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
    source_lines = _source_row_map(witness)
    effect_start = chain["effect"]["line"]
    effect_rows = []
    for ln in range(effect_start, effect_start + 12):
        if ln not in source_lines:
            break
        effect_rows.append(source_lines[ln].strip())
        if ");" in source_lines[ln]:
            break
    full_effect = " ".join(effect_rows)
    lines.append(
        f"Efek: {full_effect} "
        f"(datascrip.zip!/{path}:{effect_start}-{effect_start + len(effect_rows) - 1})."
    )
    refs.append(f"datascrip.zip!/{path}:{effect_start}-{effect_start + len(effect_rows) - 1}")
    if branch:
        next_labels = [
            label["line"] for label in witness.get("case_labels") or []
            if label["line"] > branch["line"]
        ]
        until = min(next_labels) if next_labels else chain["effect"]["line"]
        branch_rows = [
            f"{n}: {source_lines[n].rstrip()}" for n in range(branch["line"], min(until, branch["line"] + 45))
            if n in source_lines
        ]
        if branch_rows:
            lines.append("Blok CASE asli (mempertahankan IF/ELSE):\n" +
                         "\n".join(branch_rows))
            refs.append(f"datascrip.zip!/{path}:{branch['line']}-{min(until - 1, branch['line'] + 44)}")
    # For unnamed object triggers, preserve source line identity rather than
    # inventing a procedure name. Prioritize direct IF guarded calls.
    callers = witness.get("same_object_callers") or []
    scored = []
    for caller in callers:
        original = " ".join(row.get("text", "")
                            for row in (caller.get("caller_scope_source") or caller.get("nearby_original_source", [])))
        alignment = matched_concepts(question, original)
        substantial = sum(1 for match in alignment["matched"]
                          if match["concept"] not in _GENERIC_WORDS | _OPERATION_WORDS)
        weighted = substantial * 5 + len(alignment["matched"])
        scored.append((weighted, bool(_caller_guards(caller)), caller))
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
        nearby = caller.get("caller_scope_source") or caller.get("nearby_original_source") or []
        filters = [
            row for row in nearby
            if any(op in row["text"].upper() for op in ("SETRANGE(", "SETFILTER(", "FIND", "WHSE"))
        ]
        for row in filters[-9:]:
            lines.append(f"Caller context: {row['text'].strip()} ({row['citation']}).")
            refs.append(row["citation"])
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
        if row["text"].strip().upper().startswith("EXIT") and row["line"] - 1 in source_lines:
            guard = source_lines[row["line"] - 1].strip()
            if guard.upper().startswith("IF "):
                lines.append(f"Syarat penghentian awal: {guard} "
                             f"(datascrip.zip!/{path}:{row['line'] - 1}).")
                refs.append(f"datascrip.zip!/{path}:{row['line'] - 1}")
    # Source-grounded business prose is assembled from the *selected* branch,
    # its actual guards, assignments and one caller; never from object-specific
    # or question-specific answer templates. Keep C/AL expressions literal.
    executive = []
    if scored:
        chosen_call = scored[0][2]
        direct_call_guards = _caller_guards(chosen_call)
        if direct_call_guards:
            guard = direct_call_guards[-1]
            executive.append(
                f"Pemanggilan {witness['procedure']} terjadi pada jalur "
                f"IF {guard['predicate']} THEN, melalui "
                f"{chosen_call['call_statement']} ({chosen_call['citation']})."
            )
    if witness.get("source_reachable_from_entrypoint"):
        edge = witness.get("entrypoint_call_edge") or {}
        executive.append(f"Jalur ditemukan dari entrypoint melalui CALL "
                         f"{edge.get('caller', 'unknown')} → "
                         f"{edge.get('callee', witness['procedure'])} "
                         f"({edge.get('citation', witness['procedure_citation'])}).")
    if branch:
        executive.append(
            f"Untuk CASE {branch['label']} "
            f"(datascrip.zip!/{path}:{branch['line']}), "
            "aturan yang diperiksa adalah kondisional, bukan wajib untuk "
            "setiap transaksi."
        )
    branch_guards = [
        guard for guard in predicate_map.values()
        if branch is None or guard["line_start"] > branch["line"]
    ]
    branch_guards.sort(key=lambda item: item["line_start"])
    if branch_guards:
        outer = branch_guards[0]
        executive.append(
            f"Syarat awal: {outer['predicate']} "
            f"(datascrip.zip!/{path}:{outer['line_start']}-{outer['line_end']})."
        )
    assignments_by_line = sorted(assignments, key=lambda a: a["line"])
    for number, assignment in enumerate(assignments_by_line):
        candidates = _guards_for_assignment(chain, branch, assignment)
        candidates.sort(key=lambda g: g["line_start"])
        nested = candidates[-1] if candidates else None
        conditional = (
            f"jika {nested['predicate']}" if nested else
            "pada jalur source ini"
        )
        else_line = next((
            ln for ln in range(assignments_by_line[number - 1]["line"] + 1,
                               assignment["line"])
            if number and ln in source_lines
            and source_lines[ln].strip().upper() == "ELSE"
        ), None) if number else None
        prefix = (f"Jika tidak (ELSE baris {else_line}), "
                  if else_line else "")
        executive.append(
            prefix + f"{conditional}, maka {assignment['target']} := "
            f"{assignment['value'].rstrip(';')} ({assignment['citation']})."
        )
    if chain.get("terminal_guards"):
        terminal = chain["terminal_guards"][-1]
        executive.append(
            f"Jika {terminal['predicate']} terpenuhi, "
            f"pemrosesan memanggil {full_effect} "
            f"(datascrip.zip!/{path}:{effect_start}-"
            f"{effect_start + len(effect_rows) - 1})."
        )
    executive.append(qualification)
    lines.append(qualification)
    return {
        "status": "conditional_source_explanation",
        "business_summary": "\n".join(executive),
        "text": "\n".join(executive) + "\n\nEvidence source:\n" + "\n".join(lines),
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
