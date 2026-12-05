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
import zipfile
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



def _read_source_text(base: Path, company: str, source_file: str):
    """Resolve an indexed source file inside the company's TXT/ZIP input tree."""
    relative = Path(source_file)
    if relative.is_absolute() or ".." in relative.parts:
        return None
    for root in (base / "input" / company, base / company):
        if not root.exists():
            continue
        matches = []
        for candidate in root.rglob("*.txt"):
            if candidate.name.casefold() == relative.name.casefold():
                try:
                    matches.append((candidate.relative_to(root).as_posix(),
                                    candidate.read_text(encoding="utf-8-sig", errors="replace")))
                except OSError:
                    pass
        for archive in root.rglob("*.zip"):
            try:
                with zipfile.ZipFile(archive) as zf:
                    for name in zf.namelist():
                        if name.casefold().endswith(".txt") and (
                            name.casefold() == source_file.casefold()
                            or Path(name).name.casefold() == relative.name.casefold()
                        ):
                            matches.append((archive.name + "!/" + name,
                                            zf.read(name).decode("utf-8-sig", errors="replace")))
            except (OSError, zipfile.BadZipFile, KeyError):
                continue
        exact = [item for item in matches if item[0].casefold().endswith(source_file.casefold())]
        selected = exact if len(exact) == 1 else matches
        if len(selected) > 1 and len({item[1] for item in selected}) == 1:
            selected = selected[:1]
        if len(selected) == 1:
            return selected[0]
        if len(selected) > 1:
            return None
    return None


def _attach_source_snippet(evidence: dict[str, Any], base: Path, company: str,
                           max_lines: int = 80) -> dict[str, Any]:
    """Attach a bounded, line-numbered source excerpt when its file resolves uniquely."""
    source_file = evidence.get("source_file")
    line_start = evidence.get("line") or evidence.get("line_start")
    line_end = evidence.get("line_end") or line_start
    if not source_file or not isinstance(line_start, int) or line_start < 1:
        evidence["source_snippet"] = None
        evidence["source_citation"] = None
        return evidence
    resolved = _read_source_text(base, company, str(source_file))
    if resolved is None:
        evidence["source_snippet"] = None
        evidence["source_citation"] = None
        evidence["source_resolution"] = "missing_or_ambiguous"
        return evidence
    resolved_name, source = resolved
    lines = source.replace("\r\n", "\n").replace("\r", "\n").splitlines()
    end = max(line_start, int(line_end or line_start))
    if end - line_start + 1 > max_lines:
        end = line_start + max_lines - 1
    lo = max(1, line_start - 5)
    hi = min(len(lines), max(end + 5, lo + max_lines - 1))
    evidence["source_snippet"] = "\n".join(
        str(number) + ": " + lines[number - 1] for number in range(lo, hi + 1)
    )
    evidence["source_citation"] = resolved_name + ":" + str(line_start) + "-" + str(int(line_end or line_start))
    evidence["source_resolution"] = "resolved"
    return evidence


def _attach_symbol_sources(rows: list[dict[str, Any]], base: Path,
                           company: str) -> list[dict[str, Any]]:
    return [_attach_source_snippet(dict(row), base, company) for row in rows]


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
        rows = _attach_symbol_sources(rows, base, company)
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
            with _connect(symbol_path) as symbols:
                matches = symbol_search(symbols, [target.rsplit(".", 1)[1]], limit=50)
            exact = [item for item in matches
                     if item["object_type"].casefold() == target.split()[0].casefold()
                     and int(item["object_id"]) == int(target.split()[1].split(".")[0])
                     and item["kind"] == "procedure"
                     and item["name"].casefold() == target.rsplit(".", 1)[1].casefold()]
            if len(exact) == 1:
                row.update(_attach_source_snippet(exact[0], base, company))
            return _result(
                "procedure_detail", target, row,
                f"Detail prosedur {target} tersedia, termasuk caller dan callee langsung.",
            )
        row = object_detail(graph, target)
        return _result(
            "object_detail", target, row,
            f"Detail objek {target} tersedia, termasuk prosedur, dependensi, dan penggunaan tabel.",
        )


def _print_result(result: dict[str, Any], as_json: bool = False) -> None:
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
        return
    print(result["answer"])
    print(f"Intent: {result['intent']} | Confidence: {result.get('confidence', 'n/a')}")
    print(json.dumps(result.get("evidence", []), ensure_ascii=False, indent=2, default=str))
    if result.get("limitations"):
        print("Limitations: " + " ".join(result["limitations"]))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="nav-agent",
        description="Deterministic read-only NAV question answering over existing indexes.",
    )
    parser.add_argument("--company", required=True)
    parser.add_argument("--data-dir", type=Path, default=Path("data"))
    parser.add_argument("--json", action="store_true", dest="as_json")
    parser.add_argument("--interactive", action="store_true",
                        help="start a read-only question/answer session")
    parser.add_argument("question", nargs="*", help="question in Indonesian or English")
    args = parser.parse_args(argv)
    try:
        if args.interactive:
            print(f"NAV Agent ready for {args.company}. Type 'exit' to end.")
            while True:
                try:
                    question = input("NAV> ").strip()
                except EOFError:
                    break
                if question.casefold() in {"exit", "quit"}:
                    break
                if not question:
                    continue
                _print_result(answer_question(args.company, question, args.data_dir), args.as_json)
            return 0
        if not args.question:
            parser.error("provide a question or use --interactive")
        result = answer_question(args.company, " ".join(args.question), args.data_dir)
        _print_result(result, args.as_json)
        return 0
    except (FileNotFoundError, ValueError, sqlite3.Error) as exc:
        print(f"nav-agent: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
