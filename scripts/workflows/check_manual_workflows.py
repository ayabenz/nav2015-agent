#!/usr/bin/env python3
"""Offline validation: all GitHub Actions must be manual-only.

Run before committing ANY workflow changes. Does not trigger GitHub Actions.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

WORKFLOWS = Path(".github/workflows")
MANUAL = {"workflow_dispatch", "workflow_call"}
DISPATCH = re.compile(
    r"createWorkflowDispatch|\bgh workflow run\b|workflow_dispatches"
    r"|repository_dispatch|gh api.*dispatches", re.IGNORECASE
)


def audit(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    errors: list[str] = []
    start = next((i for i, line in enumerate(lines)
                  if re.match(r"^(?:on|\"on\"|'on')\s*:", line)), -1)
    if start < 0:
        return ["missing top-level on event"]
    end = start + 1
    while end < len(lines) and (
        not lines[end].strip() or lines[end][0] in " \t#"
    ):
        end += 1
    header = lines[start].split(":", 1)[1].strip()
    if header and not header.startswith("#"):
        events = {event.strip() for event in
                  header.strip("[]").split(",") if event.strip()}
    else:
        events = {m.group(1) for line in lines[start + 1:end]
                  if (m := re.match(r"^  ([\w-]+):", line))}
    unexpected = events - MANUAL
    if unexpected:
        errors.append("automatic event(s): " + ", ".join(sorted(unexpected)))
    if "workflow_dispatch" not in events:
        errors.append("missing workflow_dispatch manual trigger")
    # Downstream workflow dispatch can occur in a manually invoked job;
    # it must also be disabled to avoid hidden pipeline cascades.
    for i, line in enumerate(lines):
        if not DISPATCH.search(line):
            continue
        step = next((n for n in range(i, -1, -1)
                     if re.match(r"^      - (?:name|uses):", lines[n])), -1)
        if step < 0:
            errors.append(f"unscoped downstream dispatch at line {i+1}")
            continue
        guard = any(re.match(
            r"^        if:\s*\$\{\{\s*false\s*\}\}", lines[n])
            for n in range(step + 1, i))
        if not guard:
            errors.append(f"unguarded downstream workflow dispatch at line {i+1}")
    return errors


def main() -> int:
    if not WORKFLOWS.is_dir():
        print(f"Missing workflow directory: {WORKFLOWS}", file=sys.stderr)
        return 2
    files = sorted((*WORKFLOWS.glob("*.yml"), *WORKFLOWS.glob("*.yaml")))
    problems = [(path, issue) for path in files for issue in audit(path)]
    for path, issue in problems:
        print(f"{path}: {issue}", file=sys.stderr)
    print(f"Manual workflow policy: {len(files)} files checked, "
          f"{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
