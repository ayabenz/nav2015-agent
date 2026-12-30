"""Exercise real MCP stdio tools against the PRIVATE image evidence.

Read-only, source-neutral smoke contract. Detects an image that merely contains
native SQLite without actually exposing usable candidate evidence to MCP.
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

REQUIRED_TOOLS = (
    "search_native_candidate_catalog",
    "list_native_candidate_sections",
    "list_native_candidate_records",
    "read_native_candidate_evidence_by_ordinal",
)


def choose_real_fts_probe(db: sqlite3.Connection) -> tuple[str, str]:
    """Select a real catalog FTS token, not an arbitrary descriptor substring.

    A symbol name can contain punctuation that SQLite FTS5 tokenizes
    differently from Python regexes. Verify the token against the actual
    immutable FTS row before using it to test the real MCP catalog tool.
    """
    rows = db.execute(
        """SELECT s.id,s.candidate_id,s.name,s.context
           FROM symbols s
           WHERE EXISTS (
             SELECT 1 FROM fields f
             WHERE f.candidate_id=s.candidate_id AND f.member_count>0
           )
           ORDER BY s.id LIMIT 1024"""
    )
    for row_id, candidate_id, name, context in rows:
        words = list(dict.fromkeys(
            word for word in re.findall(r"\w+", f"{name or ''} {context or ''}")
            if len(word) > 2
        ))
        for token in words[:12]:
            expression = '"' + token.replace('"', '""') + '"'
            if db.execute(
                """SELECT 1 FROM symbols_fts
                   WHERE symbols_fts MATCH ? AND rowid=? LIMIT 1""",
                (expression, row_id),
            ).fetchone():
                return candidate_id, token
    raise AssertionError(
        "No FTS-consistent native catalog symbol with readable candidate records"
    )


def check_catalog() -> tuple[str, str, str]:
    directory = Path(os.environ["NAV_CANDIDATE_CATALOG_DIR"]).resolve()
    catalog = directory / "catalog.sqlite"
    receipt_path = directory / "receipt.json"
    assert catalog.is_file() and receipt_path.is_file(), "Native catalog or receipt absent"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    with catalog.open("rb") as stream:
        actual = hashlib.file_digest(stream, "sha256").hexdigest()
    assert actual == receipt["catalog_sha256"], "Native catalog hash mismatch"
    assert receipt.get("mcp_projection_version") == 2, "Unsupported native catalog generation"
    bpr = json.loads(Path(
        "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json"
    ).read_text(encoding="utf-8"))
    # The native receipt binds the producer and source; the immutable catalog
    # rows bind analysis_fingerprint. Do not require a receipt field that the
    # native producer does not contractually provide.
    assert (receipt.get("producer_run_id") == bpr.get("producer_run_id")
            and receipt.get("source_sha") == bpr.get("source_sha")), (
        "Native receipt producer/source differs from verified BPR generation"
    )
    with sqlite3.connect(catalog.as_uri() + "?mode=ro", uri=True) as db:
        assert db.execute("PRAGMA integrity_check").fetchone() == ("ok",), "Native catalog corrupt"
        count = db.execute("SELECT count(*) FROM candidates").fetchone()[0]
        mixed = db.execute(
            "SELECT count(*) FROM candidates WHERE source_sha IS NULL OR source_sha != ? "
            "OR analysis_fingerprint IS NULL OR analysis_fingerprint != ?",
            (bpr["source_sha"], bpr["analysis_fingerprint"]),
        ).fetchone()[0]
        assert mixed == 0, "Mixed native candidate source/analysis generations"
        assert count == receipt["candidate_count"] and count > 0, "Candidate inventory incomplete"
        candidate_id, fts_token = choose_real_fts_probe(db)
    return candidate_id, fts_token, receipt["catalog_sha256"]


def source_probe() -> tuple[str, str]:
    """Choose one actual NAV source unit rather than hardcoding a business object."""
    db_path = Path("data/search/datascrip/source_body.db").resolve()
    assert db_path.is_file(), "Original-source FTS is missing"
    with sqlite3.connect(db_path.as_uri() + "?mode=ro", uri=True) as db:
        row = db.execute(
            "SELECT object_type,object_id,procedure FROM units "
            "WHERE procedure IS NOT NULL AND length(procedure)>3 AND procedure GLOB '*[A-Za-z]*' "
            "ORDER BY id LIMIT 1"
        ).fetchone()
    assert row, "Original-source FTS has no procedure units"
    token = next((value for value in re.findall(r"\w+", row[2]) if len(value)>2), None)
    assert token, "Original-source FTS has no searchable procedure name"
    return f"{row[0]} {row[1]}", token


def graph_probe() -> tuple[str, list[dict]]:
    """Select a real CALL edge; compare MCP with the original graph rows."""
    path = Path("data/depgraph/datascrip/depgraph.db").resolve()
    assert path.is_file(), "Dependency graph database missing"
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        target = db.execute(
            "SELECT src FROM edges WHERE kind='CALL' "
            "AND (src IN (SELECT node FROM objects) OR "
            "src IN (SELECT node FROM procedures)) ORDER BY src LIMIT 1"
        ).fetchone()
        assert target is not None, "No valid indexed CALL edges"
        edges = [dict(x) for x in db.execute(
            "SELECT dst AS node, kind, count, new_vs_original FROM edges "
            "WHERE src=? AND kind='CALL' ORDER BY kind,dst", (target["src"],)
        )]
    assert edges, "Graph probe lacks actual CALL evidence"
    return target["src"], edges


def payload(result):
    # MCP SDK 2.3 exposes the Python attribute is_error (wire alias isError).
    # Test the actual model contract; do not rely on JSON wire field names.
    if result.is_error:
        raise AssertionError("MCP returned isError=true: " + str(result.content)[:500])
    structured = getattr(result, "structured_content", None)
    if isinstance(structured, dict):
        return structured
    for block in result.content:
        if getattr(block, "type", "") == "text":
            try:
                obj = json.loads(block.text)
                if isinstance(obj, dict):
                    return obj
            except ValueError:
                continue
    raise AssertionError("MCP returned no structured content")


def mcp_child_environment(overrides: dict[str, str] | None = None) -> dict[str, str]:
    """Preserve verified image configuration in stdio subprocesses.

    MCP SDK defaults may intentionally sanitize inherited process variables;
    native catalog activation depends on an explicit immutable storage path.
    """
    result = dict(os.environ)
    if overrides:
        result.update(overrides)
    return result


async def run() -> None:
    candidate_id, indexed_name, catalog_sha = check_catalog()
    source_target, source_term = source_probe()
    graph_target, expected_edges = graph_probe()
    # MCP stdio defaults to a restricted environment; pass the immutable image\n    # catalog and knowledge settings explicitly to the child MCP process.\n    params = StdioServerParameters(\n        command="python", args=["-m", "nav_ai.mcp_server"], env=mcp_child_environment(),\n    )
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = {tool.name for tool in (await session.list_tools()).tools}
            source_result = payload(await session.call_tool(
                "read_nav_object_cal_source", {
                    "company": "datascrip", "target": source_target,
                    "start_line": 1, "max_chars": 2500,
                }))
            assert source_result.get("status") == "success", (
                "Original-source MCP reader could not read a source-indexed NAV object"
            )
            source = source_result.get("result") or {}
            assert source.get("source_sha256") and source.get("source"), (
                "MCP source reader did not return original NAV source with its digest"
            )
            lexical = payload(await session.call_tool(
                "retrieve_nav_source_body_evidence", {
                    "company": "datascrip", "query": source_term,
                    "max_objects": 2, "limit": 1,
                }))
            coverage = lexical.get("index_coverage", {})
            assert coverage.get("index_source_sha256_verified") is True, (
                "Original-source FTS was not validated against the source archive"
            )
            assert coverage.get("semantic_index_status") == "ready", (
                "Multilingual semantic SQLite was packaged but not used by retrieval"
            )
            assert coverage.get("semantic_candidates_returned", 0) > 0, (
                "Semantic SQLite was marked ready but produced no indexed candidates"
            )
            graph = payload(await session.call_tool(
                "find_nav_direct_callees", {
                    "company": "datascrip", "target": graph_target,
                }))
            assert graph.get("status") == "answered", "MCP CALL graph reader unavailable"
            actual_edges = (graph.get("result") or {}).get("evidence")
            assert actual_edges == expected_edges, (
                "MCP graph evidence differs from canonical SQLite CALL edges"
            )
            missing = sorted(set(REQUIRED_TOOLS) - tools)
            assert not missing, "Native MCP tools missing: " + ", ".join(missing)

            # A catalog search uses a real descriptor, never an example/business ID.
            tokens = [x for x in re.findall(r"\w+", indexed_name) if len(x)>2]
            assert tokens, "No usable indexed symbol token"
            found = payload(await session.call_tool(
                REQUIRED_TOOLS[0], {"query": tokens[0], "candidate_id": candidate_id, "limit": 5}))
            assert found.get("status") == "ok" and found.get("results"), (
                "Native search not usable: status="
                + str(found.get("status"))
                + ", results=" + str(len(found.get("results") or []))
                + ", outcome=" + str((found.get("tool_outcome") or {}).get("code"))
            )
            section_data = payload(await session.call_tool(
                REQUIRED_TOOLS[1], {"candidate_id": candidate_id}))
            assert section_data.get("status") == "ok" and section_data.get("sections"), "Native sections missing"
            chosen = next((x for x in section_data["sections"] if x.get("member_count", 0)>0), None)
            assert chosen, "Candidate has no records"
            records = payload(await session.call_tool(
                REQUIRED_TOOLS[2], {"candidate_id": candidate_id, "section": chosen["section"], "limit": 1}))
            assert records.get("status") == "ok" and records.get("records"), "Native records unreadable"
            first = records["records"][0]
            evidence = payload(await session.call_tool(REQUIRED_TOOLS[3], {
                "candidate_id": candidate_id, "section": chosen["section"],
                "ordinal": first["ordinal"], "max_chars": 16000,
                "expected_sha256": first["evidence_sha256"],
            }))
            assert evidence.get("status") == "ok", "Native evidence unavailable"
            assert evidence.get("evidence_sha256") == first["evidence_sha256"], "Evidence hash mismatch"
            assert evidence.get("source_sha") and evidence.get("analysis_fingerprint"), "Evidence provenance missing"
            assert evidence.get("payload_chunk") is not None, "No native evidence content"
    # Counterfactual: turn off just the private catalog configuration and show
    # that the real MCP native search cannot answer. This proves that native
    # evidence is consumed, not merely present somewhere in the Docker layer.
    missing_root = str(Path(os.environ["NAV_CANDIDATE_CATALOG_DIR"]) / ".absent-probe")
    disabled = StdioServerParameters(
        command="python", args=["-m", "nav_ai.mcp_server"],
        env=mcp_child_environment({"NAV_CANDIDATE_CATALOG_DIR": missing_root}),
    )
    async with stdio_client(disabled) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            absent = payload(await session.call_tool(
                "search_native_candidate_catalog",
                {"query": tokens[0], "candidate_id": candidate_id, "limit": 5},
            ))
            assert absent.get("status") == "unavailable", (
                "Native search unexpectedly bypassed missing candidate catalog"
            )
    print("PRIVATE_NATIVE_MCP_TOOLS_ACTUALLY_USED", json.dumps({
        "verified_tool_count": len(REQUIRED_TOOLS),
        "catalog_sha256": catalog_sha,
        "tested_source_evidence": True,
        "candidate_identity_from_index": True,
        "source_and_analysis_provenance": True,
        "original_nav_source_tool_used": True,
        "source_fts_and_semantic_index_tool_used": True,
        "native_catalog_negative_control_verified": True,
        "dependency_call_graph_sqlite_parity": True,
    }, sort_keys=True))


if __name__ == "__main__":
    asyncio.run(run())
