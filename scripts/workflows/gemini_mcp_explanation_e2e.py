#!/usr/bin/env python3
"""Gemini + actual MCP stdio: source-backed explanatory investigation smoke.

Uses freshly created synthetic C/AL source, not Datascrip or a mocked MCP.
This is a DEVELOPMENT smoke; lexical checks are diagnostic, NOT independent
semantic gold grading and NOT untouched holdout acceptance.
"""
from __future__ import annotations

import asyncio
import json
import os
from pathlib import Path
import sys
import tempfile

from gemini_mcp_synthetic_smoke import generate

SOURCE = """OBJECT Codeunit 72101 Synthetic Origin
{
  CODE
  {
    VAR
      Worker@1000 : Codeunit 72102;
    PROCEDURE Submit@1(Input@1001 : Decimal);
    VAR
      Amount@1002 : Decimal;
    BEGIN
      Amount := Input;
      IF Amount > 0 THEN BEGIN
        Worker.CheckAmount(Amount);
      END;
    END;
  }
}"""
CALLEE = """OBJECT Codeunit 72102 Synthetic Validator
{
  CODE
  {
    PROCEDURE CheckAmount@1(VAR Amount@1000 : Decimal);
    BEGIN
      IF Amount = 0 THEN
        ERROR('Invalid amount');
      Amount := Amount + 1;
    END;
  }
}"""

# Independently specified fixture facts, sealed in code before candidate calls.
_EXPECTED_SOURCE_FACTS = {
    "origin": "Amount is assigned from Input in Submit",
    "guard": "Submit calls CheckAmount only on the Amount > 0 branch",
    "parameter": "CheckAmount accepts Amount by VAR reference",
    "callee": "CheckAmount raises ERROR when its Amount = 0",
    "mutation": "CheckAmount then assigns Amount := Amount + 1 on the non-error path",
    "runtime": "The source alone cannot establish runtime execution",
}
DECLARATIONS = [
    {"name": "analyze_nav_procedure_conditions",
     "description": "Read source-backed NAV procedure CFG, optional variable origin, parameter lineage and possible CALL/effects from actual MCP. Useful for explaining value provenance and callees.",
     "parameters": {"type": "OBJECT", "properties": {
         "target": {"type": "STRING", "description": "Canonical NAV Object.Procedure target"},
         "include_source_lineage": {"type": "BOOLEAN"},
         "focus_symbol": {"type": "STRING", "description": "Optional variable/field name"},
         "caller_target": {"type": "STRING", "description": "Optional canonical calling procedure"}},
         "required": ["target"]}},
    {"name": "read_nav_procedure_cal_source",
     "description": "Read actual original synthetic C/AL text for a resolved NAV procedure.",
     "parameters": {"type": "OBJECT", "properties": {
         "target": {"type": "STRING", "description": "Canonical NAV Object.Procedure target"}},
         "required": ["target"]}},
]
ALLOWED = {item["name"] for item in DECLARATIONS}
QUESTION = (
    "Analisis source NAV contoh berikut: Codeunit 72101.Submit memanggil "
    "Codeunit 72102.CheckAmount. Jelaskan asal variabel Amount, bagaimana "
    "nilai diteruskan ke procedure lain, kondisi pemanggilan dan kondisi ERROR, "
    "serta kemungkinan efek VAR-nya. Jangan menganggap CALL statis pasti terjadi. "
    "Gunakan MCP dan telusuri callee, jangan langsung menyimpulkan dari nama."
)


def _normalize_payload(result) -> dict:
    payload = result.structured_content
    if isinstance(payload, dict):
        return payload
    for item in result.content:
        if getattr(item, "type", "") == "text":
            try:
                decoded = json.loads(item.text)
                if isinstance(decoded, dict):
                    return decoded
            except (ValueError, TypeError):
                pass
    return {"status": "Unknown", "reason": "invalid_mcp_output"}


def _bounded_result(name: str, payload: dict) -> dict:
    """Return only the required, synthetic read-only evidence to Gemini."""
    result = payload.get("result") if isinstance(payload.get("result"), dict) else {}
    if payload.get("status") == "error":
        return {"status": "error", "reason": str(payload.get("error", {}).get("code", "unknown"))}
    if name == "read_nav_procedure_cal_source":
        return {"status": payload.get("status"), "target": result.get("target"),
                "source": str(result.get("source", ""))[:11000],
                "source_sha256": result.get("source_sha256"),
                "runtime_executed": False}
    expl = result.get("source_lineage_explanation") or {}
    return {"status": payload.get("status"),
            "target": expl.get("target"),
            "formal_parameters": expl.get("formal_parameters", []),
            "variable_origin_candidates": expl.get("variable_origin_candidates", [])[:10],
            "calls": expl.get("calls", [])[:4],
            "inbound_parameter_lineage": expl.get("inbound_parameter_lineage"),
            "possible_effects": expl.get("possible_effects", [])[:8],
            "unresolved_calls": expl.get("unresolved_calls", []),
            "runtime_verified": False,
            "source_lineage_available": bool(expl)}


