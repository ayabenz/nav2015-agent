"""Domain-independent NAV C/AL evidence reasoning primitives.

This module extracts *observations* from code, not executed business truth.
Every value and relation must be linked to original source lines. No built-in
warehouse codes, company configuration, or domain-specific answer templates.
"""
from __future__ import annotations

from collections import defaultdict
import re

_TOKEN = re.compile(r"[A-Za-z_][A-Za-z_0-9]*|\d+", re.U)
_IDENTIFIER = r'(?:[A-Za-z_][\w]*|"[^"]+")'
_REF = rf"{_IDENTIFIER}(?:\.{_IDENTIFIER})*"
_ASSIGN = re.compile(rf"^\s*(?P<target>{_REF})\s*:=\s*(?P<rhs>.+?)\s*;\s*(?://.*)?$")
_CALL = re.compile(rf"(?P<receiver>{_REF})\s*\.\s*(?P<operation>VALIDATE|SETFILTER|SETRANGE|TESTFIELD|GET|INSERT|MODIFY|DELETE|TRANSFERFIELDS)\s*\(", re.I)
_LITERAL = re.compile(r"'((?:''|[^'])*)'")
_OPTION = re.compile(r"\b(?P<ref>[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*)::(?P<option>[A-Za-z_]\w*)")
_BRANCH = re.compile(r"\b(?:IF|ELSE\s+IF)\b.+\bTHEN\b|\bCASE\b.+\bOF\b", re.I)
_STOPWORDS = set(
    "apa apakah yang mana saja siapa sudah belum pakai memakai menggunakan dari di ke oleh pada "
    "untuk dengan bagaimana mengapa kenapa jika apabila semua daftar list what which who are is "
    "does do the of in to and or by show give me explain tentang itu ini kode nilai data "
    "tunjukkan jelaskan terkait digunakan memakai sistem".split()
)
_ENUM = re.compile(r"\b(mana saja|apa saja|daftar|sebutkan|list|which|all|enumerate)\b", re.I)
_CAUSE = re.compile(r"\b(kenapa|mengapa|penyebab|sebab|why|root cause|mengakibatkan)\b", re.I)
_EFFECT = re.compile(r"\b(dampak|pengaruh|akibat|hasil|effect|impact|changes?|happens?)\b", re.I)
_VALUE = re.compile(r"\b(nilai|kode|code|value|constant|konstanta|option|daftar|list|mana saja)\b", re.I)


def split_identifiers(text: str) -> set[str]:
    parts = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", text)
    parts = re.sub(r"([A-Z])([A-Z][a-z])", r"\1 \2", parts)
    return {x.lower() for x in _TOKEN.findall(parts) if len(x) > 1}


def plan_intent(query: str, expanded_terms: list[str] | None = None) -> dict:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query is required")
    terms = split_identifiers(query) - _STOPWORDS
    expanded = set(terms)
    for term in expanded_terms or []:
        expanded.update(split_identifiers(term))
    enumeration = bool(_ENUM.search(query))
    causal = bool(_CAUSE.search(query))
    forward = bool(_EFFECT.search(query))
    target = sorted(terms)
    # Enumeration is an output shape, not synonymous with a list of literal
    # values. "Which conditions?" asks for source rules, not location codes.
    rule_nouns = {"kondisi", "syarat", "validasi", "pemeriksaan", "langkah",
                  "alur", "sebab", "penyebab", "conditions", "rules",
                  "validations", "checks", "steps"}
    value_nouns = {"kode", "nilai", "constant", "konstanta", "option",
                   "nomor", "values", "codes", "numbers"}
    raw_question_terms = split_identifiers(query)
    enumeration_target = (
        "rules" if enumeration and bool(raw_question_terms & rule_nouns) else
        "values" if enumeration and bool(raw_question_terms & value_nouns) else
        "mixed" if enumeration else "not_applicable"
    )
    needs = ["source_literal", "field_reference", "condition", "variable_assignment"]
    if enumeration or _VALUE.search(query):
        needs += ["candidate_value", "value_origin", "membership_proof"]
    if causal:
        needs += ["incoming_calls", "preconditions", "definitions"]
    if forward:
        needs += ["outgoing_calls", "writes", "dependents"]
    return {
        "question_type": ("enumeration" if enumeration else "reverse_cause" if causal else
                          "forward_effect" if forward else "explanation"),
        "direction": "reverse" if causal else "forward" if forward else "bidirectional",
        "enumeration_target": enumeration_target,
        "target_terms": target,
        "retrieval_terms": sorted(expanded),
        "evidence_requirements": needs,
        "runtime_state_required": bool(re.search(
            r"\b(saat ini|sekarang|aktif|actually|currently|already|sudah)\b", query, re.I)),
        "complete_without_runtime": False,
    }


