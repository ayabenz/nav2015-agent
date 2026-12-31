"""P10: actual MCP stdio tool exposes opt-in original-source lineage evidence."""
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


def test_mcp_condition_tool_exposes_opt_in_lineage_without_forcing_all_queries(tmp_path):
    data_dir = _indexes(tmp_path)
    source = """OBJECT Codeunit 80 Synthetic
{
  CODE
  {
    PROCEDURE PostItemJnlLine@1(Input@1000 : Decimal);
    VAR
      Qty@1001 : Decimal;
    BEGIN
      Qty := Input;
      IF Qty = 0 THEN
        ERROR('Invalid');
    END;
  }
}
"""
    (data_dir / "input" / "demo" / "AllObjects.txt").write_text(source)
    repo_root = Path(__file__).resolve().parents[1]
    env = {**os.environ, "PYTHONPATH": str(repo_root / "src")}
    params = StdioServerParameters(command=sys.executable,
                                   args=["-m", "nav_ai.mcp_server"], env=env)

    async def exercise():
        async with (
            stdio_client(params) as (rd, wr),
            ClientSession(rd, wr) as session,
        ):
            await session.initialize()
            tools = await session.list_tools()
            condition = next(t for t in tools.tools
                             if t.name == "analyze_nav_procedure_conditions")
            schema = condition.input_schema["properties"]
            assert "include_source_lineage" in schema
            assert "focus_symbol" in schema
            assert "caller_target" in schema
            args = {"company": "demo", "target": "Codeunit80.PostItemJnlLine",
                    "data_dir": str(data_dir)}
            normal = await session.call_tool("analyze_nav_procedure_conditions", args)
            assert not normal.is_error
            if normal.structured_content.get("status") != "error":
                assert "source_lineage_explanation" not in normal.structured_content["result"]
            detailed = await session.call_tool(
                "analyze_nav_procedure_conditions",
                {**args, "include_source_lineage": True, "focus_symbol": "Qty"})
            assert not detailed.is_error
            assert detailed.structured_content.get("status") != "error"
            explanation = detailed.structured_content["result"]["source_lineage_explanation"]
            assert explanation["target"] == "Codeunit 80.PostItemJnlLine"
            assert explanation["variable_origin_candidates"]
            assert explanation["runtime_verified"] is False
            assert explanation["business_answer_verified"] is False
            # Optional model-neutral claim review must independently re-read
            # original C/AL source and preserve the existing fast tool.
            checked = await session.call_tool(
                "analyze_nav_procedure_conditions",
                {**args, "source_claims": [
                    {"claim_kind": "assignment", "source_role": "callee",
                     "expression": "Qty:=Input"},
                    {"claim_kind": "if_condition", "source_role": "callee",
                     "expression": "Qty=0"},
                    {"claim_kind": "assignment", "source_role": "callee",
                     "expression": "Qty:=Qty+999"},
                ]})
            assert not checked.is_error
            review = checked.structured_content["result"][
                "original_source_claim_review"]
            assert review["total_claims"] == 3
            assert review["verified_original_statements"] == 2
            assert review["claims"][0]["status"] == "VerifiedSourceStatement"
            assert review["claims"][1]["source_attested"] is True
            assert review["claims"][2]["status"] == "Unknown"
            assert review["causal_path_feasibility_verified"] is False
            assert review["business_semantic_correctness_verified"] is False
            assert review["runtime_verified"] is False

    asyncio.run(exercise())