async def run() -> dict:
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise ValueError("GEMINI_API_KEY must be provided as an Actions secret")
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    from tests.test_agent import _indexes

    with tempfile.TemporaryDirectory(prefix="nav-gemini-synthetic-") as root:
        directory = Path(root)
        data = _indexes(directory)
        source_root = data / "input" / "demo"
        source_root.mkdir(parents=True, exist_ok=True)
        (source_root / "Codeunit72101.txt").write_text(SOURCE + "\n", encoding="utf-8")
        (source_root / "Codeunit72102.txt").write_text(CALLEE + "\n", encoding="utf-8")

        env = dict(os.environ)
        env["PYTHONPATH"] = "src:."
        params = StdioServerParameters(command=sys.executable,
                                       args=["-m", "nav_ai.mcp_server"], env=env)
        receipts = []
        history = [{"role": "user", "parts": [{"text": QUESTION}]}]
        async with (stdio_client(params) as (rd, wr),
                    ClientSession(rd, wr) as session):
            await session.initialize()
            listed = await session.list_tools()
            names = {tool.name for tool in listed.tools}
            if not ALLOWED.issubset(names):
                raise RuntimeError("Real MCP did not advertise required explanation tools")
            answer = ""
            for turn in range(8):
                response = generate(
                    history, key, declarations=DECLARATIONS,
                    system_instruction=(
                        "You control investigation and tool selection. "
                        "All NAV source in this isolated test is synthetic. "
                        "Inspect actual source evidence and explain causal "
                        "conditions and variable lineage, including uncertainty. "
                        "Never claim runtime execution from static evidence."))
                candidates = response.get("candidates") or []
                if not candidates:
                    raise RuntimeError("Gemini returned no candidate")
                parts = (candidates[0].get("content") or {}).get("parts") or []
                if not parts:
                    raise RuntimeError("Gemini returned no content")
                history.append({"role": "model", "parts": parts})
                calls = [p["functionCall"] for p in parts if "functionCall" in p]
                if not calls:
                    answer = "\n".join(str(p.get("text", "")) for p in parts)
                    break
                responses = []
                for call in calls:
                    name, args = call.get("name"), call.get("args") or {}
                    if name not in ALLOWED or not isinstance(args, dict):
                        raise RuntimeError("Unexpected Gemini tool/args")
                    target = args.get("target", "")
                    if (not isinstance(target, str)
                        or target.replace(" ", "") not in {
                            "Codeunit72101.Submit", "Codeunit72102.CheckAmount"}):
                        # Never let external model freely inspect private objects.
                        output = {"status": "error", "reason": "outside_synthetic_fixture"}
                    else:
                        arguments = {"company": "demo", "target": target,
                                     "data_dir": str(data)}
                        if name == "analyze_nav_procedure_conditions":
                            arguments["include_source_lineage"] = True
                            for optional in ("focus_symbol", "caller_target"):
                                if optional in args and isinstance(args[optional], str):
                                    arguments[optional] = args[optional]
                        result = await session.call_tool(name, arguments)
                        output = _bounded_result(name, _normalize_payload(result))
                    receipts.append({"turn": turn, "tool": name,
                                     "target": target, "status": output.get("status"),
                                     "lineage_available": output.get("source_lineage_available", False)})
                    responses.append({"functionResponse": {
                        "name": name, "response": {"result": output}}})
                history.append({"role": "user", "parts": responses})
            else:
                raise RuntimeError("Gemini exceeded investigation turn budget")
    if not answer:
        raise RuntimeError("Gemini ended without an explanatory answer")
    used_targets = {r["target"].replace(" ", "") for r in receipts
                    if r["status"] != "error"}
    required = {"Codeunit72101.Submit", "Codeunit72102.CheckAmount"}
    # These are *behavioral/tool usage* diagnostics, not automatic correctness.
    visited_both = required.issubset(used_targets)
    return {
        "kind": "real_mcp_synthetic_explanation_development_probe",
        "model": os.environ.get("GEMINI_TEST_MODEL"),
        "question": QUESTION,
        "expected_source_facts_predefined": _EXPECTED_SOURCE_FACTS,
        "tool_receipts": receipts,
        "answer": answer,
        "visited_source_both_procedures": visited_both,
        "real_mcp_invoked": True,
        "real_original_datascrip_source_sent": False,
        "private_datascrip_source_used": False,
        "candidate_semantic_accuracy_independently_reviewed": False,
        "untouched_holdout": False,
        "answer_quality_accepted": False,
    }


def main() -> None:
    result = asyncio.run(run())
    report = Path(os.environ.get("GEMINI_EXPLANATION_REPORT", "gemini-mcp-explanation-e2e.json"))
    report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print("Gemini real-MCP synthetic source explanation: "
          f"calls={len(result['tool_receipts'])} "
          f"visited_both={result['visited_source_both_procedures']}, "
          "independent_semantic_accuracy=False")
    if not result["visited_source_both_procedures"]:
        raise SystemExit("Gemini stopped before inspecting both relevant procedures")


if __name__ == "__main__":
    main()
