#!/usr/bin/env python3
"""Generate authenticated consolidated candidate metadata for Hardened Aggregate.

Derived from the existing accepted testing workflow; no candidate ZIP payloads
are read into memory, only SHA-256 streaming and metadata. Fail closed on gaps.
"""
import hashlib, io, json, os, re, urllib.request, zipfile
from pathlib import Path
from scripts.workflows.inventory_utils import download_artifact
run_id = os.environ["GITHUB_RUN_ID"]
repo = os.environ["GH_REPOSITORY"]
headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"],
           "Accept": "application/vnd.github+json"}
prefix = f"candidate-worker-diagnostics-{run_id}-shard-"
diagnostics = {}
for page in range(1, 100):
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/runs/{run_id}/artifacts?per_page=100&page={page}",
        headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        rows = json.load(response)["artifacts"]
    for artifact in rows:
        name = artifact["name"]
        if name.startswith(prefix) and not artifact.get("expired"):
            suffix = name[len(prefix):]
            if not suffix.isdecimal() or suffix in diagnostics:
                raise SystemExit("Invalid/duplicate worker shard receipt artifact: " + name)
            diagnostics[suffix] = artifact
    if len(rows) < 100:
        break
else:
    raise SystemExit("Worker diagnostics pagination exceeded 99 pages")
if int(os.environ["EXPECTED_PENDING_COUNT"]) > 0 and not diagnostics:
    raise SystemExit("Worker diagnostics artifacts are missing")
destination = Path("candidate-worker-receipts")
for shard, artifact in sorted(diagnostics.items(), key=lambda x: int(x[0])):
    payload = download_artifact(artifact["id"])
    digest = artifact.get("digest", "")
    if not digest.startswith("sha256:") or hashlib.sha256(payload).hexdigest() != digest[7:]:
        raise SystemExit("Worker receipt artifact digest mismatch: " + shard)
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        members = [name for name in archive.namelist()
                   if not name.endswith("/") and name.split("/")[-1] == "_worker_summary.json"]
        if len(members) != 1:
            raise SystemExit("Worker summary missing or duplicated: " + shard)
        summary = json.loads(archive.read(members[0]))
    if str(summary.get("shard")) != shard:
        raise SystemExit("Worker shard identity mismatch: " + shard)
    target = destination / ("shard-" + shard)
    target.mkdir(parents=True, exist_ok=True)
    (target / "_worker_summary.json").write_text(json.dumps(summary))
print(f"Verified {len(diagnostics)} worker shard receipt artifacts across paginated run listing")
import hashlib, io, json, os, urllib.request, zipfile
from pathlib import Path
repo = os.environ["GH_REPOSITORY"]
run_id = os.environ["GITHUB_RUN_ID"]
headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"],
           "Accept": "application/vnd.github+json"}
artifacts = {}
for page in range(1, 100):
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/runs/{run_id}/artifacts?per_page=100&page={page}",
        headers=headers)
    with urllib.request.urlopen(req, timeout=60) as response:
        rows = json.load(response)["artifacts"]
    for row in rows:
        if not row.get("expired"):
            artifacts[row["id"]] = row
    if len(rows) < 100:
        break
else:
    raise SystemExit("Artifact listing exceeded bounded pagination")
import math
evidence = {}
entries = {}
seen_candidates = set()
for receipt in sorted(Path("candidate-worker-receipts").rglob("_worker_summary.json")):
    summary = json.loads(receipt.read_text())
    if summary["failed_count"] or summary["completed_count"] != summary["candidate_count"]:
        raise SystemExit("Incomplete shard metadata receipt: " + str(receipt))
    for result in summary["results"]:
        record = result.get("manifest_index_entry")
        if result["status"] != "completed" or not isinstance(record, dict):
            raise SystemExit("Missing candidate metadata receipt: " + str(receipt))
        cid = record["candidate_id"]
        if cid in seen_candidates:
            raise SystemExit("Duplicate metadata candidate: " + cid)
        seen_candidates.add(cid)
        zip_artifact = artifacts.get(record["result_artifact_id"])
        manifest_artifact = artifacts.get(record["manifest_artifact_id"])
        if not zip_artifact or zip_artifact["name"] != record["result_artifact_name"]:
            raise SystemExit("Missing/incorrect result artifact: " + cid)
        if not manifest_artifact or manifest_artifact["name"] != record["manifest_artifact_name"]:
            raise SystemExit("Missing/incorrect manifest artifact: " + cid)
        if (record["global_analysis_fingerprint"] != os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
                or record["legacy_analysis_fingerprint"] != os.environ["ANALYSIS_FINGERPRINT"]
                or record["source_commit_sha"] != os.environ["SOURCE_SHA"]):
            raise SystemExit("Fingerprint/source mismatch: " + cid)
        slug = record["result_artifact_name"].removeprefix("candidate-result-")
        zip_path = Path("candidate-results/current-run") / slug / (slug + ".zip")
        if not zip_path.is_file() or zip_path.stat().st_size != record["zip_size_bytes"]:
            raise SystemExit("Aggregate ZIP missing or size mismatch: " + cid)
        with zip_path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest != record["zip_sha256"]:
            raise SystemExit("Aggregate ZIP SHA-256 mismatch: " + cid)
        if result["candidate_id"] != cid:
            raise SystemExit("Worker result identity mismatch: " + cid)
        metrics = result.get("summary_metrics")
        if metrics is not None:
            if metrics.get("schema_version") != 1 or metrics.get("candidate_id") != cid:
                raise SystemExit("Invalid worker metric identity: " + cid)
            evidence[cid] = {"zip_sha256": digest, "summary_metrics": metrics}
        timing = result.get("tracing_seconds")
        timing_fields = {}
        if isinstance(timing, (int, float)) and not isinstance(timing, bool) and math.isfinite(timing) and timing > 0:
            timing_fields = {"tracing_seconds": timing, "timing_sample_count": 1}
        entries[str(record["manifest_artifact_id"])] = {
            **timing_fields,
            "candidate_id": cid,
            "manifest_artifact_name": record["manifest_artifact_name"],
            "manifest_size_bytes": manifest_artifact["size_in_bytes"],
            "result_artifact_id": record["result_artifact_id"],
            "validated_record": record,
        }