def _unquoted(statement: str) -> str:
    output, i = [], 0
    while i < len(statement):
        if statement[i:i+2] == "//":
            break
        if statement[i] in ("'", '"'):
            quote = statement[i]
            output.append(" ")
            i += 1
            while i < len(statement):
                if statement[i] == quote:
                    if i + 1 < len(statement) and statement[i + 1] == quote:
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            continue
        output.append(statement[i])
        i += 1
    return "".join(output)


def observe_statement(statement: str) -> dict:
    """Classify literal source text. Raw literal values are not runtime records."""
    code = _unquoted(statement)
    if not code.strip():
        return {"kind": "non_executable", "assignment": None, "options": [],
                "condition_present": False, "values": [], "relations": [],
                "execution_verified": False}
    match = _ASSIGN.match(statement.strip())
    assignment = None
    relations = []
    if match:
        target, rhs = match.group("target"), match.group("rhs")
        assignment = {"target": target, "expression": rhs,
                      "direct_literal": bool(re.fullmatch(r"'(?:''|[^'])*'|\d+(?:\.\d+)?", rhs))}
        relations.append({"kind": "assignment", "from": rhs, "to": target})
    for hit in _CALL.finditer(code):
        relations.append({"kind": hit.group("operation").lower(),
                          "receiver": hit.group("receiver"), "line_local": True})
    values = []
    # Only literal values in executable expressions, not comments or text-only source.
    if match or relations or _BRANCH.search(code):
        for literal in _LITERAL.finditer(statement):
            value = literal.group(1).replace("''", "'")
            if value:
                # A filter exclusion is not evidence that the excluded value is a member.
                before = statement[:literal.start()]
                excluded = bool(re.search(r"\bSETFILTER\s*\(", code, re.I) and
                                value.lstrip().startswith("<>"))
                values.append({"value": value, "kind": "string",
                               "polarity": "exclusion" if excluded else "unclassified",
                               "field_membership_proven": False})
    if assignment and re.fullmatch(r"\d+(?:\.\d+)?", assignment["expression"]):
        values.append({"value": assignment["expression"], "kind": "number",
                       "polarity": "unclassified", "field_membership_proven": False})
    options = [{"reference": m.group("ref"), "option": m.group("option")}
               for m in _OPTION.finditer(code)]
    kind = ("assignment" if assignment else
            "condition" if _BRANCH.search(code) else
            "filter_or_field" if relations else "other")
    return {"kind": kind, "assignment": assignment, "options": options,
            "values": values, "relations": relations,
            "condition_present": bool(_BRANCH.search(code)),
            "execution_verified": False}


