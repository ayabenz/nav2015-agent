"""Source-bound graph manifest regression tests; no candidate tracing."""
import hashlib
import json
import sqlite3
import zipfile

from nav_ai.analysis.depgraph import write_graph_manifest


def _digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _verify(graph, source, manifest):
    evidence = json.loads(manifest.read_text(encoding="utf-8"))
    return (evidence.get("schema_version") == 1
            and evidence.get("graph_sha256") == _digest(graph)
            and evidence.get("source_zip_sha256") == _digest(source))


def test_graph_manifest_binds_exact_source_and_graph_bytes(tmp_path):
    graph = tmp_path / "depgraph.db"
    source = tmp_path / "datascrip.zip"
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE procedures(node TEXT)")
    with zipfile.ZipFile(source, "w") as archive:
        archive.writestr("codeunit/Codeunit80.txt", "OBJECT Codeunit 80 Sales-Post")
    manifest = tmp_path / "depgraph_manifest.json"
    record = write_graph_manifest(graph, source, manifest)
    assert record["graph_sha256"] == _digest(graph)
    assert record["source_zip_sha256"] == _digest(source)
    assert _verify(graph, source, manifest)
    with sqlite3.connect(graph) as db:
        db.execute("INSERT INTO procedures VALUES ('Codeunit 80.Post')")
    assert not _verify(graph, source, manifest)
    write_graph_manifest(graph, source, manifest)
    assert _verify(graph, source, manifest)
    with zipfile.ZipFile(source, "a") as archive:
        archive.writestr("codeunit/Codeunit90.txt", "OBJECT Codeunit 90 Purch.-Post")
    assert not _verify(graph, source, manifest)


def test_graph_manifest_rejects_missing_or_non_zip_source(tmp_path):
    graph = tmp_path / "depgraph.db"
    graph.write_bytes(b"fixture")
    source = tmp_path / "datascrip.zip"
    import pytest
    with pytest.raises(ValueError):
        write_graph_manifest(graph, source)
    source.write_bytes(b"not a ZIP")
    with pytest.raises(ValueError):
        write_graph_manifest(graph, source)
