"""Real MCP stdio P1/P2: optional source CFG contradiction and VAR witnesses."""
from __future__ import annotations

import asyncio
import os
from pathlib import Path
import sys

import pytest

pytest.importorskip("mcp")
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from .test_agent import _indexes


def test_optional_original_source_guard_and_var_proof_remains_static(tmp_path):
    data = _indexes(tmp_path)
    raw = """OBJECT Codeunit 77001 Independent
{
  CODE
  {
    VAR
      Helper@100 : Codeunit 77002;
    PROCEDURE Process@1(VAR Quantity@10 : Decimal);
    BEGIN
      IF Quantity > 10 THEN BEGIN
        IF Quantity < 5 THEN
          Helper.Check(Quantity);
      END;
      Quantity := Quantity + 1;
    END;
  }
}"""
    (data / "input" / "demo" / "AllObjects.txt").write_text(raw)
    root = Path(__file__).resolve().parents[1]
    env = {**os.environ, "PYTHONPATH": str(root / "src")}
    params = StdioServerParameters(
        command=sys.executable, args=["-m", "nav_ai.mcp_server"], env=env)

    async def run():
        async with (
            stdio_client(params) as (read, write),
            ClientSession(read, write) as session,
        ):
            await session.initialize()
            args = {"company": "demo", "data_dir": str(data),
                    "target": "Codeunit77001.Process"}
            # Verify default behavior remains unchanged.
            original = await session.call_tool(
                "analyze_nav_procedure_conditions", args)
            assert not original.is_error
            assert "original_source_claim_review" not in (
                original.structured_content.get("result") or {})
            updated = await session.call_tool(
                "analyze_nav_procedure_conditions", {
                    **args, "source_claims": [
                        {"source_role": "callee", "claim_kind": "guarded_call",
                         "condition": "Quantity > 10",
                         "expression": "Helper.Check(Quantity)"},
                        {"source_role": "callee", "claim_kind": "var_assignment",
                         "expression": "Quantity:=Quantity+1"},
                    ]})
            assert not updated.is_error
            receipt = updated.structured_content["result"][
                "original_source_claim_review"]
            assert receipt["total_claims"] == 2
            assert receipt["claims"][0]["source_attested"] is True
            assert receipt["claims"][0]["status"] == "ContradictedSourcePath"
            assert receipt["claims"][0]["guard_path_status"] == "Contradicted"
            assert receipt["claims"][1]["by_reference_mutation_possible"] is True
            assert receipt["claims"][1]["reaching_definition_verified"] is False
            assert receipt["runtime_verified"] is False
            assert receipt["business_semantic_correctness_verified"] is False

    asyncio.run(run())
