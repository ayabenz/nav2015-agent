"""Uniform AI-readable MCP outcome without changing existing tool result schemas.

The wrapper preserves each tool's signature and SDK error semantics. An outcome
reports execution, not NAV business truth or complete investigation.
"""
from __future__ import annotations

from functools import wraps
import inspect
import json
import sqlite3
from collections.abc import Mapping


_ERROR_HINTS = {
    "NAV_SOURCE_UNAVAILABLE": (
        "Source NAV asli tidak dapat ditemukan, target tidak cocok, atau rentang source tidak tersedia.",
        "Cari identitas dengan search_nav_source_symbols atau search_nav_object_source_previews, "
        "lalu baca source dengan identitas yang persis ditemukan; jika arsip hilang, periksa dataset server.",
    ),
    "NAV_ANALYSIS_ERROR": (
        "Pembacaan indeks atau analisis kode gagal untuk target yang diminta.",
        "Periksa target dengan read_nav_procedure_cal_source, kemudian coba analisis lebih sempit. "
        "Jika indeks bermasalah, operator harus memeriksa artefak indeks.",
    ),
    "ROUTING_MISMATCH": (
        "Tool menerima target tetapi router internal memilih jenis operasi yang berbeda.",
        "Gunakan pembaca original source untuk memverifikasi identitas target. "
        "Laporkan ketidaksesuaian kontrak; jangan menyimpulkan bahwa procedure tidak ada.",
    ),
    "INDEX_UNAVAILABLE": (
        "Indeks yang dibutuhkan tool tidak tersedia atau tidak cocok dengan sumber.",
        "Gunakan pembaca original source atau native candidate catalog bila tersedia; "
        "operator harus memperbaiki indeks server sebelum mengulang pencarian indeks.",
    ),
    "AMBIGUOUS_NAV_TARGET": (
        "Lebih dari satu object/procedure cocok dengan nama yang diberikan.",
        "Pilih satu identitas canonical dari kandidat, lalu ulangi pemanggilan.",
    ),
    "NOT_FOUND": (
        "Target tidak ditemukan dalam bukti/indeks yang diperiksa.",
        "Cari kembali dengan nama, sinonim, atau source preview dan verifikasi identitas.",
    ),
    "CANDIDATE_RESULT_UNAVAILABLE": (
        "Laporan kandidat tersimpan tidak tersedia atau gagal dibaca.",
        "Periksa candidate_id dan lokasi laporan; gunakan pembaca original source sebagai alternatif.",
    ),
    "RECURSIVE_TRACE_UNAVAILABLE": (
        "CALL graph tidak dapat ditelusuri dengan target atau indeks yang tersedia.",
        "Verifikasi target menggunakan original source lalu coba batas kedalaman lebih kecil "
        "atau cari hubungan direct callers/callees.",
    ),
    "BUSINESS_ANALYSIS_UNAVAILABLE": (
        "Penelusuran entrypoint tidak dapat dijalankan dengan indeks atau target yang tersedia.",
        "Cari object/procedure dengan source search lalu telusuri direct callers/callees.",
    ),
    "DISCOVERY_UNAVAILABLE": (
        "Pencarian kandidat entrypoint tidak dapat dijalankan.",
        "Coba pencarian simbol atau pembacaan source langsung; operator memeriksa indeks bila hilang.",
    ),
    "INVALID_TARGET": (
        "Parameter, identitas, atau format permintaan tidak sesuai kontrak tool.",
        "Periksa skema parameter, gunakan identitas NAV canonical dari hasil pencarian, "
        "dan ulangi hanya setelah input diperbaiki.",
    ),
    "TOOL_EXCEPTION": (
        "Tool gagal sebelum memberikan hasil terstruktur yang dapat dipercaya.",
        "Gunakan tool lain yang membaca original source, atau laporkan kegagalan ke operator; "
        "jangan mengarang bukti yang tidak dikembalikan.",
    ),
}

_PARTIAL = {"partial", "incomplete", "step_budget_reached", "budget_exhausted",
            "partial_source_evidence", "timeout", "needs_clarification"}
