from __future__ import annotations

import json
import subprocess
import sys
import zipfile
from pathlib import Path


def _write_source_archive(path: Path, comment: bytes) -> None:
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("AllObjects.txt", "OBJECT Codeunit 1 Example\\nPROPERTIES\\n{\\n}\\n")
        archive.comment = comment


def test_unchanged_objects_still_publish_current_plan(tmp_path: Path) -> None:
    base_zip = tmp_path / "base.zip"
    head_zip = tmp_path / "head.zip"
    _write_source_archive(base_zip, b"base archive")
    _write_source_archive(head_zip, b"head archive")
    plan_path = tmp_path / "reports" / "selective_regeneration_plan.json"

    subprocess.run(
        [
            sys.executable,
            "scripts/selective_report_regeneration.py",
            "--base-zip", str(base_zip),
            "--head-zip", str(head_zip),
            "--depgraph", str(tmp_path / "not-built.db"),
            "--base-source-commit", "base-commit",
            "--head-source-commit", "head-commit",
            "--reports", str(tmp_path / "reports"),
            "--plan", str(plan_path),
            "--execute",
        ],
        check=True,
        capture_output=True,
        text=True,
    )

    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    assert plan["schema"] == 2
    assert plan["base_source_commit"] == "base-commit"
    assert plan["head_source_commit"] == "head-commit"
    assert plan["changed_objects"] == []
    assert plan["affected_objects"] == []
    assert plan["source_object_count"] == 1
