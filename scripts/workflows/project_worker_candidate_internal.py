#!/usr/bin/env python3
"""Publish the immutable, full-fidelity Worker-native candidate SQLite separately.

The original candidate-result ZIP remains the canonical recovery container;
this projection is a byte-identical copy of its native object-detail SQLite.
MCP uses a separately filtered/compressed projection.
"""
import argparse
import hashlib
import json
import re
import shutil
import sqlite3
from pathlib import Path

from native_candidate_sqlite import write_detail


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def project(source_dir: Path, candidate: str, destination: Path, *, allow_json_for_non_graph=False):
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate).strip("._-")
    if not slug or destination.exists():
        raise ValueError("Invalid internal candidate identity or existing artifact")
    src = source_dir / "objects" / (slug + ".sqlite")
    fallback = source_dir / "objects" / (slug + ".json")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if src.is_file():
        shutil.copyfile(src, destination)
    elif allow_json_for_non_graph and fallback.is_file():
        # Non-call-graph/unavailable objects do not have an analyzer-native
        # SQLite writer. Preserve their full structural record, never a report stub.
        with fallback.open(encoding="utf-8") as stream:
            data = json.load(stream)
        if not isinstance(data, dict):
            raise ValueError("Internal non-graph source is not a JSON object")
        write_detail(destination, data)
    elif allow_json_for_non_graph and (source_dir / "objects" / (slug + ".md")).is_file():
        report = (source_dir / "objects" / (slug + ".md"))
        write_detail(destination, {"structural_report": report.read_text(encoding="utf-8")})
    else:
        raise ValueError("Missing native internal SQLite for call-graph candidate: " + candidate)
    with sqlite3.connect(destination.resolve().as_uri() + "?mode=ro", uri=True) as db:
        if db.execute("PRAGMA quick_check").fetchone() != ("ok",):
            raise ValueError("Internal candidate SQLite failed integrity check")
        schema = db.execute("PRAGMA user_version").fetchone()[0]
        if schema not in (1, 2):
            raise ValueError("Unexpected native candidate SQLite schema")
        names = {row[0] for row in db.execute("SELECT name FROM fields")}
        if not names:
            raise ValueError("Empty internal candidate SQLite")
    if src.is_file() and digest(src) != digest(destination):
        raise ValueError("Internal native projection changed the original bytes")
    receipt = {
        "candidate_id": candidate, "projection_version": 1,
        "source_kind": "native" if src.is_file() else "non_graph_json",
        "sqlite_schema_version": schema, "sqlite_sha256": digest(destination),
        "sqlite_bytes": destination.stat().st_size,
        "field_count": len(names),
        "includes_internal_fields": True,
    }
    destination.with_suffix(".receipt.json").write_text(
        json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--candidate", required=True)
    parser.add_argument("--destination", type=Path, required=True)
    parser.add_argument("--allow-json-for-non-graph", action="store_true")
    args = parser.parse_args()
    print("WORKER_NATIVE_INTERNAL_PASS", json.dumps(project(
        args.source_dir, args.candidate, args.destination,
        allow_json_for_non_graph=args.allow_json_for_non_graph), sort_keys=True), flush=True)
