"""Source-derived *static* Sales Posting guard, CALL and ledger-write witness.

A reported witness proves exact C/AL text and record type only. This module
never asserts branch feasibility, executed CALL order, transaction/rollback,
runtime ledger effects, or full NAV business-process completeness.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
from pathlib import Path
from zipfile import ZipFile

EXPECTED_SOURCE = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
CANDIDATES = {
    "Codeunit80": "codeunit/Codeunit80.txt",
    "Codeunit22": "codeunit/Codeunit22.txt",
    "Codeunit12": "codeunit/Codeunit12.txt",
}
LEDGERS = {17: "G/L Entry", 21: "Cust. Ledger Entry", 32: "Item Ledger Entry"}
VAR = re.compile(r'\b("(?:""|[^"]+)"|[A-Za-z_]\w*)@\d+\s*:\s*Record\s+(\d+)\b', re.I)
WRITE = re.compile(r'\b("(?:""|[^"]+)"|[A-Za-z_]\w*)\s*\.\s*(INSERT|MODIFY|DELETE|MODIFYALL|DELETEALL)\s*(?:\(|;)', re.I)
GUARD = re.compile(r'\b(?:IF|CASE)\b.*?\bSalesHeader\s*\.\s*(Ship|Invoice|Receive)\b', re.I)
CALL = re.compile(r'\b([A-Za-z_]\w*)\s*\.\s*(RUN|RUNWITHCHECK|CODE)\s*\(', re.I)
SHA = re.compile(r"^[0-9a-f]{64}$")


def clean_source(line: str) -> str:
    """Mask C/AL single-quoted literals and // comments before classification."""
    out, i, quoted = [], 0, False
    while i < len(line):
        if line[i] == "'":
            if quoted and i + 1 < len(line) and line[i+1] == "'":
                out.extend("  "); i += 2; continue
            quoted = not quoted
            out.append(" "); i += 1; continue
        if not quoted and line[i:i+2] == "//":
            break
        out.append(" " if quoted else line[i])
        i += 1
    return "".join(out)


def witnesses(lines: list[str], member: str, *, max_per_category: int = 20) -> dict:
    """Collect bounded, source-line-bound witnesses; no execution inference."""
    declarations: dict[str, int] = {}
    for line in lines:
        m = VAR.search(clean_source(line))
        if m:
            declarations[m.group(1).strip('"').casefold()] = int(m.group(2))
    results: dict[str, list[dict]] = {"guards": [], "ledger_writes": [], "calls": [], "commits": []}
    for idx, original in enumerate(lines, 1):
        masked = clean_source(original)
        base = {"source_path": member, "line": idx}
        if (m := GUARD.search(masked)) and len(results["guards"]) < max_per_category:
            results["guards"].append({**base, "field": m.group(1).capitalize(),
                                      "verification": "literal_guard_statement_only"})
        for m in WRITE.finditer(masked):
            table = declarations.get(m.group(1).strip('"').casefold())
            if table in LEDGERS and len(results["ledger_writes"]) < max_per_category:
                results["ledger_writes"].append({
                    **base, "table_id": table, "table": LEDGERS[table],
                    "operation": m.group(2).upper(),
                    "verification": "typed_record_write_statement_only",
                })
        for m in CALL.finditer(masked):
            if len(results["calls"]) < max_per_category:
                results["calls"].append({**base, "receiver": m.group(1),
                                         "method": m.group(2).upper(),
                                         "verification": "source_call_syntax_only"})
        if re.search(r'\bCOMMIT\s*;', masked, re.I) and len(results["commits"]) < max_per_category:
            results["commits"].append({**base, "verification": "literal_commit_statement_only"})
    return results


def _sha256(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def build_static_oracle(source: Path, graph_db: Path, manifest_path: Path) -> dict:
    digest = _sha256(source)
    if digest != EXPECTED_SOURCE:
        raise ValueError("source_archive_sha256_mismatch")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("source_zip_sha256") != digest:
        raise ValueError("graph_source_identity_mismatch")
    if manifest.get("graph_sha256") != _sha256(graph_db):
        raise ValueError("graph_bytes_identity_mismatch")
    scans = {}
    with ZipFile(source) as archive:
        for obj, member in CANDIDATES.items():
            info = archive.getinfo(member)
            if info.file_size > 15 * 1024 * 1024:
                raise ValueError("oversized_source_object")
            data = archive.read(member)
            try:
                lines = data.decode("utf-8-sig").splitlines()
            except UnicodeDecodeError:
                lines = data.decode("cp1252", errors="replace").splitlines()
            scans[obj] = witnesses(lines, member)
    guard_fields = {g["field"] for g in scans["Codeunit80"]["guards"]}
    if not guard_fields.intersection({"Ship", "Invoice"}):
        raise ValueError("missing_sales_posting_guard")
    # Existing graph receipt is independently SHA checked; object-level edges
    # remain clues and cannot certify that a CALL executes.
    with sqlite3.connect(f"file:{graph_db}?mode=ro", uri=True) as db:
        schema = db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        if ("edges",) not in schema:
            raise ValueError("dependency_graph_missing_edges")
        graph = db.execute("""
            SELECT src,dst FROM edges WHERE kind='CALL'
              AND (src LIKE 'Codeunit 80.%' OR src='Codeunit 80')
              AND (dst LIKE 'Codeunit 22%' OR dst LIKE 'Codeunit 12%')
            LIMIT 80
        """).fetchall()
    return {
        "status": "verified_static_partial",
        "source_zip_sha256": digest,
        "graph_sha256": manifest["graph_sha256"],
        "object_witnesses": scans,
        "guard_fields_observed": sorted(guard_fields),
        "codeunit80_to_ledger_posting_graph_hints": [
            {"from": a, "to": b, "proof": "indexed_static_call_edge_only"}
            for a,b in graph],
        "ledger_write_witness_count": sum(len(v["ledger_writes"]) for v in scans.values()),
        "complete_process_coverage": False,
        "cfg_path_feasibility_verified": False,
        "call_order_verified": False,
        "ledger_effects_executed": False,
        "commit_rollback_verified": False,
        "runtime_verified": False,
        "verification_scope": "digest_bound_static_guards_typed_writes_and_graph_hints",
    }
