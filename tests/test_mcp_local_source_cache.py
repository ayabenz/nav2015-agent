from __future__ import annotations

import asyncio
import hashlib
import json
import os
import sys
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


OBJECT_TEXT = """OBJECT Codeunit 90 Cache Test
  OBJECT-PROPERTIES
    Date=01/01/26;
  CODE
    PROCEDURE CheckCache()
    BEGIN
    END;
}
"""


def _prepare_local_source_cache(data_dir: Path) -> Path:
    company_dir = data_dir / "input" / "datascrip"
    company_dir.mkdir(parents=True)

    # Keep a valid but empty archive: a successful lookup must come from
    # source-cache, not from the raw ZIP fallback scanner.
    source_archive = company_dir / "datascrip.zip"
    with zipfile.ZipFile(source_archive, "w"):
        pass
    source_sha = hashlib.sha256(source_archive.read_bytes()).hexdigest()

    cache_dir = company_dir / "source-cache"
    relative = Path("objects/Codeunit/90/AllObjects.txt")
    object_path = cache_dir / relative
    object_path.parent.mkdir(parents=True)
    payload = OBJECT_TEXT.encode("utf-8")
    object_path.write_bytes(payload)

    manifest = {
        "schema_version": 2,
        "cache_kind": "nav-source-object-snapshot",
        "source_sha256": source_sha,
        "object_count": 1,
        "complete": True,
        "objects": [
            {
                "type": "Codeunit",
                "id": 90,
                "name": "Cache Test",
                "path": relative.as_posix(),
                "source_member": "AllObjects.txt",
                "source_line": 120,
                "source_line_count": 500,
                "source_encoding": "utf-8",
                "size_bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(),
            }
        ],
    }
    (cache_dir / "manifest.json").write_text(
        json.dumps(manifest), encoding="utf-8"
    )
    return cache_dir


def test_mcp_stdio_reads_object_source_from_local_manifest_cache(tmp_path: Path):
    data_dir = tmp_path / "data"
    cache_dir = _prepare_local_source_cache(data_dir)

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

                result = await session.call_tool(
                    "get_object_source",
                    {
                        "company": "datascrip",
                        "target": "Codeunit 90",
                        "data_dir": str(data_dir),
                    },
                )
                assert not result.is_error
                payload = result.structured_content["result"]
                assert payload["object"]["id"] == 90
                assert payload["object"]["name"] == "Cache Test"
                assert "PROCEDURE CheckCache()" in payload["source"]
                assert payload["source_file"].endswith(
                    "source-cache/objects/Codeunit/90/AllObjects.txt"
                )
                assert payload["object_line_start"] == 120
                assert payload["source_line_count"] == 500

    assert (cache_dir / "manifest.json").is_file()
    asyncio.run(exercise())
