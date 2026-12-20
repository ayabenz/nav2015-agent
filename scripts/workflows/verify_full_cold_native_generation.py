#!/usr/bin/env python3
"""Read-only exact full-generation audit of one immutable Hardened workflow run.

Does NOT download per-candidate ZIP or native SQLite. Attests every candidate
artifact via GitHub's artifact digest inventory plus SHA-verified Worker receipts,
Aggregate success, and SHA-verified consolidated manifest and snapshot.
"""
import argparse
import collections
import hashlib
import io
import json
import os
import re
import urllib.request
import zipfile

from inventory_utils import download_artifact

PREFIXES = (
    "candidate-result-",
    "candidate-manifest-",
    "nav-internal-candidate-references-",
    "nav-mcp-candidate-evidence-",
)
EXPECTED_RUN_PATH = ".github/workflows/datascrip-candidate-inventory-hardened.yml"


def verify(run_id: int, expected: int, branch: str) -> dict:
    repo = os.environ["GH_REPOSITORY"]
    token = os.environ["GH_TOKEN"]
    base = f"https://api.github.com/repos/{repo}"
    headers = {
        "Authorization": "Bearer " + token,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "nav-full-native-generation-acceptance",
    }
    def fetch_json(url: str) -> dict:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as response:
            return json.load(response)
    def download(artifact_id: int) -> bytes:
        # GitHub artifact API redirects to a signed blob URL. Never forward
        # GITHUB_TOKEN to the redirect host; use the verified existing downloader.
        return download_artifact(artifact_id, redirect_timeout=300)

    run = fetch_json(base + f"/actions/runs/{run_id}")
    if (run.get("status") != "completed" or run.get("head_branch") != branch
            or run.get("path") != EXPECTED_RUN_PATH):
        raise ValueError("Source Hardened run unfinished or identity mismatch")
    jobs = []
    for page in range(1, 10):
        batch = fetch_json(base + f"/actions/runs/{run_id}/jobs?filter=latest&per_page=100&page={page}")["jobs"]
        jobs.extend(batch)
        if len(batch) < 100:
            break
    counts = collections.Counter(job["conclusion"] for job in jobs)
    for required in ("prepare", "bootstrap", "aggregate", "Finalize candidate inventory run status"):
        if sum(job["name"] == required and job["conclusion"] == "success" for job in jobs) != 1:
            raise ValueError("Required successful job missing: " + required)
    worker_jobs = [j for j in jobs if j["name"].startswith(("worker(", "priority-worker(")) and "shard $" not in j["name"]]
    if not worker_jobs or any(j["conclusion"] != "success" for j in worker_jobs):
        raise ValueError("Incomplete shard Worker jobs")
    artifacts = []
    for page in range(1, 100):
        batch = fetch_json(base + f"/actions/runs/{run_id}/artifacts?per_page=100&page={page}")["artifacts"]
        artifacts.extend(batch)
        if len(batch) < 100:
            break
    by_name = {}
    by_id = {}
    for a in artifacts:
        name = a["name"]
        if name in by_name or a["id"] in by_id:
            raise ValueError("Duplicate artifact name/id: " + name)
        by_name[name] = a
        by_id[a["id"]] = a
        if (a.get("expired") or int(a.get("size_in_bytes") or 0) < 1
                or not re.fullmatch(r"sha256:[0-9a-f]{64}", str(a.get("digest") or ""))):
            raise ValueError("Artifact missing immutable SHA-256/size: " + name)
    observed = {}
    for prefix in PREFIXES:
        group = {name.removeprefix(prefix): a for name,a in by_name.items() if name.startswith(prefix)}
        if len(group) != expected:
            raise ValueError(f"{prefix} artifact coverage={len(group)}, expected={expected}")
        observed[prefix] = group
    slugs = set(observed[PREFIXES[0]])
    if not all(set(group) == slugs for group in observed.values()):
        raise ValueError("ZIP/manifest/native internal/MCP artifact candidate sets differ")
    required_singletons = ["consolidated-candidate-manifest",
                            f"candidate-aggregate-snapshot-{run_id}-{run['run_attempt']}"]
    for name in required_singletons:
        if name not in by_name:
            raise ValueError("Missing completed Aggregate publication " + name)

    def checked_archive(artifact):
        raw = download(int(artifact["id"]))
        if len(raw) != artifact["size_in_bytes"] or hashlib.sha256(raw).hexdigest() != artifact["digest"][7:]:
            raise ValueError("Downloaded GitHub artifact SHA/size mismatch: " + artifact["name"])
        return zipfile.ZipFile(io.BytesIO(raw))
    with checked_archive(by_name["consolidated-candidate-manifest"]) as archive:
        manifest = json.loads(archive.read("consolidated-candidate-manifest.json"))
    entries = manifest.get("entries")
    if manifest.get("schema_version") != 3 or not isinstance(entries, dict) or len(entries) != expected:
        raise ValueError("Consolidated metadata incomplete or schema mismatch")
    parsed = {}
    for item in entries.values():
        record = item.get("validated_record", {})
        cid = record.get("candidate_id")
        if not isinstance(cid, str) or cid in parsed:
            raise ValueError("Duplicate or malformed consolidated record")
        slug = re.sub(r"[^A-Za-z0-9._-]+", "_", cid).strip("._-")
        if slug not in slugs:
            raise ValueError("Consolidated candidate artifact absent: " + cid)
        if (record.get("result_artifact_id") != observed[PREFIXES[0]][slug]["id"]
                or record.get("manifest_artifact_id") != observed[PREFIXES[1]][slug]["id"]
                or record.get("internal_artifact_id") != observed[PREFIXES[2]][slug]["id"]
                or record.get("mcp_evidence_artifact_id") != observed[PREFIXES[3]][slug]["id"]
                or record.get("internal_artifact_name") != PREFIXES[2] + slug
                or record.get("mcp_evidence_artifact_name") != PREFIXES[3] + slug
                or record.get("internal_projection_version") != 1
                or record.get("mcp_projection_version") != 2):
            raise ValueError("Artifact identity/projection mismatch: " + cid)
        for field in ("zip_sha256", "internal_sqlite_sha256", "mcp_evidence_sha256"):
            if not re.fullmatch(r"[0-9a-f]{64}", str(record.get(field) or "")):
                raise ValueError("Missing recorded payload SHA: " + cid + " " + field)
        if not record.get("internal_sqlite_bytes", 0) > 0 or not record.get("mcp_evidence_bytes", 0) > 0:
            raise ValueError("Missing native SQLite payload size: " + cid)
        parsed[cid] = record
    if len(parsed) != expected:
        raise ValueError("Missing candidates from consolidated index")

    receipts = [a for a in artifacts if a["name"].startswith(f"candidate-worker-diagnostics-{run_id}-shard-")]
    actual = {}
    for receipt in receipts:
        with checked_archive(receipt) as archive:
            names = [name for name in archive.namelist() if name.endswith("_worker_summary.json")]
            if len(names) != 1:
                raise ValueError("Missing shard worker summary")
            summary = json.loads(archive.read(names[0]))
        if summary["failed_count"] or summary["completed_count"] != summary["candidate_count"]:
            raise ValueError("Incomplete shard report")
        for result in summary["results"]:
            cid = result["candidate_id"]
            record = result["manifest_index_entry"]
            if cid in actual or cid not in parsed or result["status"] != "completed":
                raise ValueError("Invalid/duplicate Worker receipt: " + cid)
            for field in ("zip_sha256","internal_sqlite_sha256","mcp_evidence_sha256",
                          "internal_artifact_id","mcp_evidence_artifact_id"):
                if record.get(field) != parsed[cid].get(field):
                    raise ValueError("Consolidated vs Worker receipt mismatch: " + cid + " " + field)
            metric = result.get("summary_metrics")
            if not isinstance(metric, dict) or metric.get("candidate_id") != cid or metric.get("schema_version") != 1:
                raise ValueError("Missing native Worker summary metrics: " + cid)
            actual[cid] = True
    if set(actual) != set(parsed):
        raise ValueError(f"Worker receipts cover {len(actual)} of {expected}")
    evidence = {
        "run_id": run_id, "head_sha": run["head_sha"], "status": run["status"],
        "conclusion": run["conclusion"], "expected_candidates": expected,
        "worker_receipts_verified": len(actual), "worker_jobs_success": len(worker_jobs),
        "artifact_count": len(artifacts),
        "artifact_groups": {prefix: len(observed[prefix]) for prefix in PREFIXES},
        "publication_names": required_singletons,
    }
    print("FULL_COLD_NATIVE_785_ARTIFACT_COVERAGE_PASS " + json.dumps(evidence, sort_keys=True), flush=True)
    return evidence


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", type=int, required=True)
    parser.add_argument("--expected", type=int, default=785)
    parser.add_argument("--branch", default="integrate-metadata-aggregate-datascrip-20261219")
    args = parser.parse_args()
    verify(args.run_id, args.expected, args.branch)
