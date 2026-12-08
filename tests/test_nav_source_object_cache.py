from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

from scripts import nav_source_object_cache
from scripts.nav_source_object_cache import build, verify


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


def test_source_object_cache_reads_foldered_per_object_archive(tmp_path: Path):
    source = tmp_path / "datascrip.zip"
    members = {
        "codeunit/Codeunit60000.txt": (
            "OBJECT Codeunit 60000 Test\\n{\\n  CODE\\n  {\\n  }\\n}\\n"
        ),
        "page/Page46.txt": (
            "OBJECT Page 46 Customer Card\\n{\\n  PROPERTIES\\n  {\\n  }\\n}\\n"
        ),
        "report/Report50000.txt": (
            "OBJECT Report 50000 Test Report\\n{\\n}\\n"
        ),
        "table/Table36.txt": (
            "OBJECT Table 36 Sales Header\\n{\\n}\\n"
        ),
        "xmlport/XMLport50000.txt": (
            "OBJECT XMLport 50000 Test Import\\n{\\n}\\n"
        ),
    }
    with zipfile.ZipFile(source, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, content in members.items():
            archive.writestr(name, content)

    expected_sha = hashlib.sha256(source.read_bytes()).hexdigest()
    cache_dir = tmp_path / "source-cache"
    build(source, cache_dir, expected_sha, "b" * 40)

    manifest = json.loads((cache_dir / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["object_count"] == len(members)
    assert manifest["txt_member_count"] == len(members)
    assert {record["source_member"] for record in manifest["objects"]} == set(members)
    assert {(record["type"], record["id"]) for record in manifest["objects"]} == {
        ("Codeunit", 60000), ("Page", 46), ("Report", 50000),
        ("Table", 36), ("XMLport", 50000),
    }
    assert all(record["source_line"] == 1 for record in manifest["objects"])
    assert all((cache_dir / record["path"]).is_file() for record in manifest["objects"])
    verify(cache_dir, expected_sha)


def test_source_object_cache_uses_incremental_line_accounting():
    assert nav_source_object_cache.ROOT == Path(__file__).resolve().parents[1]
    source = Path("scripts/nav_source_object_cache.py").read_text(encoding="utf-8")
    assert "last_line_offset = 0" in source
    assert "current_source_line += normalized.count" in source
    assert "normalized.count(\"\\n\", 0, match.start())" not in source
