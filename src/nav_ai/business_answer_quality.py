"""Bounded, source-attested NAV business answers and independent literal claim audit.

Only assert *literal source observations*. The static graph/BPR does not prove
runtime execution order, branch reachability, ledgers, or full business semantics.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from zipfile import ZipFile

from .business_process_orchestrator import orchestrate_business_process
from .evidence_provenance import _cal_executable_code

_SOURCE_PATH = re.compile(r"^(codeunit|page|table|report|xmlport|query)/[A-Za-z]+[0-9]+\.txt$", re.I)
_OPERATIONS = (
    ("validation", re.compile(r"\b(TESTFIELD|VALIDATE)\s*\(", re.I)),
    ("branch", re.compile(r"\b(IF|CASE|ELSE|WHEN)\b", re.I)),
    ("error", re.compile(r"\b(ERROR|FIELDERROR)\s*\(", re.I)),
    ("data_operation", re.compile(r"\b(INSERT|MODIFY|DELETE|RENAME|MODIFYALL|DELETEALL)\s*(?:\(|;)", re.I)),
    ("transaction_token", re.compile(r"\bCOMMIT\s*(?:\(|;)", re.I)),
)
MAX_CLAIMS = 24


def _source_lines(source: ZipFile, path: str, cache: dict) -> list[str]:
    if path not in cache:
        info = source.getinfo(path)
        if info.file_size > 15 * 1024 * 1024:
            raise ValueError("source object too large")
        with source.open(info) as stream:
            cache[path] = stream.read().decode("utf-8-sig", errors="replace").splitlines()
    return cache[path]


def verify_source_claims(claims: list[dict], data_dir: str = "data") -> dict:
    """Independently replay source citations, not the text supplied by BPR.

    Verify exact C/AL line, statement class, and canonical archive path.
    Never upgrade this evidence into proof of executed business behavior.
    """
    source_path = Path(data_dir) / "input/datascrip/datascrip.zip"
    checked = 0
    rejected = []
    if not source_path.is_file():
        return {"status": "unavailable", "checked": 0, "verified": 0,
                "rejected": len(claims), "reason": "source_archive_missing",
                "claim_support_score_100": 0}
    cache = {}
    with ZipFile(source_path) as source:
        for index, claim in enumerate(claims):
            try:
                path, line = claim["source_path"], claim["source_line"]
                text, kind = claim["source_statement"], claim["kind"]
                if not isinstance(path, str) or not _SOURCE_PATH.fullmatch(path):
                    raise ValueError("unsafe source path")
                if type(line) is not int or line < 1:
                    raise ValueError("bad source line")
                originals = _source_lines(source, path, cache)
                if line > len(originals) or originals[line - 1].strip() != text:
                    raise ValueError("source statement mismatch")
                executable = _cal_executable_code(text)
                if not any(name == kind and pattern.search(executable)
                           for name, pattern in _OPERATIONS):
                    raise ValueError("statement classification mismatch")
                if not claim.get("artifact_sha256") or len(claim["artifact_sha256"]) != 64:
                    raise ValueError("missing BPR artifact receipt")
                checked += 1
            except (KeyError, ValueError, TypeError, OSError, IndexError, UnicodeError) as exc:
                rejected.append({"claim_index": index, "reason": type(exc).__name__})
    total = len(claims)
    return {"status": "pass" if checked == total and total > 0 else "fail",
            "checked": total, "verified": checked, "rejected": len(rejected),
            "rejections": rejected[:24],
            "claim_support_score_100": round(100 * checked / total, 2) if total else 0,
            "verification_scope": "exact_source_statement_not_runtime_or_control_flow"}


def _claims_from_steps(steps: list[dict], limit: int) -> list[dict]:
    # Bounded collection before selection: the earliest BPR excerpt may contain
    # many IF statements and crowd out later validated writes/COMMIT witnesses.
    # Diversity is about source statement *kinds*, not runtime phase coverage.
    claims = []
    seen = set()
    candidate_cap = max(128, limit * 16)
    for step in steps:
        for inspected in step.get("source_inspection", []):
            if not inspected.get("source_line_verified") or inspected.get("source_excerpt_truncated"):
                continue
            path = inspected.get("source_path")
            start = inspected.get("start")
            if not isinstance(path, str) or type(start) is not int:
                continue
            for relative, raw in enumerate(inspected.get("source_excerpt", "").splitlines()):
                statement = raw.strip()
                if not statement:
                    continue
                executable = _cal_executable_code(raw)
                for kind, pattern in _OPERATIONS:
                    if not pattern.search(executable):
                        continue
                    identity = (path, start + relative, kind)
                    if identity in seen:
                        continue
                    seen.add(identity)
                    claims.append({
                        "kind": kind, "source_path": path,
                        "source_line": start + relative,
                        "source_statement": statement,
                        "artifact_id": step["artifact_id"],
                        "artifact_sha256": step["artifact_sha256"],
                        "report_phase": step["phase"],
                        "verification_scope": "source_line_exact",
                        "runtime_verified": False,
                        "business_semantics_verified": False,
                    })
                    if len(claims) >= candidate_cap:
                        return _diverse_claims(claims, limit)
    return _diverse_claims(claims, limit)


def _diverse_claims(claims: list[dict], limit: int) -> list[dict]:
    """Reserve one source witness per observed operation kind, then BPR order.

    Exact line verification still runs after selection. A witnessed COMMIT or
    ledger write must never be described as an executed transaction/effect.
    """
    if len(claims) <= limit:
        return claims
    selected = []
    picked = set()
    kinds = set()
    for idx, claim in enumerate(claims):
        if claim["kind"] not in kinds:
            selected.append(claim)
            picked.add(idx)
            kinds.add(claim["kind"])
            if len(selected) == limit:
                return selected
    for idx, claim in enumerate(claims):
        if idx not in picked:
            selected.append(claim)
            if len(selected) == limit:
                break
    return selected


def _narrative(claims: list[dict], steps: list[dict], complete: bool) -> str:
    lines = [
        "Ringkasan evidence statis NAV2015 (bukan urutan eksekusi yang terbukti).",
        "Bagian laporan yang diperiksa: " + (
            "; ".join(dict.fromkeys(s["phase"] for s in steps))[:700] if steps
            else "tidak tersedia") + ".",
        "Pernyataan C/AL yang cocok persis dengan source:",
    ]
    for claim in claims:
        statement = claim["source_statement"].replace("\n", " ")[:260]
        lines.append("- " + claim["kind"] + ": `" + statement.replace("`", "'") +
                     "` (" + claim["source_path"] + ":" + str(claim["source_line"]) + ").")
    if not claims:
        lines.append("- Tidak ada pernyataan source yang berhasil diverifikasi secara independen.")
    lines.append("Cakupan halaman: " + ("habis" if complete else "dibatasi; masih ada halaman.") +
                 " Urutan CALL/branch yang dieksekusi, perubahan ledger, dan akurasi semantik alur bisnis belum dibuktikan.")
    return "\n".join(lines)


def generate_business_answer(
    query: str,
    results_dir: str = "reports/datascrip/business_process",
    data_dir: str = "data",
    max_pages: int = 3,
    max_steps_per_page: int = 8,
    max_source_reads: int = 2,
    max_claims: int = 12,
) -> dict:
    """P1-P4: bounded automatic continuation -> literal claims -> independent verification -> score."""
    if not isinstance(query, str) or not query.strip():
        return {"status": "invalid_query", "answer_ready": False}
    if (type(max_pages) is not int or not 1 <= max_pages <= 8
            or type(max_steps_per_page) is not int or not 1 <= max_steps_per_page <= 20
            or type(max_source_reads) is not int or not 0 <= max_source_reads <= 8
            or type(max_claims) is not int or not 1 <= max_claims <= MAX_CLAIMS):
        return {"status": "invalid_limit", "answer_ready": False}
    pages = []
    steps = []
    seen = set()
    cursor = None
    duplicate_sections = 0
    mandatory_unmet = []
    graph_verified_pages = 0
    graph_correlation_count = 0
    for number in range(max_pages):
        page = orchestrate_business_process(
            query, results_dir, "datascrip", data_dir, True,
            max_steps_per_page, max_source_reads, cursor)
        if page.get("status") != "success":
            return {"status": "unresolved", "reason": page.get("reason", page.get("status")),
                    "answer_ready": False, "pages_read": len(pages)}
        gate = page.get("answer_gate", {})
        mandatory_unmet.extend(gate.get("mandatory_unmet", []))
        dependency = (page.get("evidence_consumption") or {}).get("dependency_graph") or {}
        provenance = dependency.get("provenance") or {}
        graph_valid = (dependency.get("status") == "consumed"
                       and provenance.get("graph_source_verified") is True)
        if graph_valid:
            graph_verified_pages += 1
            graph_correlation_count += len(dependency.get("correlations") or [])
        else:
            mandatory_unmet.append({"source": "dependency_graph",
                                    "status": "not_verified"})
        for step in page.get("steps", []):
            key = (step["artifact_id"], step["report_line_start"], step["report_line_end"])
            if key in seen:
                duplicate_sections += 1
                continue
            seen.add(key)
            steps.append(step)
        pages.append({"number": number + 1, "sections": len(page.get("steps", [])),
                      "has_more": bool(page.get("continuation_has_more")),
                      "graph_cache_reused": bool((page.get("retrieval_performance", {})
                          .get("source_timings_ms") or {}).get("indexed_graph_checkpoint_reused"))})
        new_cursor = page.get("continuation_cursor")
        if not page.get("continuation_has_more"):
            cursor = None
            break
        if not new_cursor or new_cursor == cursor:
            return {"status": "invalid_continuation", "answer_ready": False,
                    "pages_read": len(pages)}
        cursor = new_cursor
    selected = _claims_from_steps(steps, max_claims)
    verification = verify_source_claims(selected, data_dir)
    verified_claims = selected if verification["status"] == "pass" else []
    complete = cursor is None
    ready = bool(verified_claims and not mandatory_unmet and duplicate_sections == 0
                 and graph_verified_pages == len(pages))
    return {
        "status": "success" if ready else "partial",
        "answer_ready": ready,
        "query": query,
        "answer": _narrative(verified_claims, steps, complete),
        "claims": verified_claims,
        "quality": {
            "source_claims_proposed": len(selected),
            "source_claims_verified": verification["verified"],
            "unsupported_claims_emitted": 0,
            "citation_integrity_score_100": verification["claim_support_score_100"],
            "duplicate_sections": duplicate_sections,
            "pages_read": len(pages),
            "sections_read": len(steps),
            "graph_verified_pages": graph_verified_pages,
            "graph_correlations_observed": graph_correlation_count,
            "bpr_receipt_sha256_count": len({s.get("artifact_sha256") for s in steps
                                            if s.get("artifact_sha256")}),
            "graph_proof_scope": "indexed_static_correlation_not_executed_call_path",
            "process_coverage_complete": False,
            "report_pagination_exhausted": complete,
            "semantic_business_accuracy": "not_measured",
            "runtime_verified": False,
            "verification": verification,
            "mandatory_unmet": mandatory_unmet[:20],
        },
        "pagination": {"pages": pages, "has_more": not complete,
                       "continuation_cursor": cursor},
        "source_provenance": "verified_canonical_artifact_and_exact_source_lines",
        "limitations": ["Static source statements only; no executed CALL path proof.",
                        "Business semantic correctness is not independently certified.",
                        "Page budget can leave process-report sections unread."],
    }
