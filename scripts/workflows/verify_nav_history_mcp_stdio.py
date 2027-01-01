"""Authenticated-local stdio integration over exact private NAV history evidence.

No original NAV source, credentials or object identifiers are printed.
Validates all temporal tools against a real SHA-attested historical snapshot.
"""
from __future__ import annotations

import asyncio
import os
import sqlite3
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

def unwrap(response):
    if response.is_error:
        raise AssertionError("Historical MCP tool reported isError")
    item = response.structured_content
    if not isinstance(item, dict):
        raise AssertionError("Historical MCP structured JSON missing")
    # Existing generic MCP envelope may wrap the source-backed tool result.
    if item.get("contract_version") and isinstance(item.get("result"), dict):
        return item["result"]
    return item

async def verify(database: Path):
    if not database.is_file():
        raise ValueError("Private history SQLite is not available")
    with sqlite3.connect(f"file:{database.resolve()}?mode=ro", uri=True) as db:
        latest = db.execute("SELECT commit_sha FROM snapshots ORDER BY rowid DESC LIMIT 1").fetchone()
        if latest is None:
            raise ValueError("No historical snapshots")
        source = db.execute(
            "SELECT object_key,source_sha256 FROM snapshot_objects WHERE commit_sha=? ORDER BY object_key LIMIT 1",
            (latest[0],)
        ).fetchone()
        if source is None:
            raise ValueError("No attested historical source")
    env = os.environ.copy()
    env["NAV_HISTORY_DATABASE"] = str(database.resolve())
    env["PYTHONPATH"] = os.pathsep.join([str(Path.cwd() / "src"), env.get("PYTHONPATH", "")])
    params = StdioServerParameters(command=sys.executable, args=["-m", "nav_ai.mcp_server"], env=env)
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            names = {t.name for t in (await session.list_tools()).tools}
            required = {
                "get_nav_source_history_status", "search_nav_source_history",
                "read_nav_historical_object_source", "get_nav_source_change_report",
                "compare_nav_historical_object_versions",
            }
            assert required.issubset(names), "Missing historical MCP tools"
            state = unwrap(await session.call_tool("get_nav_source_history_status", {}))
            assert state["status"] == "success"
            assert state["last_indexed_commit"] == latest[0]
            change = unwrap(await session.call_tool(
                "get_nav_source_change_report", {"commit_sha": latest[0], "limit": 1}))
            assert change["status"] == "success" and change["commit_sha"] == latest[0]
            found = unwrap(await session.call_tool(
                "search_nav_source_history", {"object_key": source[0], "limit": 1}))
            assert found["status"] == "success"
            assert found["results"] and found["results"][0]["object_key"] == source[0]
            original = unwrap(await session.call_tool(
                "read_nav_historical_object_source",
                {"commit_sha": latest[0], "object_key": source[0], "max_chars": 4000}))
            assert original["status"] == "success"
            assert original["result"]["source_sha256"] == source[1]
            assert original["result"]["evidence_status"] == "verified_source_bytes"
            # A single verified baseline is enough to validate real source
            # comparability; it does NOT establish a second historical version.
            compared = unwrap(await session.call_tool(
                "compare_nav_historical_object_versions", {
                    "before_commit": latest[0], "after_commit": latest[0],
                    "object_key": source[0],
                }))
            assert compared["status"] == "success"
            assert compared["change_kind"] == "unchanged"
            assert compared["before"]["source_sha256"] == source[1]
            assert compared["after"]["source_sha256"] == source[1]
            assert compared["runtime_verified"] is False
    print("NAV_HISTORY_REAL_MCP_STDIO_E2E_VERIFIED", len(required), "tools")

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: verify_nav_history_mcp_stdio.py <private-history.sqlite>")
    asyncio.run(verify(Path(sys.argv[1])))

if __name__ == "__main__":
    main()
