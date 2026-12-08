from __future__ import annotations

import json
from pathlib import Path

from nav_ai.analysis import ingest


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


def test_zip_parser_reads_nested_per_object_source_directories(tmp_path):
    import zipfile
    from nav_ai.analysis.parser import parse_zip

    archive = tmp_path / "datascrip.zip"
    members = {
        "codeunit/Codeunit60000.txt": "OBJECT Codeunit 60000 Test\\n{\\n}\\n",
        "page/Page46.txt": "OBJECT Page 46 Customer Card\\n{\\n}\\n",
        "report/Report50000.txt": "OBJECT Report 50000 Test Report\\n{\\n}\\n",
        "table/Table36.txt": "OBJECT Table 36 Sales Header\\n{\\n}\\n",
        "xmlport/XMLport50000.txt": "OBJECT XMLport 50000 Test Import\\n{\\n}\\n",
    }
    with zipfile.ZipFile(archive, "w") as zf:
        for member, payload in members.items():
            zf.writestr(member, payload)

    objects = parse_zip(archive)
    assert {(obj["object"]["type"], obj["object"]["id"]) for obj in objects} == {
        ("Codeunit", 60000), ("Page", 46), ("Report", 50000),
        ("Table", 36), ("XMLport", 50000),
    }
    assert {obj["source"]["zip_member"] for obj in objects} == set(members)


def test_zip_objects_keep_individual_hash_and_member_hash(tmp_path):
    import hashlib
    import zipfile
    from nav_ai.analysis.parser import parse_zip

    archive = tmp_path / "objects.zip"
    payload = (
        "OBJECT Codeunit 101 First Object\n{\n}\n"
        "OBJECT Codeunit 102 Second Object\n{\n}\n"
    ).encode("utf-8")
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("objects.txt", payload)

    objects = parse_zip(archive)
    assert len(objects) == 2
    assert objects[0]["source"]["sha256"] != objects[1]["source"]["sha256"]
    expected_member_hash = hashlib.sha256(payload).hexdigest()
    assert all(obj["source"]["member_sha256"] == expected_member_hash for obj in objects)