_ERROR_STATES = {"error", "unavailable", "invalid_query", "invalid_target", "not_found"}


def _error_detail(error: object, status: str) -> dict:
    original = error if isinstance(error, Mapping) else {}
    code = str(original.get("code") or (
        "INDEX_UNAVAILABLE" if status == "unavailable" else
        "NOT_FOUND" if status == "not_found" else "TOOL_EXCEPTION"))
    cause, remediation = _ERROR_HINTS.get(code, _ERROR_HINTS["TOOL_EXCEPTION"])
    return {
        "code": code,
        "message": str(original.get("message") or original.get("reason") or status),
        "cause": str(original.get("cause") or cause),
        "remediation": str(original.get("remediation") or remediation),
        "retryable": bool(original.get("retryable", False)),
        **({"candidates": original["candidates"]} if "candidates" in original else {}),
    }


def normalize_outcome(result: dict) -> dict:
    """Add stable, non-invasive execution outcome; never change business evidence."""
    if not isinstance(result, dict):
        return result
    observed = result.get("result") if isinstance(result.get("result"), dict) else result
    status = str(result.get("status") or observed.get("status") or "success").casefold()
    inner_status = str(observed.get("status") or "").casefold()
    raw_error = result.get("error") or observed.get("error")
    failed = bool(raw_error) or status in _ERROR_STATES or inner_status in _ERROR_STATES
    partial = not failed and (status in _PARTIAL or inner_status in _PARTIAL or
                              bool(observed.get("truncated")) or
                              bool(observed.get("incomplete")))
    if failed:
        raw = raw_error if isinstance(raw_error, Mapping) else {
            "message": str(raw_error or observed.get("reason") or status),
            "code": "INDEX_UNAVAILABLE" if status == "unavailable" else "TOOL_EXCEPTION",
        }
        error = _error_detail(raw, status)
        return {**result, "tool_outcome": {
            "state": "error", "code": error["code"],
            "cause": error["cause"], "next_action": error["remediation"],
            "retryable": error["retryable"], "business_answer_verified": False},
            "error": error if result.get("error") is not None or result.get("status") == "error"
            else result.get("error"),
            **({"error_guidance": error} if result.get("error") is None else {}),
        }
    if partial:
        why = "Hasil dibatasi atau belum lengkap; jangan simpulkan seluruh jalur sudah diperiksa."
        action = ("Lanjutkan dengan cursor/pagination atau gunakan source dan CALL graph "
                  "untuk memeriksa bagian yang belum tercakup.")
    else:
        why = "Tool berhasil mengembalikan hasil; kebenaran jawaban bisnis belum dinilai."
        action = "Periksa bukti source yang relevan sebelum menarik kesimpulan bisnis."
    return {**result, "tool_outcome": {
        "state": "partial" if partial else "success",
        "code": "PARTIAL_EVIDENCE" if partial else "OK",
        "cause": why, "next_action": action,
        "retryable": False, "business_answer_verified": False,
    }}


def readable_tool(function):
    """Keep original MCP signature; do not swallow invalid-parameters protocol errors."""
    @wraps(function)
    def wrapped(*args, **kwargs):
        try:
            return normalize_outcome(function(*args, **kwargs))
        except (ValueError, FileNotFoundError, OSError, sqlite3.Error, KeyError,
                TimeoutError) as exc:
            raw = str(exc)
            try:
                parsed = json.loads(raw)
            except (TypeError, ValueError):
                parsed = {}
            if not isinstance(parsed, dict):
                parsed = {}
            code = str(parsed.get("code") or (
                "NAV_SOURCE_UNAVAILABLE" if isinstance(exc, FileNotFoundError) else
                "INVALID_TARGET" if isinstance(exc, ValueError) else "TOOL_EXCEPTION"))
            detail = _error_detail({**parsed, "code": code,
                                    "message": parsed.get("message") or raw}, "error")
            raise ValueError(json.dumps(detail, ensure_ascii=False)) from exc

    wrapped.__signature__ = inspect.signature(function)
    return wrapped
