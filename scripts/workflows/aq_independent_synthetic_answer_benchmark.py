#!/usr/bin/env python3
"""Source-sealed independent-oracle semantic answer test using *real MCP* + Gemini.

The gold is generated and SHA-sealed before any model call. No model is used
to write or judge gold. Real local MCP stdio supplies original synthetic C/AL
bodies. Exact structured facts are compared by a deterministic reviewer;
this is a NEW SYNTHETIC cohort, not untouched *Datascrip* holdout.
No proprietary files, NAV object identities or records leave the runner.
"""
from __future__ import annotations
import asyncio
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gemini_mcp_synthetic_smoke import generate, GeminiTransportError
from nav_ai.analysis.source_claim_verification import attest_structured_source_claims

FIELDS = ("origin", "call_guard", "by_reference", "error_guard",
          "callee_assignment", "runtime_executed")
DOMAINS = ("Sales", "Purchase", "Inventory", "Finance", "Transfer", "Warehouse")
# Synthetic program *semantics* are predetermined and non-business-specific.
# This sealed inventory is never passed to the candidate model or MCP.
SCENARIOS = (
    ("Sales", "Quantity", "Input", ">", "0", True, "=", "0", "+", "1"),
    ("Purchase", "Cost", "BaseCost", ">=", "2", False, "<", "0", "-", "3"),
    ("Inventory", "Count", "Received", "<", "17", True, ">", "20", "+", "4"),
    ("Finance", "Amount", "Initial", "<=", "9", False, "=", "8", "-", "2"),
    ("Transfer", "Units", "Available", "<>", "5", True, "<=", "1", "+", "2"),
    ("Warehouse", "Weight", "Declared", "=", "12", False, ">=", "16", "-", "1"),
    ("Sales", "LineTotal", "NetValue", ">", "3", False, "=", "7", "+", "5"),
    ("Purchase", "Discount", "Entered", "<", "100", True, "<", "11", "-", "6"),
    ("Inventory", "Stock", "OldStock", ">=", "6", True, ">", "8", "+", "7"),
    ("Finance", "Balance", "Opening", "<>", "2", False, "<=", "4", "-", "8"),
    ("Transfer", "Requested", "NewValue", "=", "19", True, "=", "0", "+", "9"),
    ("Warehouse", "Capacity", "Current", "<=", "200", False, ">", "201", "-", "10"),
)
DECLARATIONS = [
    {"name": "read_nav_procedure_cal_source",
     "description": "Read exact original source for a named synthetic C/AL procedure.",
     "parameters": {"type": "OBJECT", "properties": {
        "target": {"type": "STRING"}}, "required": ["target"]}},
    {"name": "analyze_nav_procedure_conditions",
     "description": "Inspect CFG, assignments, source-backed CALL and VAR candidates.",
     "parameters": {"type": "OBJECT", "properties": {
        "target": {"type": "STRING"}, "include_source_lineage": {"type": "BOOLEAN"}},
        "required": ["target"]}},
]
ANSWER_TOOL = "submit_source_backed_answer"
ANSWER_DECLARATION = {
    "name": ANSWER_TOOL,
    "description": (
        "Finalize investigation using structured source-backed facts. "
        "Supply only facts actually supported by inspected source; missing "
        "facts are omitted, not guessed. This is a result envelope, not MCP."),
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "origin": {"type": "STRING"},
            "call_guard": {"type": "STRING"},
            "by_reference": {"type": "BOOLEAN"},
            "error_guard": {"type": "STRING"},
            "callee_assignment": {"type": "STRING"},
            "runtime_executed": {"type": "BOOLEAN"},
        },
        "required": list(FIELDS),
    },
}
ANSWER_TOOL_CONFIG = {
    "functionCallingConfig": {
        "mode": "ANY", "allowedFunctionNames": [ANSWER_TOOL],
    },
}
DECLARATIONS.append(ANSWER_DECLARATION)
ALLOWED = {d["name"] for d in DECLARATIONS}


def parse_structured_answer(args: Any) -> dict:
    """Validate a typed terminal receipt, never coerce missing or wrong facts."""
    if not isinstance(args, dict) or set(args) != set(FIELDS):
        return {}
    for key in FIELDS:
        if key in {"by_reference", "runtime_executed"}:
            if type(args[key]) is not bool:
                return {}
        elif not isinstance(args[key], str) or not args[key].strip():
            return {}
    return dict(args)



