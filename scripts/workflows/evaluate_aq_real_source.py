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
    # Acceptance for the precise reported failure: no canonical BPR is required
    # when an independently verified source contains temporal stocktake rules.
    from nav_ai.source_process_fallback import recover_question_from_source
    stocktake = recover_question_from_source(
        "kapan pengecekan stocktake dilakukan?",
        data_dir="data", results_dir="reports/datascrip/business_process",
        max_source_reads=3,
    )
    temporal = (stocktake or {}).get("source_answer", {}).get("conditional_time_evidence", [])
    if not stocktake or stocktake["status"] != "partial_source_evidence" or not temporal:
        raise SystemExit("AQ_STOCKTAKE_TEMPORAL_FALLBACK_NOT_FOUND")
    if not any(t["field"].casefold() == "start date" for t in temporal) or not any(
        t["field"].casefold() == "end date" for t in temporal
    ):
        raise SystemExit("AQ_STOCKTAKE_DATE_BOUNDARIES_MISSING")
    if any(t["execution_verified"] for t in temporal) or stocktake["answer_ready"]:
        raise SystemExit("AQ_STOCKTAKE_RUNTIME_OVERCLAIM")
    print("AQ_REAL_SOURCE_STOCKTAKE_TEMPORAL_FALLBACK_PASS")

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
