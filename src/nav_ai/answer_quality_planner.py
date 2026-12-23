"""Reusable, evidence-driven planning for NAV source questions.

This module does not infer business answers, object IDs or actual runtime
execution. It describes proof obligations and bounded retrieval tasks.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Mapping

_OBJECT = re.compile(r"(?i)\b(codeunit|page|table|report|xmlport|query)\s*[-#:]?\s*(\d{1,8})\b")
_CUES = {
    "enumeration": (r"\b(?:daftar|list|semua|seluruh|setiap|masing.masing|mana saja|apa saja|which|all|each|every|enumerate|berapa banyak|hitung (?:total|jumlah|banyak)|count (?:all|total|number))\b",),
    "reverse_reasoning": (r"\b(?:mengapa|kenapa|penyebab|sebab|menyebab\w*|disebabkan|karena|why|cause|root cause|gagal|error|failed|tertolak)\b",),
    "forward_reasoning": (r"\b(?:apa yang terjadi|apa akibat\w*|apa konsekuensi\w*|apa efek|efek apa|bagaimana jika|what happens|what if|jika diubah|when changed|efek perubahan|memicu|berdampak pada)\b",),
    "impact": (r"\b(?:impact|dependency|dependensi|dampak|dipakai|references|terpengaruh|berpengaruh|pengaruh|mempengaruhi|memengaruhi|ketergantungan)\b",),
    "data_lineage": (r"\b(?:asal|dari mana|darimana|berasal|bersumber|peroleh|dihitung|perhitungan dari|calculated from|diturunkan dari|lineage|data flow|alur data|assignment|diisi dari|sumber nilai)\b",),
    "conditional": (r"\b(?:syarat|kapan|when|condition|kondisi|validasi|validation|aturan|rule|perlu|harus|wajib|mandatory|required|jika|bila|apabila|ketika|asalkan|seandainya|hanya jika|unless|provided that)\b",),
    "comparison": (r"\b(?:beda|perbedaan|bandingkan|compare|versus|vs\.?|difference|lebih dari)\b",),
    "business_process": (r"\b(?:alur|proses|workflow|business process|process flow|end.to.end|posting flow|how does|posting|post)\b",),
    "object_or_source": (r"\b(?:source|source code|kode sumber|kode program|code|procedure|prosedur|fungsi|function|object|objek|implementasi)\b",),
    "entity_discovery": (r"\b(?:cari|temukan|find|discover|locate|yang termasuk|memenuhi|termasuk)\b",),
}
_ORDER = (
    "enumeration", "reverse_reasoning", "forward_reasoning", "impact",
    "data_lineage", "conditional", "comparison", "business_process",
    "object_or_source", "entity_discovery",
)
# Obligations are capabilities, NOT assumptions that evidence has been found.
_OBLIGATIONS = {
    "enumeration": ("entity_candidates", "membership_predicate", "search_coverage"),
    "reverse_reasoning": ("observed_effect", "backward_dependencies", "path_conditions"),
    "forward_reasoning": ("change_origin", "forward_dependencies",
                          "side_effects", "path_conditions"),
    "impact": ("dependency_graph", "affected_entities",
               "source_spans", "path_conditions"),
    "data_lineage": ("symbol_resolution", "assignment_origins",
                     "field_lineage", "path_conditions"),
    "conditional": ("branch_conditions", "validation_paths", "source_spans"),
    "comparison": ("comparison_operands", "comparable_evidence", "differences"),
    "business_process": ("process_roots", "reachable_calls", "process_effects"),
    "object_or_source": ("object_identity", "source_spans"),
    "entity_discovery": ("entity_candidates", "identity_resolution"),
}
# Capability-to-tool hints stay domain independent and never imply a tool succeeded.
_CAPABILITY_TO_TASK = {
    "entity_candidates": "search_nav_source_symbols",
    "membership_predicate": "read_nav_object_cal_source",
    "search_coverage": "get_analysis_coverage",
    "observed_effect": "read_nav_object_cal_source",
    "backward_dependencies": "find_nav_direct_callers",
    "path_conditions": "analyze_nav_procedure_conditions",
    "change_origin": "read_nav_object_cal_source",
    "forward_dependencies": "find_nav_direct_callees",
    "side_effects": "find_nav_table_references",
    "dependency_graph": "analyze_nav_entrypoint_call_graph",
    "affected_entities": "trace_nav_transitive_callers",
    "source_spans": "read_nav_object_cal_source",
    "symbol_resolution": "search_nav_source_symbols",
    "assignment_origins": "read_nav_object_cal_source",
    "field_lineage": "read_nav_object_cal_source",
    "branch_conditions": "analyze_nav_procedure_conditions",
    "validation_paths": "read_nav_object_cal_source",
    "comparison_operands": "search_nav_source_symbols",
    "comparable_evidence": "retrieve_business_evidence",
    "differences": "lookup_nav_procedure_metadata",
    "process_roots": "discover_nav_entrypoint_candidates",
    "reachable_calls": "analyze_nav_entrypoint_call_graph",
    "process_effects": "find_nav_table_references",
    "object_identity": "lookup_nav_object_metadata",
    "identity_resolution": "search_nav_source_symbols",
}


def understand_question(question: str) -> dict:
    """Return multi-intent proof requirements without inventing NAV facts."""
    if not isinstance(question, str) or not question.strip():
        return {"status": "insufficient_question", "intents": [],
                "primary_intent": "unknown", "proof_requirements": [],
                "explicit_objects": [], "ambiguities": ["question_empty"]}
    # Normalize common inflectional/quantifier forms before detecting
    # reasoning *operations*. This is task grammar, never NAV domain mapping.
    query = " ".join(question.casefold().split())
    query = re.sub(r"\bseberapa\s+banyak\b", "berapa banyak", query)
    query = re.sub(r"\bprasyarat\b", "syarat", query)
    query = re.sub(r"\bdiperoleh\b", "peroleh", query)
    intents = [name for name in _ORDER if any(
        re.search(pattern, query, re.I) for pattern in _CUES[name])]
    objects = list(dict.fromkeys(
        f"{kind.capitalize()} {int(num)}" for kind, num in _OBJECT.findall(query)
    ))
    if objects and not intents:
        intents = ["object_or_source"]
    if not intents:
        # Absence of strong task cues must NOT silently mean a process question.
        intents = ["entity_discovery"]
    # Every substantive NAV answer must be traceable to original source.
    # This is an evidence obligation, not a claim that a matching span exists.
    obligations = ["source_spans", *dict.fromkeys(
        requirement for intent in intents for requirement in _OBLIGATIONS[intent]
    )]
    obligations = list(dict.fromkeys(obligations))
    return {
        "status": "planned",
        "intents": intents,
        "primary_intent": intents[0],
        "proof_requirements": obligations,
        "explicit_objects": objects,
        "ambiguities": [],
        "runtime_verified": False,
        "semantic_answer_verified": False,
    }


def make_plan(question: str, *, inspect_source: bool = True,
              max_steps: int = 8, max_source_reads: int = 2,
              observed: Mapping | None = None) -> dict:
    """Compute bounded tasks, then re-plan from observed proof coverage.

    Observed maps requirement names to 'verified', 'missing', 'failed',
    'contradicted', 'conditional', or 'unknown'. A failed tool is not evidence.
    """
    understanding = understand_question(question)
    seen = observed or {}
    if not isinstance(seen, Mapping):
        raise TypeError("observed must be a mapping")
    requirements = understanding["proof_requirements"]
    remaining = [key for key in requirements if seen.get(key) != "verified"]
    tasks = []
    # All implicit-object questions require entity/symbol discovery before
    # target-bound causal tasks. A reasoning intent never identifies its object.
    if (inspect_source and not understanding["explicit_objects"] and remaining
            and understanding["intents"] != ["business_process"]):
        tasks.append("search_nav_source_symbols")
    for requirement in remaining:
        tool = _CAPABILITY_TO_TASK[requirement]
        if not inspect_source and tool not in ("retrieve_business_evidence",):
            continue
        if tool == "read_nav_object_cal_source" and max_source_reads < 1:
            continue
        if tool not in tasks:
            tasks.append(tool)
    return {
        "schema_version": 1,
        "understanding": understanding,
        "requirements": requirements,
        "verified_requirements": [r for r in requirements if seen.get(r) == "verified"],
        "unmet_requirements": remaining,
        "tasks": tasks,
        "task_budget": {"max_steps": max_steps, "max_source_reads": max_source_reads},
        "inspect_source": inspect_source,
        "status": "insufficient_question" if understanding["status"] != "planned"
                  else "unresolved" if remaining and not tasks
                  else "complete" if not remaining else "pending_evidence",
        "complete": bool(requirements) and not remaining,
        "runtime_verified": False,
        "semantic_answer_verified": False,
    }


def replan_from_evidence(plan: Mapping, evidence: Mapping) -> dict:
    """Update obligations from independently assessed evidence, not query text.

    Never upgrade a retrieved citation or a tool 'success' to verified.
    """
    understanding = plan["understanding"]
    requirements = list(understanding["proof_requirements"])
    observed = {key: value for key, value in evidence.items()
                if key in requirements
                and value in ("verified", "missing", "failed", "contradicted",
                              "conditional", "unknown")}
    remaining = [key for key in requirements if observed.get(key) != "verified"]
    tasks = []
    if (plan.get("inspect_source", True) and not understanding["explicit_objects"]
            and remaining and understanding["intents"] != ["business_process"]):
        tasks.append("search_nav_source_symbols")
    for requirement in remaining:
        tool = _CAPABILITY_TO_TASK[requirement]
        if not plan.get("inspect_source", True) and tool != "retrieve_business_evidence":
            continue
        if tool == "read_nav_object_cal_source" and not plan["task_budget"]["max_source_reads"]:
            continue
        if tool not in tasks:
            tasks.append(tool)
    return {
        **dict(plan),
        "observed": observed,
        "verified_requirements": [r for r in requirements if observed.get(r) == "verified"],
        "unmet_requirements": remaining,
        "tasks": tasks,
        "complete": bool(requirements) and not remaining,
        "status": ("complete" if requirements and not remaining
                   else "pending_evidence" if tasks
                   else "unresolved"),
        "runtime_verified": False,
        "semantic_answer_verified": False,
    }