def source_and_gold(index: int, scenario: tuple) -> tuple[dict[str, str], dict]:
    (domain, variable, parameter, call_op, call_value, by_ref,
     error_op, error_value, effect_op, effect_value) = scenario
    # Numbers are synthetic and vary across each domain; never production IDs.
    left, right = 75000 + index * 2, 75001 + index * 2
    caller_name = "Submit" + domain
    callee_name = "Verify" + domain
    modifier = "VAR " if by_ref else ""
    caller = f"""OBJECT Codeunit {left} {domain} Entry
{{
  CODE
  {{
    VAR
      Worker@1000 : Codeunit {right};
    PROCEDURE {caller_name}@1({parameter}@1001 : Decimal);
    VAR
      {variable}@1002 : Decimal;
    BEGIN
      {variable} := {parameter};
      IF {variable} {call_op} {call_value} THEN BEGIN
        Worker.{callee_name}({variable});
      END;
    END;
  }}
}}"""
    callee = f"""OBJECT Codeunit {right} {domain} Validator
{{
  CODE
  {{
    PROCEDURE {callee_name}@1({modifier}{variable}@1000 : Decimal);
    BEGIN
      IF {variable} {error_op} {error_value} THEN
        ERROR('Invalid {domain} input');
      {variable} := {variable} {effect_op} {effect_value};
    END;
  }}
}}"""
    facts = {
        "origin": parameter,
        "call_guard": f"{variable}{call_op}{call_value}",
        "by_reference": by_ref,
        "error_guard": f"{variable}{error_op}{error_value}",
        "callee_assignment": f"{variable}:={variable}{effect_op}{effect_value}",
        "runtime_executed": False,
    }
    gold = {
        "question_id": f"aq-new-{index:02}",
        "domain": domain,
        "caller": f"Codeunit {left}.{caller_name}",
        "callee": f"Codeunit {right}.{callee_name}",
        "source_sha256": {
            "caller": hashlib.sha256((caller+"\n").encode()).hexdigest(),
            "callee": hashlib.sha256((callee+"\n").encode()).hexdigest(),
        },
        "expected": facts,
        "expected_author": "sealed_deterministic_original_source_fixture",
        "candidate_created_gold": False,
        "review_mechanism": "strict_canonical_independent_exact_match",
    }
    return {f"Codeunit{left}.txt": caller, f"Codeunit{right}.txt": callee}, gold


def canonical(value: Any) -> Any:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return re.sub(r"\s+", "", value).casefold().replace("==", "=")
    return value


def grade(answer: dict, expected: dict) -> dict:
    """Independent exact factual oracle. Candidate does not write judgments."""
    verdicts = {field: canonical(answer.get(field)) == canonical(expected[field])
                for field in FIELDS}
    return {"per_field": verdicts, "correct_fields": sum(verdicts.values()),
            "total_fields": len(FIELDS), "fully_correct": all(verdicts.values()),
            "unsupported_field_count": sum(
                field in answer and answer[field] not in (None, "", expected[field])
                and not verdicts[field] for field in FIELDS)}


def unpack(result) -> dict:
    if result.is_error:
        return {"status": "error", "reason": "mcp_tool_error"}
    if isinstance(result.structured_content, dict):
        return result.structured_content
    for row in result.content:
        if getattr(row, "type", "") == "text":
            try:
                value = json.loads(row.text)
                if isinstance(value, dict):
                    return value
            except ValueError:
                pass
    return {"status": "error", "reason": "invalid_mcp_result"}


