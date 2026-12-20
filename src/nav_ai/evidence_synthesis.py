"""General evidence-aware NAV answer draft, without inferred runtime facts.

Statements are rendered only as source observations. The caller may use the
structured claims to produce a fuller answer after verifying data/CFG gaps.
"""
from __future__ import annotations

from collections import defaultdict


def synthesize_evidence(reasoning: dict, *, max_claims: int = 8, relevance: dict | None = None) -> dict:
    plan = reasoning.get("plan") or {}
    facts = reasoning.get("facts") or []
    values = reasoning.get("candidate_values") or []
    flows = reasoning.get("local_data_flow_hints") or []
    mode = plan.get("question_type", "explanation")
    claims = []
    seen = set()
    eligible = None if relevance is None else {
        citation for rule in relevance.get("rules", [])
        for citation in rule.get("citations", [])[:1]
    }
    if mode == "enumeration" and plan.get("enumeration_target", "values") != "rules":
        for item in values:
            if item.get("entity_field_aligned") is False:
                continue
            if eligible is not None and item.get("citation") not in eligible:
                continue
            value = item.get("value", "")
            polarity = item.get("polarity", "unclassified")
            proof_kind = ("excluded_by_source_predicate" if polarity == "exclusion"
                          else "source_literal_not_active_entity")
            key = (value, proof_kind)
            if not value or key in seen:
                continue
            seen.add(key)
            claims.append({
                "kind": "candidate_value",
                "value": value, "proof_kind": proof_kind,
                "citations": [item["citation"]],
                "claim": (f"Literal '{value}' muncul sebagai pengecualian filter, bukan anggota yang terbukti."
                          if polarity == "exclusion" else
                          f"Literal '{value}' ditemukan dalam source, tetapi status entitas belum terbukti."),
                "entity_membership_confirmed": False,
            })
            if len(claims) >= max_claims:
                break
    else:
        if relevance is not None:
            for rule in relevance.get("rules", []):
                citation = rule["citations"][0]
                if citation in seen:
                    continue
                seen.add(citation)
                kind = rule["kind"]
                statement = rule["statement"].strip()[:220]
                procedure = rule.get("procedure") or "object scope"
                description = {
                    "conditional_predicate": "Kondisi yang diperiksa pada source",
                    "validation_or_error": "Pemeriksaan atau error yang tercantum pada source",
                    "record_filter": "Filter record yang diterapkan pada source",
                    "possible_mutation": "Operasi perubahan record yang mungkin dijalankan",
                    "possible_return": "Nilai keluaran yang mungkin dikembalikan",
                    "assignment": "Assignment nilai yang terdapat pada source",
                }.get(kind, "Statement pada source")
                claim = f"{description} ({procedure}): {statement}"
                if rule.get("guard") and len(rule["citations"]) > 1:
                    claim += f". Terdapat kondisi berdekatan: {rule['guard']} (jalur CFG belum diverifikasi)."
                claims.append({
                    "kind": kind,
                    "proof_kind": "static_source_statement",
                    "citations": rule["citations"],
                    "claim": claim,
                    "execution_confirmed": False,
                    "semantic_question_alignment": rule["question_alignment"],
                    "control_flow_verified": False,
                })
                if len(claims) >= max_claims:
                    break
        else:
            for item in facts:
                observed = item.get("observation") or {}
                kind = observed.get("kind")
                if kind not in ("condition", "assignment", "filter_or_field"):
                    continue
                citation = item.get("citation")
                if citation in seen:
                    continue
                seen.add(citation)
                brief = item["source_statement"].strip()[:180]
                claims.append({
                    "kind": kind, "proof_kind": "static_source_statement",
                    "citations": [citation],
                    "claim": f"Source menunjukkan: {brief}",
                    "execution_confirmed": False,
                })
                if len(claims) >= max_claims:
                    break
    if mode == "enumeration" and plan.get("enumeration_target") == "rules":
        intro = (f"Ditemukan {len(claims)} kondisi atau validasi source yang relevan. "
                 "Daftar ini tidak membuktikan kelengkapan jalur eksekusi.")
    elif mode == "enumeration":
        negatives = sum(x["proof_kind"] == "excluded_by_source_predicate" for x in claims)
        intro = (f"Ditemukan {len(claims)} literal terkait pertanyaan pada source NAV; "
                 f"{negatives} merupakan pengecualian filter. "
                 "Ini bukan daftar entitas yang terbukti aktif.")
    elif mode == "reverse_cause":
        intro = "Kondisi atau assignment terkait ditemukan, namun jalur sebab-akibat runtime belum terverifikasi."
    elif mode == "forward_effect":
        intro = "Potensi dampak terindikasi oleh source, tetapi eksekusi dan perubahan data belum terverifikasi."
    else:
        intro = "Berikut observasi source yang relevan, bukan kepastian perilaku runtime."
    if not claims:
        intro = "Belum ditemukan bukti cukup untuk menyusun jawaban yang didukung source."
    needs = list(reasoning.get("missing_proof") or [])
    return {
        "status": "partial_supported" if claims else "insufficient_evidence",
        "question_type": mode,
        "intro": intro,
        "claims": claims,
        "required_next_evidence": needs,
        "full_answer_verified": False,
        "runtime_verified": False,
        "source_citations_present": bool(claims),
        "warning": (
            "Literal, filter, assignment dan Option dalam source tidak otomatis "
            "membuktikan konfigurasi aktif, dampak transaksi, ataupun daftar lengkap."
        ),
    }
