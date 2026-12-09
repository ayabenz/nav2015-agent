"""Read-only Datascrip discovery summary for MCP clients."""
from __future__ import annotations

import json
from pathlib import Path


def get_datascrip_context(data_dir: str = "data", results_dir: str = "reports/datascrip/business_process") -> dict:
    base = Path(data_dir)
    reports = Path(results_dir)
    source = base / "input" / "datascrip" / "datascrip.zip"
    graph = base / "depgraph" / "datascrip" / "depgraph.db"
    symbols = base / "search" / "datascrip" / "search.db"
    summary_path = reports / "candidate_inventory_summary.json"
    summary = json.loads(summary_path.read_text(encoding="utf-8-sig")) if summary_path.is_file() else {}
    return {
        "dataset": "Datascrip", "company_parameter": "datascrip",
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
        "guidance": [
            "For all object and procedure tools, pass company='datascrip'.",
            "For an unknown object ID, search_symbols(company='datascrip', query=<business keyword>) first.",
            "For an identified object, get_object_details and get_object_source provide metadata and exact C/AL source.",
            "For process flows, use trace_process_recursive with bounded depth and include_source.",
            "For business domains or candidates, list_candidate_results with domain filter, then get_candidate_result.",
            "Evidence is static; do not claim NAV runtime execution or invent missing source.",
        ],
        "example_queries": ["sales order posting", "warehouse", "purchase", "inventory", "finance"],
    }
