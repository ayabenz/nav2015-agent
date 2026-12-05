"""Read-only question router over the existing NAV intelligence indexes.

This is a deterministic MVP: it selects an existing query, returns source/index
evidence, and never claims runtime execution.
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path
from typing import Any

from .intelligence import (
    _connect,
    graph_neighbors,
    impact,
    object_detail,
    procedure_detail,
    symbol_search,
    table_usage,
)


_NODE = re.compile(
    r"\b(Table|Page|Codeunit|Report|Query|XMLport|MenuSuite|Form|Dataport)\s+"
    r"(\d+)(?:\.([A-Za-z_][A-Za-z0-9_]*))?",
    re.IGNORECASE,
)


def _target(question: str) -> str | None:
    match = _NODE.search(question)
    if not match:
        return None
    base = f"{match.group(1)} {match.group(2)}"
    procedure = (match.group(3) or "").strip()
    return f"{base}.{procedure}" if procedure else base


def _terms(question: str) -> list[str]:
    cleaned = _NODE.sub(" ", question)
    words = re.findall(r"[A-Za-z0-9_]+", cleaned)
    stop = {
        "siapa", "apa", "yang", "dari", "pada", "untuk", "dengan", "jelaskan",
        "tampilkan", "cari", "tolong", "bagaimana", "prosedur", "object",
        "objek", "codeunit", "table", "page", "report", "caller", "callers",
        "callee", "callees", "impact", "dampak", "pengaruh", "memanggil",
        "dipanggil", "memanggilnya", "ke", "oleh", "show", "find", "the",
        "what", "who", "which", "does", "call", "calls", "called", "from",
        "this", "that", "on", "in", "of", "for",
    }
    return [word for word in words if word.casefold() not in stop]


def _result(intent: str, target: str | None, evidence: Any,
            answer: str, confidence: str = "high") -> dict[str, Any]:
    return {
        "status": "answered",
        "intent": intent,
        "target": target,
        "answer": answer,
        "confidence": confidence,
        "evidence": evidence,
        "evidence_basis": "indexed NAV source metadata and/or static dependency graph",
        "runtime_executed": False,
        "limitations": [
            "Static/indexed evidence does not prove that NAV invoked or executed this path.",
            "Missing or unresolved dependency edges may make the result incomplete.",
        ],
    }


def answer_question(company: str, question: str, data_dir: str | Path = "data") -> dict[str, Any]:
    """Answer a bounded NAV question using existing SQLite indexes only."""
    if not question.strip():
        raise ValueError("Question must not be empty")
    base = Path(data_dir)
    graph_path = base / "depgraph" / company / "depgraph.db"
    symbol_path = base / "search" / company / "search.db"
    target = _target(question)
    q = question.casefold()
    caller_intent = any(term in q for term in (
        "siapa memanggil", "siapa yang memanggil", "dipanggil dari", "caller", "callers", "who calls",
    ))
    callee_intent = any(term in q for term in (
        "memanggil apa", "apa yang dipanggil", "memanggil siapa", "callee", "callees", "what does", "calls from",
    ))
    impact_intent = any(term in q for term in ("dampak", "impact", "terpengaruh", "affected"))
    table_intent = any(term in q for term in ("penggunaan", "digunakan", "table usage", "read/write", "akses table"))

    if target is None:
        terms = _terms(question)
        if not terms:
            return {
                "status": "needs_clarification",
                "intent": "unresolved",
                "answer": "Sebutkan nama objek, prosedur, atau kata kunci NAV yang ingin dicari.",
                "evidence": [],
                "runtime_executed": False,
            }
        with _connect(symbol_path) as symbols:
            rows = symbol_search(symbols, terms, limit=20)
        return _result(
            "symbol_search", None, rows,
            f"Ditemukan {len(rows)} kandidat simbol untuk kata kunci: {', '.join(terms)}.",
            "medium" if rows else "low",
        )

    with _connect(graph_path) as graph:
        if caller_intent:
            rows = graph_neighbors(graph, target, "callers")
            return _result("direct_callers", target, rows,
                           f"{len(rows)} pemanggil langsung terindeks untuk {target}.")
        if callee_intent:
            rows = graph_neighbors(graph, target, "callees")
            return _result("direct_callees", target, rows,
                           f"{len(rows)} target CALL langsung terindeks dari {target}.")
        if impact_intent:
            rows = impact(graph, target)
            return _result("transitive_impact", target, rows,
                           f"{len(rows)} node pemanggil transitif terjangkau dari {target}.")
        if table_intent and target.casefold().startswith("table "):
            rows = table_usage(graph, target)
            return _result("table_usage", target, rows,
                           f"{len(rows)} catatan penggunaan terindeks untuk {target}.")
        if "." in target:
            row = procedure_detail(graph, target)
            return _result(
                "procedure_detail", target, row,
                f"Detail prosedur {target} tersedia, termasuk caller dan callee langsung.",
            )
        row = object_detail(graph, target)
        return _result(
            "object_detail", target, row,
            f"Detail objek {target} tersedia, termasuk prosedur, dependensi, dan penggunaan tabel.",
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="nav-agent",
        description="Deterministic read-only NAV question answering over existing indexes.",
    )
    parser.add_argument("--company", required=True)
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("question", nargs="+", help="question in Indonesian or English")
    args = parser.parse_args(argv)
    try:
        result = answer_question(args.company, " ".join(args.question), args.data_dir)
        if args.as_json:
            print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
        else:
            print(result["answer"])
            print(f"Intent: {result['intent']} | Confidence: {result.get('confidence', 'n/a')}")
            print(json.dumps(result.get("evidence", []), ensure_ascii=False, indent=2, default=str))
            if result.get("limitations"):
                print("Limitations: " + " ".join(result["limitations"]))
        return 0
    except (FileNotFoundError, ValueError, sqlite3.Error) as exc:
        print(f"nav-agent: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
