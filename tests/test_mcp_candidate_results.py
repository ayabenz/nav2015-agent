from __future__ import annotations

import asyncio
import json
import os
import sys
from pathlib import Path

import pytest

pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


def test_mcp_candidate_result_tools_read_persisted_artifacts(tmp_path):
    results_dir = tmp_path / "business_process"
    reports_dir = results_dir / "candidates"
    reports_dir.mkdir(parents=True)
    (reports_dir / "Codeunit_80.md").write_text(
        "# Codeunit 80 Candidate Result\n\nSource-backed report.",
        encoding="utf-8",
    )
    manifest = {
        "schema_version": 1,
        "global_analysis_fingerprint": "global-fixture",
        "analysis_fingerprint": "analysis-fixture",
        "source_sha": "source-fixture",
        "total_candidate_count": 1,
        "completed_candidate_count": 1,
        "remaining_candidate_count": 0,
        "candidates": {
            "Codeunit 80": {
                "candidate_id": "Codeunit 80",
                "candidate_index": 1,
                "status": "completed",
                "trace_status": "generated",
                "procedure_count": 7,
                "truncated": False,
                "candidate_type": "Codeunit",
                "candidate_name": "Sales-Post",
                "origin": "CUSTOM",
                "domain": "sales",
                "analysis_kind": "call_graph",
                "evidence_class": "source_dependency_evidence",
                "global_analysis_fingerprint": "global-fixture",
                "analysis_fingerprint": "analysis-fixture",
                "completed_run_id": "run-fixture",
                "source_sha": "source-fixture",
                "report": "candidates/Codeunit_80.md",
            }
        },
    }
    (results_dir / "candidate_manifest.json").write_text(
        json.dumps(manifest), encoding="utf-8"
    )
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
                listed = await session.call_tool(
                    "list_candidate_results", {
                        "results_dir": str(results_dir), "limit": 10,
                        "analysis_kind": "call_graph", "domain": "sales",
                    }
                )
                assert not listed.is_error
                assert listed.structured_content["result"]["candidate_count_in_manifest"] == 1
                assert listed.structured_content["result"]["global_analysis_fingerprint"] == "global-fixture"
                assert listed.structured_content["result"]["candidates"][0]["evidence_class"] == "source_dependency_evidence"

                detail = await session.call_tool(
                    "get_candidate_result",
                    {"candidate_id": "Codeunit 80", "results_dir": str(results_dir)},
                )
                assert not detail.is_error
                result = detail.structured_content["result"]
                assert result["report_status"] == "available"
                assert result["procedure_count"] == 7
                assert result["analysis_kind"] == "call_graph"
                assert result["candidate_type"] == "Codeunit"
                assert "# Codeunit 80 Candidate Result" in result["report_markdown"]

    asyncio.run(exercise())