def reason_evidence(query: str, verified_evidence: list[dict],
                    expanded_terms: list[str] | None = None, max_facts: int = 80) -> dict:
    """Rank candidate facts by question relevance, resolve local assignment origin.

    Cross-object jumps are *navigation suggestions* until graph and source
    generation equivalence have been verified. No unsupported code values
    are promoted to actual configured business entities.
    """
    plan = plan_intent(query, expanded_terms)
    rows = []
    seen = set()
    for item in verified_evidence:
        if not item.get("verified"):
            continue
        for line in item.get("context", []):
            key = (item["path"], line["line"])
            if key in seen:
                continue
            seen.add(key)
            observation = observe_statement(line["statement"])
            if observation["kind"] == "non_executable":
                continue
            tokens = split_identifiers(line["statement"])
            matched = sorted(set(plan["target_terms"]) & tokens)
            expanded = sorted((set(plan["retrieval_terms"]) - set(plan["target_terms"])) & tokens)
            requirements = plan["evidence_requirements"]
            structured = (observation["kind"] in ("assignment", "filter_or_field", "condition")
                          or bool(observation["values"]))
            objective = (("candidate_value" in requirements and bool(observation["values"]))
                         or ("value_origin" in requirements and bool(observation["assignment"]))
                         or ("preconditions" in requirements and observation["condition_present"])
                         or ("writes" in requirements and any(
                            r["kind"] in ("insert", "modify", "delete") for r in observation["relations"])))
            # Exact topic relevance and requested proof type dominate generic object title hits.
            score = 8 * len(matched) + 2 * len(expanded) + 6 * int(objective) + 2 * int(structured)
            if not score:
                continue
            rows.append({
                "source_path": item["path"], "source_line": line["line"],
                "source_sha256": item.get("source_sha256"),
                "citation": f"datascrip.zip!/{item['path']}:{line['line']}",
                "procedure_hint": item.get("procedure", ""),
                "score": score, "matched_terms": matched,
                "observation": observation,
                "source_statement": line["statement"],
                "runtime_verified": False,
            })
    ranked = sorted(rows, key=lambda r: (-r["score"], r["source_path"], r["source_line"]))
    selected = ranked[:max_facts]
    by_scope = defaultdict(list)
    for row in rows:
        by_scope[(row["source_path"], row["procedure_hint"])].append(row)
    # Link direct assignment definitions to uses in the same procedure. This is
    # textual may-reach reasoning only: no CFG dominance, branch, or VAR claim.
    paths = []
    for row in selected:
        stmt = row["source_statement"]
        observation = row["observation"]
        references = split_identifiers(stmt)
        scope = (row["source_path"], row["procedure_hint"])
        earlier = [candidate for candidate in by_scope[scope]
                   if candidate["source_line"] < row["source_line"] and
                   candidate["observation"].get("assignment") and
                   candidate["observation"]["assignment"]["target"].lower() in stmt.lower()]
        if earlier:
            preceding = sorted(earlier, key=lambda c: -c["source_line"])[0]
            paths.append({
                "kind": "potential_reaching_definition",
                "from": preceding["citation"], "to": row["citation"],
                "variable": preceding["observation"]["assignment"]["target"],
                "path_feasibility": "not_verified",
                "interprocedural": False,
            })
    values = []
    for row in selected:
        observation = row["observation"]
        statement = row["source_statement"]
        literal_start = re.search(r"'(?:''|[^'])*'", statement)
        # Entity typing: do not present error/status literals as warehouse/
        # customer/etc values solely because their enclosing object matched.
        ref_text = (observation.get("assignment") or {}).get("target", "")
        if not ref_text:
            ref_text = statement[:literal_start.start()] if literal_start else statement
        identifier_terms = split_identifiers(ref_text)
        type_match = bool(identifier_terms & set(plan["retrieval_terms"]))
        for v in observation["values"]:
            values.append({**v, "citation": row["citation"],
                           "evidence_kind": observation["kind"],
                           "entity_field_aligned": type_match,
                           "business_entity_confirmed": False})
        for option in observation.get("options", []):
            ref_aligned = bool(split_identifiers(option["reference"]) &
                               set(plan["retrieval_terms"]))
            values.append({"value": option["option"], "kind": "option",
                           "polarity": "unclassified", "citation": row["citation"],
                           "evidence_kind": observation["kind"],
                           "entity_field_aligned": ref_aligned,
                           "business_entity_confirmed": False})
    return {
        "status": "evidence_found" if selected else "no_relevant_facts",
        "plan": plan, "facts": selected, "candidate_values": values,
        "local_data_flow_hints": paths[:30],
        "support_status": "static_source_observations_only",
        "entity_membership_verified": False, "branch_feasibility_verified": False,
        "execution_order_verified": False, "runtime_verified": False,
        "answer_complete": False,
        "missing_proof": (["live_configuration_or_transaction_records"]
                          if plan["runtime_state_required"] else []) +
                         ["semantic_entity_membership", "feasible_control_flow",
                          "cross_object_data_flow", "independently_verified_answer"],
    }
