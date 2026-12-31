"""Read-only Datascrip discovery summary for MCP clients."""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path


def describe_datascrip_source_inventory(data_dir: str = "data", results_dir: str = "reports/datascrip/business_process") -> dict:
    base = Path(data_dir)
    reports = Path(results_dir)
    source = base / "input" / "datascrip" / "datascrip.zip"
    graph = base / "depgraph" / "datascrip" / "depgraph.db"
    symbols = base / "search" / "datascrip" / "search.db"
    summary_path = reports / "candidate_inventory_summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8-sig")) if summary_path.is_file() else {}
    indexed_objects = None
    if symbols.is_file():
        try:
            with sqlite3.connect(str(symbols)) as db:
                indexed_objects = db.execute("SELECT COUNT(*) FROM symbols WHERE kind='object'").fetchone()[0]
        except sqlite3.Error:
            pass
    return {
        "dataset": "Datascrip",
        "readiness": {"discovery": indexed_objects is not None, "indexed_objects": indexed_objects, "recursive_tracing": source.is_file() and graph.is_file() and indexed_objects is not None},
        "limitations": ["Static analysis is not runtime execution.", "Unknown names require indexed source.", "Ambiguous names require explicit canonical selection."], "company_parameter": "datascrip",
        "organization": summary.get("company", "PT DATASCRIP"),
        "platform": "Microsoft Dynamics NAV 2015 (C/AL)",
        "availability": {
            "source_archive": source.is_file(),
            "dependency_graph": graph.is_file(),
            "symbol_index": symbols.is_file(),
            "candidate_summary": summary_path.is_file(),
        },
        "candidate_inventory": {
            key: summary.get(key) for key in (
                "total_candidate_count", "completed_candidate_count",
                "remaining_candidate_count", "candidate_type_counts",
                "domain_hint_counts", "analysis_kind_counts",
            ) if key in summary
        },
        "source_sha": summary.get("source_sha"),
        "terminology": {
            "nav_object": "Native Microsoft Dynamics NAV object such as Table, Page, Codeunit, or Report.",
            "procedure": "C/AL function or trigger within an NAV object; metadata is different from its executable source statements.",
            "analysis_candidate": "Internal pipeline unit for a selected NAV source-analysis target; NOT a NAV object type or business record.",
            "candidate_id": "Storage identifier for a persisted analysis unit; obtain from candidate search/catalog/list tools, not a business field.",
            "candidate_result": "Saved static-analysis result for an analysis candidate, not a runtime NAV transaction.",
            "candidate_evidence": "Saved, potentially derived source-analysis evidence; validate its source provenance and limitations.",
            "native_candidate_sqlite": "Read-only SQLite containing detailed per-candidate analysis records.",
            "global_candidate_catalog": "Small index for finding candidates and evidence sections; a hit is not the full evidence payload.",
            "section": "Named partition of stored analysis evidence, not necessarily an NAV source section.",
            "ordinal": "Position of a member within a candidate evidence section.",
            "evidence_sha256": "SHA-256 identifier of one immutable evidence payload, distinct from the original source hash.",
            "source_sha": "Hash identifying source material; not interchangeable with evidence digest or analysis fingerprint.",
            "analysis_fingerprint": "Identifier for analyzer inputs/settings/derived result generation.",
            "knowledge_generation": "Validated immutable knowledge snapshot that binds source, indexes and their dependencies.",
            "reconstruction": "Static source-backed business-flow summary; not a record of executed NAV runtime behavior.",
            "call_edge": "Statically discovered possible caller-callee relationship; not evidence a call executed.",
            "cfg": "Control-flow graph describing possible branches; branch reachability alone does not prove runtime execution.",
        },
        "guidance": [
            "The AI chooses tools and investigation order. No first tool or orchestration helper is mandatory.",
            "Choose indexed metadata tools for identities and structural summaries; use original source tools for exact C/AL statements and causal verification.",
            "For unknown identifiers, inspect matching symbol/source search or candidate indexes and confirm the canonical identity before making claims.",
            "Analysis candidate is an internal persisted source-analysis unit, not an NAV business entity or object type.",
            "To access native evidence, discover a candidate_id and section, enumerate records, and use ordinal plus optional checksum to read payload; alternative source tools remain available.",
            "data_dir is an optional backend index root (default data), not a business input; leave it at default for ordinary calls.",
            "For graph and CFG results, distinguish possible static paths from observed runtime execution.",
            "An unavailable reconstruction or search result does not prove a NAV behavior does not exist.",
            "For multi-part questions, identify distinct answer obligations and check each against original source; a ranked hit or one cited source line is not semantic completeness.",
            "Continue through caller/callee, CFG conditions, assignment and VAR propagation, field lineage, mutations, reverse/forward impacts, or exhaustive enumeration when required by the actual question; select tools freely.",
            "Optional assess_nav_evidence_sufficiency re-reads exact C/AL lines and reports unattested references and unresolved coverage. It does NOT verify that a business claim follows, nor force the model to stop or continue.",
            "On truncation, unresolved dispatch, source-reader errors, or incomplete search, consider paginating, checkpoint continuation, alternate source reader, indexed catalog or reverse caller discovery before abstaining.",
            "When evidence is partial, select any tool that can fill the missing proof obligation; preserve provenance and state unknowns.",
        ],
        "example_queries": ["sales order posting", "warehouse", "purchase", "inventory", "finance"],
    }
