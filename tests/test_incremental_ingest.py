from __future__ import annotations

import json
from pathlib import Path

from nav_ai import ingest


def _parsed(path: Path, object_id: int, source_hash: str) -> dict:
    return {
        "object": {
            "type": "Codeunit", "id": object_id, "name": f"CU {object_id}",
            "modified": "", "date": "", "version_list": "",
        },
        "fields": [], "keys": [], "controls": [], "actions": [],
        "procedures": [], "variables": [], "triggers": [], "dependencies": [],
        "source": {"file": path.name, "sha256": source_hash},
    }


def test_incremental_ingest_reuses_unchanged_files_and_reports_deltas(tmp_path, monkeypatch):
    source = tmp_path / "input"
    output = tmp_path / "parsed"
    snapshots = tmp_path / "snapshots"
    source.mkdir()
    a = source / "a.txt"
    b = source / "b.txt"
    a.write_text("A-v1", encoding="utf-8")
    b.write_text("B-v1", encoding="utf-8")

    calls: list[str] = []

    def fake_parse(path: Path):
        calls.append(path.name)
        raw = path.read_bytes()
        object_id = {"a.txt": 1, "b.txt": 2, "c.txt": 3}[path.name]
        return _parsed(path, object_id, __import__("hashlib").sha256(raw).hexdigest())

    monkeypatch.setattr(ingest, "parse_file", fake_parse)
    first = ingest.ingest_directory(source, output, snapshots)
    assert first["object_count"] == 2
    assert set(calls) == {"a.txt", "b.txt"}
    assert first["incremental"]["added_objects"] == ["Codeunit:1", "Codeunit:2"]

    calls.clear()
    second = ingest.ingest_directory(source, output, snapshots)
    assert second["object_count"] == 2
    assert calls == []
    assert second["incremental"]["reused_files"] == ["a.txt", "b.txt"]
    assert second["incremental"]["unchanged_objects"] == ["Codeunit:1", "Codeunit:2"]

    calls.clear()
    a.write_text("A-v2", encoding="utf-8")
    b.unlink()
    c = source / "c.txt"
    c.write_text("C-v1", encoding="utf-8")
    third = ingest.ingest_directory(source, output, snapshots)
    assert calls == ["a.txt", "c.txt"]
    assert third["object_count"] == 2
    assert third["incremental"]["changed_objects"] == ["Codeunit:1"]
    assert third["incremental"]["added_objects"] == ["Codeunit:3"]
    assert third["incremental"]["removed_objects"] == ["Codeunit:2"]


def test_full_mode_reparses_all_files(tmp_path, monkeypatch):
    source = tmp_path / "input"
    source.mkdir()
    (source / "a.txt").write_text("A", encoding="utf-8")
    output, snapshots = tmp_path / "parsed", tmp_path / "snapshots"
    calls: list[str] = []

    def fake_parse(path: Path):
        calls.append(path.name)
        import hashlib
        return _parsed(path, 7, hashlib.sha256(path.read_bytes()).hexdigest())

    monkeypatch.setattr(ingest, "parse_file", fake_parse)
    ingest.ingest_directory(source, output, snapshots)
    calls.clear()
    result = ingest.ingest_directory(source, output, snapshots, mode="full")
    assert calls == ["a.txt"]
    assert result["mode"] == "full"
    assert result["incremental"]["added_objects"] == []


def test_parser_version_change_invalidates_incremental_cache(tmp_path, monkeypatch):
    source = tmp_path / "input"
    source.mkdir()
    (source / "a.txt").write_text("A", encoding="utf-8")
    output, snapshots = tmp_path / "parsed", tmp_path / "snapshots"
    calls: list[str] = []

    def fake_parse(path: Path):
        calls.append(path.name)
        import hashlib
        return _parsed(path, 9, hashlib.sha256(path.read_bytes()).hexdigest())

    monkeypatch.setattr(ingest, "parse_file", fake_parse)
    ingest.ingest_directory(source, output, snapshots)
    calls.clear()
    monkeypatch.setattr(ingest, "PARSER_VERSION", "test-parser-version-change")
    result = ingest.ingest_directory(source, output, snapshots)
    assert calls == ["a.txt"]
    assert result["cache_compatible"] is False
    assert result["incremental"]["unchanged_objects"] == ["Codeunit:9"]
