"""Independent, generic C/AL source-claim proof gate across unseen identities."""
from __future__ import annotations

import asyncio
import importlib.util
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest

from nav_ai.analysis.source_claim_verification import attest_structured_source_claims

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts/workflows"
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location(
    "aq_sealed_semantics", SCRIPTS / "aq_independent_synthetic_answer_benchmark.py")
bench = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bench)


def sources_for(row, index):
    files, gold = bench.source_and_gold(index, row)
    records = {}
    for file, source in files.items():
        role = "caller" if file == f"Codeunit{75000 + index * 2}.txt" else "callee"
        records[role] = {
            "source": "\n".join(f"{number}: {line}"
                                for number, line in enumerate(source.splitlines(), 1)),
            "source_sha256": gold["source_sha256"][role],
            "truncated": False,
        }
    return records, gold


@pytest.mark.parametrize("index", range(1, 13))
def test_source_evidence_attests_each_domain_without_expected_answer_mapping(index):
    sources, gold = sources_for(bench.SCENARIOS[index - 1], index)
    verdict = attest_structured_source_claims(gold["expected"], sources)
    assert verdict["accepted"], (index, verdict)
    assert len(verdict["checked"]) == 6
    assert verdict["runtime_verified"] is False
    assert verdict["control_flow_feasibility_verified"] is False


def test_incomplete_source_and_unattested_callee_mutation_fail_closed():
    sources, gold = sources_for(bench.SCENARIOS[0], 1)
    assert not attest_structured_source_claims(
        gold["expected"], {"caller": sources["caller"]})["accepted"]
    mutated = {**gold["expected"],
               "callee_assignment": "Quantity:=Quantity+999"}
    verdict = attest_structured_source_claims(mutated, sources)
    assert not verdict["accepted"]
    assert "CALLEE_ASSIGNMENT_NOT_ATTESTED_IN_SOURCE" in verdict["reasons"]
    assert "Quantity:=Quantity+999" not in str(verdict["reasons"])
    proof = verdict["original_source_recovery"]["callee"]
    assert proof and len(proof) <= 8
    assert all(item["source_sha256"] == gold["source_sha256"]["callee"]
               for item in proof)
    assert any("Quantity := Quantity + 1" in item["original_statement"]
               for item in proof)
    assert all(item["runtime_verified"] is False for item in proof)
    assert "Quantity:=Quantity+999" not in str(proof)
    sources["callee"]["truncated"] = True
    assert not attest_structured_source_claims(
        gold["expected"], sources)["accepted"]


class FakeSession:
    def __init__(self, sources):
        self.sources = sources
        self.targets = []
    async def call_tool(self, name, args):
        assert name == "read_nav_procedure_cal_source"
        target = args["target"].replace(" ", "")
        self.targets.append(target)
        role = "caller" if target.endswith("SubmitSales") else "callee"
        return SimpleNamespace(
            is_error=False,
            structured_content={"status": "success",
                                "result": self.sources[role]},
        )


def reply_function(name, args):
    return {"functionCall": {"name": name, "args": args}}


def mock_gemini_responses(monkeypatch, responses):
    iterator = iter(responses)
    def mock_generate(*args, **kwargs):
        return {"candidates": [{
            "finishReason": "STOP",
            "content": {"role": "model",
                        "parts": [reply_function(*next(iterator))]},
        }]}
    monkeypatch.setattr(bench, "generate", mock_generate)


def test_controller_rejects_early_final_then_rechecks_callee_from_original_source(
    monkeypatch,
):
    monkeypatch.setenv("AQ_SYNTHETIC_DATA_DIR", "/tmp/isolated-source-fixture")
    sources, gold = sources_for(bench.SCENARIOS[0], 1)
    missing = {**gold["expected"],
               "callee_assignment": "Quantity:=Quantity+777"}
    caller = gold["caller"]
    callee = gold["callee"]
    mock_gemini_responses(monkeypatch, [
        (bench.ANSWER_TOOL, missing),
        ("read_nav_procedure_cal_source", {"target": caller}),
        ("read_nav_procedure_cal_source", {"target": callee}),
        (bench.ANSWER_TOOL, missing),
        (bench.ANSWER_TOOL, gold["expected"]),
    ])
    session = FakeSession(sources)
    result = asyncio.run(bench.investigate(session, gold, "test-key"))
    assert result["answer"] == gold["expected"]
    assert result["source_attestation_passed"] is True
    assert result["source_attestation_retries"] == 2
    assert result["original_source_roles_attested"] == ["callee", "caller"]
    assert result["tool_calls"] == 2
    assert bench.grade(result["answer"], gold["expected"])["fully_correct"]


def test_wrong_assignment_after_complete_source_never_accepted(monkeypatch):
    monkeypatch.setenv("AQ_SYNTHETIC_DATA_DIR", "/tmp/isolated-source-fixture")
    sources, gold = sources_for(bench.SCENARIOS[0], 1)
    fake = FakeSession(sources)
    incorrect = {**gold["expected"],
                 "callee_assignment": "Quantity:=Quantity+444"}
    mock_gemini_responses(monkeypatch, [
        ("read_nav_procedure_cal_source", {"target": gold["caller"]}),
        ("read_nav_procedure_cal_source", {"target": gold["callee"]}),
        (bench.ANSWER_TOOL, incorrect),
        (bench.ANSWER_TOOL, incorrect),
        (bench.ANSWER_TOOL, incorrect),
    ])
    result = asyncio.run(bench.investigate(fake, gold, "test-key"))
    assert not result["source_attestation_passed"]
    assert "CALLEE_ASSIGNMENT_NOT_ATTESTED_IN_SOURCE" in result[
        "source_attestation_reasons"]
    assert bench.grade(result["answer"], gold["expected"])["fully_correct"] is False
