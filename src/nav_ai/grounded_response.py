"""Deterministic, evidence-grounded response assembly for NAV Agent tools.

This module does not infer new NAV facts. It converts stable tool envelopes into
an answer plus explicit references and uncertainty metadata. A provider may
phrase the supplied facts, but must preserve these references and limitations.
"""
from __future__ import annotations

from typing import Any, Iterable, Mapping, Sequence


def _text(value: Any) -> str | None:
    if isinstance(value, str) and value.strip():
        return value.strip()
    return None


def _source_reference(item: Mapping[str, Any]) -> dict[str, Any] | None:
    citation = _text(item.get("source_citation"))
    source_file = _text(item.get("source_file"))
    line = item.get("line") or item.get("line_start")
    line_end = item.get("line_end") or line

    if citation:
        location = citation
    elif source_file:
        location = source_file
        if isinstance(line, int) and line > 0:
            location += f":{line}"
            if isinstance(line_end, int) and line_end > line:
                location += f"-{line_end}"
    else:
        location = None

    identity = next(
        (_text(item.get(key)) for key in (
            "node", "object_node", "src", "dst", "procedure", "target",
            "table_node", "object_name", "name",
        ) if _text(item.get(key))),
        None,
    )
    if location is None and identity is None:
        return None

    return {
        "kind": "source" if location else "static_index",
        "identity": identity,
        "location": location,
        "evidence_type": _text(item.get("kind") or item.get("usage") or item.get("edge_kind")),
    }


def _walk_evidence(value: Any) -> Iterable[Mapping[str, Any]]:
    if isinstance(value, Mapping):
        yield value
        for key, child in value.items():
            if key in {"source_snippet", "report_markdown"}:
                continue
            if isinstance(child, (Mapping, list, tuple)):
                yield from _walk_evidence(child)
    elif isinstance(value, (list, tuple)):
        for child in value:
            yield from _walk_evidence(child)


def _collect_references(evidence: Any) -> list[dict[str, Any]]:
    references: list[dict[str, Any]] = []
    seen: set[tuple[Any, ...]] = set()
    for item in _walk_evidence(evidence):
        reference = _source_reference(item)
        if reference is None:
            continue
        key = (
            reference["kind"], reference["identity"],
            reference["location"], reference["evidence_type"],
        )
        if key in seen:
            continue
        seen.add(key)
        reference["id"] = f"E{len(references) + 1}"
        references.append(reference)
    return references


def _candidate_response(result: Mapping[str, Any]) -> dict[str, Any]:
    tool_name = result.get("tool_name")
    if tool_name == "list_candidate_analysis_reports":
        candidates = result.get("candidates")
        candidates = candidates if isinstance(candidates, list) else []
        references = [{
            "id": "E1",
            "kind": "artifact",
            "identity": "Candidate Result manifest",
            "location": "candidate_manifest.json",
            "evidence_type": "persisted_manifest",
        }]
        answer = (
            f"Manifest mencatat {result.get('candidate_count_in_manifest', len(candidates))} "
            f"Candidate Result; {result.get('completed_candidate_count', 'unknown')} completed "
            f"dan {result.get('remaining_candidate_count', 'unknown')} remaining."
        )
        incomplete = (
            result.get("remaining_candidate_count", 0) not in (0, None)
            or any(item.get("status") != "completed" or item.get("truncated") for item in candidates)
        )
        return {
            "status": "grounded_with_gaps" if incomplete else "grounded",
            "answer": answer,
            "citations": references,
            "evidence_count": 1,
            "runtime_executed": False,
            "evidence_basis": "persisted Candidate Result manifest metadata",
            "limitations": (
                ["Manifest menunjukkan Candidate Result yang belum selesai atau trace yang terpotong."]
                if incomplete else []
            ),
        }

    candidate_id = _text(result.get("candidate_id")) or "Candidate Result"
    report_status = result.get("report_status")
    report_available = report_status == "available" and bool(_text(result.get("report_markdown")))
    references = [{
        "id": "E1",
        "kind": "artifact",
        "identity": candidate_id,
        "location": _text(result.get("report_path")) if report_available else "candidate_manifest.json",
        "evidence_type": "persisted_candidate_report" if report_available else "persisted_manifest",
    }]
    complete = result.get("status") == "completed" and not result.get("truncated")
    if complete and report_available:
        status = "grounded"
        answer = (
            f"Candidate Result untuk {candidate_id} berstatus completed; "
            f"trace berisi {result.get('procedure_count', 0)} prosedur. "
            "Laporan tersimpan dan tersedia."
        )
    else:
        status = "grounded_with_gaps"
        answer = (
            f"Candidate Result untuk {candidate_id} belum dapat dianggap lengkap "
            f"(status={result.get('status', 'unknown')}, report={report_status or 'unknown'})."
        )
    limitations = []
    if not complete:
        limitations.append("Candidate Result belum completed atau trace ditandai truncated.")
    if not report_available:
        limitations.append("Laporan Markdown tidak tersedia; rincian proses tidak dapat dikutip.")
    return {
        "status": status,
        "answer": answer,
        "citations": references,
        "evidence_count": 1 if report_available else 0,
        "runtime_executed": False,
        "evidence_basis": "persisted Candidate Result manifest and report",
        "provenance": {
            "global_analysis_fingerprint": result.get("global_analysis_fingerprint"),
            "analysis_fingerprint": result.get("analysis_fingerprint"),
            "source_sha": result.get("source_sha"),
            "completed_run_id": result.get("completed_run_id"),
        },
        "limitations": limitations,
    }


