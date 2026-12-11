"""Execute the actual incremental restore gate against minimal real SQLite fixtures."""
import hashlib
import json
import os
import sqlite3
import subprocess
import sys
import textwrap
from pathlib import Path


def _restore_script():
    workflow = (Path(__file__).resolve().parents[1]
                / ".github/workflows/nav-incremental-analysis.yml").read_text()
    step = workflow.split("      - name: Validate restored downstream indexes\n", 1)[1]
    step = step.split("      - name: Restore verified source-object cache\n", 1)[0]
    return textwrap.dedent(step.split("          python - <<'PY'\n", 1)[1].split("          PY\n", 1)[0])


def _digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _fixture(tmp_path):
    data = tmp_path / "data"
    source = data / "input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    source.write_bytes(b"source-fixture")
    artifacts = {}
    for name, relative, tables in [
        ("symbol_index", "search/datascrip/search.db", ["symbols"]),
        ("dependency_graph", "depgraph/datascrip/depgraph.db",
         ["objects", "procedures", "edges", "table_usage", "custom_to_standard"]),
    ]:
        db = data / relative
        db.parent.mkdir(parents=True)
        with sqlite3.connect(db) as conn:
            for table in tables:
                conn.execute(f"CREATE TABLE {table}(id INTEGER)")
        artifacts[name] = {"sha256": _digest(db), "source_fingerprint": "test-source"}
    graph_manifest = data / "depgraph/datascrip/depgraph_manifest.json"
    graph_manifest.write_text(json.dumps({
        "schema_version": 1,
        "source_zip_sha256": _digest(source),
        "graph_sha256": artifacts["dependency_graph"]["sha256"],
    }))
    (data / "analysis-index-manifest.json").write_text(json.dumps({
        "schema_version": 1, "company": "datascrip",
        "source_fingerprint": "test-source",
        "analyzer_fingerprint": "test-analyzer",
        "artifacts": artifacts,
    }))
    return source, graph_manifest


def _run(tmp_path):
    output = tmp_path / "output.txt"
    env = dict(os.environ, SOURCE_FINGERPRINT="test-source",
               ANALYZER_FINGERPRINT="test-analyzer", ANALYSIS_MODE="incremental",
               GITHUB_OUTPUT=str(output))
    result = subprocess.run([sys.executable, "-c", _restore_script()],
                            cwd=tmp_path, env=env, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return output.read_text().strip(), result.stdout


def test_restore_gate_accepts_matching_source_bound_graph(tmp_path):
    _fixture(tmp_path)
    output, _ = _run(tmp_path)
    assert output == "reuse=true"


def test_restore_gate_rejects_missing_manifest(tmp_path):
    _, manifest = _fixture(tmp_path)
    manifest.unlink()
    output, detail = _run(tmp_path)
    assert output == "reuse=false"
    assert "manifest" in detail


def test_restore_gate_rejects_changed_source(tmp_path):
    source, _ = _fixture(tmp_path)
    source.write_bytes(b"changed")
    output, detail = _run(tmp_path)
    assert output == "reuse=false"
    assert "checksum mismatch" in detail


def test_restore_gate_rejects_changed_graph_manifest(tmp_path):
    _, manifest = _fixture(tmp_path)
    record = json.loads(manifest.read_text())
    record["graph_sha256"] = "0" * 64
    manifest.write_text(json.dumps(record))
    output, _ = _run(tmp_path)
    assert output == "reuse=false"


def test_restore_gate_rejects_invalid_schema(tmp_path):
    _, manifest = _fixture(tmp_path)
    record = json.loads(manifest.read_text())
    record["schema_version"] = 999
    manifest.write_text(json.dumps(record))
    output, _ = _run(tmp_path)
    assert output == "reuse=false"


def _publish_script():
    workflow = (Path(__file__).resolve().parents[1]
                / ".github/workflows/nav-incremental-analysis.yml").read_text()
    step = workflow.split("      - name: Publish fingerprinted analysis index manifest\n", 1)[1]
    step = step.split("      - name: Verify fingerprinted analysis index manifest JSON\n", 1)[0]
    return textwrap.dedent(step.split("          python - <<'PY'\n", 1)[1].split("          PY\n", 1)[0])


def _publish(tmp_path):
    env = dict(os.environ, SOURCE_FINGERPRINT="test-source",
               ANALYZER_FINGERPRINT="test-analyzer",
               PYTHONPATH=str(Path(__file__).resolve().parents[1] / "src"))
    return subprocess.run([sys.executable, "-c", _publish_script()],
                          cwd=tmp_path, env=env, capture_output=True, text=True)


def test_publication_gate_accepts_matching_source_bound_graph(tmp_path):
    _fixture(tmp_path)
    result = _publish(tmp_path)
    assert result.returncode == 0, result.stderr
    manifest = json.loads((tmp_path / "data/analysis-index-manifest.json").read_text())
    assert manifest["artifacts"]["dependency_graph"]["source_fingerprint"] == "test-source"


def test_publication_gate_rejects_changed_source(tmp_path):
    source, _ = _fixture(tmp_path)
    source.write_bytes(b"changed")
    result = _publish(tmp_path)
    assert result.returncode != 0
    assert "Generated graph provenance" in result.stderr


def test_publication_gate_rejects_changed_graph_manifest(tmp_path):
    _, manifest = _fixture(tmp_path)
    record = json.loads(manifest.read_text())
    record["graph_sha256"] = "0" * 64
    manifest.write_text(json.dumps(record))
    result = _publish(tmp_path)
    assert result.returncode != 0
    assert "Generated graph provenance" in result.stderr
