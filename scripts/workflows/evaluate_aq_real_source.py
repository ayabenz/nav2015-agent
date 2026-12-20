"""Real-source universal retrieval acceptance: metadata-only public output.

No source text, procedure identifiers, source paths, candidate contents or
business answers are printed or included in artifacts.
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import resource
import time
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from nav_ai.universal_retrieval import build_source_index, retrieve_universal_evidence

EXPECTED_SHA = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
SOURCE = Path("data/input/datascrip/datascrip.zip")
OUT = Path("aq-real-source-receipt.json")
OBJECT = re.compile(r"^(codeunit|page|table|report|xmlport|query|menusuite)/[A-Za-z]+\d+\.txt$", re.I)
DECL = re.compile(r"\b(?:LOCAL\s+)?PROCEDURE\s+([A-Za-z_]\w*)", re.I)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    actual = digest(SOURCE)
    if actual != EXPECTED_SHA:
        raise SystemExit("SOURCE_ARCHIVE_PROVENANCE_MISMATCH")
    before = time.perf_counter()
    index = build_source_index("data")
    elapsed = time.perf_counter() - before
    if index["status"] != "ready" or index["source_sha256"] != EXPECTED_SHA:
        raise SystemExit("INDEX_PROVENANCE_FAILURE")
    with ZipFile(SOURCE) as archive:
        entries = [n for n in archive.namelist() if OBJECT.fullmatch(n)]
        names = Counter()
        candidates = []
        for entry in entries:
            if archive.getinfo(entry).file_size > 20 * 1024 * 1024:
                continue
            with archive.open(entry) as stream:
                for line in stream:
                    found = DECL.search(line.decode("utf-8-sig", "replace"))
                    if found:
                        name = found.group(1)
                        if len(name) >= 10 and name.lower() not in ("initialization", "validation"):
                            candidates.append((name, entry))
                            names[name.lower()] += 1
    unique = [(name, path) for name, path in candidates if names[name.lower()] == 1]
    rng = random.Random(20261220)
    rng.shuffle(unique)
    samples = unique[:20]
    if len(samples) < 20:
        raise SystemExit("INSUFFICIENT_HOLDOUT_PROCEDURES")
    found = 0
    latencies = []
    for name, expected_path in samples:
        start = time.perf_counter()
        result = retrieve_universal_evidence(name, "data", limit=12, max_hops=2)
        latencies.append((time.perf_counter() - start) * 1000)
        if result["source_sha256"] != EXPECTED_SHA or result["quality"]["source_statements_rejected"]:
            raise SystemExit("SOURCE_LINE_CITATION_FAILURE")
        if any(item["path"] == expected_path for item in result["evidence"]):
            found += 1
    # Two held-out enumeration prompts exercise the intent-specific retrieval
    # branch that plain procedure-name benchmark queries do not reach.
    for question in (
        "Apa saja kondisi yang memblokir dokumen pembelian?",
        "Daftar kode lokasi gudang yang terkait WMS",
    ):
        enumeration = retrieve_universal_evidence(question, "data", limit=12)
        if enumeration["status"] not in ("success", "no_evidence"):
            raise RuntimeError("AQ_ENUMERATION_RETRIEVAL_STATUS:" + enumeration["status"])
        assert enumeration["query_plan"]["requires_enumeration"] is True
    print("AQ_REAL_SOURCE_ENUMERATION_NO_ERROR_PASS")
    # Independent original-source structural oracle: sample arbitrary object
    # graph edges; do not select code paths based on prior user questions.
    from nav_ai.source_graph_walk import walk_original_source_graph
    graph_pool = [entry for entry in entries if entry.startswith("codeunit/")]
    random.Random(20261221).shuffle(graph_pool)
    checked_graph_edges, verified_declared_methods = 0, 0
    with ZipFile(SOURCE) as graph_source:
        for entry in graph_pool[:32]:
            traversal = walk_original_source_graph(
                [entry], data_dir="data", source_archive_sha256=EXPECTED_SHA,
                max_depth=1, max_objects=5, max_edges=80,
            )
            for edge in traversal.get("edges", []):
                if edge.get("target_method_resolution") != "declared_in_target_source":
                    continue
                checked_graph_edges += 1
                target = edge["target_path"]
                if target not in graph_source.namelist():
                    raise SystemExit("AQ_GRAPH_TARGET_MISSING")
                line_no = int(edge["target_method_citation"].rsplit(":", 1)[1])
                with graph_source.open(target) as stream:
                    source_lines = stream.read().decode("utf-8-sig", "replace").splitlines()
                declaration = source_lines[line_no - 1].strip()
                # Intentionally independent from graph's procedure scanner.
                normalized = declaration.upper().split()
                expected_name = edge["method"].upper()
                if not any(
                    chunk.split("(", 1)[0].split("@", 1)[0] == expected_name
                    for chunk in normalized[1:3]
                ) or "PROCEDURE" not in normalized:
                    raise SystemExit("AQ_GRAPH_FALSE_DECLARED_METHOD")
                verified_declared_methods += 1
    if checked_graph_edges == 0:
        raise SystemExit("AQ_GRAPH_REAL_SOURCE_NO_METHOD_EVIDENCE")
    print("AQ_REAL_SOURCE_GRAPH_METHODS",
          verified_declared_methods, "/", checked_graph_edges)

    recall = found / len(samples)
    size = Path(index["index_path"]).stat().st_size
    metrics = {
        "source_sha256": actual,
        "index_sha256": digest(Path(index["index_path"])),
        "indexed_statements": index["records"],
        "source_object_entries": len(entries),
        "index_bytes": size,
        "build_seconds": round(elapsed, 3),
        "holdout_count": len(samples),
        "holdout_recall_at_12": round(recall, 3),
        "p95_query_ms": round(sorted(latencies)[int(0.95 * (len(latencies)-1))], 2),
        "peak_rss_kb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "graph_method_oracle_checked": checked_graph_edges,
        "graph_method_oracle_verified": verified_declared_methods,
        "semantic_business_accuracy": "not_measured",
        "runtime_verified": False,
        "source_claims_unsupported": 0,
    }
    OUT.write_text(json.dumps(metrics, indent=2, sort_keys=True))
    print("AQ_REAL_SOURCE_COUNTS", len(entries), index["records"], len(samples))
    print("AQ_REAL_SOURCE_RECALL_AT_12", metrics["holdout_recall_at_12"])
    print("AQ_REAL_SOURCE_BUILD_S", metrics["build_seconds"])
    print("AQ_REAL_SOURCE_INDEX_BYTES", size)
    print("AQ_REAL_SOURCE_P95_QUERY_MS", metrics["p95_query_ms"])
    print("AQ_REAL_SOURCE_PEAK_RSS_KB", metrics["peak_rss_kb"])
    if recall < 0.75:
        raise SystemExit("AQ_HOLDOUT_RECALL_BELOW_THRESHOLD")


if __name__ == "__main__":
    main()
