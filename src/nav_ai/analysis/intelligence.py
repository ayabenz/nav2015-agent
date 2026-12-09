"""Query layer over the existing NAV symbol index and dependency graph.

This module deliberately does not parse NAV source or rebuild the graph. It
joins the two existing SQLite artifacts and exposes evidence-oriented queries.
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from collections import defaultdict, deque
from pathlib import Path
from typing import Any

from .control_flow import analyze_control_flow
from .parser import parse_nav_text, split_objects
from .semantic_conditions import (enrich_control_flow, load_table_sources,
                                   parse_record_variables, parse_source_table_id)
from .record_filters import analyze_record_filter_paths, annotate_record_lookup_conditions
from .snapshot_evaluator import evaluate_control_flow_snapshot
from .branch_effects import summarize_branch_effects
from .assignment_flow import analyze_assignment_flow
from .filter_value_resolution import enrich_record_filter_values
from .record_lookup_lineage import annotate_record_lookup_lineage
from .interprocedural import (analyze_direct_call_bindings, build_caller_var_effect_map,
                              annotate_callsite_boolean_branches)
from .var_mutation import analyze_var_parameter_mutations
from .source_discovery import trace_call_graph
from .business_docs import default_report_name, write_business_process_report
from .process_discovery import discover_process_entrypoints
from .process_mapping import map_candidate_processes
from .business_inventory import generate_business_process_inventory
from .sql_snapshot import (connect_sql_server, discover_condition_record_fields, discover_source_table_fields, extract_record_snapshot, parse_record_sql_table_arguments, parse_record_where_arguments, parse_where_arguments)
from .record_lookup_lineage import build_lookup_where_from_snapshot


def _attach_snapshot_evaluations(nodes: Any, snapshot: dict[str, Any],
                                 variables: dict[str, int],
                                 tables: dict[int, dict[str, Any]],
                                 default_table_id: int | None = None) -> None:
    evaluate_control_flow_snapshot(nodes, snapshot, variables, tables, default_table_id)



def _build_nested_call_effects(caller_block: str, caller_path: str,
                               nested_sources: list[str], max_depth: int = 1,
                               _visited: set[str] | None = None) -> dict[int, list[dict[str, Any]]]:
    """Summarize direct nested callees up to a bounded call depth.

    Each hop is resolved against supplied NAV object exports. Repeated object
    identities on the current path are skipped to prevent recursive cycles.
    """
    combined: dict[int, list[dict[str, Any]]] = {}
    if max_depth <= 0:
        return combined
    caller_parsed = parse_nav_text(caller_block, caller_path)
    caller_identity = caller_parsed["object"]
    caller_key = f'{caller_identity["type"]} {caller_identity["id"]}'.casefold()
    visited = set(_visited or ())
    visited.add(caller_key)
    for nested_path in nested_sources:
        nested_text = Path(nested_path).read_text(encoding="utf-8-sig", errors="replace")
        for _, nested_block in split_objects(nested_text):
            nested_parsed = parse_nav_text(nested_block, nested_path)
            nested_identity = nested_parsed["object"]
            nested_key = f'{nested_identity["type"]} {nested_identity["id"]}'.casefold()
            if nested_key in visited:
                continue
            for nested_procedure in nested_parsed.get("procedures", []):
                child_effects = _build_nested_call_effects(
                    nested_block, nested_path, nested_sources,
                    max_depth=max_depth - 1,
                    _visited=visited | {nested_key},
                ) if max_depth > 1 else {}
                mutation_summary = analyze_var_parameter_mutations(
                    nested_block, nested_procedure["name"], nested_path,
                    call_effects=child_effects,
                )
                effects_by_parameter = {
                    item["parameter"].casefold(): item
                    for item in mutation_summary["var_parameters"]
                }
                binding = analyze_direct_call_bindings(
                    caller_block, nested_block, nested_procedure["name"],
                    caller_path, nested_path,
                )
                for site in binding["call_sites"]:
                    site["var_parameter_effects"] = []
                    for argument in site["arguments"]:
                        if not argument.get("by_reference"):
                            continue
                        effect = effects_by_parameter.get(argument["parameter"].casefold())
                        if effect:
                            site["var_parameter_effects"].append({
                                "parameter": argument["parameter"],
                                "caller_argument": argument.get("argument"),
                                "caller_argument_record_type": argument.get("argument_record_type"),
                                "mutation_state": effect["mutation_state"],
                                "mutations": effect["mutations"],
                                "propagation": "symbolic_only",
                            })
                effect_map = build_caller_var_effect_map(binding)
                for line, effects in effect_map.items():
                    combined.setdefault(line, []).extend(effects)
    return combined


def _analyze_caller_effect_flows(caller_text: str, caller_path: str,
                                  effect_map: dict[int, list[dict[str, Any]]]) -> list[dict[str, Any]]:
    """Run path-sensitive assignment analysis on caller procedures containing mapped calls."""
    if not effect_map:
        return []
    results = []
    for _, object_text in split_objects(caller_text):
        object_line_offset = caller_text[:caller_text.find(object_text)].count("\n")
        parsed = parse_nav_text(object_text, caller_path)
        for procedure in parsed.get("procedures", []):
            proc_start = object_line_offset + int(procedure["line_start"])
            proc_end = object_line_offset + int(procedure["line_end"])
            local_effects = {
                line: effects for line, effects in effect_map.items()
                if proc_start <= line <= proc_end
            }
            if not local_effects:
                continue
            lines = procedure["raw"].splitlines()
            begin = next((i for i, line in enumerate(lines)
                          if line.strip().upper() == "BEGIN"), None)
            if begin is None:
                continue
            body = "\n".join(lines[begin:])
            body_line_offset = proc_start + begin - 1
            tree = analyze_control_flow(
                body, parsed["object"]["type"], parsed["object"]["id"],
                parsed["object"]["name"], procedure["name"], caller_path,
                line_offset=body_line_offset,
            )
            flow = analyze_assignment_flow(
                tree["nodes"], caller_path, call_effects=local_effects
            )
            results.append({
                "caller": f'{parsed["object"]["type"]} {parsed["object"]["id"]}.{procedure["name"]}',
                "source_file": caller_path,
                "line_start": proc_start,
                "line_end": proc_end,
                "assignment_flow_analysis": flow,
                "control_flow_nodes": tree["nodes"],
                "runtime_evaluated": False,
            })
    return results


def _connect(path: str | Path) -> sqlite3.Connection:
    p = Path(path)
    if not p.is_file():
        raise FileNotFoundError(f"Required index not found: {p}")
    db = sqlite3.connect(p)
    db.row_factory = sqlite3.Row
    return db


def _one(db: sqlite3.Connection, sql: str, args: tuple = ()) -> dict[str, Any] | None:
    row = db.execute(sql, args).fetchone()
    return dict(row) if row else None


def _many(db: sqlite3.Connection, sql: str, args: tuple = ()) -> list[dict[str, Any]]:
    return [dict(r) for r in db.execute(sql, args).fetchall()]


def _resolve_node(graph: sqlite3.Connection, node: str) -> str:
    """Resolve exact canonical node or a unique object name / id."""
    row = _one(graph, "SELECT node FROM objects WHERE node=? COLLATE NOCASE", (node,))
    if row:
        return row["node"]
    rows = _many(
        graph,
        "SELECT node FROM objects WHERE name=? COLLATE NOCASE OR node LIKE ? ORDER BY node LIMIT 3",
        (node, f"% {node}"),
    )
    if len(rows) == 1:
        return rows[0]["node"]
    if len(rows) > 1:
        raise ValueError("Ambiguous object reference. Use the canonical 'Type ID' form: " +
                         ", ".join(r["node"] for r in rows))
    # A procedure node is canonical: "Codeunit 80.PostItemJnlLine".
    row = _one(graph, "SELECT node FROM procedures WHERE node=? COLLATE NOCASE", (node,))
    if row:
        return row["node"]
    raise ValueError(f"Object/procedure not found in dependency graph: {node}")


def object_detail(graph: sqlite3.Connection, node: str) -> dict[str, Any]:
    node = _resolve_node(graph, node)
    obj = _one(graph, "SELECT * FROM objects WHERE node=?", (node,))
    if not obj:
        raise ValueError(f"Not an object node: {node}")
    obj["top_procedures"] = _many(
        graph, "SELECT node,name,line,is_local,origin FROM procedures WHERE object_node=? ORDER BY name",
        (node,),
    )
    obj["incoming_dependencies"] = _many(
        graph, "SELECT src,kind,count,new_vs_original FROM edges WHERE dst=? ORDER BY kind,src LIMIT 100",
        (node,),
    )
    obj["outgoing_dependencies"] = _many(
        graph, "SELECT dst,kind,count,new_vs_original FROM edges WHERE src=? ORDER BY kind,dst LIMIT 100",
        (node,),
    )
    obj["table_usage"] = _many(
        graph, "SELECT table_node,table_name,usage,count,new_vs_original FROM table_usage "
              "WHERE src_object=? ORDER BY table_node,usage", (node,),
    )
    return obj


def procedure_detail(graph: sqlite3.Connection, node: str) -> dict[str, Any]:
    row = _one(graph, "SELECT * FROM procedures WHERE node=? COLLATE NOCASE", (node,))
    if not row:
        raise ValueError(f"Procedure not found in dependency graph: {node}")
    row["callers"] = _many(
        graph, "SELECT src,kind,count,new_vs_original FROM edges WHERE dst=? AND kind='CALL' ORDER BY src",
        (row["node"],),
    )
    row["callees"] = _many(
        graph, "SELECT dst,kind,count,new_vs_original FROM edges WHERE src=? AND kind='CALL' ORDER BY dst",
        (row["node"],),
    )
    return row


def graph_neighbors(graph: sqlite3.Connection, node: str, direction: str,
                    kinds: tuple[str, ...] = ("CALL",)) -> list[dict[str, Any]]:
    node = _resolve_node(graph, node)
    if not kinds:
        raise ValueError("At least one dependency kind is required")
    placeholders = ",".join("?" for _ in kinds)
    if direction == "callers":
        sql = (f"SELECT src AS node,kind,count,new_vs_original FROM edges "
               f"WHERE dst=? AND kind IN ({placeholders}) ORDER BY kind,src")
    else:
        sql = (f"SELECT dst AS node,kind,count,new_vs_original FROM edges "
               f"WHERE src=? AND kind IN ({placeholders}) ORDER BY kind,dst")
    return _many(graph, sql, (node, *kinds))


def impact(graph: sqlite3.Connection, node: str, kinds: tuple[str, ...] = ("CALL",)) -> list[str]:
    """Return transitive callers. CALL is the safe default; loose refs are opt-in."""
    start = _resolve_node(graph, node)
    if not kinds:
        raise ValueError("At least one dependency kind is required")
    placeholders = ",".join("?" for _ in kinds)
    rows = _many(graph, f"SELECT src,dst FROM edges WHERE kind IN ({placeholders})", kinds)
    reverse: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        reverse[row["dst"]].append(row["src"])
    seen, queue = {start}, deque([start])
    while queue:
        current = queue.popleft()
        for caller in reverse[current]:
            if caller not in seen:
                seen.add(caller)
                queue.append(caller)
    seen.discard(start)
    return sorted(seen)


def table_usage(graph: sqlite3.Connection, table: str, usage: str | None = None) -> list[dict[str, Any]]:
    table_node = _resolve_node(graph, table)
    if not table_node.startswith("Table "):
        raise ValueError(f"Expected a Table node, got: {table_node}")
    sql = ("SELECT src,src_origin,table_node,table_name,usage,count,new_vs_original "
           "FROM table_usage WHERE table_node=?")
    args: tuple[Any, ...] = (table_node,)
    if usage:
        sql += " AND usage=?"
        args += (usage.upper(),)
    return _many(graph, sql + " ORDER BY usage,src", args)


def symbol_search(symbols: sqlite3.Connection, terms: list[str], limit: int = 30) -> list[dict[str, Any]]:
    if not terms:
        raise ValueError("Provide one or more search terms")
    where, args = [], []
    for term in terms:
        where.append("instr(lower(name || ' ' || object_name || ' ' || detail),lower(?))>0")
        args.append(term)
    return _many(
        symbols,
        "SELECT kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end "
        "FROM symbols WHERE " + " AND ".join(where) +
        " ORDER BY CASE kind WHEN 'object' THEN 0 WHEN 'procedure' THEN 1 ELSE 2 END,"
        "object_type,object_id,line LIMIT ?",
        (*args, limit),
    )


def _print(data: Any, as_json: bool = False) -> None:
    if as_json:
        print(json.dumps(data, ensure_ascii=False, indent=2, default=str))
        return
    if isinstance(data, list):
        if not data:
            print("(no results)")
        for item in data:
            if isinstance(item, dict):
                print(" | ".join(f"{k}={v}" for k, v in item.items()))
            else:
                print(item)
    elif isinstance(data, dict):
        for key, value in data.items():
            print(f"{key}:")
            if isinstance(value, list):
                for item in value:
                    print("  - " + (", ".join(f"{k}={v}" for k, v in item.items())
                                     if isinstance(item, dict) else str(item)))
            else:
                print(f"  {value}")
    else:
        print(data)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="nav-intel",
        description="Evidence-oriented queries over existing NAV symbol and dependency indexes.",
    )
    parser.add_argument("--company", required=True)
    parser.add_argument("--json", action="store_true", dest="as_json")
    sub = parser.add_subparsers(dest="command", required=True)

    find = sub.add_parser("search", help="search indexed NAV symbols")
    find.add_argument("terms", nargs="+")
    find.add_argument("--limit", type=int, default=30)

    show = sub.add_parser("object", help="show object metadata and graph neighborhood")
    show.add_argument("node", help='canonical node, e.g. "Codeunit 80"')

    proc = sub.add_parser("procedure", help="show procedure callers and callees")
    proc.add_argument("node", help='canonical node, e.g. "Codeunit 80.PostItemJnlLine"')

    for name in ("callers", "callees"):
        cmd = sub.add_parser(name, help=f"list direct {name}")
        cmd.add_argument("node")
        cmd.add_argument("--kinds", default="CALL", help="comma-separated edge kinds")

    imp = sub.add_parser("impact", help="find transitive callers (impact surface)")
    imp.add_argument("node")
    imp.add_argument("--kinds", default="CALL")

    discover = sub.add_parser("discover", help="rank candidate business-process entry objects from the dependency graph")
    discover.add_argument("--limit", type=int, default=200, help="maximum candidates to return")
    discover.add_argument("--offset", type=int, default=0, help="number of ranked candidates to skip")
    discover.add_argument("--include-standard", action="store_true", help="include STANDARD_UNCHANGED objects")

    mapping = sub.add_parser("map-processes", help="group entry candidates by Table usage across reachable CALL procedures")
    mapping.add_argument("--limit", type=int, default=200, help="maximum entry candidates to map")
    mapping.add_argument("--offset", type=int, default=0, help="number of ranked candidates to skip")
    mapping.add_argument("--include-standard", action="store_true", help="include STANDARD_UNCHANGED objects")
    mapping.add_argument("--min-similarity", type=float, default=0.25, help="minimum Jaccard overlap of transitive Table sets (0, 1]")
    mapping.add_argument("--max-depth", type=int, default=5, help="maximum CALL edges from each candidate (default: 5)")
    mapping.add_argument("--max-nodes", type=int, default=5000, help="maximum graph nodes per candidate (default: 5000)")

    inventory = sub.add_parser("inventory", help="automatically generate process inventory and per-candidate source reports")
    inventory.add_argument("--source-root", action="append", required=True, help="TXT file, ZIP file, or directory containing NAV TXT exports; repeatable")
    inventory.add_argument("--output-dir", type=Path, help="output directory (default: reports/<company>/business_process)")
    inventory.add_argument("--limit", type=int, default=100, help="maximum ranked candidates to document")
    inventory.add_argument("--offset", type=int, default=0, help="number of ranked candidates to skip for a disjoint batch")
    inventory.add_argument("--include-standard", action="store_true", help="include STANDARD_UNCHANGED objects")
    inventory.add_argument("--min-similarity", type=float, default=0.25)
    inventory.add_argument("--max-depth", type=int, default=5)
    inventory.add_argument("--max-nodes", type=int, default=5000)
    inventory.add_argument("--max-interprocedural-depth", type=int, default=2)
    inventory.add_argument("--checkpoint-dir", type=Path, help="directory for resumable per-candidate traversal checkpoints")
    inventory.add_argument("--checkpoint-identity", help="semantic/source identity required to accept existing checkpoints")
    inventory.add_argument("--skip-conditions", action="store_true", help="skip IF/ELSE/CASE, assignment and filter analysis")
    inventory.add_argument("--skip-global-analysis", action="store_true", help="use previously generated global analysis artifacts; requires --global-analysis-dir")
    inventory.add_argument("--global-analysis-dir", type=Path, help="directory containing the immutable Global Analysis artifact files")
    inventory.add_argument("--global-analysis-only", action="store_true", help="build global analysis artifacts and exit without tracing candidates")
    inventory.add_argument("--parallel-global-analysis", action="store_true", help="read NAV source once and build source entrypoint evidence with six workers")
    inventory.add_argument("--expected-global-fingerprint", help="required source fingerprint for artifact verification in candidate-only mode")
    inventory.add_argument("--job-queue-snapshot", type=Path, help="optional JSON export of Job Queue Entry configuration; Parameter String is redacted in reports")

    trace = sub.add_parser("trace", help="trace reachable CALL procedures and discover their source exports")
    trace.add_argument("start", help='object or procedure node, e.g. "Codeunit 50107"')
    trace.add_argument("--source-root", action="append", required=True, help="TXT file, ZIP file, or directory containing NAV TXT exports; repeatable")
    trace.add_argument("--max-depth", type=int, default=5, help="maximum procedure-call edges from the start (default: 5)")
    trace.add_argument("--max-nodes", type=int, default=5000, help="maximum procedure nodes to include (default: 5000)")
    trace.add_argument("--max-interprocedural-depth", type=int, default=2, help="maximum additional VAR-effect propagation hops across discovered calls (default: 2)")
    trace.add_argument("--analyze-conditions", action="store_true", help="analyze IF/ELSE/CASE, assignments and filters for discovered procedures; load Table metadata from source roots")

    document = sub.add_parser("document", help="generate Markdown and JSON business-process documentation from a dependency-graph trace")
    document.add_argument("start", help='object or procedure node, e.g. "Codeunit 50107"')
    document.add_argument("--source-root", action="append", required=True, help="TXT file, ZIP file, or directory containing NAV TXT exports; repeatable")
    document.add_argument("--output", type=Path, help="Markdown output path; JSON is written beside it (default: reports/<company>/business_process/<start>.md)")
    document.add_argument("--max-depth", type=int, default=5)
    document.add_argument("--max-nodes", type=int, default=5000)
    document.add_argument("--max-interprocedural-depth", type=int, default=2)
    document.add_argument("--analyze-conditions", action="store_true", help="include IF/ELSE/CASE, assignment, filter and branch-effect analysis")

    tab = sub.add_parser("table", help="show all indexed READ/WRITE usage for a table")
    tab.add_argument("node", help='canonical table node, e.g. "Table 36"')
    tab.add_argument("--usage", choices=("READ", "WRITE", "VAR", "SOURCE", "RELATION", "REF"))

    sql_snapshot = sub.add_parser("snapshot-sql", help="read SourceTable and explicit NAV Record variables using SELECT-only snapshot queries")
    sql_snapshot.add_argument("--source-file", required=True, help="NAV object TXT export containing a SourceTable and/or declared Record variables")
    sql_snapshot.add_argument("--table-source", action="append", required=True, help="NAV Table TXT metadata export; repeatable")
    sql_snapshot.add_argument("--sql-schema", default="dbo", help="SQL Server schema (default: dbo)")
    sql_snapshot.add_argument("--sql-table", help="exact physical company table name for SourceTable in SQL Server; omit when only explicit Record variables are extracted")
    sql_snapshot.add_argument("--where", action="append", default=[], help="unique SourceTable row filter FIELD=VALUE; repeatable")
    sql_snapshot.add_argument("--field", action="append", default=[], help="NAV field to include; repeatable (defaults to current-record fields in IF/CASE predicates)")
    sql_snapshot.add_argument("--record-sql-table", action="append", default=[], help="explicit Record mapping VARIABLE=physical SQL table; repeatable")
    sql_snapshot.add_argument("--record-where", action="append", default=[], help="explicit Record filter VARIABLE.FIELD=VALUE; repeatable")
    sql_snapshot.add_argument("--connection-string", help="SQL connection string; otherwise NAV_SQL_CONNECTION_STRING is used")
    sql_snapshot.add_argument("--output", type=Path, required=True, help="output snapshot JSON path")

    cond = sub.add_parser("conditions", help="extract IF/ELSE and CASE paths from a C/AL source export")
    cond.add_argument("--source-file", required=True, help="NAV TXT export containing the target object")
    cond.add_argument("--object", dest="object_node", help='optional object identity, e.g. "Codeunit 80"')
    cond.add_argument("--procedure", help="procedure name; omit to analyze the full object CODE section")
    cond.add_argument("--table-source", action="append", default=[], help="Table TXT metadata export; repeat for multiple tables")
    cond.add_argument("--snapshot-json", help="explicit Record-variable snapshot JSON; requires --table-source")
    cond.add_argument("--call-source", action="append", default=[], help="caller NAV TXT export to inspect for direct calls into the selected procedure; repeatable")
    cond.add_argument("--nested-source", action="append", default=[], help="NAV TXT exports containing nested callees; repeatable")
    cond.add_argument("--max-call-depth", type=int, default=1, help="maximum nested VAR-effect hops from the selected procedure (default: 1)")

    args = parser.parse_args(argv)
    base = Path("data")
    graph_path = base / "depgraph" / args.company / "depgraph.db"
    symbol_path = base / "search" / args.company / "search.db"
    try:
        if args.command == "snapshot-sql":
            source = Path(args.source_file).read_text(encoding="utf-8-sig", errors="replace")
            tables = load_table_sources(args.table_source)
            discovered = discover_condition_record_fields(source, args.source_file, tables)
            source_table_id = parse_source_table_id(source)
            if source_table_id is not None and source_table_id not in tables:
                raise ValueError(f"Table metadata for SourceTable {source_table_id} was not supplied")
            sql_tables = parse_record_sql_table_arguments(args.record_sql_table)
            scoped_where = parse_record_where_arguments(args.record_where)
            if "rec" in sql_tables:
                raise ValueError("Use --sql-table for the Page/Report current record Rec, not --record-sql-table")
            if "rec" in scoped_where:
                raise ValueError("Use --where for the Page/Report current record Rec, not --record-where")
            snapshot: dict[str, Any] = {}
            connection = connect_sql_server(args.connection_string)
            try:
                if args.sql_table:
                    if source_table_id is None:
                        raise ValueError("--sql-table requires a static SourceTable=Table<ID>")
                    fields = list(args.field)
                    for field_name in discovered.get("rec", {}).get("fields", []):
                        if field_name.casefold() not in {name.casefold() for name in fields}:
                            fields.append(field_name)
                    if not fields:
                        raise ValueError("No current-record fields found in IF/CASE predicates; provide --field explicitly")
                    if not args.where:
                        raise ValueError("--sql-table requires at least one --where FIELD=VALUE filter")
                    rec = extract_record_snapshot(
                        connection, args.sql_schema, args.sql_table, tables[source_table_id],
                        fields, parse_where_arguments(args.where), record_key="Rec",
                    )
                    snapshot["Rec"] = rec["Rec"]
                    snapshot.setdefault("_snapshot_metadata", {})["Rec"] = rec["_snapshot_metadata"]
                elif args.where or args.field:
                    raise ValueError("--where/--field require --sql-table")
                pending = {
                    key: info for key, info in discovered.items()
                    if key != "rec"
                }
                unresolved_reasons: dict[str, str] = {}
                while pending:
                    progressed = False
                    for key, record_info in list(pending.items()):
                        variable = record_info["variable"]
                        table_id = record_info["table_id"]
                        table = tables[table_id]
                        sql_table = sql_tables.get(key)
                        if not sql_table:
                            raise ValueError(
                                f"Missing --record-sql-table {variable}=... for discovered Record variable "
                                f"(Table {table_id}: {table['table_name']})"
                            )
                        where = scoped_where.get(key, {})
                        where_source = "manual_record_where"
                        if not where:
                            candidates = []
                            for lookup in record_info.get("lookup_paths", []):
                                derived = build_lookup_where_from_snapshot(lookup, snapshot)
                                if derived.get("status") == "ready_for_select":
                                    candidates.append(derived["where"])
                                else:
                                    unresolved_reasons[key] = derived.get("status", "lookup_not_ready")
                            unique_candidates = {
                                tuple(sorted(
                                    (str(name).casefold(), type(value).__name__, repr(value))
                                    for name, value in candidate.items()
                                ))
                                for candidate in candidates
                            }
                            if len(unique_candidates) == 1:
                                where = candidates[0]
                                where_source = "explicit_record_field_lineage"
                            elif len(unique_candidates) > 1:
                                unresolved_reasons[key] = "multiple_conflicting_lookup_paths"
                                continue
                            else:
                                continue
                        if not record_info["fields"]:
                            raise ValueError(
                                f"No condition fields discovered for {variable}; refusing to SELECT an unspecified field set"
                            )
                        record_snapshot = extract_record_snapshot(
                            connection, args.sql_schema, sql_table, table,
                            record_info["fields"], where, record_key=variable,
                        )
                        snapshot[variable] = record_snapshot[variable]
                        metadata = record_snapshot["_snapshot_metadata"]
                        metadata["where_source"] = where_source
                        snapshot.setdefault("_snapshot_metadata", {})[variable] = metadata
                        pending.pop(key)
                        unresolved_reasons.pop(key, None)
                        progressed = True
                    if not progressed:
                        details = "; ".join(
                            f"{discovered[key]['variable']}: {unresolved_reasons.get(key, 'no unique proven lookup path or source snapshot')}"
                            for key in pending
                        )
                        raise ValueError(
                            "Cannot derive unique WHERE for related Record snapshot(s): " + details +
                            ". Supply --record-where explicitly for a seed Record or ambiguous lookup."
                        )
                unknown_tables = set(sql_tables) - set(discovered)
                unknown_filters = set(scoped_where) - set(discovered)
                if unknown_tables:
                    raise ValueError("Record SQL table mapping references undeclared/unused variable(s): " + ", ".join(sorted(unknown_tables)))
                if unknown_filters:
                    raise ValueError("Record WHERE mapping references undeclared/unused variable(s): " + ", ".join(sorted(unknown_filters)))
                if not snapshot:
                    raise ValueError("No records were extracted; provide --sql-table for SourceTable or mappings for explicit Record variables")
                connection.rollback()
            finally:
                connection.close()
            snapshot["_snapshot_metadata"] = {
                **snapshot.get("_snapshot_metadata", {}),
                "source": "sql_server_read_only_select",
                "runtime_evaluated": False,
                "record_count": len([key for key in snapshot if key != "_snapshot_metadata"]),
            }
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False, default=str) + "\n", encoding="utf-8")
            records = [key for key in snapshot if key != "_snapshot_metadata"]
            print(f"SQL snapshot written: {args.output}")
            print(f"Records: {', '.join(records)}; runtime evaluated: false")
            return 0
        elif args.command == "conditions":
            source = Path(args.source_file).read_text(encoding="utf-8-sig", errors="replace")
            objects = split_objects(source)
            if not objects:
                raise ValueError(f"No NAV OBJECT found in source file: {args.source_file}")
            selected = []
            for object_match, block in objects:
                parsed_candidate = parse_nav_text(block, args.source_file)
                identity = parsed_candidate["object"]
                if args.object_node:
                    wanted = args.object_node.casefold()
                    if (f"{identity['type']} {identity['id']}".casefold() != wanted
                            and identity["name"].casefold() != wanted):
                        continue
                selected.append((object_match, block, parsed_candidate))
            if len(selected) != 1:
                raise ValueError('Source file must resolve to exactly one object; use --object "Type ID"')
            object_match, block, parsed_block = selected[0]
            parsed = parsed_block
            file_line_offset = source.count("\n", 0, object_match.start())
            if args.procedure:
                matches = [p for p in parsed_block["procedures"] if p["name"].casefold() == args.procedure.casefold()]
                if len(matches) != 1:
                    raise ValueError(f"Expected one procedure named {args.procedure!r}; found {len(matches)}")
                raw_lines = matches[0]["raw"].splitlines()
                begin = next((i for i, line in enumerate(raw_lines) if line.strip().upper() == "BEGIN"), None)
                if begin is None:
                    raise ValueError(f"Procedure {args.procedure!r} has no BEGIN block")
                code = "\n".join(raw_lines[begin:])
                line_offset = file_line_offset + matches[0]["line_start"] + begin - 1
                result = analyze_control_flow(code, parsed["object"]["type"], parsed["object"]["id"],
                                              parsed["object"]["name"], matches[0]["name"], args.source_file,
                                              line_offset=line_offset)
            else:
                section = parsed_block["sections"].get("CODE")
                if not section:
                    raise ValueError("Selected object has no CODE section")
                code = "\n".join(block.splitlines()[section["line_start"] - 1:section["line_end"]])
                line_offset = file_line_offset + section["line_start"] - 1
                result = analyze_control_flow(code, parsed["object"]["type"], parsed["object"]["id"],
                                              parsed["object"]["name"], None, args.source_file,
                                              line_offset=line_offset)
            if (args.call_source or args.nested_source) and not args.procedure:
                raise ValueError("--call-source and --nested-source require --procedure")
            if args.max_call_depth < 1:
                raise ValueError("--max-call-depth must be at least 1")
            if args.max_call_depth > 1 and not args.nested_source:
                raise ValueError("--max-call-depth greater than 1 requires --nested-source")
            nested_effect_map = (
                _build_nested_call_effects(
                    block, args.source_file, args.nested_source,
                    max_depth=args.max_call_depth,
                ) if args.nested_source else {}
            )
            mutation_summary = analyze_var_parameter_mutations(
                block, args.procedure, args.source_file, call_effects=nested_effect_map
            ) if args.procedure else None
            if mutation_summary is not None:
                result["callee_var_mutation_summary"] = mutation_summary
                result["nested_call_effect_map"] = nested_effect_map
            assignment_analysis = analyze_assignment_flow(result["nodes"], args.source_file)
            result["assignment_flow_analysis"] = assignment_analysis
            if args.call_source:
                call_bindings = []
                for caller_path in args.call_source:
                    caller_text = Path(caller_path).read_text(encoding="utf-8-sig", errors="replace")
                    binding = analyze_direct_call_bindings(
                        caller_text, block, args.procedure or "",
                        caller_path, args.source_file,
                    )
                    effects_by_parameter = {
                        item["parameter"].casefold(): item
                        for item in mutation_summary["var_parameters"]
                    }
                    for site in binding["call_sites"]:
                        site["var_parameter_effects"] = []
                        for argument in site["arguments"]:
                            if not argument.get("by_reference"):
                                continue
                            effect = effects_by_parameter.get(argument["parameter"].casefold())
                            if effect:
                                site["var_parameter_effects"].append({
                                    "parameter": argument["parameter"],
                                    "caller_argument": argument.get("argument"),
                                    "caller_argument_record_type": argument.get("argument_record_type"),
                                    "mutation_state": effect["mutation_state"],
                                    "mutations": effect["mutations"],
                                    "propagation": "symbolic_only",
                                })
                    binding["callee_var_mutation_summary"] = mutation_summary
                    annotate_callsite_boolean_branches(result["nodes"], binding)
                    binding["caller_state_effect_map"] = build_caller_var_effect_map(binding)
                    binding["caller_state_effect_map_semantics"] = (
                        "explicit callee VAR mutations whose path is unconditional or fully "
                        "specialized by Boolean literal call arguments; symbolic values only"
                    )
                    binding["caller_assignment_flow"] = _analyze_caller_effect_flows(
                        caller_text, caller_path, binding["caller_state_effect_map"]
                    )
                    call_bindings.append(binding)
                result["interprocedural_call_bindings"] = call_bindings
            if args.snapshot_json and not args.table_source:
                raise ValueError("--snapshot-json requires at least one --table-source")
            if args.table_source:
                variable_source = "\n".join(v["raw"] for v in parsed_block["variables"])
                if args.procedure:
                    variable_source += "\n" + matches[0]["raw"]
                variables = parse_record_variables(variable_source)
                tables = load_table_sources(args.table_source)
                default_table_id = parse_source_table_id(block)
                if default_table_id is not None:
                    variables.setdefault("rec", default_table_id)
                enrich_control_flow(result["nodes"], variables, tables, default_table_id)
                filter_analysis = analyze_record_filter_paths(
                    result["nodes"], variables, tables, args.source_file
                )
                enrich_record_filter_values(filter_analysis, assignment_analysis)
                annotate_record_lookup_lineage(filter_analysis, variables)
                annotate_record_lookup_conditions(result["nodes"], filter_analysis["lookups"])
                result["record_filter_analysis"] = filter_analysis
                result["semantic_resolution"] = {
                    "enabled": True,
                    "record_variables": variables,
                    "default_source_table_id": default_table_id,
                    "table_ids_loaded": sorted(tables),
                    "runtime_evaluated": False,
                }
                if args.snapshot_json:
                    snapshot = json.loads(Path(args.snapshot_json).read_text(encoding="utf-8"))
                    if not isinstance(snapshot, dict) or not all(isinstance(v, dict) for v in snapshot.values()):
                        raise ValueError("Snapshot JSON must map Record variable names to field/value objects")
                    _attach_snapshot_evaluations(result["nodes"], snapshot, variables, tables, default_table_id)
                    result["snapshot_source"] = str(args.snapshot_json)
                    result["snapshot_provenance"] = "caller_supplied_snapshot"
                    result["runtime_evaluated"] = False
            else:
                result["semantic_resolution"] = {
                    "enabled": False,
                    "reason": "provide --table-source to resolve Table/Field/Option metadata",
                    "runtime_evaluated": False,
                }
        elif args.command == "search":
            with _connect(symbol_path) as symbols:
                result = symbol_search(symbols, args.terms, args.limit)
        else:
            with _connect(graph_path) as graph:
                if args.command == "discover":
                    result = discover_process_entrypoints(
                        graph, limit=args.limit, include_standard=args.include_standard,
                        offset=args.offset,
                    )
                elif args.command == "map-processes":
                    result = map_candidate_processes(
                        graph, limit=args.limit, include_standard=args.include_standard,
                        offset=args.offset, min_similarity=args.min_similarity,
                        max_depth=args.max_depth, max_nodes_per_candidate=args.max_nodes,
                    )
                elif args.command == "inventory":
                    output_dir = args.output_dir or (
                        Path("reports") / args.company / "business_process"
                    )
                    if args.skip_global_analysis and args.global_analysis_only:
                        raise ValueError("--skip-global-analysis and --global-analysis-only cannot be combined")
                    if args.parallel_global_analysis and args.skip_global_analysis:
                        raise ValueError("--parallel-global-analysis requires global analysis to be enabled")
                    if args.skip_global_analysis and args.global_analysis_dir is None:
                        raise ValueError("--skip-global-analysis requires --global-analysis-dir; workers may not silently omit global analysis")
                    if args.skip_global_analysis and not args.expected_global_fingerprint:
                        raise ValueError("--skip-global-analysis requires --expected-global-fingerprint")
                    job_queue_snapshot = (
                        json.loads(args.job_queue_snapshot.read_text(encoding="utf-8"))
                        if args.job_queue_snapshot else None
                    )
                    with _connect(symbol_path) as symbols:
                        inventory_result = generate_business_process_inventory(
                            graph, symbols, args.source_root, output_dir,
                            limit=args.limit, offset=args.offset, include_standard=args.include_standard,
                            min_similarity=args.min_similarity,
                            max_depth=args.max_depth, max_nodes=args.max_nodes,
                            analyze_conditions=not args.skip_conditions,
                            max_interprocedural_depth=args.max_interprocedural_depth,
                            job_queue_snapshot=job_queue_snapshot,
                            include_global_analysis=not args.skip_global_analysis,
                            global_analysis_dir=args.global_analysis_dir,
                            global_analysis_only=args.global_analysis_only,
                            expected_global_fingerprint=args.expected_global_fingerprint,
                            parallel_global_analysis=args.parallel_global_analysis,
                            checkpoint_dir=args.checkpoint_dir,
                            checkpoint_identity=args.checkpoint_identity,
                        )
                    if args.global_analysis_only:
                        print(f"Global analysis artifacts: {output_dir}")
                        print(f"Candidate catalog size: {inventory_result.get('candidate_count', 0)}")
                        return 0
                    print(f"Business process inventory: {output_dir / 'process_inventory.md'}")
                    print(f"Machine-readable inventory: {output_dir / 'process_inventory.json'}")
                    print(f"Candidate traces: {inventory_result['trace_success_count']} generated; "
                          f"{inventory_result['trace_failure_count']} unavailable")
                    return 0
                elif args.command == "trace":
                    if not args.source_root:
                        raise ValueError("trace requires at least one --source-root")
                    with _connect(symbol_path) as symbols:
                        result = trace_call_graph(
                            graph, args.start, args.source_root, symbols,
                            max_depth=args.max_depth, max_nodes=args.max_nodes,
                            analyze_conditions=args.analyze_conditions,
                            max_interprocedural_depth=args.max_interprocedural_depth,
                        )
                elif args.command == "document":
                    with _connect(symbol_path) as symbols:
                        result = trace_call_graph(
                            graph, args.start, args.source_root, symbols,
                            max_depth=args.max_depth, max_nodes=args.max_nodes,
                            analyze_conditions=args.analyze_conditions,
                            max_interprocedural_depth=args.max_interprocedural_depth,
                        )
                    output = args.output or (
                        Path("reports") / args.company / "business_process" /
                        (default_report_name(result["start"]) + ".md")
                    )
                    markdown_path, json_path = write_business_process_report(result, output)
                    print(f"Business process report: {markdown_path}")
                    print(f"Machine-readable trace: {json_path}")
                    print(f"Procedures: {result['procedure_count']}; tables: {result['process_summary']['table_count']}; "
                          f"effects: {sum(result['process_summary']['branch_effect_counts'].values())}")
                    return 0
                elif args.command == "object":
                    result = object_detail(graph, args.node)
                elif args.command == "procedure":
                    result = procedure_detail(graph, args.node)
                elif args.command in ("callers", "callees"):
                    result = graph_neighbors(graph, args.node, args.command, tuple(args.kinds.split(",")))
                elif args.command == "impact":
                    result = impact(graph, args.node, tuple(args.kinds.split(",")))
                else:
                    result = table_usage(graph, args.node, args.usage)
        _print(result, args.as_json)
        return 0
    except (FileNotFoundError, ValueError, sqlite3.Error) as exc:
        print(f"nav-intel: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
