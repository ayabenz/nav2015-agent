"""Read-only authenticated remote MCP E2E for private Railway Bucket evidence.

Business answer quality is evaluated independently on untouched questions.
This smoke verifies only source, lexical/semantic, native SQLite and graph tool usage.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from aq_verify_remote_semantic import call


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    args = parser.parse_args()
    token = os.environ["NAV_MCP_BEARER_TOKEN"]
    serial = 0
    def query(name, params):
        nonlocal serial
        serial += 1
        return call(args.url, token, name, params, serial)

    lexical = query("retrieve_nav_source_body_evidence",
                    {"company": "datascrip", "query": "posting", "limit": 5, "max_objects": 12})
    scope = lexical.get("index_coverage") or {}
    assert scope.get("index_source_sha256_verified") is True, (
        "Original NAV source index not verified by MCP"
    )
    assert scope.get("semantic_index_status") == "ready", (
        "Semantic index not consumed through source-backed MCP tool"
    )
    assert int(scope.get("semantic_candidates_returned", 0)) > 0, (
        "Semantic vectors missing from MCP retrieval evidence"
    )
    catalog = query("search_native_candidate_catalog", {"query": "posting", "limit": 5})
    assert catalog.get("status") == "ok" and catalog.get("results"), (
        "MCP Native SQLite catalog search failed"
    )
    selected = catalog["results"][0]
    identifier = selected["candidate_id"]
    sections = query("list_native_candidate_sections", {"candidate_id": identifier})
    assert sections.get("status") == "ok" and sections.get("sections"), (
        "Native SQLite candidate file unavailable"
    )
    section = selected["section"]
    records = query("list_native_candidate_records",
                    {"candidate_id": identifier, "section": section,
                     "offset": selected["ordinal"], "limit": 1})
    assert records.get("status") == "ok" and records.get("records"), (
        "Native SQLite section records unavailable"
    )
    row = records["records"][0]
    assert row["ordinal"] == selected["ordinal"]
    evidence = query("read_native_candidate_evidence_by_ordinal",
                     {"candidate_id": identifier, "section": section,
                      "ordinal": row["ordinal"], "expected_sha256": row["evidence_sha256"],
                      "max_chars": 16000})
    assert evidence.get("status") == "ok" and evidence.get("evidence_sha256") == row["evidence_sha256"], (
        "SHA-bound Native SQLite payload could not be read through MCP"
    )
    assert evidence.get("payload_chunk") and evidence.get("source_sha"), (
        "Native SQLite evidence/provenance missing"
    )
    source = query("read_nav_object_cal_source",
                   {"company": "datascrip", "target": identifier,
                    "start_line": 1, "max_chars": 2000})
    assert source.get("status") == "success" and (source.get("result") or {}).get("source"), (
        "MCP original C/AL source reader not operational"
    )
    graph = query("find_nav_direct_callees", {"company": "datascrip", "target": identifier})
    assert graph.get("status") == "answered", (
        "MCP dependency graph tool failed"
    )
    print(json.dumps({
        "status": "RAILWAY_STAGING_BUCKET_MCP_EVIDENCE_VERIFIED",
        "semantic_index_status": scope.get("semantic_index_status"),
        "indexed_units": scope.get("indexed_units"),
        "semantic_candidates": scope.get("semantic_candidates_returned"),
        "native_catalog_mode": (catalog.get("catalog_provenance") or {}).get("storage_mode"),
        "native_evidence_sha256": evidence["evidence_sha256"],
        "native_source_sha": evidence["source_sha"],
        "graph_tool_operational": True,
        "source_sha256_verified": True,
        "business_answer_quality": "NOT_SCORED",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
