"""Check actual MCP stdio tools/list and historical comparison on isolated ZIP snapshots."""
from __future__ import annotations

import asyncio
import io
import os
import sqlite3
import sys
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from src.nav_history.zip_history import init_db, ingest_snapshot

def _zip(source: str) -> bytes:
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as archive:
        archive.writestr("synthetic.txt", source)
    return stream.getvalue()

@pytest.mark.asyncio
async def test_historical_comparison_is_available_to_real_mcp_client(tmp_path):
    db_path = tmp_path / "historical.sqlite"
    source_a = ("OBJECT Codeunit 731 Demo\n{\nCODE\n{\n"
                " PROCEDURE Process();\n BEGIN\n MESSAGE('old');\n END;\n}\n}\n")
    source_b = source_a.replace("MESSAGE('old')", "ERROR('new')")
    with sqlite3.connect(db_path) as database:
        init_db(database)
        ingest_snapshot(database, "1" * 40, None, "blob-1", _zip(source_a),
                        "2026-01-01", "test", "baseline")
        ingest_snapshot(database, "2" * 40, "1" * 40, "blob-2", _zip(source_b),
                        "2026-02-01", "test", "delta")
    root = Path(__file__).resolve().parents[1]
    env = {**os.environ, "NAV_HISTORY_DATABASE": str(db_path),
           "PYTHONPATH": str(root / "src")}
    parameters = StdioServerParameters(
        command=sys.executable, args=["-m", "nav_ai.mcp_server"], env=env,
    )
    async with stdio_client(parameters) as (incoming, outgoing):
        async with ClientSession(incoming, outgoing) as session:
            await session.initialize()
            listed = await session.list_tools()
            assert "compare_nav_historical_object_versions" in {t.name for t in listed.tools}
            assert {"get_nav_source_diff", "get_nav_change_log"}.issubset({t.name for t in listed.tools})
            result = await session.call_tool("compare_nav_historical_object_versions", {
                "before_commit": "1" * 40,
                "after_commit": "2" * 40,
                "object_key": "Codeunit731",
            })
            assert not result.is_error
            payload = result.structured_content
            assert payload["status"] == "success", payload
            assert payload["change_kind"] == "modified"
            assert payload["procedure_changes"]["code_token_modified"] == ["procedure:process"]
            assert payload["runtime_verified"] is False
            patch = await session.call_tool("get_nav_source_diff", {
                "before_commit": "1" * 40, "after_commit": "2" * 40,
                "object_key": "Codeunit731", "procedure": "Process",
            })
            assert not patch.is_error
            assert patch.structured_content["status"] == "success"
            assert "- MESSAGE('old')" in patch.structured_content["unified_diff"]
            assert "+ ERROR('new')" in patch.structured_content["unified_diff"]
            assert patch.structured_content["before"]["source_sha256"]
            assert patch.structured_content["after"]["source_sha256"]
            history = await session.call_tool("get_nav_change_log", {
                "object_key": "Codeunit731", "limit": 2,
                "include_diff": True,
            })
            assert not history.is_error
            assert history.structured_content["status"] == "success"
            assert len(history.structured_content["entries"]) == 1
            assert history.structured_content["entries"][0]["diff"]["source_verified"] is True

            bad = await session.call_tool("compare_nav_historical_object_versions", {
                "before_commit": "3" * 40,
                "after_commit": "2" * 40,
                "object_key": "Codeunit731",
            })
            assert not bad.is_error
            assert bad.structured_content["error"]["code"] == "NAV_HISTORY_SNAPSHOT_NOT_FOUND"
            impact = await session.call_tool("trace_nav_historical_call_impact", {
                "before_commit": "1" * 40,
                "after_commit": "2" * 40,
                "object_key": "Codeunit731", "procedure_name": "Process",
            })
            assert not impact.is_error
            assert impact.structured_content["status"] == "success"
            assert impact.structured_content["runtime_executed"] is False
            assert impact.structured_content["deployment_verified"] is False
