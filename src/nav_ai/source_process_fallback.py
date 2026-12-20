"""Canonical-miss recovery: question-first, source-attested answer with honest scope.

BPR catalogs are optional for arbitrary NAV questions. A missing BPR cannot
override independently verified original-source evidence. No source values or
question-specific object identities are embedded in this module.
"""
from __future__ import annotations

import re
from .universal_retrieval import retrieve_universal_evidence

_TEMPORAL = re.compile(r"\b(?:CURRENTDATETIME|CURRENTDATE|TODAY|WORKDATE|TIME)\b", re.I)
_FILTER = re.compile(r"\.\s*SETFILTER\s*\(\s*(?P<field>\"[^\"]+\"|[\w.]+)\s*,\s*'(?P<op><=|>=|<>|<|>|=)[^']*'[^;]*", re.I)
_DATE_FIELD = re.compile(r"(?i)\b(date|time|tanggal|waktu|start|end|awal|akhir)\b")


def recover_question_from_source(query: str, *, data_dir: str, results_dir: str,
                                 max_source_reads: int = 2) -> dict | None:
    """Read bounded verified original-source evidence when canonical report misses."""
    if max_source_reads < 1:
        return None
    source = retrieve_universal_evidence(
        query, data_dir=data_dir, results_dir=results_dir,
        limit=min(12, max(4, max_source_reads * 4)),
        max_hops=2, max_candidates=180,
    )
    if source.get("status") != "success" or not source.get("evidence"):
        return None
    verified = [e for e in source["evidence"] if e.get("verified")]
    if not verified:
        return None
    draft = source.get("grounded_answer_draft") or {}
    evidence_rules = (source.get("evidence_relevance") or {}).get("rules") or []
    # Temporal evidence comes from one procedure / object and *actual source
    # expressions*, never merely from similarly named objects.
    temporal = []
    seen = set()
    for item in verified:
        for span in item.get("context", []):
            stmt = span.get("statement", "")
            match = _FILTER.search(stmt)
            if not match or not _DATE_FIELD.search(match.group("field")):
                continue
            if not _TEMPORAL.search(stmt):
                continue
            key = (item["path"], span["line"])
            if key in seen:
                continue
            seen.add(key)
            temporal.append({
                "field": match.group("field").strip('"'),
                "comparison": match.group("op"),
                "source_expression": stmt.strip()[:300],
                "source_citation": f"datascrip.zip!/{item['path']}:{span['line']}",
                "procedure_hint": item.get("procedure", ""),
                "source_sha256": item.get("source_sha256"),
                "execution_verified": False,
            })
            if len(temporal) >= 12:
                break
    claims = draft.get("claims", [])[:10]
    time_question = bool(re.search(r"(?i)\b(kapan|when|waktu|tanggal|periode|period|jadwal)\b", query))
    if time_question and temporal:
        citations = [t["source_citation"] for t in temporal]
        summary = (
            "Source NAV memeriksa periode waktu melalui filter: " +
            "; ".join(f'{t["field"]} {t["comparison"]} CURRENTDATETIME'
                      for t in temporal[:4]) +
            ". Pemeriksaan hanya dapat terjadi saat procedure terkait dipanggil; "
            "titik pemanggilan dan eksekusi runtime belum dibuktikan."
        )
    elif claims:
        citations = [ref for claim in claims for ref in claim.get("citations", [])]
        summary = draft.get("intro", "Source menyediakan bukti terkait, tetapi jawaban belum lengkap.")
    elif evidence_rules:
        citations = [ref for rule in evidence_rules[:8] for ref in rule.get("citations", [])]
        summary = "Ditemukan aturan source yang relevan; kondisi eksekusi belum diverifikasi."
    else:
        citations = [f'datascrip.zip!/{e["path"]}:{e["line"]}' for e in verified]
        summary = "Ditemukan source relevan, tetapi tidak cukup untuk memastikan jawaban."
    return {
        "status": "partial_source_evidence",
        "query": query,
        "answer": summary,
        "source_answer": {
            "text": summary,
            "citations": list(dict.fromkeys(citations))[:24],
            "conditional_time_evidence": temporal,
            "claims": claims,
            "source_generation_sha256": source.get("source_sha256"),
            "is_partial": True,
            "runtime_verified": False,
        },
        "fallback": {
            "trigger": "canonical_catalog_missing",
            "method": "original_source_question_retrieval",
            "used": True,
            "source_evidence_count": len(verified),
            "candidate_graph_edges": len((source.get("cross_object_navigation") or {}).get("edges", [])),
            "runtime_verified": False,
        },
        "answer_ready": False,
        "answer_gate": {
            "ready": False,
            "status": "partial_source_attested",
            "complete_answer_ready": False,
            "claims_semantically_verified": 0,
            "runtime_verified": False,
            "unresolved_reasons": [
                "source_relationship_to_runtime_unverified",
                "call_path_and_branch_feasibility_unverified",
            ],
        },
        "complete_answer_ready": False,
        "evidence_completeness": "partial",
        "evidence": verified[:12],
        "trace_executed": False,
        "runtime_verified": False,
        "limitations": [
            "Static original-source statements, not proof that a transaction executed.",
            "Temporal filters do not prove the source procedure's caller or trigger.",
            "No complete process/CALL path or live stocktake configuration proven.",
        ],
    }
