#!/usr/bin/env python3
"""Prove canonical SQLite and aggregate metrics for one deterministic shard of an immutable Hardened run.

No candidate is retraced. Every outer GitHub artifact is SHA-256 verified and
all canonical JSON is byte-reconstructed before SQLite can receive a reuse receipt.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

from download_current_run_candidate_zips import (
    collect_candidate_artifacts, _fetch_artifact_page,
    download_candidate_artifacts, verify_recovery_run_with_github,
)
from sqlite_summary_integration import sha256_file

ROOT = Path("sqlite-785")
SOURCE_ROOT = Path("candidate-results/current-run")
MAX_SHARDS = 32


def main():
    run_id = int(os.environ["SOURCE_RUN_ID"])
    shard = int(os.environ["SQLITE_SHARD"])
    if not 0 <= shard < MAX_SHARDS:
        raise ValueError("Shard out of range")
    env = os.environ
    env["CANDIDATE_ARTIFACT_RUN_ID"] = str(run_id)
    env["EXPECTED_PENDING_COUNT"] = "785"
    env["EXPECTED_CANDIDATE_COUNT"] = "785"
    env["SOURCE_SHA"] = "79c09836866bd2e68fd27e1cf2d9cb5d28ed04e4"
    env["EXPECTED_GLOBAL_FINGERPRINT"] = "17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b"
    env["ANALYSIS_FINGERPRINT"] = "e348cd5396eeaeb3449e8d2533adfe3f559a4d0bd67b41516f1a8263590f9e2d"
    env["RECOVERY_PINNED_GLOBAL_MANIFEST_PATH"] = "global-analysis/manifest.json"
    attested=json.loads(Path("source-artifact-index/attested-candidate-artifacts.json").read_text())
    for key,expected in {
        "schema":"authenticated-hardened-sqlite-source-artifacts-v1",
        "source_run_id":run_id,
        "source_commit_sha":env["SOURCE_SHA"],
        "global_analysis_fingerprint":env["EXPECTED_GLOBAL_FINGERPRINT"],
        "analysis_fingerprint":env["ANALYSIS_FINGERPRINT"],
        "candidate_count":785,
    }.items():
        if attested.get(key)!=expected:
            raise ValueError(f"Source attestation {key} mismatch")
    artifacts=attested["artifacts"]
    if len(artifacts)!=785 or any(not a.get("digest","").startswith("sha256:") for a in artifacts):
        raise ValueError("Source attestation incomplete or missing artifact digests")
    plan = json.loads(Path("candidate-lifecycle-plan/candidate-lifecycle-plan.json").read_text())
    global_manifest = json.loads(Path("global-analysis/manifest.json").read_text())
    catalog = json.loads(Path("global-analysis/candidate_catalog.json").read_text())
    if global_manifest.get("source_commit_sha") != env["SOURCE_SHA"]:
        raise ValueError("Global source fingerprint mismatch")
    if global_manifest.get("global_analysis_fingerprint") != env["EXPECTED_GLOBAL_FINGERPRINT"]:
        raise ValueError("Global fingerprint mismatch")
    if plan.get("source_commit_sha") != env["SOURCE_SHA"]:
        raise ValueError("Lifecycle source SHA mismatch")
    if plan.get("counts", {}).get("rebuild") != 785 or plan.get("counts", {}).get("reuse") != 0:
        raise ValueError("Expected exact 785 fresh rebuild decisions")
    ids = sorted((row["candidate_id"] for row in plan["decisions"] if row["action"] == "rebuild"), key=str.casefold)
    expected_catalog = {str(row["object"]) for row in catalog["candidates"]}
    if len(ids) != 785 or set(ids) != expected_catalog or len(expected_catalog) != 785:
        raise ValueError("Candidate catalog / lifecycle coverage differs")
    selected = [cid for i, cid in enumerate(ids) if i % MAX_SHARDS == shard]
    by_name = {a["name"]: a for a in artifacts}
    if len(artifacts) != 785 or set(by_name) != {("candidate-result-" + cid.replace(" ", "_")) for cid in ids}:
        raise ValueError("Authenticated candidate result artifact coverage is not exactly 785")
    to_download = [by_name["candidate-result-" + cid.replace(" ", "_")] for cid in selected]
    print(f"SQLite shard {shard}/{MAX_SHARDS}: {len(selected)} of 785 authenticated candidate ZIPs", flush=True)
    ROOT.mkdir(exist_ok=True)
    report_rows = []
    failures = []
    for n, (cid, artifact) in enumerate(zip(selected, to_download), 1):
        try:
            slug = cid.replace(" ", "_")
            if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*_[0-9]+", slug):
                raise ValueError("Unsafe NAV candidate slug")
            download_candidate_artifacts([artifact], SOURCE_ROOT, expected_count=1, max_workers=1)
            zip_path = SOURCE_ROOT / slug / (slug + ".zip")
            zip_hash = sha256_file(zip_path)
            output = ROOT / slug
            output.mkdir(exist_ok=False)
            started = time.monotonic()
            subprocess.run([sys.executable, "scripts/workflows/sqlite_canonical_bounded.py",
                            "--candidate-zip", str(zip_path), "--candidate-id", slug,
                            "--expected-zip-sha256", zip_hash, "--output-dir", str(output)], check=True)
            db = output / (slug.lower() + "-complete.sqlite")
            subprocess.run([sys.executable, "scripts/workflows/sqlite_candidate_aggregate_parity.py",
                            "--candidate-zip", str(zip_path), "--candidate-id", slug,
                            "--expected-zip-sha256", zip_hash, "--sqlite", str(db),
                            "--output-dir", str(output)], check=True)
            report = json.loads((output / "complete-canonical-report.json").read_text())
            metrics = json.loads((output / (slug + "-aggregate-parity.json")).read_text())
            if (report["candidate_id"] != slug or report["source_zip_sha256"] != zip_hash
                    or report["exact_canonical_sha256_equal"] is not True
                    or metrics["exact_aggregate_metric_parity"] is not True
                    or report["top_level_fields"] < 1 or report["checkpoint_fields"] not in (0,17)):
                raise AssertionError(cid + ": native source canonical and aggregate parity failed")
            receipt = {
                "schema": "nav-sqlite-canonical-reuse-v1",
                "candidate_id": slug,
                "candidate_zip_sha256": zip_hash,
                "global_analysis_fingerprint": env["EXPECTED_GLOBAL_FINGERPRINT"],
                "analysis_fingerprint": env["ANALYSIS_FINGERPRINT"],
                "canonical_detail_sha256": report["source_sha256"],
                "canonical_detail_bytes": report["source_bytes"],
                "sqlite_sha256": sha256_file(db),
                "sqlite_bytes": db.stat().st_size,
                "original_candidate_run_id": run_id,
            }
            (output / "sqlite-reuse-receipt.json").write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
            report_rows.append({"candidate_id": cid, "zip_sha256": zip_hash,
                                "sqlite_sha256": receipt["sqlite_sha256"],
                                "canonical_sha256": report["source_sha256"],
                                "sqlite_bytes": db.stat().st_size,
                                "canonical_bytes": report["source_bytes"],
                                "top_level_fields": report["top_level_fields"],
                                "checkpoint_fields": report["checkpoint_fields"],
                                "full_canonical_schema": report["top_level_fields"] == 27 and report["checkpoint_fields"] == 17,
                                "seconds": round(time.monotonic() - started, 2)})
            zip_path.unlink()
            print("SQLITE_785 VERIFIED", n, "/", len(selected), cid,
                  "sqlite_bytes", db.stat().st_size, flush=True)

        except Exception as exc:
            failures.append({"candidate_id": cid, "type": type(exc).__name__, "error": str(exc)[:1200]})
            print("SQLITE_785_CANDIDATE_FAILED", cid, type(exc).__name__, str(exc), flush=True)
            continue

    (ROOT / f"shard-receipt-{shard}.json").write_text(json.dumps({
        "schema": "nav-hardened-sqlite-785-shard-v1",
        "source_run_id": run_id, "shard": shard, "shards": MAX_SHARDS,
        "source_sha": env["SOURCE_SHA"],
        "global_fingerprint": env["EXPECTED_GLOBAL_FINGERPRINT"],
        "analysis_fingerprint": env["ANALYSIS_FINGERPRINT"],
        "candidate_count": len(selected), "candidates": report_rows,
        "all_exact": not failures, "failures": failures,
    }, sort_keys=True, indent=2) + "\n")
    if failures:
        raise RuntimeError(f"SQLite shard {shard} has {len(failures)} failed candidates: " + repr(failures[:5]))
    print("SQLITE_785_SHARD_SUCCESS", shard, len(selected), flush=True)


if __name__ == "__main__":
    main()
