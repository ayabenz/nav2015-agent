from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

from scripts.tests.nav_source_object_cache import build, verify


def test_source_object_cache_build_preserves_line_numbers_and_verifies(tmp_path: Path):
    source = tmp_path / "datascrip.zip"
    content = (
        "OBJECT Codeunit 1 First\n"
        "{\n"
        "  PROCEDURE Run();\n"
        "}\n"
        "OBJECT Table 2 Second\n"
        "{\n"
        "}\n"
    )
    with zipfile.ZipFile(source, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("AllObjects.txt", content)

    expected_sha = hashlib.sha256(source.read_bytes()).hexdigest()
    cache_dir = tmp_path / "source-cache"
    build(source, cache_dir, expected_sha, "a" * 40)

    manifest = json.loads((cache_dir / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["complete"] is True
    assert manifest["object_count"] == 2
    assert [item["source_line"] for item in manifest["objects"]] == [1, 5]
    assert all(item["source_line_count"] == 7 for item in manifest["objects"])
    verify(cache_dir, expected_sha)


def test_source_object_cache_uses_incremental_line_accounting():
    source = Path("scripts/tests/nav_source_object_cache.py").read_text(encoding="utf-8")
    assert "last_line_offset = 0" in source
    assert "current_source_line += normalized.count" in source
    assert "normalized.count(\"\\n\", 0, match.start())" not in source
