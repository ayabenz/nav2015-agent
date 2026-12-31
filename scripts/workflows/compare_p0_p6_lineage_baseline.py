#!/usr/bin/env python3
"""Differential P9/P10 non-regression against an immutable verified baseline.

Runs the pre-change source-lineage module against identical synthetic source,
using the *same* shared engine dependencies. The new output must preserve all
old fields and values (strict recursive subset); additive metadata is allowed.
No proprietary NAV source is read and no per-question source map is added.
"""
from __future__ import annotations

import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import types

from nav_ai import source_lineage_explanation as current
from nav_ai.analysis.interprocedural import _object

BASELINE_SHA = "9fbb45f496c519745dfe8b221c3444cfaae250db"
CALLER = """OBJECT Codeunit 73001 Caller
{
  CODE
  {
    VAR
      Worker@10 : Codeunit 73002;
    PROCEDURE Run@1(Input@2 : Decimal);
    VAR
      Amount@3 : Decimal;
    BEGIN
      Amount := Input;
      IF Amount > 0 THEN
        Worker.Check(Amount);
    END;
  }
}"""
CALLEE = """OBJECT Codeunit 73002 Worker
{
  CODE
  {
    PROCEDURE Check@1(VAR Amount@2 : Decimal);
    BEGIN
      IF Amount = 0 THEN ERROR('zero');
      Amount := Amount + 1;
    END;
  }
}"""


def _source_fixture(source, file):
    parsed, block = _object(source, file)
    return {"parsed": parsed, "object_text": block,
            "source_file": file, "source_sha256": "a" * 64,
            "object_line_start": 1}


def _old_module():
    content = subprocess.check_output([
        "git", "show", BASELINE_SHA + ":src/nav_ai/source_lineage_explanation.py"
    ], text=True)
    old = types.ModuleType("nav_ai._p0_p6_original_lineage")
    old.__package__ = "nav_ai"
    exec(compile(content, BASELINE_SHA + "/source_lineage_explanation.py",
                 "exec"), old.__dict__)
    return old


def _contains_without_regression(previous, after, location="root"):
    if isinstance(previous, dict):
        assert isinstance(after, dict), location
        for key, value in previous.items():
            assert key in after, f"Missing existing field: {location}.{key}"
            _contains_without_regression(
                value, after[key], f"{location}.{key}")
    elif isinstance(previous, list):
        assert isinstance(after, list) and len(previous) == len(after), location
        for i, value in enumerate(previous):
            _contains_without_regression(value, after[i], f"{location}[{i}]")
    else:
        assert previous == after, (
            f"Existing value changed at {location}: "
            + repr(previous)[:140] + " != " + repr(after)[:140])


def main():
    old = _old_module()
    source = {
        "Codeunit 73001": _source_fixture(CALLER, "caller.txt"),
        "Codeunit 73002": _source_fixture(CALLEE, "callee.txt"),
    }
    def resolve(root, company, target):
        return source[target.split(".", 1)[0]]
    old._resolve_object = resolve
    current._resolve_object = resolve
    cases = [
        {"focus_symbol": "Amount"},
        {"caller_target": "Codeunit73001.Run", "focus_symbol": "Amount"},
    ]
    targets = ["Codeunit73001.Run", "Codeunit73002.Check"]
    counts = []
    for target, opts in zip(targets, cases):
        before = old.explain_nav_procedure_lineage("fixture", target, **opts)
        after = current.explain_nav_procedure_lineage("fixture", target, **opts)
        _contains_without_regression(before, after)
        counts.append({
            "old_key_count": len(before),
            "new_key_count": len(after),
            "existing_fields_preserved": True,
            "runtime_verified": False,
        })
    print(json.dumps({
        "status": "IMMUTABLE_SOURCE_LINEAGE_CONTRACT_NONREGRESSION",
        "baseline_sha": BASELINE_SHA,
        "cases": counts,
        "original_datascrip_source_sent": False,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
