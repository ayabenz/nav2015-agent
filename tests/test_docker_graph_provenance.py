"""Exercise the Dockerfile graph provenance guard without rebuilding images."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


def _guard():
    dockerfile = (Path(__file__).resolve().parents[1] / "Dockerfile").read_text()
    line = next(line for line in dockerfile.splitlines()
                if line.startswith('RUN python -c ') and "Docker graph provenance:" in line)
    # Docker RUN uses double quotes around a Python -c script with single-quoted literals.
    match = re.fullmatch(r'RUN python -c "(.*)"', line)
    assert match, "Docker provenance guard missing"
    return match.group(1)


def _fixture(tmp_path, with_manifest=True):
    graph = tmp_path / "data/depgraph/datascrip/depgraph.db"
    source = tmp_path / "data/input/datascrip/datascrip.zip"
    graph.parent.mkdir(parents=True)
    source.parent.mkdir(parents=True)
    graph.write_bytes(b"graph-fixture")
    source.write_bytes(b"source-fixture")
    if with_manifest:
        manifest = graph.with_name("depgraph_manifest.json")
        manifest.write_text(json.dumps({
            "schema_version": 1,
            "graph_sha256": hashlib.sha256(graph.read_bytes()).hexdigest(),
            "source_zip_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        }))
    return graph, source


def _run(tmp_path):
    return subprocess.run([sys.executable, "-c", _guard()], cwd=tmp_path,
                          text=True, capture_output=True)


def test_docker_guard_accepts_matching_graph_and_source(tmp_path):
    _fixture(tmp_path)
    result = _run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert "verified" in result.stdout


def test_docker_guard_rejects_source_tampering(tmp_path):
    _, source = _fixture(tmp_path)
    source.write_bytes(b"changed")
    assert _run(tmp_path).returncode != 0


def test_docker_guard_rejects_graph_tampering(tmp_path):
    graph, _ = _fixture(tmp_path)
    graph.write_bytes(b"changed")
    assert _run(tmp_path).returncode != 0


def test_docker_guard_explicitly_labels_legacy_unbound(tmp_path):
    _fixture(tmp_path, with_manifest=False)
    result = _run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert "legacy unbound" in result.stdout
