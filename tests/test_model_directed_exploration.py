"""Real MCP stdio chain: model-selected discovery, reverse entity, source read.

Synthetic object names are deliberately unrelated to the business query.
This checks tool composition, not runtime business-semantic correctness.
"""
from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path
from zipfile import ZipFile

import pytest

pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def test_model_can_follow_unfamiliar_entity_without_answer_or_object_map(tmp_path):
    path = tmp_path / "input/datascrip/datascrip.zip"
    path.parent.mkdir(parents=True)
    with ZipFile(path, "w") as archive:
        archive.writestr("table/Table71234.txt",
                         "OBJECT Table 71234 Custom Depot\n{\n  FIELDS\n}\n")
        archive.writestr("codeunit/Codeunit88123.txt",
                         "OBJECT Codeunit 88123 Abstract Business Handler\n{\n"
                         "  CODE\n  {\n    PROCEDURE HiddenGate()\n    VAR\n"
                         "      RecX@100 : Record 71234;\n    BEGIN\n"
                         "      RecX.SETRANGE(Code,Target);\n"
                         "      IF RecX.RequiresReview THEN\n"
                         "        ERROR('blocked');\n    END;\n  }\n}\n")
    root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(root / "src")
    env.pop("NAV_KB_GENERATION_DIR", None)
    env.pop("NAV_KB_GENERATION_RECEIPT", None)
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "nav_ai.mcp_server"], env=env
    )

    async def run():
        async with (stdio_client(params) as (reader, writer),
                    ClientSession(reader, writer) as session):
            await session.initialize()
            discovery = await session.call_tool("discover_nav_objects", {
                "query": "Custom Depot", "data_dir": str(tmp_path),
                "object_type": "Table", "limit": 5,
            })
            assert not discovery.is_error
            rows = discovery.structured_content["objects"]
            assert rows and rows[0]["object_name"] == "Custom Depot"
            assert rows[0]["object_id"] == 71234
            refs = await session.call_tool("discover_entity_relations", {
                "table": "Table71234", "company": "demo",
                "data_dir": str(tmp_path), "query": "unrelated semantic question",
                "limit": 20,
            })
            assert not refs.is_error
            related = refs.structured_content
            assert related["status"] == "success"
            assert any("Codeunit 88123" in c["identity"]
                       for c in related["candidates"])
            source = await session.call_tool("explore_nav_source", {
                "path": "codeunit/Codeunit88123.txt",
                "data_dir": str(tmp_path), "mode": "find",
                "query": "RequiresReview",
            })
            assert not source.is_error
            found = source.structured_content
            assert found["status"] == "success"
            assert any("RequiresReview" in x["text"] for x in found["results"])
            graph = await session.call_tool("navigate_nav_dependencies", {
                "path": "codeunit/Codeunit88123.txt",
                "data_dir": str(tmp_path), "max_depth": 1,
            })
            assert not graph.is_error
            links = graph.structured_content
            assert links["runtime_verified"] is False
            assert any(edge.get("target_object") == "Table71234"
                       for edge in links["edges"])
    asyncio.run(run())
