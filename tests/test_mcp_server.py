from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

import pytest

pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from .test_agent import _indexes


def test_mcp_stdio_discovers_and_invokes_nav_tools(tmp_path):
    data_dir = _indexes(tmp_path)
    source = """OBJECT Codeunit 80 Sales-Post
{
  OBJECT-PROPERTIES
  {
  }
  CODE
  {
    PROCEDURE PostItemJnlLine()
    BEGIN
      MESSAGE('posting');
    END;
  }
}
"""
    source_path = data_dir / "input" / "demo" / "NavFixtureObjects.txt"
    source_path.write_text(source, encoding="utf-8")
    repo_root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(repo_root / "src")
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "nav_ai.mcp_server"],
        env=env,
    )

    async def exercise():
        async with (
            stdio_client(params) as (read_stream, write_stream),
            ClientSession(read_stream, write_stream) as session,
        ):
                await session.initialize()
                listed = await session.list_tools()
                names = {tool.name for tool in listed.tools}
                # Read-only BPR helpers remain in backend code, but their
                # public model-facing tools/list registration is disabled.
                from nav_ai.mcp_server import HIDDEN_BPR_DEPENDENT_TOOLS, HIDDEN_MODEL_INTERNAL_TOOLS
                assert len(names) == 33
                assert {"get_nav_source_history_status", "search_nav_source_history",
                        "read_nav_historical_object_source",
                        "get_nav_source_change_report", "compare_nav_historical_object_versions",
                        "trace_nav_historical_call_impact", "get_nav_source_diff", "get_nav_change_log"}.issubset(names)
                assert names.isdisjoint(HIDDEN_BPR_DEPENDENT_TOOLS | HIDDEN_MODEL_INTERNAL_TOOLS)
                assert {
                    "search_nav_source_symbols", "discover_nav_entrypoint_candidates",
                    "analyze_nav_entrypoint_call_graph",
                    "read_nav_object_cal_source", "read_nav_procedure_cal_source",
                    "find_nav_direct_callers", "find_nav_direct_callees", "analyze_nav_procedure_conditions",
                    "read_native_candidate_evidence_by_ordinal",
                }.issubset(names)
                # BPR retrieval remains tested by its own direct backend
                # contracts; do not expose its tools in client discovery.
                search = next(tool for tool in listed.tools if tool.name == "search_nav_source_symbols")
                assert set(search.input_schema["required"]) == {"company", "query"}
                assert "company" in search.input_schema["properties"]
                result = await session.call_tool(
                    "search_nav_source_symbols",
                    {"company": "demo", "query": "PostItemJnlLine", "data_dir": str(data_dir)},
                )
                assert not result.is_error
                payload = result.structured_content
                assert payload.get("contract_version") == "1.1.0", {"keys": list(payload), "payload": repr(payload)[:1600]}
                assert payload["tool_name"] == "search_nav_source_symbols"
                assert payload["result"]["intent"] == "symbol_search"
                assert payload["result"]["runtime_executed"] is False
                assert payload["evidence_metadata"]["scope"] == "single_tool_result"
                assert payload["evidence_metadata"]["answer_semantically_verified"] is False
                assert payload["evidence_metadata"]["stop_decision"] == "model_owned"

                # A small first page must remain source-backed, with a stable
                # continuation cursor for the model to request more evidence.
                assert payload["result"]["pagination"]["evidence"]["offset"] == 0
                first_page = await session.call_tool(
                    "search_nav_source_symbols",
                    {"company": "demo", "query": "PostItemJnlLine",
                     "data_dir": str(data_dir), "limit": 1, "offset": 0},
                )
                assert not first_page.is_error
                assert len(first_page.structured_content["result"]["evidence"]) <= 1
                assert first_page.structured_content["result"]["pagination"]["evidence"]["returned"] <= 1
                structure_page = await session.call_tool(
                    "inspect_nav_object_structure",
                    {"company": "demo", "target": "Codeunit 80",
                     "data_dir": str(data_dir), "limit": 1},
                )
                assert not structure_page.is_error
                assert structure_page.structured_content["result"]["counts"]["procedures"] == 1
                assert structure_page.structured_content["result"]["pagination"]["procedures"]["total"] == 1

                source_result = await session.call_tool(
                    "read_nav_object_cal_source",
                    {"company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir)},
                )
                assert not source_result.is_error
                source_payload = source_result.structured_content["result"]
                assert source_payload["object"]["name"] == "Sales-Post"
                assert "PROCEDURE PostItemJnlLine" in source_payload["source"]
                assert source_payload["source_sha256"]
                source_metadata = source_result.structured_content["evidence_metadata"]
                assert source_metadata["evidence_kind"] == "original_source"
                assert source_metadata["source_reference_present"] is True
                assert source_metadata["source_line_independently_attested"] is False
                assert source_metadata["coverage_complete_for_user_question"] == "not_assessed"

                # Invalid original-source targets are reported as actionable
                # tool results rather than opaque MCP transport exceptions.
                invalid_semantic = await session.call_tool(
                    "analyze_nav_semantic_claims", {
                        "company": "demo", "target": "Codeunit 80.@NonexistentTrigger",
                        "data_dir": str(data_dir),
                    })
                assert not invalid_semantic.is_error
                assert invalid_semantic.structured_content["status"] == "error"
                assert invalid_semantic.structured_content["error"]["code"] == "NAV_SOURCE_UNAVAILABLE"
                sufficiency = next(tool for tool in listed.tools
                                   if tool.name == "assess_nav_evidence_sufficiency")
                assert {"company", "requirements", "observations"}.issubset(
                    sufficiency.input_schema["required"])
                source_line = next(
                    int(line.split(":", 1)[0]) for line in source_payload["source"].splitlines()
                    if "MESSAGE('posting');" in line)
                coverage = await session.call_tool("assess_nav_evidence_sufficiency", {
                    "company": "demo", "data_dir": str(data_dir),
                    "requirements": [{"id": "posted_line", "evidence_kind": "source_statement"}],
                    "observations": [{
                        "requirement_id": "posted_line", "target": "Codeunit80",
                        "line": source_line, "source_sha256": source_payload["source_sha256"],
                        "statement": "MESSAGE('posting');",
                    }],
                })
                assert not coverage.is_error
                checked = coverage.structured_content
                assert checked["source_reference_coverage"] == 1
                assert checked["independent_semantic_answer_verified"] is False
                assert checked["stop_decision"] == "model_owned"

                procedure_result = await session.call_tool(
                    "read_nav_procedure_cal_source",
                    {"company": "demo", "target": "Codeunit 80.PostItemJnlLine", "data_dir": str(data_dir)},
                )
                assert not procedure_result.is_error
                assert "MESSAGE('posting')" in procedure_result.structured_content["result"]["source"]

                audit_result = await session.call_tool(
                    "inspect_nav_object_structure",
                    {"company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir)},
                )
                assert not audit_result.is_error
                assert audit_result.structured_content["result"]["counts"]["procedures"] == 1

                # Stage 9: real stdio protocol round-trip for recursive tools.
                source_search = await session.call_tool(
                    "search_nav_object_source_previews",
                    {"company": "demo", "query": "Codeunit 80", "data_dir": str(data_dir)},
                )
                assert not source_search.is_error
                assert source_search.structured_content["result"]["matches"][0]["source_sha256"]
                trace_args = {"company": "demo", "target": "Codeunit 80.PostItemJnlLine",
                              "data_dir": str(data_dir), "max_depth": 1,
                              "max_nodes": 5, "include_source": True, "max_chars": 1000}
                first_trace = await session.call_tool("trace_nav_recursive_call_graph", trace_args)
                assert not first_trace.is_error
                assert first_trace.structured_content["result"]["runtime_executed"] is False
                second_trace = await session.call_tool("trace_nav_recursive_call_graph", trace_args)
                assert not second_trace.is_error
                assert second_trace.structured_content["result"]["recursive_checkpoint_reused"]
                assert second_trace.structured_content["result"]["recursive_traversal_zero_work"]
                # Master Stage 3: name resolution is identical over real stdio
                # for source reads, recursive checkpoints and source search.
                import sqlite3
                with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
                    db.execute(
                        "INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
                        "VALUES ('object','Sales-Post',80,'Codeunit',80,'Sales-Post','','NavFixtureObjects.txt',1,1)"
                    )
                named_source = await session.call_tool("read_nav_object_cal_source", {
                    "company": "demo", "target": "Sales Post", "data_dir": str(data_dir)})
                assert not named_source.is_error
                assert named_source.structured_content["result"] == source_payload
                named_search = await session.call_tool("search_nav_object_source_previews", {
                    "company": "demo", "query": "Sales Post", "data_dir": str(data_dir)})
                assert not named_search.is_error
                assert named_search.structured_content["result"]["matches"][0]["source_sha256"]

                # Master Stage 1: real stdio transport must retain typed ambiguity
                # in the result envelope, while invalid canonical inputs fail closed.
                import sqlite3
                with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
                    db.execute(
                        "INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
                        "VALUES ('object','Sales-Post',80,'Codeunit',80,'Sales-Post','','NavFixtureObjects.txt',1,1)"
                    )
                    db.execute(
                        "INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
                        "VALUES ('object','Sales-Post',60020,'Page',60020,'Sales-Post','','NavFixtureObjects.txt',1,1)"
                    )
                ambiguous_result = await session.call_tool(
                    "lookup_nav_object_metadata",
                    {"company": "demo", "target": "Sales Post", "data_dir": str(data_dir)},
                )
                assert not ambiguous_result.is_error
                assert ambiguous_result.structured_content["status"] == "error"
                assert ambiguous_result.structured_content["error"]["code"] == "AMBIGUOUS_NAV_TARGET"
                assert len(ambiguous_result.structured_content["error"]["candidates"]) == 2
                invalid_result = await session.call_tool(
                    "lookup_nav_object_metadata",
                    {"company": "demo", "target": "not a real object", "data_dir": str(data_dir)},
                )
                assert invalid_result.is_error

                # AI-facing MCP excludes internal agent delegation and
                # unavailable monolithic knowledge-index tools. Their backend
                # implementations retain separate direct-unit contracts.
                assert "delegate_nav_source_analysis" not in names
                assert "search_indexed_candidate_evidence" not in names

    asyncio.run(exercise())



def test_real_datascrip_hidden_orchestration_backend_retains_evidence_contract():
    """Hidden MCP endpoint must not remove original backend source analysis."""
    repo_root = Path(__file__).resolve().parents[1]
    assert (repo_root / "data/depgraph/datascrip/depgraph_manifest.json").is_file()
    from nav_ai.business_process_orchestrator import orchestrate_business_process
    result = orchestrate_business_process(
        query="jelaskan alur posting order di datascrip",
        company="datascrip", inspect_source=True,
        max_steps=5, max_source_reads=1)
    contract = result["answer_contract"]
    assert contract["schema_version"] == "aq-proof-v1"
    assert contract["answer_semantically_verified"] is False
    assert contract.get("answer") is None
    assert result["trace_executed"] is False
    assert result["runtime_verified"] is False
    assert result["evidence_consumption"]["dependency_graph"]["provenance"]["status"] == "verified"
    assert result["evidence_consumption"]["source_objects"]["citations"]
    # The legacy MCP client-facing adapter is hidden. This tests only
    # preserved backend source/BPR evidence, not an advertised tool.