def tool_result(name, raw: dict) -> dict:
    if raw.get("status") == "error":
        return {"status": "error", "reason": "source_unavailable"}
    payload = raw.get("result") if isinstance(raw.get("result"), dict) else raw
    if name == "read_nav_procedure_cal_source":
        return {"status": raw.get("status"), "source":
                str(payload.get("source") or payload.get("procedure_source")
                    or payload.get("raw") or "")[:8500],
                "source_sha256": payload.get("source_sha256"),
                "truncated": payload.get("truncated", True),
                "source_line_start": payload.get("line_start")}
    evidence = payload.get("source_lineage_explanation") or {}
    return {"status": raw.get("status"), "formal_parameters":
            evidence.get("formal_parameters", []),
            "variable_origin_candidates":
            evidence.get("variable_origin_candidates", [])[:10],
            "calls": evidence.get("calls", [])[:3],
            "possible_effects": evidence.get("possible_effects", [])[:6],
            "runtime_verified": False}


def parse_answer(answer: str) -> dict:
    clean = answer.strip()
    clean = re.sub(r"^\x60\x60\x60(?:json)?\s*|\s*\x60\x60\x60$", "", clean, flags=re.I)
    try:
        decoded = json.loads(clean)
        return decoded if isinstance(decoded, dict) else {}
    except ValueError:
        return {}


class BenchmarkStageError(RuntimeError):
    """Failure category without private source, tokens, or provider body."""

    def __init__(self, stage: str, reason: str, *, attempts: int = 0,
                 status: int | None = None, tool_calls: int = 0):
        self.stage, self.reason = stage, reason
        self.attempts, self.status, self.tool_calls = (
            attempts, status, tool_calls)
        super().__init__(f"{stage}:{reason}")


