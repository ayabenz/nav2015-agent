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
    repo_root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(repo_root / "src")
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "nav_ai.mcp_server"],
        env=env,
    )

    async def exercise():
        async with stdio_client(params) as (read_stream, write_stream):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                listed = await session.list_tools()
                names = {tool.name for tool in listed.tools}
                assert names == {
                    "search_symbols", "get_object_details", "get_procedure_details",
                    "find_callers", "find_callees", "analyze_impact", "get_table_usage",
                    "explain_condition", "trace_process",
                }
                search = next(tool for tool in listed.tools if tool.name == "search_symbols")
                assert set(search.input_schema["required"]) == {"company", "query"}
                assert "company" in search.input_schema["properties"]
                result = await session.call_tool(
                    "search_symbols",
                    {"company": "demo", "query": "PostItemJnlLine", "data_dir": str(data_dir)},
                )
                assert not result.is_error
                payload = result.structured_content
                assert payload["contract_version"] == "1.0.0"
                assert payload["tool_name"] == "search_symbols"
                assert payload["result"]["intent"] == "symbol_search"
                assert payload["result"]["runtime_executed"] is False

                invalid = await session.call_tool(
                    "search_symbols",
                    {"company": "demo", "query": "PostItemJnlLine", "unexpected": "value", "data_dir": str(data_dir)},
                )
                assert invalid.is_error

    asyncio.run(exercise())
