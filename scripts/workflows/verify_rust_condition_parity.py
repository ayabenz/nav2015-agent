#!/usr/bin/env python3
"""Strict Rust/Python condition AST comparison, including real Codeunit 80 conditions."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from nav_ai.analysis.control_flow import analyze_control_flow
from nav_ai.analysis.condition_expression import normalize_condition_expression
from verify_rust_receiver_calls import source_block


def iter_conditions(nodes):
    for node in nodes:
        if not isinstance(node, dict):
            continue
        if node.get("type") == "if" and isinstance(node.get("condition"), str):
            yield node["condition"]
        for key in ("children", "true_branch", "false_branch", "default"):
            child = node.get(key)
            if isinstance(child, list):
                yield from iter_conditions(child)
            elif isinstance(child, dict):
                yield from iter_conditions([child])
        for arm in node.get("arms", []):
            body = arm.get("body")
            if isinstance(body, dict):
                yield from iter_conditions([body])
            elif isinstance(body, list):
                yield from iter_conditions(body)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    source = source_block(args.source, "Codeunit", 80)
    flow = analyze_control_flow(source)
    samples = list(dict.fromkeys(iter_conditions(flow.get("nodes", []))))
    samples += [
        "NOT (A = 1 OR B IN [1, 2])",
        "A <> B AND C = TRUE",
        "Rec.\"Posting Date\" <> 0D",
        "A IN [1,2,3]",
        "(A = 1)",
        "A OR B AND C",
        "''",
        "",
        "FALSE",
    ]
    checked = 0
    mismatches = []
    try:
        for expression in samples:
            if not expression.isascii():
                continue
            os.environ["NAV_CONDITION_ANALYSIS_BACKEND"] = "python"
            expected = normalize_condition_expression(expression)
            os.environ["NAV_CONDITION_ANALYSIS_BACKEND"] = "rust"
            actual = normalize_condition_expression(expression)
            checked += 1
            if expected != actual:
                mismatches.append({"condition": expression, "python": expected, "rust": actual})
                if len(mismatches) >= 10:
                    break
    finally:
        os.environ.pop("NAV_CONDITION_ANALYSIS_BACKEND", None)
    report = {"object": "Codeunit 80", "checked": checked, "mismatch_count": len(mismatches),
              "mismatch_examples": mismatches, "matched": not mismatches,
              "source_condition_count": len(samples) - 9}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"checked": checked, "mismatch_count": len(mismatches)}))
    if not checked or mismatches:
        raise SystemExit("Native condition AST parity check failed")


if __name__ == "__main__":
    main()
