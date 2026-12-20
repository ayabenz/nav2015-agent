"""Source-only answer synthesis for bounded original NAV graph observations.

Every claim is a static conditional observation with original-source pointers.
Nothing here proves branch feasibility, completeness or runtime business state.
"""
from __future__ import annotations

from .semantic_concepts import matched_concepts


def synthesize_graph_observations(
    query: str, *,
    question_type: str,
    guarded_effects: list[dict],
    transitive_var_paths: list[dict],
    max_observations: int = 5,
) -> dict:
    if not 1 <= max_observations <= 20:
        return {"status": "invalid_limit", "observations": [], "text": ""}
    observations = []
    seen = set()
    if question_type in ("reverse_cause", "explanation", "enumeration"):
        for rule in guarded_effects:
            chain = rule.get("condition_chain") or []
            source_ref, source_sha = rule.get("source_citation"), rule.get("source_sha256")
            if not chain or not source_ref or not source_sha:
                continue
            if not all(g.get("condition") and g.get("citation") for g in chain):
                continue
            procedure = rule.get("caller_procedure") or "(procedure unresolved)"
            statement = rule.get("statement", "").strip()
            text_for_matching = (
                procedure + " " + statement + " " +
                " ".join(g["condition"] for g in chain)
            )
            relevance = matched_concepts(query, text_for_matching)
            if not relevance["grounded"]:
                continue
            kind = rule.get("kind", "")
            if question_type in ("reverse_cause", "enumeration") and kind not in (
                "error", "validation"
            ):
                continue
            conditions = " DAN ".join(g["condition"] for g in chain)
            refs = list(dict.fromkeys(
                [g["citation"] for g in chain] + [source_ref]
            ))
            key = ("guarded", tuple(refs))
            if key in seen:
                continue
            seen.add(key)
            observations.append({
                "observation_type": "conditional_source_effect",
                "text": (
                    f"Source procedure {procedure} memiliki cabang IF dengan "
                    f"kondisi '{conditions}' dan statement '{statement}'. "
                    "Ini hubungan sintaks statis; prasyarat eksekusi lengkap belum terbukti."
                ),
                "citations": refs,
                "source_sha256": source_sha,
                "question_relevance": relevance["coverage"],
                "execution_proven": False,
                "branch_feasibility_verified": False,
                "claim_semantically_verified": False,
            })
    if question_type in ("forward_effect", "explanation"):
        for path in transitive_var_paths:
            chain = path.get("call_chain") or []
            writes = path.get("terminal_write_citations") or []
            if len(chain) < 2 or not writes:
                continue
            if not all(
                hop.get("call_citation") and hop.get("declaration_citation") and
                hop.get("callee_procedure") for hop in chain
            ):
                continue
            root = path.get("root_actual") or ""
            target = chain[-1]["callee_procedure"]
            relevance = matched_concepts(
                query, root + " " + target + " " +
                " ".join(hop["callee_procedure"] for hop in chain)
            )
            if not relevance["grounded"]:
                continue
            refs = list(dict.fromkeys(
                [ref for hop in chain for ref in (
                    hop["call_citation"], hop["declaration_citation"]
                )] + writes
            ))
            key = ("var", tuple(refs))
            if key in seen:
                continue
            seen.add(key)
            details = path.get("terminal_write_details") or []
            fields = list(dict.fromkeys(
                str(detail["target_field"]) for detail in details
                if detail.get("target_field")
            ))
            field_info = (
                " Field yang ditulis menurut source: " + ", ".join(fields[:5]) + "."
                if fields else ""
            )
            observations.append({
                "observation_type": "possible_transitive_VAR_effect",
                "text": (
                    f"Source menunjukkan parameter VAR '{root}' diteruskan "
                    f"melalui {len(chain)} CALL sampai procedure '{target}', "
                    "dengan witness statement perubahan pada source tujuan."
                    + field_info +
                    " Ini kemungkinan efek statis, bukan bukti perubahan runtime."
                ),
                "citations": refs,
                "question_relevance": relevance["coverage"],
                "execution_proven": False,
                "branch_feasibility_verified": False,
                "claim_semantically_verified": False,
            })
    observations.sort(key=lambda item: (
        -item["question_relevance"], item["observation_type"], item["citations"][0]
    ))
    observations = observations[:max_observations]
    return {
        "status": ("partial_static_observations" if observations
                   else "no_relevant_graph_observation"),
        "observations": observations,
        "text": "\n".join(item["text"] for item in observations),
        "complete_answer": False,
        "runtime_verified": False,
        "semantic_business_accuracy": "not_measured",
    }
