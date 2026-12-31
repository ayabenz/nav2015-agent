"""Read-only question router over the existing NAV intelligence indexes.

This is a deterministic MVP: it selects an existing query, returns source/index
evidence, and never claims runtime execution.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
import zipfile
from pathlib import Path
from typing import Any

from .analysis.control_flow import analyze_control_flow
from .analysis.parser import parse_nav_text, split_objects
from .analysis.source_discovery import trace_call_graph
from .analysis.assignment_flow import analyze_assignment_flow

from .analysis.intelligence import (
    _connect,
    graph_neighbors,
    impact,
    object_detail,
    procedure_detail,
    symbol_search,
    table_usage,
)


_NODE = re.compile(
    r"\b(Table|Page|Codeunit|Report|Query|XMLport|MenuSuite|Form|Dataport)\s*"
    r"(\d+)(?:\s*\.\s*(@?[A-Za-z_][A-Za-z0-9_]*(?::[A-Za-z0-9_]+)?))?",
    re.IGNORECASE,
)


def _trace_budget(name: str, default: int, minimum: int = 0) -> int:
    """Read a bounded trace budget from the environment, falling back safely."""
    try:
        value = int(os.environ.get(name, str(default)))
    except (TypeError, ValueError):
        return default
    return max(minimum, value)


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



def _adaptive_symbol_search(symbols: sqlite3.Connection, terms: list[str],
                            limit: int = 20) -> tuple[list[dict[str, Any]], bool]:
    """Recover source-indexed symbols when a multi-term AND query is too strict.

    Ranking happens over the filtered source index before the result limit,
    avoiding alphabetic truncation bias. Every row remains source-indexed; a
    partial keyword match must not be mistaken for causal evidence.
    """
    original = symbol_search(symbols, terms, limit=limit)
    if original or len(terms) <= 1:
        return original, False
    from .object_resolver import ABBREVIATIONS, normalize

    focus = []
    stop = {
        "what", "when", "which", "where", "does", "after", "before",
        "about", "dalam", "proses", "sebelum", "setelah", "dengan",
        "terhadap", "untuk", "dibuat", "melalui", "menjadi",
    }
    for term in terms:
        for token in normalize(term).split():
            if len(token) < 4 or token in stop:
                continue
            variants = {token}
            variants.update(abbr for abbr, expanded in ABBREVIATIONS.items()
                            if expanded == token)
            focus.append(sorted(variants))
    if not focus:
        return [], True
    focus = focus[:10]
    # Score independent business terms in names more strongly than mentions
    # in declarations; no curated object/procedure mappings are used.
    def fields():
        return (
            "lower(coalesce(name,''))",
            "lower(coalesce(object_name,''))",
            "lower(coalesce(detail,''))",
        )
    checks, params = [], []
    for variations in focus:
        clauses = []
        for value in variations:
            for expression, _weight in zip(fields(), (6, 3, 1)):
                clauses.append(f"instr({expression}, ?) > 0")
                params.append(value)
        checks.append("(" + " OR ".join(clauses) + ")")
    score_terms, score_params = [], []
    for variations in focus:
        weighted = []
        for value in variations:
            for expression, weight in zip(fields(), (6, 3, 1)):
                weighted.append(f"(CASE WHEN instr({expression}, ?) > 0 THEN {weight} ELSE 0 END)")
                score_params.append(value)
        score_terms.append("(" + " + ".join(weighted) + ")")
    rows = symbols.execute(
        "SELECT kind,name,num,object_type,object_id,object_name,detail,"
        "source_file,line,line_end FROM symbols WHERE "
        + " OR ".join(checks)
        + " ORDER BY (" + " + ".join(score_terms)
        + ") DESC, CASE kind WHEN 'object' THEN 0 WHEN 'procedure' THEN 1 ELSE 2 END,"
        " object_type,object_id,line LIMIT ?",
        (*params, *score_params, limit),
    ).fetchall()
    return [dict(row) for row in rows], True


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



def _condition_evidence(symbols: sqlite3.Connection, base: Path, company: str,
                        target: str) -> dict[str, Any]:
    """Analyze the same original procedure used by the canonical source reader.

    Source-backed condition analysis must not fail merely because the symbol
    index omitted or truncated a declaration; the source reader is the
    authoritative identity and line-provenance resolver.
    """
    from .source_audit import _resolve_object

    object_part, procedure_name = target.split(".", 1)
    resolved = _resolve_object(base, company, target)
    parsed = resolved["parsed"]
    if procedure_name.startswith("@"):
        # Source entrypoints are not ordinary procedure rows in the dependency
        # graph. Resolve through the same original-source entrypoint inventory
        # that powers read_nav_procedure_cal_source, not a parallel name map.
        from .analysis.entrypoint_bodies import discover_entrypoint_bodies
        entries = discover_entrypoint_bodies(source_items=[(
            resolved["source_file"], resolved["source_file"], resolved["object_text"]
        )])["entries"]
        selector = procedure_name[1:]
        if selector.casefold().startswith("action:"):
            key = selector.split(":", 1)[1]
            matching = [item for item in entries if item.get("entry_kind") == "page_action_body"
                        and str(item.get("action_id", "")).casefold() == key.casefold()]
        else:
            trigger, separator, field_selector = selector.partition(":")
            matching = [item for item in entries
                        if str(item.get("trigger", "")).casefold() == trigger.casefold()]
            if separator:
                matching = [item for item in matching
                            if str(item.get("field_id", "")).casefold() == field_selector.casefold()
                            or str(item.get("field_name", "")).casefold() == field_selector.casefold()]
        if len(matching) != 1:
            raise ValueError(f"Expected one original source entrypoint for {target}; found {len(matching)}")
        entry = matching[0]
        raw_lines = entry["body"].splitlines()
        procedure = {"name": procedure_name, "line_start": entry["line_start"],
                     "line_end": entry["line_end"]}
    else:
        procedures = [
            item for item in parsed.get("procedures", [])
            if item["name"].casefold() == procedure_name.casefold()
        ]
        if len(procedures) != 1:
            raise ValueError(
                f"Expected one original source procedure for {target}; found {len(procedures)}"
            )
        procedure = procedures[0]
        raw_lines = procedure["raw"].splitlines()
    begin = next(
        (index for index, line in enumerate(raw_lines)
         if re.search(r"\bBEGIN\b", line, re.IGNORECASE)), None
    )
    if begin is None:
        raise ValueError(f"Procedure {target} has no BEGIN block")
    # C/AL triggers may start with OnRun=BEGIN rather than a separate BEGIN
    # line; retain the original absolute line number in the CFG result.
    flow_lines = raw_lines[begin:]
    flow_lines[0] = re.sub(r"^.*?\bBEGIN\b", "BEGIN", flow_lines[0],
                           count=1, flags=re.IGNORECASE)
    source_file = resolved["source_file"]
    object_identity = parsed["object"]
    source_start = resolved["object_line_start"] + int(procedure["line_start"]) - 1
    source_end = resolved["object_line_start"] + int(procedure["line_end"]) - 1
    flow = analyze_control_flow(
        "\n".join(flow_lines),
        object_identity["type"], object_identity["id"],
        object_identity["name"], procedure["name"], source_file,
        line_offset=source_start + begin - 1,
    )
    # Resolve Record scope from THIS procedure's declaration, never from
    # similarly named variables in unrelated procedures. Resolve bounded
    # Table metadata directly against the same attested original NAV archive.
    # If a table is missing, keep its field resolution explicitly unknown.
    from .analysis.semantic_conditions import (
        parse_source_table_id, parse_table_metadata,
        enrich_control_flow, resolve_record_variable_scope,
    )
    scoped_records = resolve_record_variable_scope(
        parsed, procedure, "\n".join(raw_lines[:begin]))
    declared_records = scoped_records["records"]
    source_table = parse_source_table_id(resolved["object_text"])
    priority_types: list[int] = []
    def gather_scopes(node: Any) -> None:
        if isinstance(node, list):
            for child in node:
                gather_scopes(child)
        elif isinstance(node, dict):
            receiver = node.get("with_record")
            if isinstance(receiver, str):
                table_id = declared_records.get(receiver.casefold())
                if table_id is not None and table_id not in priority_types:
                    priority_types.append(table_id)
            for key in ("children", "true_branch", "false_branch", "arms",
                        "body", "default"):
                gather_scopes(node.get(key))
    gather_scopes(flow["nodes"])
    for table_id in ([source_table] if source_table is not None else []):
        if table_id not in priority_types:
            priority_types.append(table_id)
    for table_id in declared_records.values():
        if table_id not in priority_types:
            priority_types.append(table_id)
    table_metadata = {}
    table_original_sources = {}
    unresolved_table_ids = []
    for table_id in priority_types[:8]:
        try:
            original_table = _resolve_object(base, company, f"Table {table_id}")
            table_metadata[table_id] = parse_table_metadata(
                original_table["object_text"], original_table["source_file"])
            table_original_sources[table_id] = original_table
        except (OSError, ValueError, KeyError, FileNotFoundError):
            unresolved_table_ids.append(table_id)
    enrich_control_flow(
        flow["nodes"], declared_records, table_metadata,
        default_table_id=source_table,
    )
    flow["record_symbol_resolution"] = {
        "scope": "current_procedure_declarations_and_bounded_original_table_source",
        "record_types_declared": len(declared_records),
        "record_scope": {
            key: value for key, value in scoped_records.items()
            if key != "records"
        },
        "table_metadata_loaded": len(table_metadata),
        "unresolved_table_ids": unresolved_table_ids,
        "table_budget_reached": len(priority_types) > 8,
        "runtime_value_verified": False,
    }
    assignment = analyze_assignment_flow(flow["nodes"], source_file)
    from .analysis.record_trigger_lineage import attach_record_trigger_lineage
    trigger_lineage = attach_record_trigger_lineage(
        assignment["events"], declared_records, table_original_sources,
        source_table_id=source_table,
    )
    from .analysis.static_causal_evidence import summarize_static_causal_evidence
    causal = summarize_static_causal_evidence(
        assignment, source_file=source_file,
        source_sha256=resolved["source_sha256"],
        cfg_diagnostics=flow.get("diagnostics", []),
    )
    evidence = {
        "kind": "procedure", "name": procedure["name"],
        "object_type": object_identity["type"],
        "object_id": object_identity["id"],
        "source_file": source_file, "line": source_start,
        "line_end": source_end,
        "source_sha256": resolved["source_sha256"],
        "source_citation": f"{source_file}:{source_start}-{source_end}",
        "source_resolution": "original_source",
        "control_flow": flow,
        "assignment_flow_analysis": assignment,
        "record_trigger_source_lineage": trigger_lineage,
        "static_causal_evidence": causal,
        "runtime_evaluated": False,
    }
    return evidence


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
    condition_intent = any(term in q for term in ("kondisi", "syarat", "condition", "if/else", "case", "conditional"))
    process_intent = any(term in q for term in ("alur proses", "telusuri alur", "trace alur", "process trace", "business process"))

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
            rows, recovered = _adaptive_symbol_search(symbols, terms, limit=20)
        rows = _attach_symbol_sources(rows, base, company)
        result = _result(
            "symbol_search", None, rows,
            f"Ditemukan {len(rows)} kandidat simbol untuk kata kunci: {', '.join(terms)}.",
            "medium" if rows else "low",
        )
        result["retrieval_mode"] = "ranked_partial_keyword_recovery" if recovered else "exact_keyword_intersection"
        result["semantic_answer_verified"] = False
        result["retrieval_complete"] = not recovered
        return result

    # Condition/assignment analysis is source-backed. It must remain usable
    # if an unrelated graph or symbol index is missing or incomplete.
    if condition_intent:
        if "." not in target:
            return {
                "status": "needs_clarification",
                "intent": "condition_explanation",
                "answer": "Sebutkan prosedur kanonis, misalnya Codeunit 80.PostItemJnlLine.",
                "evidence": [],
                "runtime_executed": False,
            }
        evidence = _condition_evidence(None, base, company, target)
        return _result("condition_explanation", target, evidence,
                       f"Struktur IF/ELSE/CASE statis untuk {target} berhasil dianalisis.")

    with _connect(graph_path) as graph:
        if process_intent:
            source_root = base / "input" / company
            if not source_root.exists():
                raise FileNotFoundError(f"NAV source export directory not found: {source_root}")
            with _connect(symbol_path) as symbols:
                trace = trace_call_graph(
                    graph, target, [str(source_root)], symbols=symbols,
                    max_depth=_trace_budget("NAV_MCP_TRACE_MAX_DEPTH", 5),
                    max_nodes=_trace_budget("NAV_MCP_TRACE_MAX_NODES", 5000, minimum=1),
                    analyze_conditions=False,
                    max_interprocedural_depth=_trace_budget(
                        "NAV_MCP_TRACE_INTERPROCEDURAL_DEPTH", 2
                    ),
                )
            return _result(
                "process_trace", target, trace,
                f"Static CALL trace for {target} is complete within the configured depth/node limits.",
                "medium" if trace.get("truncated") else "high",
            )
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
