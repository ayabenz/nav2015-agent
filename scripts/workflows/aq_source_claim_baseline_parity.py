#!/usr/bin/env python3
"""Immutable deployed-baseline compatibility and timing for original-source claims.

This is a regression/performance tool, NOT a NAV business accuracy evaluator.
It uses the SAME synthetic source snapshot and claims on the old and new code,
preserves all previously accepted decisions, and emits only aggregate metrics.
"""
from __future__ import annotations

import json
import subprocess
import time
import types

from nav_ai.analysis import source_claim_verification as current
from tests.test_aq_source_claim_verification import sources_for
from scripts.workflows.aq_independent_synthetic_answer_benchmark import SCENARIOS

DEPLOYED_SOURCE_SHA = "c3785a7d1acce6b676da0efcd4823f17c3ebbca6"


def baseline_module():
    source = subprocess.check_output([
        "git", "show",
        DEPLOYED_SOURCE_SHA + ":src/nav_ai/analysis/source_claim_verification.py",
    ], text=True)
    module = types.ModuleType("nav_ai.analysis._original_source_claim_baseline")
    module.__package__ = "nav_ai.analysis"
    exec(compile(source, "immutable/source_claim_verification.py", "exec"),
         module.__dict__)
    return module


def require_old_fields(before, after, label=""):
    if isinstance(before, dict):
        assert isinstance(after, dict), label
        for name, value in before.items():
            assert name in after, f"Lost old field {label}.{name}"
            require_old_fields(value, after[name], label + "." + name)
    elif isinstance(before, list):
        assert isinstance(after, list) and len(before) == len(after), label
        for index, (a, b) in enumerate(zip(before, after)):
            require_old_fields(a, b, f"{label}[{index}]")
    else:
        assert before == after, f"Previously verified result regressed: {label}"


def main():
    old = baseline_module()
    examples = [sources_for(row, i) for i, row in enumerate(SCENARIOS, 1)]
    statements = [
        {"source_role": "callee", "claim_kind": "assignment",
         "expression": case["expected"]["callee_assignment"]}
        for _, case in examples
    ]
    for index, ((sources, gold), statement) in enumerate(
        zip(examples, statements), 1
    ):
        previous = old.attest_structured_source_claims(gold["expected"], sources)
        latest = current.attest_structured_source_claims(gold["expected"], sources)
        require_old_fields(previous, latest, f"source_claim[{index}]")
        assert previous["accepted"] and latest["accepted"]
        prev_statement = old.attest_procedure_source_statements(
            [statement], sources)
        new_statement = current.attest_procedure_source_statements(
            [statement], sources)
        require_old_fields(prev_statement, new_statement,
                           f"optional_claim[{index}]")

    # Paired run on the same CPU/process without touching private NAV source.
    iterations = 70
    before = time.perf_counter()
    for _ in range(iterations):
        for sources, gold in examples:
            old.attest_structured_source_claims(gold["expected"], sources)
    old_s = time.perf_counter() - before
    before = time.perf_counter()
    for _ in range(iterations):
        for sources, gold in examples:
            current.attest_structured_source_claims(gold["expected"], sources)
    new_s = time.perf_counter() - before
    slowdown = new_s / old_s if old_s else float("inf")
    # A generous regression threshold, not an SLO: catch catastrophic
    # slowdowns while avoiding false failure on shared CI worker noise.
    assert slowdown < 15, "Large source-claim processing regression"
    print(json.dumps({
        "status": "DEPLOYED_SOURCE_CLAIM_PARITY_VERIFIED",
        "baseline_sha": DEPLOYED_SOURCE_SHA,
        "source_cases": len(examples),
        "previously_verified_outputs_preserved": True,
        "source_claim_evaluations": len(examples) * iterations,
        "old_elapsed_ms": round(old_s * 1000, 2),
        "new_elapsed_ms": round(new_s * 1000, 2),
        "relative_time": round(slowdown, 2),
        "private_nav_source_read": False,
        "semantic_answer_quality_accepted": False,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
