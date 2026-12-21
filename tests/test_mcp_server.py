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
    source_path = data_dir / "input" / "demo" / "AllObjects.txt"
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
                from nav_ai.mcp_server import HIDDEN_BPR_RETRIEVAL_TOOLS
                assert len(names) == 32
                assert names.isdisjoint(HIDDEN_BPR_RETRIEVAL_TOOLS)
                assert {
                    "search_symbols", "discover_business_process",
                    "analyze_business_process", "orchestrate_business_process",
                    "get_object_source", "get_procedure_source",
                    "find_callers", "find_callees", "explain_condition",
                    "search_candidate_knowledge", "get_native_candidate_evidence",
                }.issubset(names)
                # BPR retrieval remains tested by its own direct backend
                # contracts; do not expose its tools in client discovery.
                search = next(tool for tool in listed.tools if tool.name == "search_symbols")
                assert set(search.input_schema["required"]) == {"company", "query"}
                assert "company" in search.input_schema["properties"]
                result = await session.call_tool(
                    "search_symbols",
                    {"company": "demo", "query": "PostItemJnlLine", "data_dir": str(data_dir)},
                )
                assert not result.is_error
                payload = result.structured_content
                assert payload["contract_version"] == "1.1.0"
                assert payload["tool_name"] == "search_symbols"
                assert payload["result"]["intent"] == "symbol_search"
                assert payload["result"]["runtime_executed"] is False

                source_result = await session.call_tool(
                    "get_object_source",
                    {"company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir)},
                )
                assert not source_result.is_error
                source_payload = source_result.structured_content["result"]
                assert source_payload["object"]["name"] == "Sales-Post"
                assert "PROCEDURE PostItemJnlLine" in source_payload["source"]
                assert source_payload["source_sha256"]

                procedure_result = await session.call_tool(
                    "get_procedure_source",
                    {"company": "demo", "target": "Codeunit 80.PostItemJnlLine", "data_dir": str(data_dir)},
                )
                assert not procedure_result.is_error
                assert "MESSAGE('posting')" in procedure_result.structured_content["result"]["source"]

                audit_result = await session.call_tool(
                    "audit_object",
                    {"company": "demo", "target": "Codeunit 80", "data_dir": str(data_dir)},
                )
                assert not audit_result.is_error
                assert audit_result.structured_content["result"]["counts"]["procedures"] == 1

                # Stage 9: real stdio protocol round-trip for recursive tools.
                source_search = await session.call_tool(
                    "search_object_source",
                    {"company": "demo", "query": "Codeunit 80", "data_dir": str(data_dir)},
                )
                assert not source_search.is_error
                assert source_search.structured_content["result"]["matches"][0]["source_sha256"]
                trace_args = {"company": "demo", "target": "Codeunit 80.PostItemJnlLine",
                              "data_dir": str(data_dir), "max_depth": 1,
                              "max_nodes": 5, "include_source": True, "max_chars": 1000}
                first_trace = await session.call_tool("trace_process_recursive", trace_args)
                assert not first_trace.is_error
                assert first_trace.structured_content["result"]["runtime_executed"] is False
                second_trace = await session.call_tool("trace_process_recursive", trace_args)
                assert not second_trace.is_error
                assert second_trace.structured_content["result"]["recursive_checkpoint_reused"]
                assert second_trace.structured_content["result"]["recursive_traversal_zero_work"]
                trace_status = await session.call_tool("get_trace_status", {
                    "company": "demo", "target": "Codeunit 80.PostItemJnlLine",
                    "data_dir": str(data_dir)})
                assert not trace_status.is_error
                assert trace_status.structured_content["result"]["available"]

                # Master Stage 3: name resolution is identical over real stdio
                # for source reads, recursive checkpoints and source search.
                import sqlite3
                with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
                    db.execute(
                        "INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
                        "VALUES ('object','Sales-Post',80,'Codeunit',80,'Sales-Post','','AllObjects.txt',1,1)"
                    )
                named_source = await session.call_tool("get_object_source", {
                    "company": "demo", "target": "Sales Post", "data_dir": str(data_dir)})
                assert not named_source.is_error
                assert named_source.structured_content["result"] == source_payload
                named_status = await session.call_tool("get_trace_status", {
                    "company": "demo", "target": "Sales Post", "data_dir": str(data_dir)})
                assert not named_status.is_error
                assert named_status.structured_content["result"]["runtime_executed"] is False
                named_search = await session.call_tool("search_object_source", {
                    "company": "demo", "query": "Sales Post", "data_dir": str(data_dir)})
                assert not named_search.is_error
                assert named_search.structured_content["result"]["matches"][0]["source_sha256"]

                # Master Stage 1: real stdio transport must retain typed ambiguity
                # in the result envelope, while invalid canonical inputs fail closed.
                import sqlite3
                with sqlite3.connect(data_dir / "search" / "demo" / "search.db") as db:
                    db.execute(
                        "INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
                        "VALUES ('object','Sales-Post',80,'Codeunit',80,'Sales-Post','','AllObjects.txt',1,1)"
                    )
                    db.execute(
                        "INSERT INTO symbols(kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end) "
                        "VALUES ('object','Sales-Post',60020,'Page',60020,'Sales-Post','','AllObjects.txt',1,1)"
                    )
                ambiguous_result = await session.call_tool(
                    "get_object_details",
                    {"company": "demo", "target": "Sales Post", "data_dir": str(data_dir)},
                )
                assert not ambiguous_result.is_error
                assert ambiguous_result.structured_content["status"] == "error"
                assert ambiguous_result.structured_content["error"]["code"] == "AMBIGUOUS_NAV_TARGET"
                assert len(ambiguous_result.structured_content["error"]["candidates"]) == 2
                invalid_result = await session.call_tool(
                    "get_object_details",
                    {"company": "demo", "target": "not a real object", "data_dir": str(data_dir)},
                )
                assert invalid_result.is_error

                registry = await session.call_tool("list_specialized_agents", {})
                assert not registry.is_error
                registered = registry.structured_content["agents"]
                assert [item["agent_id"] for item in registered] == [
                    "code_intelligence", "debugging"
                ]

                specialist = await session.call_tool(
                    "run_code_intelligence",
                    {
                        "company": "demo",
                        "intent": "symbol_search",
                        "query": "PostItemJnlLine",
                        "data_dir": str(data_dir),
                    },
                )
                assert not specialist.is_error
                specialist_payload = specialist.structured_content
                assert specialist_payload["tool_name"] == "run_code_intelligence"
                assert specialist_payload["result"]["agent"]["agent_id"] == "code_intelligence"
                assert specialist_payload["result"]["runtime_executed"] is False

                debugging = await session.call_tool(
                    "investigate_nav_issue",
                    {
                        "company": "demo",
                        "issue": "Unexpected posting result",
                        "target": "Codeunit 80",
                        "data_dir": str(data_dir),
                    },
                )
                assert not debugging.is_error
                debugging_payload = debugging.structured_content
                assert debugging_payload["tool_name"] == "investigate_nav_issue"
                assert debugging_payload["result"]["agent"]["agent_id"] == "debugging"
                assert debugging_payload["result"]["agent"]["metadata"]["root_cause_confirmed"] is False

    asyncio.run(exercise())



def test_real_datascrip_stdio_orchestration_evidence_parity():
    """STDIO and HTTP expose the same real canonical, graph and source evidence contract."""
    import json
    repo_root = Path(__file__).resolve().parents[1]
    assert (repo_root / "data/depgraph/datascrip/depgraph_manifest.json").is_file()
    env = os.environ.copy()
    env["PYTHONPATH"] = str(repo_root / "src")
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "nav_ai.mcp_server"], env=env)

    async def exercise():
        async with (
            stdio_client(params) as (read_stream, write_stream),
            ClientSession(read_stream, write_stream) as session,
        ):
            await session.initialize()
            response = await session.call_tool("orchestrate_business_process", {
                "query": "jelaskan alur posting order di datascrip",
                "company": "datascrip", "inspect_source": True,
                "max_steps": 5, "max_source_reads": 1})
            assert not response.is_error, response
            result = getattr(response, "structuredContent", None)
            if not result:
                result = json.loads(response.content[0].text)
            assert next(iter(result)) == "answer_contract"
            contract = result["answer_contract"]
            assert contract["ready"] is result["answer_gate"]["ready"]
            assert contract["presentation"] == (
                "evidence_backed" if contract["ready"] else "partial_evidence_only")
            assert contract["mandatory_unmet"] == result["answer_gate"]["mandatory_unmet"]
            assert contract["trace_executed"] is result["trace_executed"]
            assert contract["runtime_verified"] is False
            assert contract["graph_correlation_diagnostics"] == result["graph_correlation_diagnostics"]
            assert contract["readiness_scope"] == "mandatory_source_presence_not_full_semantic_or_runtime_proof"
            assert contract["complete_process_coverage"] is False
            assert contract["claims_semantically_verified"] == 0
            assert contract["evidence_consumption"]["dependency_graph"]["status"]
            consumed = result["evidence_consumption"]
            assert consumed["canonical_catalog"]["artifact_ids"] == ["datascrip:bpr:sales_order"]
            assert consumed["rbp"]["sections"]
            assert consumed["dependency_graph"]["provenance"]["status"] == "verified"
            assert consumed["source_objects"]["citations"]
            assert result["trace_executed"] is False
            assert result["runtime_verified"] is False
            assert result["answer_ready"] is (result["answer_gate"]["ready"] is True)
            assert result["server_evidence_policy"] in (
                "mandatory_evidence_gate_passed", "incomplete_evidence_fail_closed")
    asyncio.run(exercise())
