"""Independent sealed synthetic semantic oracle for NEW questions; no LLM judging."""
from __future__ import annotations
import importlib.util
from pathlib import Path

p=Path("scripts/workflows/aq_independent_synthetic_answer_benchmark.py")
spec=importlib.util.spec_from_file_location("sealed_aq",p)
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_fresh_cross_domain_gold_is_sealed_before_candidate_and_source_attested():
    import hashlib
    for index,row in enumerate(mod.SCENARIOS,1):
        files,gold=mod.source_and_gold(index,row)
        assert len(files)==2
        assert gold["candidate_created_gold"] is False
        for filename,source in files.items():
            key="caller" if "Codeunit"+str(75000+index*2)+".txt"==filename else "callee"
            assert hashlib.sha256((source+"\n").encode()).hexdigest()==gold["source_sha256"][key]
        expected=gold["expected"]
        assert expected["runtime_executed"] is False
        assert "CODEUNIT" not in expected["origin"]
    assert len(set(x[0] for x in mod.SCENARIOS))==6
    assert any(x[5] is False for x in mod.SCENARIOS)
    assert any(x[5] is True for x in mod.SCENARIOS)


def test_strict_source_oracle_rejects_wrong_causal_claim_even_if_other_fields_correct():
    _,gold=mod.source_and_gold(2,mod.SCENARIOS[1])
    correct=gold["expected"]
    assert mod.grade(correct,correct)["fully_correct"]
    deceptive={**correct,"by_reference":True}
    score=mod.grade(deceptive,correct)
    assert score["correct_fields"]==5
    assert score["fully_correct"] is False
    assert score["unsupported_field_count"]==1
    assert mod.grade({},correct)["fully_correct"] is False
    assert mod.grade({**correct,"runtime_executed":True},correct)["fully_correct"] is False


def test_candidate_json_output_must_be_parseable_with_literal_answer():
    assert mod.parse_answer('{"origin":"Input","runtime_executed":false}')["runtime_executed"] is False
    assert mod.parse_answer("The answer is yes") == {}
    assert mod.canonical(" Count := Count + 2 ")=="count:=count+2"
