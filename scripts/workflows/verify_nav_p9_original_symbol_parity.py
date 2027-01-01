"""Original-source P9 proof: compare staged incremental symbol index to full build.

All mutations are local to a TemporaryDirectory. Only SHA/count/timing metrics
are exposed, never private source or object identifiers.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sqlite3
import tempfile
import time
import zipfile
from pathlib import Path

from nav_ai.analysis.search import build_index
from scripts.workflows.build_knowledge_generation import refresh_search


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for b in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(b)
    return h.hexdigest()


def inject_one_comment(original, target):
    # Original NAV C/AL exports often use CRLF. Preserve line positions.
    source_pat = re.compile(r"(?mi)^([ \t]*BEGIN)[ \t]*(?=\r?$)")
    altered = False
    with zipfile.ZipFile(original) as inp, zipfile.ZipFile(target, "w") as out:
        for info in inp.infolist():
            raw = inp.read(info)
            if not altered and info.filename.lower().endswith((".txt", ".cal")):
                text = raw.decode("utf-8", "surrogateescape")
                # Only a pure BEGIN line inside a parsed original NAV procedure.
                marker = re.search(r"(?mi)^[ \t]*(?:LOCAL[ \t]+)?PROCEDURE[ \t]+", text)
                if marker:
                    match = source_pat.search(text, marker.end())
                    if match:
                        text = text[:match.end()] + " // synthetic read-only cache proof" + text[match.end():]
                        raw = text.encode("utf-8", "surrogateescape")
                        altered = True
            out.writestr(info, raw)
    if not altered:
        raise ValueError("No original NAV procedure found for source-independent delta test")


def rows_sha(path):
    h = hashlib.sha256()
    with sqlite3.connect(path) as db:
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Invalid symbol SQLite")
        for row in db.execute(
            "SELECT kind,name,num,object_type,object_id,object_name,detail,source_file,line,line_end "
            "FROM symbols ORDER BY object_type,object_id,kind,name,num,source_file,line,line_end"
        ):
            encoded = json.dumps(row, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
            h.update(len(encoded).to_bytes(8, "big"))
            h.update(encoded)
        objects = db.execute(
            "SELECT COUNT(*) FROM (SELECT DISTINCT object_type,object_id FROM symbols)"
        ).fetchone()[0]
    return h.hexdigest(), objects


def verify(original: Path, manifest: Path):
    expected = json.loads(manifest.read_text())
    original_sha = digest(original)
    if expected.get("source_zip_sha256") != original_sha:
        raise ValueError("Original source SHA does not match immutable graph manifest")
    with tempfile.TemporaryDirectory(prefix="p9-real-original-") as t:
        root = Path(t)
        source = root / "data/input/datascrip/datascrip.zip"
        source.parent.mkdir(parents=True)
        shutil.copyfile(original, source)
        producer = root / "src/nav_ai/analysis"
        producer.parent.mkdir(parents=True)
        shutil.copytree(Path(__file__).resolve().parents[2] / "src/nav_ai/analysis", producer)
        started = time.perf_counter()
        baseline = refresh_search(root)
        baseline_seconds = time.perf_counter() - started
        if baseline["action"] != "rebuild":
            raise ValueError("Missing original-source cold baseline")
        updated = root / "single-comment.zip"
        inject_one_comment(source, updated)
        shutil.copyfile(updated, source)
        started = time.perf_counter()
        incremental = refresh_search(root)
        incremental_seconds = time.perf_counter() - started
        if (incremental.get("action") != "incremental"
                or incremental.get("changed") != 1
                or incremental.get("removed") != 0):
            raise ValueError("Unchanged NAV objects were unexpectedly reparsed")
        full = root / "independent-full.sqlite"
        started = time.perf_counter()
        objects, counts, errors = build_index([source], full)
        full_seconds = time.perf_counter() - started
        if errors:
            raise ValueError("Reference full-symbol parser incomplete")
        inc_sha, inc_objects = rows_sha(root / "data/search/datascrip/search.db")
        ref_sha, ref_objects = rows_sha(full)
        if inc_sha != ref_sha or inc_objects != ref_objects or objects != inc_objects:
            raise ValueError("P9 incremental symbol index differs from full reference")
        return {
            "schema": "nav-p9-original-source-symbol-parity-v1",
            "original_source_sha256": original_sha,
            "original_objects": baseline["objects"],
            "changed_objects": incremental["changed"],
            "removed_objects": incremental["removed"],
            "symbol_result_sha256": inc_sha,
            "baseline_seconds": round(baseline_seconds, 3),
            "incremental_seconds": round(incremental_seconds, 3),
            "reference_full_seconds": round(full_seconds, 3),
            "result": "exact_full_index_parity",
            "published": False,
        }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", required=True, type=Path)
    p.add_argument("--source-graph-manifest", required=True, type=Path)
    p.add_argument("--report", required=True, type=Path)
    args = p.parse_args()
    result = verify(args.source, args.source_graph_manifest)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print("NAV_P9_ORIGINAL_SYMBOL_INCREMENTAL_PARITY_VERIFIED", json.dumps(result))


if __name__ == "__main__":
    main()
