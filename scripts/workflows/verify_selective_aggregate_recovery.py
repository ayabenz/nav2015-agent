#!/usr/bin/env python3
"""Read-only isolated Stage 15 acceptance from five immutable Worker outputs."""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import urllib.request
import zipfile
from contextlib import redirect_stdout
from scripts.workflows.inventory_utils import download_artifact
from scripts.workflows.download_current_run_candidate_zips import download_candidate_artifacts
from scripts.workflows.build_candidate_inventory_summary import build_inventory_summary
from scripts.workflows.merge_candidate_results import main as merge_main

EXPECTED = {"Codeunit 12", "Codeunit 22", "Codeunit 5704", "Codeunit 5705", "Report 121"}
RUN = 50493373728


def main():
    repo = os.environ["GH_REPOSITORY"]
    token = os.environ["GH_TOKEN"]
    base = f"https://api.github.com/repos/{repo}/actions"
    headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"}
    def get(url):
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=90) as response:
            return json.load(response)

    run = get(f"{base}/runs/{RUN}")
    assert run["head_branch"] == "integrate-metadata-aggregate-datascrip-20261219"
    assert run["path"] == ".github/workflows/datascrip-candidate-inventory-hardened.yml"
    jobs = []
    for page in range(1, 5):
        batch = get(f"{base}/runs/{RUN}/jobs?per_page=100&page={page}")["jobs"]
        jobs.extend(batch)
        if len(batch) < 100:
            break
    assert sum(job["name"] == "prepare" and job["conclusion"] == "success" for job in jobs) == 1
    assert sum(job["name"] == "bootstrap" and job["conclusion"] == "success" for job in jobs) == 1
    workers = [job for job in jobs if re.fullmatch(r"worker\(shard \d+, 1 candidates\)", job["name"])]
    assert len(workers) == 5 and all(job["conclusion"] == "success" for job in workers)

    rows = []
    for page in range(1, 10):
        batch = get(f"{base}/runs/{RUN}/artifacts?per_page=100&page={page}")["artifacts"]
        rows.extend(batch)
        if len(batch) < 100:
            break
    prefix = f"candidate-worker-diagnostics-{RUN}-shard-"
    results = [a for a in rows if a["name"].startswith("candidate-result-") and not a["expired"]]
    manifests = [a for a in rows if a["name"].startswith("candidate-manifest-") and not a["expired"]]
    diagnostics = [a for a in rows if a["name"].startswith(prefix) and not a["expired"]]
    assert len(results) == len(manifests) == len(diagnostics) == 5
    assert {a["name"].removeprefix("candidate-result-").replace("_", " ") for a in results} == EXPECTED
    assert {a["name"].removeprefix("candidate-manifest-") for a in manifests} == {
        a["name"].removeprefix("candidate-result-") for a in results}
    for a in results + manifests + diagnostics:
        assert str(a["digest"]).startswith("sha256:") and a["size_in_bytes"] > 0

    oldbase = Path("reports/datascrip/business_process")
    index = json.loads(Path("candidate-reuse-index/validated_candidate_artifacts.json").read_text())
    old_manifest = json.loads((oldbase/"candidate_manifest.json").read_text())
    old_summary = json.loads((oldbase/"candidate_inventory_summary.json").read_text())
    old_metrics = json.loads((oldbase/"candidate_summary_cache.json").read_text())
    assert len(old_manifest["candidates"]) == len(old_metrics["metrics"]) == 785
    assert set(index) >= set(old_manifest["candidates"]) - EXPECTED
    for cid in set(old_manifest["candidates"]) - EXPECTED:
        assert index[cid]["zip_sha256"] == old_manifest["candidates"][cid]["zip_sha256"] == old_metrics["metrics"][cid]["sha256"]

    download_candidate_artifacts(results, Path("candidate-results/current-run"), expected_count=5, max_workers=5)
    evidence = {}
    verified = set()
    for art in diagnostics:
        raw = download_artifact(art["id"])
        assert len(raw) == art["size_in_bytes"]
        assert hashlib.sha256(raw).hexdigest() == art["digest"].removeprefix("sha256:")
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            members = [name for name in z.namelist() if name.endswith("_worker_summary.json")]
            assert len(members) == 1
            shard = json.loads(z.read(members[0]))
        assert shard["failed_count"] == 0 and shard["completed_count"] == shard["candidate_count"] == 1
        for result in shard["results"]:
            cid = result["candidate_id"]
            assert cid in EXPECTED and cid not in verified
            record = result["manifest_index_entry"]
            assert record["candidate_id"] == cid
            zip_path = Path("candidate-results/current-run") / cid.replace(" ", "_") / (cid.replace(" ", "_") + ".zip")
            assert zip_path.is_file()
            sha = hashlib.sha256(zip_path.read_bytes()).hexdigest()
            assert sha == record["zip_sha256"]
            metrics = result["summary_metrics"]
            assert metrics["schema_version"] == 1 and metrics["candidate_id"] == cid
            evidence[cid] = {"zip_sha256": sha, "summary_metrics": metrics}
            verified.add(cid)
    assert verified == EXPECTED, verified

    # Preserve original Worker run provenance inside the candidate records.
    os.environ["GITHUB_RUN_ID"] = str(RUN)
    merge_main()
    state = json.loads((oldbase/"candidate_manifest.json").read_text())
    assert len(state["candidates"]) == state["completed_candidate_count"] == 785
    assert all(state["candidates"][cid]["zip_sha256"] == index[cid]["zip_sha256"]
               for cid in set(state["candidates"]) - EXPECTED)
    assert all(str(state["candidates"][cid]["completed_run_id"]) == str(RUN) for cid in EXPECTED)

    captured = io.StringIO()
    with redirect_stdout(captured):
        summary = build_inventory_summary(Path("global-analysis"), oldbase/"candidate_manifest.json",
                                          Path("candidate-results"), oldbase,
                                          verified_worker_metrics=evidence)
    output = captured.getvalue()
    print(output, flush=True)
    assert "[summary stream]" not in output and "[summary legacy]" not in output, output
    assert "Summary metrics cache: 780 hits, 5 misses" in output, output
    assert summary == old_summary, "Selective and full Summary JSON differ despite unchanged source"
    new_metrics = json.loads((oldbase/"candidate_summary_cache.json").read_text())
    assert len(new_metrics["metrics"]) == 785
    mismatched = [cid for cid in new_metrics["metrics"] if new_metrics["metrics"][cid] != old_metrics["metrics"][cid]]
    for cid in mismatched:
        before = old_metrics["metrics"][cid]
        after = new_metrics["metrics"][cid]
        print("CACHE_DIFF", cid, "old_sha", before.get("sha256"), "new_sha", after.get("sha256"),
              "trace_equal", before.get("trace") == after.get("trace"),
              "metric_keys_differing", [key for key in after.get("metrics", {})
                                       if after["metrics"].get(key) != before.get("metrics", {}).get(key)],
              flush=True)
    assert not (set(mismatched) - EXPECTED), "Reused candidate metrics changed unexpectedly"
    print("SELECTIVE_AGGREGATE_780_CACHE_HITS_5_WORKER_RECEIPTS_NO_STREAM_PARITY_PASS", flush=True)


if __name__ == "__main__":
    main()
