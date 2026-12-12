import json
import sqlite3
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/workflows"))
import restore_generation_graph as graph

@pytest.fixture
def bundle(tmp_path, monkeypatch):
    root = tmp_path / "root"
    source = root / "data/input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    source.write_bytes(b"source fixture")
    bundle = tmp_path / "bundle"
    db = bundle / "data/depgraph/datascrip/depgraph.db"
    db.parent.mkdir(parents=True)
    with sqlite3.connect(db) as conn:
        for table in ("objects", "procedures", "edges", "table_usage", "custom_to_standard"):
            conn.execute(f"CREATE TABLE {table} (id INTEGER)")
    manifest = bundle / "data/analysis-index-manifest.json"
    manifest.write_text(json.dumps({"schema_version": 1, "company": "datascrip",
        "source_fingerprint": "source", "analyzer_fingerprint": "analyzer",
        "artifacts": {"dependency_graph": {"source_fingerprint": "source",
        "sha256": graph.digest(db.read_bytes())}}}))
    monkeypatch.setattr(graph, "calculate_source_fingerprint", lambda: "source")
    monkeypatch.setattr(graph, "calculate_analyzer_fingerprint", lambda: "analyzer")
    return root, bundle, db, manifest

def test_restore_verified_graph(bundle):
    root, folder, db, _ = bundle
    graph.restore(folder, root)
    target = root / "data/depgraph/datascrip/depgraph.db"
    assert target.read_bytes() == db.read_bytes()
    receipt = json.loads(target.with_name("depgraph_manifest.json").read_text())
    assert receipt["graph_sha256"] == graph.digest(db.read_bytes())
    assert receipt["source_zip_sha256"] == graph.digest(b"source fixture")

@pytest.mark.parametrize("field", ["source_fingerprint", "analyzer_fingerprint"])
def test_restore_rejects_stale_identity(bundle, field):
    root, folder, _, manifest = bundle
    data = json.loads(manifest.read_text())
    data[field] = "stale"
    manifest.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="stale graph"):
        graph.restore(folder, root)
    assert not (root / "data/depgraph/datascrip/depgraph.db").exists()

def test_restore_rejects_corrupt_payload(bundle):
    root, folder, db, _ = bundle
    db.write_bytes(b"corrupt")
    with pytest.raises(ValueError, match="checksum"):
        graph.restore(folder, root)

def test_restore_rejects_incomplete_schema(bundle):
    root, folder, db, manifest = bundle
    with sqlite3.connect(db) as conn:
        conn.execute("DROP TABLE edges")
    data = json.loads(manifest.read_text())
    data["artifacts"]["dependency_graph"]["sha256"] = graph.digest(db.read_bytes())
    manifest.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="incomplete graph schema"):
        graph.restore(folder, root)
