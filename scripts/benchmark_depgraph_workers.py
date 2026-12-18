"""Same-runner, cold per-object scan benchmark for 4/6/8 processes.

Runs the same real Datascrip objects, same source and diff, one Python process
on one GitHub runner. No cache writes, no downstream dispatch.
"""
from __future__ import annotations
import argparse
import contextlib
import hashlib
import io
import json
import os
import platform
import sqlite3
import time
from pathlib import Path

from nav_ai.analysis import depgraph
from nav_ai.analysis import semantic_diff as n

TABLES = ("objects", "procedures", "edges", "table_usage", "custom_to_standard")

def benchmark(out: Path) -> dict:
    source = Path("data/input/datascrip/datascrip.zip")
    report = Path("reports/datascrip/NAV_Semantic_Source_Diff_Report_v3.xlsx")
    assert source.is_file() and report.is_file(), "Real source/diff evidence required"
    source_sha = hashlib.sha256(source.read_bytes()).hexdigest()
    change, added, modified = depgraph.parse_diff(report)
    start = time.perf_counter()
    original = n.load_original("data/input/original")
    company = n.load_company("data/input/datascrip")
    loading = time.perf_counter() - start
    print(f"Real source loaded once in {loading:.3f}s; company={len(company)} baseline={len(original)}", flush=True)
    info = {"source_zip_sha256": source_sha,
            "diff_sha256": hashlib.sha256(report.read_bytes()).hexdigest(),
            "cpu_count": os.cpu_count(),
            "runner": platform.platform(),
            "loading_seconds": round(loading, 3),
            "runs": []}
    expected = None
    # No cache directory and no per-object reuse: all objects recomputed.
    for workers in (4, 6, 8):
        capture = io.StringIO()
        start = time.perf_counter()
        with contextlib.redirect_stdout(capture):
            result = depgraph.analyze(original, company, change, added, modified,
                                      workers=workers, cache_dir=None)
        seconds = time.perf_counter() - start
        phases = capture.getvalue()
        print(phases, end="", flush=True)
        # Canonical sorted row fingerprint independent of dict/worker ordering.
        evidence = {}
        for table, field in zip(TABLES, ("objects", "procs", "edges", "usage", "c2s")):
            rows = sorted(tuple(row) for row in result[field])
            digest = hashlib.sha256(json.dumps(rows, ensure_ascii=False,
                                               sort_keys=True, separators=(",", ":")).encode()).hexdigest()
            evidence[table] = {"rows": len(rows), "sha256": digest}
        if expected is None:
            expected = evidence
        else:
            if evidence != expected:
                raise RuntimeError(f"{workers}-worker graph differs from 4-worker canonical output")
        observation = {"workers": workers, "analyze_seconds": round(seconds, 3),
                       "tables": evidence, "exact": True}
        info["runs"].append(observation)
        print(f"BENCHMARK workers={workers} analyze={seconds:.3f}s exact=True", flush=True)
        del result
    fastest = min(info["runs"], key=lambda r: r["analyze_seconds"])
    info["fastest_observed_workers"] = fastest["workers"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(info, indent=2, sort_keys=True)+"\n")
    print(f"FASTEST observed same-runner workers={fastest['workers']}", flush=True)
    return info

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="benchmark-4-6-8.json")
    args = ap.parse_args()
    benchmark(Path(args.output))