def build_grounded_response(tool_envelope: Mapping[str, Any] | Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    """Build a citation-bearing response without adding unsupported NAV claims.

    Tool errors and empty evidence fail closed. Static/index evidence is never
    represented as proof of runtime execution.
    """
    if isinstance(tool_envelope, Sequence) and not isinstance(tool_envelope, (str, bytes, Mapping)):
        responses = [build_grounded_response(item) for item in tool_envelope]
        if not responses:
            return {
                "status": "insufficient_evidence",
                "answer": "Tidak ada hasil tool yang dapat dijadikan bukti.",
                "citations": [],
                "evidence_count": 0,
                "runtime_executed": False,
                "limitations": ["No tool results were supplied."],
            }
        citations = []
        limitations = []
        answers = []
        statuses = {item["status"] for item in responses}
        for index, response in enumerate(responses, 1):
            answers.append(response["answer"])
            limitations.extend(response.get("limitations", []))
            for citation in response.get("citations", []):
                citations.append({
                    **citation,
                    "id": f"E{len(citations) + 1}",
                    "tool_result": index,
                })
        if "error" in statuses:
            status = "error"
        elif "insufficient_evidence" in statuses:
            status = "insufficient_evidence"
        elif "needs_clarification" in statuses:
            status = "needs_clarification"
        elif "grounded_with_gaps" in statuses:
            status = "grounded_with_gaps"
        else:
            status = "grounded"
        return {
            "status": status,
            "answer": " ".join(answers),
            "citations": citations,
            "evidence_count": len(citations),
            "runtime_executed": False,
            "limitations": list(dict.fromkeys(limitations)),
        }

    if not isinstance(tool_envelope, Mapping):
        raise TypeError("tool_envelope must be a mapping")

    if tool_envelope.get("status") == "error":
        error = tool_envelope.get("error")
        message = error.get("message") if isinstance(error, Mapping) else None
        return {
            "status": "error",
            "answer": "NAV Agent tidak dapat memverifikasi jawaban karena tool gagal dijalankan.",
            "citations": [],
            "evidence_count": 0,
            "runtime_executed": False,
            "limitations": [_text(message) or "Tool execution failed."],
        }

    result = tool_envelope.get("result")
    if not isinstance(result, Mapping):
        return {
            "status": "insufficient_evidence",
            "answer": "Bukti tidak tersedia dalam hasil tool; kesimpulan tidak dibuat.",
            "citations": [],
            "evidence_count": 0,
            "runtime_executed": False,
            "limitations": ["Tool result is missing or is not a structured object."],
        }

    tool_name = tool_envelope.get("tool_name")
    if tool_name in {"list_candidate_analysis_reports", "read_candidate_analysis_report"}:
        return _candidate_response({**result, "tool_name": tool_name})

    result_status = result.get("status")
    if result_status == "needs_clarification":
        return {
            "status": "needs_clarification",
            "answer": _text(result.get("answer")) or "Permintaan perlu diperjelas sebelum analisis.",
            "citations": [],
            "evidence_count": 0,
            "runtime_executed": False,
            "limitations": ["Belum ada evidence yang dapat mendukung jawaban."],
        }

    evidence = result.get("evidence")
    citations = _collect_references(evidence)
    if not citations:
        return {
            "status": "insufficient_evidence",
            "answer": "Bukti terindeks yang cukup tidak ditemukan; NAV Agent tidak akan menyimpulkan hasil.",
            "citations": [],
            "evidence_count": 0,
            "runtime_executed": False,
            "evidence_basis": _text(result.get("evidence_basis")),
            "limitations": list(result.get("limitations") or []) + [
                "Tidak ada referensi sumber atau node indeks yang dapat dikutip."
            ],
        }

    limitations = list(result.get("limitations") or [])
    if result.get("runtime_executed") is not False:
        limitations.append("Status runtime tidak dinyatakan secara eksplisit oleh tool.")
    else:
        limitations.append("Hasil ini berasal dari static/indexed evidence, bukan bukti eksekusi runtime.")

    return {
        "status": "grounded",
        "answer": _text(result.get("answer")) or "Evidence ditemukan; ringkasan otomatis tidak tersedia.",
        "intent": result.get("intent"),
        "target": result.get("target"),
        "citations": citations,
        "evidence_count": len(citations),
        "runtime_executed": False,
        "evidence_basis": _text(result.get("evidence_basis")),
        "confidence": result.get("confidence"),
        "limitations": limitations,
    }
