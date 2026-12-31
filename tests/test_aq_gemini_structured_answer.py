"""Generic terminal structured-response contracts for Gemini MCP investigations."""
from __future__ import annotations

import asyncio
import importlib.util
from pathlib import Path
import sys

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts" / "workflows"
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location(
    "aq_sealed_json", SCRIPTS / "aq_independent_synthetic_answer_benchmark.py")
benchmark = importlib.util.module_from_spec(spec)
spec.loader.exec_module(benchmark)

GOLD = benchmark.source_and_gold(1, benchmark.SCENARIOS[0])[1]
EXPECTED = GOLD["expected"]


def candidate(parts, reason="STOP"):
    return {"candidates": [{"finishReason": reason, "content": {
        "role": "model", "parts": parts}}]}


def terminal(args):
    return {"functionCall": {"name": benchmark.ANSWER_TOOL, "args": args}}


def test_typed_answer_envelope_rejects_missing_fields_wrong_bool_and_unknown_keys():
    assert benchmark.parse_structured_answer(EXPECTED) == EXPECTED
    assert benchmark.parse_structured_answer({**EXPECTED, "extra": "x"}) == {}
    assert benchmark.parse_structured_answer(
        {**EXPECTED, "by_reference": "true"}) == {}
    assert benchmark.parse_structured_answer(
        {key: value for key, value in EXPECTED.items()
         if key != "callee_assignment"}) == {}
    assert benchmark.parse_structured_answer(
        {**EXPECTED, "call_guard": ""}) == {}


def test_structured_function_result_is_not_mcp_tool_call(monkeypatch):
    seen = []
    def generate(*args, **kwargs):
        seen.append(kwargs)
        return candidate([terminal(EXPECTED)])
    monkeypatch.setattr(benchmark, "generate", generate)
    result = asyncio.run(benchmark.investigate(None, GOLD, "key", require_source_attestation=False))
    assert result["answer"] == EXPECTED
    assert result["answer_format"] == "structured_function_call"
    assert result["tool_calls"] == 0
    assert not result["format_recovery_attempted"]
    assert benchmark.grade(result["answer"], EXPECTED)["fully_correct"]
    assert seen[0]["declarations"][-1]["name"] == benchmark.ANSWER_TOOL


def test_invalid_free_text_gets_one_structured_format_recovery_without_gold(monkeypatch):
    prompts = []
    responses = iter([
        candidate([{"text": "This is an explanation, not JSON"}]),
        candidate([terminal(EXPECTED)]),
    ])
    def generate(*args, **kwargs):
        prompts.append(kwargs)
        return next(responses)
    monkeypatch.setattr(benchmark, "generate", generate)
    result = asyncio.run(benchmark.investigate(None, GOLD, "key", require_source_attestation=False))
    assert result["answer"] == EXPECTED
    assert result["answer_format"] == "recovered_structured_function_call"
    assert result["format_recovery_attempted"] is True
    assert len(prompts) == 2
    assert prompts[1]["declarations"] == [benchmark.ANSWER_DECLARATION]
    assert prompts[1]["tool_config"] == benchmark.ANSWER_TOOL_CONFIG


def test_invalid_recovery_fails_closed_and_is_not_filled_from_gold(monkeypatch):
    responses = iter([
        candidate([{"text": "Not JSON"}]),
        candidate([terminal({"origin": "Input"})]),
    ])
    monkeypatch.setattr(benchmark, "generate", lambda *_a, **_kw: next(responses))
    result = asyncio.run(benchmark.investigate(None, GOLD, "key", require_source_attestation=False))
    assert result["answer"] == {}
    assert not result["parseable"]
    assert benchmark.grade(result["answer"], EXPECTED)["correct_fields"] == 0


def test_bad_final_function_type_does_not_fake_semantic_success(monkeypatch):
    invalid = {**EXPECTED, "runtime_executed": "false"}
    responses = iter([candidate([terminal(invalid)]), candidate([terminal(invalid)])])
    monkeypatch.setattr(benchmark, "generate", lambda *_a, **_kw: next(responses))
    result = asyncio.run(benchmark.investigate(None, GOLD, "key", require_source_attestation=False))
    assert result["answer"] == {}
    assert result["format_recovery_attempted"]
    assert benchmark.grade(result["answer"], EXPECTED)["fully_correct"] is False


def test_unrelated_model_calls_and_terminal_result_mixed_are_rejected(monkeypatch):
    reply = candidate([
        terminal(EXPECTED),
        {"functionCall": {"name": "read_nav_procedure_cal_source",
                          "args": {"target": GOLD["caller"]}}},
    ])
    monkeypatch.setattr(benchmark, "generate", lambda *_a, **_kw: reply)
    with pytest.raises(benchmark.BenchmarkStageError, match="MIXED_OR_DUPLICATE"):
        asyncio.run(benchmark.investigate(None, GOLD, "key", require_source_attestation=False))
