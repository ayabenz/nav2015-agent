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
                assert names == {
                    "search_symbols", "discover_business_process", "analyze_business_process", "get_object_details", "get_procedure_details",
                    "get_object_source", "get_procedure_source", "audit_object", "inspect_wms_locations",
                    "find_callers", "find_callees", "analyze_impact", "get_table_usage",
                    "explain_condition", "trace_process", "trace_process_recursive", "search_object_source", "get_trace_status", "list_candidate_results", "get_candidate_result",
                    "run_code_intelligence", "investigate_nav_issue", "list_specialized_agents",
                    "get_datascrip_context", "get_business_process_reconstruction",
                    "list_reconstruction_artifacts", "get_reconstruction_artifact", "get_analysis_coverage",
                    "search_business_knowledge", "search_reconstruction_sections",
                    "retrieve_business_evidence", "orchestrate_business_process",
                    "search_candidate_knowledge", "list_candidate_knowledge_sections",
                    "list_candidate_knowledge_records", "get_candidate_knowledge_evidence",
                    "search_native_candidate_catalog", "list_native_candidate_sections",
                    "list_native_candidate_records", "get_native_candidate_evidence",
                    "get_investigation_contract", "investigate_nav_question", "generate_business_answer", "retrieve_universal_evidence", "explore_nav_source", "inspect_nav_question", "discover_nav_objects", "navigate_nav_dependencies", "discover_entity_relations", "search_nav_source_text",
                }
                natural_query = await session.call_tool(
                    "search_business_knowledge",
                    {"query": "jelaskan alur posting order di datascrip"})
                assert not natural_query.is_error
                assert natural_query.structured_content["status"] == "success"
                assert natural_query.structured_content["results"][0]["artifact_id"] == "datascrip:bpr:sales_order"
                assert natural_query.structured_content["trace_required"] is False
                coverage_tool = next(tool for tool in listed.tools if tool.name == "get_analysis_coverage")
                assert coverage_tool.input_schema["properties"]["max_citations"]
                invalid_coverage = await session.call_tool(
                    "get_analysis_coverage", {"process": "not_a_process"})
                assert not invalid_coverage.is_error
                assert invalid_coverage.structured_content["status"] == "invalid_process"
                limited_coverage = await session.call_tool(
                    "get_analysis_coverage", {"max_citations": 0})
                assert not limited_coverage.is_error
                assert limited_coverage.structured_content["status"] == "invalid_limit"
                reconstruction = await session.call_tool(
                    "get_business_process_reconstruction",
                    {"process": "sales_order", "max_chars": 1200},
                )
                assert not reconstruction.is_error
                artifact = reconstruction.structured_content
                assert artifact["status"] == "success", artifact
                # Explicit legacy BPR read must verify payload/provenance,
                # not a stale report title or particular historical filename.
                assert artifact["content"].lstrip().startswith("#")
                assert "sales" in artifact["content"].splitlines()[0].lower()
                assert artifact["evidence_class"] in (
                    "canonical_source_evidence", "generated_source_reconstruction",
                    "static_source_reconstruction")
                assert artifact.get("uri", "sales_order.md").endswith(".md")
                assert artifact["runtime_verified"] is False
                assert artifact["truncated"] is True
                assert artifact["artifact_sha256"]
                missing = await session.call_tool(
                    "get_business_process_reconstruction",
                    {"process": "sales_order", "results_dir": str(tmp_path / "missing")},
                )
                assert not missing.is_error
                assert missing.structured_content["status"] == "artifact_unavailable"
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
