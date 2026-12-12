"""Restore only a graph bound to the pinned analysis inputs."""
import json
from pathlib import Path
import shutil
import sqlite3
import sys
from knowledge_lifecycle import digest, calculate_source_fingerprint, calculate_analyzer_fingerprint
from knowledge_generation import atomic_json

def restore(bundle, root=Path(".")):
    bundle, root = Path(bundle), Path(root)
    manifest = json.loads((bundle / "data/analysis-index-manifest.json").read_text())
    if (manifest.get("schema_version") != 1 or manifest.get("company") != "datascrip"
            or manifest.get("source_fingerprint") != calculate_source_fingerprint()
            or manifest.get("analyzer_fingerprint") != calculate_analyzer_fingerprint()):
        raise ValueError("stale graph input identity")
    relative = Path("data/depgraph/datascrip/depgraph.db")
    graph = bundle / relative
    record = manifest["artifacts"]["dependency_graph"]
    actual = digest(graph.read_bytes())
    if record.get("sha256") != actual or record.get("source_fingerprint") != manifest["source_fingerprint"]:
        raise ValueError("graph checksum or source mismatch")
    with sqlite3.connect(graph.resolve().as_uri() + "?mode=ro", uri=True) as db:
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("invalid graph database")
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not {"objects", "procedures", "edges", "table_usage", "custom_to_standard"} <= tables:
            raise ValueError("incomplete graph schema")
    target = root / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".staging")
    shutil.copyfile(graph, temporary)
    if digest(temporary.read_bytes()) != actual:
        raise ValueError("graph copy mismatch")
    temporary.replace(target)
    source = root / "data/input/datascrip/datascrip.zip"
    atomic_json(target.with_name("depgraph_manifest.json"), {
        "schema_version": 1, "graph_sha256": actual,
        "source_zip_sha256": digest(source.read_bytes()),
        "source_fingerprint": manifest["source_fingerprint"],
        "analyzer_fingerprint": manifest["analyzer_fingerprint"],
        "producer": "verified_incremental_analysis_index_bundle",
    })

if __name__ == "__main__":
    restore(sys.argv[1])