expected = int(os.environ["EXPECTED_PENDING_COUNT"])
if len(entries) != expected:
    raise SystemExit(f"Metadata receipt count mismatch: {len(entries)} != {expected}")
# Merge unchanged, *explicitly validated* reused candidates from the
# prior compact index. Never copy arbitrary old or cross-revision rows.
plan = json.loads(Path("candidate-lifecycle-plan/candidate-lifecycle-plan.json").read_text())
reuse_ids = {r["candidate_id"] for r in plan["decisions"] if r["action"] == "reuse"}
if reuse_ids:
    prior_request = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/actions/artifacts?name=consolidated-candidate-manifest&per_page=100",
        headers=headers)
    with urllib.request.urlopen(prior_request, timeout=60) as response:
        historical_artifacts = json.load(response)["artifacts"]
    from scripts.workflows.inventory_utils import download_artifact
    prior = None
    for artifact in historical_artifacts:
        if artifact.get("expired"):
            continue
        try:
            with zipfile.ZipFile(io.BytesIO(download_artifact(artifact["id"]))) as archive:
                document = json.loads(archive.read("consolidated-candidate-manifest.json"))
            if document.get("schema_version") == 3 and isinstance(document.get("entries"), dict):
                prior = document["entries"]
                break
        except (OSError, ValueError, KeyError, zipfile.BadZipFile):
            continue
    if prior is None:
        raise SystemExit("No prior metadata index for verified reused candidates; refusing partial publication")
    reuse_index = json.loads(Path("candidate-reuse-index/validated_candidate_artifacts.json").read_text())
    retained = set()
    for key, entry in prior.items():
        cid = entry.get("candidate_id") if isinstance(entry, dict) else None
        if cid not in reuse_ids:
            continue
        record = entry.get("validated_record")
        validated = reuse_index.get(cid)
        if (not isinstance(record, dict) or not isinstance(validated, dict)
                or record.get("candidate_id") != cid
                or record.get("manifest_artifact_id") != validated.get("manifest_artifact_id")
                or record.get("result_artifact_id") != validated.get("result_artifact_id")
                or record.get("zip_sha256") != validated.get("zip_sha256")
                or record.get("global_analysis_fingerprint") != os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
                or record.get("legacy_analysis_fingerprint") != os.environ["ANALYSIS_FINGERPRINT"]
                or record.get("source_commit_sha") != os.environ["SOURCE_SHA"]
                or record.get("source_compatibility_proof") is not None):
            continue
        if key not in entries:
            entries[key] = entry
        retained.add(cid)
    if retained != reuse_ids:
        raise SystemExit(f"Missing compatible prior metadata for {len(reuse_ids - retained)} reused candidates")
expected_total = int(os.environ["EXPECTED_CANDIDATE_COUNT"])
if len(entries) != expected_total:
    raise SystemExit(f"Consolidated index incomplete: {len(entries)} != {expected_total}")
output = Path("consolidated-candidate-manifest.json")
output.write_text(json.dumps({"schema_version": 3, "entries": entries},
                             ensure_ascii=False, separators=(",", ":")) + "\n")
print(f"Aggregate consolidated metadata: {len(entries)} verified, bytes={output.stat().st_size}")
print(f"Verified SHA-bound worker summary metric receipts: {len(evidence)}/{len(entries)}")

