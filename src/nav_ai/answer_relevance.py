"""Source-grounded relevance and executable-looking rule pairs for NAV C/AL.

These are bounded *static conditional* assertions: no claim that an actual
transaction executed, that a user is configured, or that a branch is feasible.
Relevance is based on question concepts in the same procedure, not object names.
"""
from __future__ import annotations

import re
from collections import defaultdict

from .reasoning_evidence import plan_intent, split_identifiers, observe_statement, _unquoted
from .semantic_concepts import matched_concepts

_IF = re.compile(r"^\s*(?:IF|ELSE\s+IF)\s+(.*?)\s+THEN\b", re.I)
_ERROR = re.compile(r"\b(?:ERROR|FIELDERROR|TESTFIELD)\s*\(", re.I)
_WRITE = re.compile(r"\b(?:INSERT|MODIFY|DELETE|MODIFYALL|DELETEALL)\s*(?:[;(])", re.I)
_RETURN = re.compile(r"\bEXIT\s*\(", re.I)
_FILTER = re.compile(r"\b(?:SETFILTER|SETRANGE)\s*\(", re.I)
_COMMENT = re.compile(r"^\s*(?://|/\*|\*)")
_BARE = frozenset(["the", "and", "for", "code", "object", "status", "apa", "data"])

def _anchors(query: str) -> set[str]:
    plan = plan_intent(query)
    return set(plan["target_terms"]) - _BARE

def _source_concepts(path: str, procedure: str, statement: str) -> set[str]:
    # File names include non-business ids and must NOT be counted as relevance.
    return split_identifiers(procedure + " " + statement)

def _relevant(query: str, source_text: str, expanded: set[str]) -> dict:
    """Independent bilingual concepts, not accidental multi-synonym hits."""
    result = matched_concepts(query, source_text)
    source_terms = split_identifiers(source_text)
    expanded_only = expanded & source_terms
    return {
        "original_term_matches": sorted(m["concept"] for m in result["matched"]),
        "expanded_matches": sorted(expanded_only),
        "original_coverage": result["coverage"],
        "required_original_matches": result["required"],
        "topic_grounded": result["grounded"],
        "missing_concepts": result["missing"],
    }


def assess_evidence(query: str, evidence: list[dict],
                    expanded_terms: list[str] | None = None,
                    *, max_rules: int = 16) -> dict:
    """Classify source claims and pair guards with nearby effects conservatively.

    A 'guarded' rule is a source adjacency observation only. It is not proven
    by a NAV parser/CFG to be the actual reachability condition.
    """
    anchors = _anchors(query)
    expanded = set(split_identifiers(" ".join(expanded_terms or []))) | anchors
    scopes = defaultdict(dict)
    source_hashes = {}
    for item in evidence:
        if not item.get("verified"):
            continue
        key = (item["path"], item.get("procedure", ""))
        source_hashes[item["path"]] = item.get("source_sha256")
        for row in item.get("context", []):
            scopes[key][row["line"]] = row["statement"]
    rules = []
    counted = {"relevant_statements": 0, "irrelevant_statements": 0}
    for (path, procedure), mapped in scopes.items():
        # Do not pair statements across gaps: a result's context can be sparse.
        ordered = sorted(mapped.items())
        scope_terms = split_identifiers(procedure)
        # A procedure name alone is insufficient: candidate must also match
        # at least one term in the executable statement or its local guard.
        for i, (line_no, statement) in enumerate(ordered):
            if _COMMENT.match(statement):
                continue
            observation = observe_statement(statement)
            executable = _unquoted(statement)
            if observation["kind"] == "non_executable":
                continue
            statement_terms = split_identifiers(statement)
            measured = _relevant(query, procedure + " " + statement, expanded)
            direct = matched_concepts(query, statement)["matched"]
            if not measured["topic_grounded"] or not direct:
                counted["irrelevant_statements"] += 1
                continue
            counted["relevant_statements"] += 1
            kind, guard = "source_observation", None
            guard_line = None
            if _IF.search(executable):
                kind = "conditional_predicate"
                guard = _IF.search(statement).group(1)
            elif _ERROR.search(executable):
                kind = "validation_or_error"
            elif _FILTER.search(executable):
                kind = "record_filter"
            elif _WRITE.search(executable):
                kind = "possible_mutation"
            elif _RETURN.search(executable):
                kind = "possible_return"
            elif observation.get("assignment"):
                kind = "assignment"
            if kind == "source_observation":
                continue
            # Conjunctively tie a *nearby* guard to ERROR/TESTFIELD or a write,
            # but do not assert CFG parentage (ELSE/BEGIN nesting unresolved).
            if kind in ("validation_or_error", "possible_mutation", "possible_return"):
                for prior_line, prior_stmt in reversed(ordered[:i]):
                    if line_no - prior_line > 4:
                        break
                    hit = _IF.search(_unquoted(prior_stmt))
                    if hit:
                        guard, guard_line = hit.group(1), prior_line
                        break
            refs = [f"datascrip.zip!/{path}:{line_no}"]
            if guard_line is not None:
                refs.append(f"datascrip.zip!/{path}:{guard_line}")
            rules.append({
                "kind": kind,
                "source_path": path,
                "procedure": procedure,
                "source_line": line_no,
                "source_sha256": source_hashes[path],
                "statement": statement,
                "guard": guard,
                "citations": refs,
                "question_alignment": measured,
                "source_semantics": (
                    "guard_text_nearby_not_cfg_verified" if guard_line is not None
                    else "literal_statement_only"
                ),
                "execution_verified": False,
                "branch_feasibility_verified": False,
                "runtime_entity_membership_verified": False,
            })
            if len(rules) >= max_rules:
                break
        if len(rules) >= max_rules:
            break
    rules.sort(
        key=lambda x: (-len(x["question_alignment"]["original_term_matches"]),
                       x["kind"] not in ("validation_or_error", "conditional_predicate", "record_filter"),
                       x["source_path"], x["source_line"])
    )
    return {
        "status": "relevant_static_rules" if rules else "insufficient_semantic_evidence",
        "question_anchors": sorted(anchors),
        "rules": rules[:max_rules],
        "relevant_statement_count": counted["relevant_statements"],
        "discarded_unrelated_statements": counted["irrelevant_statements"],
        "answer_ready": False,
        "complete_answer_ready": False,
        "runtime_verified": False,
        "control_flow_verified": False,
        "semantic_accuracy_independently_measured": False,
        "reason_for_limitations": (
            "Same-procedure statement relevance and nearby guard evidence are not "
            "a feasible interprocedural execution path or active configuration."
        ),
    }