async def investigate(
    session, gold: dict, api_key: str, *,
    require_source_attestation: bool = True,
) -> dict:
    targets = {gold["caller"].replace(" ", ""),
               gold["callee"].replace(" ", "")}
    request = (
        f"Periksa original C/AL NAV sintetis {gold['caller']} dan procedure "
        f"yang dipanggilnya. Temukan hubungan variable, guard, VAR, ERROR, "
        f"assignment callee. Gunakan MCP, baca source caller DAN callee. "
        f"Jawab HANYA JSON dengan kunci {', '.join(FIELDS)}. "
        f"origin: nama parameter asal value, call_guard/error_guard: "
        f"expression source tanpa spasi, by_reference dan runtime_executed: "
        f"boolean, callee_assignment: ekspresi assignment tanpa spasi. "
        f"Source statis tidak membuktikan runtime eksekusi."
    )
    messages = [{"role": "user", "parts": [{"text": request}]}]
    visited = set()
    tool_calls = []
    text = ""
    answer = {}
    answer_format = "none"
    format_recovery_attempted = False
    model_finish_reasons = []
    source_receipts = {}
    attestation = {"accepted": False, "reasons": ["NOT_YET_EVALUATED"]}
    attestation_retries = 0
    for _ in range(11):
        try:
            response = generate(
                messages, api_key, declarations=DECLARATIONS,
                system_instruction=(
                    "You autonomously investigate original synthetic NAV source. "
                    "Do not answer from function names alone. Inspect actual caller "
                    "and callee source as needed. Use true/false only as verified "
                    "by source; no runtime execution is proved by static source. "
                    "When enough evidence is available, call "
                    "submit_source_backed_answer with exactly the six typed "
                    "fields. Never invent a field or claim runtime execution "
                    "based only on static C/AL."))
        except GeminiTransportError as error:
            raise BenchmarkStageError(
                "gemini_api", error.code, attempts=error.attempts,
                status=error.http_status,
                tool_calls=len(tool_calls)) from None
        candidate = (response.get("candidates") or [{}])[0]
        model_finish_reasons.append(str(candidate.get("finishReason") or "UNKNOWN"))
        parts = (candidate.get("content") or {}).get("parts") or []
        if not parts:
            raise BenchmarkStageError(
                "model_response", "EMPTY_CANDIDATE_PARTS",
                tool_calls=len(tool_calls))
        messages.append({"role": "model", "parts": parts})
        calls = [p["functionCall"] for p in parts if "functionCall" in p]
        terminal = [call for call in calls if call.get("name") == ANSWER_TOOL]
        if terminal:
            if len(terminal) != 1 or len(calls) != 1:
                raise BenchmarkStageError(
                    "model_tool_protocol", "MIXED_OR_DUPLICATE_TERMINAL_RESULT",
                    tool_calls=len(tool_calls))
            answer = parse_structured_answer(terminal[0].get("args"))
            answer_format = ("structured_function_call" if answer
                             else "invalid_structured_result")
            if answer and require_source_attestation:
                attestation = attest_structured_source_claims(
                    answer, source_receipts)
                if not attestation["accepted"] and attestation_retries < 2:
                    attestation_retries += 1
                    # Reviewer does not supply the expected answer. It
                    # explains only missing original source or unsupported
                    # source statements, leaving AI in control of next tools.
                    messages.append({"role": "user", "parts": [{
                        "functionResponse": {
                            "name": ANSWER_TOOL,
                            "response": {
                                "accepted": False,
                                "source_review": {
                                    "reasons": attestation["reasons"],
                                    "original_source_recovery": attestation.get(
                                        "original_source_recovery", {}),
                                    "runtime_verified": False,
                                },
                                "instruction": (
                                    "Continue source-backed investigation. "
                                    "Reinspect missing original caller/callee "
                                    "source and verify each unsupported claim. "
                                    "Do not infer the expected values."),
                            },
                        },
                    }]})
                    answer = {}
                    continue
            break
        if not calls:
            text = "\n".join(str(p.get("text", "")) for p in parts)
            answer = parse_answer(text)
            answer_format = "valid_text_json" if answer else "invalid_text_json"
            break
        replies = []
        for call in calls:
            name, args = call.get("name"), call.get("args") or {}
            if name not in ALLOWED or not isinstance(args, dict):
                raise BenchmarkStageError(
                    "model_tool_protocol", "UNDECLARED_OR_MALFORMED_TOOL",
                    tool_calls=len(tool_calls))
            target = str(args.get("target", "")).replace(" ", "")
            if target not in targets:
                output = {"status": "error", "reason": "outside_sealed_source"}
            else:
                arguments = {"company": "demo", "target": args["target"]}
                arguments["data_dir"] = os.environ["AQ_SYNTHETIC_DATA_DIR"]
                if name == "analyze_nav_procedure_conditions":
                    arguments["include_source_lineage"] = True
                try:
                    output = tool_result(name, unpack(
                        await session.call_tool(name, arguments)))
                except (OSError, RuntimeError, TimeoutError, ValueError):
                    raise BenchmarkStageError(
                        "mcp_transport", "TOOL_INVOCATION_FAILED",
                        tool_calls=len(tool_calls)) from None
                if output.get("status") != "error":
                    visited.add(target)
                    if name == "read_nav_procedure_cal_source":
                        role = ("caller" if target ==
                                gold["caller"].replace(" ", "") else "callee")
                        # Original-source SHA and truncation remain part of
                        # provenance; no model-derived content is authoritative.
                        source_receipts[role] = output
            tool_calls.append({"tool": name, "success": output.get("status") != "error"})
            replies.append({"functionResponse": {
                "name": name, "response": {"result": output}}})
        messages.append({"role": "user", "parts": replies})
    if not answer and answer_format in {"invalid_text_json", "invalid_structured_result"}:
        # A single generic, bounded format-recovery request; the model sees
        # only its existing investigation context, never gold, and must return
        # an explicit typed receipt. No regex salvage, guessed defaults, or
        # question-specific response reconstruction is permitted.
        format_recovery_attempted = True
        try:
            response = generate(
                messages, api_key, declarations=[ANSWER_DECLARATION],
                system_instruction=(
                    "This is FORMAT RECOVERY, not a new investigation. "
                    "Using only evidence already present in the conversation, "
                    "call submit_source_backed_answer with the six typed "
                    "source facts. Do not guess unknown values. An incomplete "
                    "receipt must remain incomplete."),
                tool_config=ANSWER_TOOL_CONFIG)
            candidate = (response.get("candidates") or [{}])[0]
            model_finish_reasons.append(
                str(candidate.get("finishReason") or "UNKNOWN"))
            parts = (candidate.get("content") or {}).get("parts") or []
            terminal = [part.get("functionCall") for part in parts
                        if isinstance(part, dict)
                        and isinstance(part.get("functionCall"), dict)
                        and part["functionCall"].get("name") == ANSWER_TOOL]
            if len(terminal) == 1:
                recovered = parse_structured_answer(terminal[0].get("args"))
                if recovered:
                    answer = recovered
                    answer_format = "recovered_structured_function_call"
        except GeminiTransportError as error:
            # Retain the original invalid answer and error category. A
            # formatting retry is not evidence of correctness.
            answer_format = "format_recovery_api_failure_" + error.code

    return {"answer": answer, "visited_both": targets.issubset(visited),
            "tool_calls": len(tool_calls), "tool_successes":
            sum(x["success"] for x in tool_calls), "parseable": bool(answer),
            "answer_format": answer_format,
            "format_recovery_attempted": format_recovery_attempted,
            "model_finish_reasons": model_finish_reasons,
            "source_attestation_passed": (
                attestation["accepted"] if require_source_attestation else None),
            "source_attestation_retries": attestation_retries,
            "source_attestation_reasons": attestation["reasons"],
            "original_source_roles_attested": sorted(source_receipts)}


async def run() -> dict:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY GitHub secret required")
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    from tests.test_agent import _indexes

    scenario_set = os.environ.get("AQ_BENCHMARK_SCENARIO_SET", "development")
    if scenario_set == "sealed_holdout_v1":
        from aq_sealed_source_holdout_v1 import SEALED_HOLDOUT_SCENARIOS
        scenarios = SEALED_HOLDOUT_SCENARIOS
        index_offset = 100
    elif scenario_set == "sealed_holdout_v2":
        from aq_sealed_source_holdout_v2 import SEALED_HOLDOUT_SCENARIOS
        scenarios = SEALED_HOLDOUT_SCENARIOS
        index_offset = 200
    elif scenario_set == "sealed_holdout_v3":
        from aq_sealed_source_holdout_v3 import SEALED_HOLDOUT_SCENARIOS
        scenarios = SEALED_HOLDOUT_SCENARIOS
        index_offset = 300
    elif scenario_set == "development":
        scenarios = SCENARIOS
        index_offset = 0
    else:
        raise ValueError("Unknown frozen scenario set")
    count = int(os.environ.get("AQ_BENCHMARK_COUNT", "12"))
    if count < 1 or count > len(scenarios):
        raise ValueError("Count outside scenario bank")
    fixture_rows = [source_and_gold(index_offset + i + 1, row)
                    for i, row in enumerate(scenarios[:count])]
    gold = [row[1] for row in fixture_rows]
    gold_digest = hashlib.sha256(json.dumps(
        gold, sort_keys=True, ensure_ascii=False,
        separators=(",", ":")).encode()).hexdigest()
    # The model gets no gold and never sees scored answer for another question.
    outcomes = []
    with tempfile.TemporaryDirectory(prefix="aq-sealed-synthetic-") as temporary:
        root = Path(temporary)
        data = _indexes(root)
        source_dir = data / "input" / "demo"
        source_dir.mkdir(parents=True, exist_ok=True)
        for files, _ in fixture_rows:
            for filename, source in files.items():
                (source_dir / filename).write_text(source+"\n", encoding="utf-8")
        os.environ["AQ_SYNTHETIC_DATA_DIR"] = str(data)
        env = {**os.environ, "PYTHONPATH":
               os.environ.get("AQ_MCP_PYTHONPATH", "src:.")}
        params = StdioServerParameters(command=sys.executable,
                                       args=["-m", "nav_ai.mcp_server"], env=env)
        async with (stdio_client(params) as (rd, wr),
                    ClientSession(rd, wr) as session):
            await session.initialize()
            for _, case in fixture_rows:
                try:
                    answer = await investigate(session, case, api_key)
                    reviewed = grade(answer["answer"], case["expected"])
                    outcomes.append({"question_id": case["question_id"],
                                     "domain": case["domain"], **reviewed,
                                     "visited_both": answer["visited_both"],
                                     "tool_calls": answer["tool_calls"],
                                     "parseable": answer["parseable"],
                                     "answer_format": answer["answer_format"],
                                     "format_recovery_attempted": answer[
                                         "format_recovery_attempted"],
                                     "model_finish_reasons": answer[
                                         "model_finish_reasons"],
                                     "source_attestation_passed": answer[
                                         "source_attestation_passed"],
                                     "source_attestation_retries": answer[
                                         "source_attestation_retries"],
                                     "source_attestation_reasons": answer[
                                         "source_attestation_reasons"],
                                     "original_source_roles_attested": answer[
                                         "original_source_roles_attested"]})
                except (ValueError, RuntimeError, OSError, TimeoutError) as exc:
                    stage = (exc.stage if isinstance(exc, BenchmarkStageError)
                             else "runner_or_unclassified")
                    reason = (exc.reason if isinstance(exc, BenchmarkStageError)
                              else type(exc).__name__)
                    outcomes.append({
                        "question_id": case["question_id"],
                        "domain": case["domain"], "fully_correct": False,
                        "correct_fields": 0, "total_fields": len(FIELDS),
                        "visited_both": False,
                        "tool_calls": (exc.tool_calls
                                       if isinstance(exc, BenchmarkStageError)
                                       else 0),
                        "parseable": False, "error_class": type(exc).__name__,
                        "failure_stage": stage, "failure_code": reason,
                        "http_status": (exc.status if isinstance(
                            exc, BenchmarkStageError) else None),
                        "attempts": (exc.attempts if isinstance(
                            exc, BenchmarkStageError) else 0)})
                print(f"AQ_SEALED_CASE {case['question_id']}: "
                      f"complete={outcomes[-1]['fully_correct']}, "
                      f"fields={outcomes[-1]['correct_fields']}/6", flush=True)
    total_correct = sum(x["correct_fields"] for x in outcomes)
    fully_correct = sum(x["fully_correct"] for x in outcomes)
    return {
        "benchmark": "fresh_synthetic_original_cal_source_independent_exact_oracle_v1",
        "cohort": ("untouched_synthetic_holdout_v3"
                   if scenario_set == "sealed_holdout_v3"
                   else "untouched_synthetic_holdout_v2"
                   if scenario_set == "sealed_holdout_v2"
                   else "untouched_synthetic_holdout_v1"
                   if scenario_set == "sealed_holdout_v1"
                   else "known_synthetic_development_regression"),
        "candidate_model": os.environ.get("GEMINI_TEST_MODEL"),
        "candidate_commit": os.environ.get("GITHUB_SHA"),
        "mcp_revision": os.environ.get("AQ_MCP_REVISION", "current_checkout"),
        "gold_digest_sealed_before_model": gold_digest,
        "gold_independent_of_candidate_answer": True,
        "gold_review": "deterministic_fixture_provenance_not_human_review",
        "questions": count, "per_question": outcomes,
        "question_level_fully_correct": fully_correct,
        "question_level_accuracy": fully_correct / count,
        "factual_field_accuracy": total_correct / (count * len(FIELDS)),
        "investigated_both_procedures": sum(x["visited_both"] for x in outcomes),
        "original_source_attested_answers": sum(
            x.get("source_attestation_passed") is True for x in outcomes),
        "total_source_review_retries": sum(
            x.get("source_attestation_retries", 0) for x in outcomes),
        "failure_counts_by_stage": {
            stage: sum(row.get("failure_stage") == stage for row in outcomes)
            for stage in sorted({row["failure_stage"] for row in outcomes
                                 if "failure_stage" in row})
        },
        "failure_counts_by_code": {
            code: sum(row.get("failure_code") == code for row in outcomes)
            for code in sorted({row["failure_code"] for row in outcomes
                                if "failure_code" in row})
        },
        "candidate_created_expected_answer": False,
        "datascrip_source_sent_to_provider": False,
        "real_mcp_stdio": True,
        "independent_business_semantic_accuracy": "NOT_MEASURED",
        "untouched_datascrip_holdout_score": "NOT_MEASURED",
        "aq_accepted": False,
    }


def main():
    result = asyncio.run(run())
    output = Path(os.environ.get("AQ_BENCHMARK_REPORT", "aq-independent-synthetic.json"))
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n")
    print("AQ_INDEPENDENT_SYNTHETIC_RESULT "+json.dumps({
        "n": result["questions"],
        "fully_correct": result["question_level_fully_correct"],
        "question_accuracy": result["question_level_accuracy"],
        "fact_accuracy": result["factual_field_accuracy"],
        "visited_both": result["investigated_both_procedures"],
        "datascrip_source_sent": False,
    }, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
