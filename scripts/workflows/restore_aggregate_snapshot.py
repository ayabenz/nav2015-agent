import hashlib
import io
import json
import os
from pathlib import Path
import re
import urllib.request
import zipfile
from urllib.parse import urlencode
from inventory_utils import download_artifact

NAMES = ("candidate_manifest.json", "candidate_inventory_summary.json",
         "candidate_inventory_summary.md", "candidate_summary_cache.json")


def _verify_snapshot(raw: bytes, reuse: dict, expected: dict) -> dict[str, bytes]:
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        receipt = json.loads(archive.read("candidate_zero_work_receipt.json"))
        if not isinstance(receipt, dict) or set(receipt) != set(NAMES):
            raise ValueError("invalid snapshot publication receipt")
        files = {name: archive.read(name) for name in NAMES}
        for name, digest in receipt.items():
            if not re.fullmatch(r"[0-9a-f]{64}", str(digest)) or hashlib.sha256(files[name]).hexdigest() != digest:
                raise ValueError("snapshot publication SHA-256 mismatch: " + name)
        registry = json.loads(files["candidate_manifest.json"])
        cache = json.loads(files["candidate_summary_cache.json"])
        summary = json.loads(files["candidate_inventory_summary.json"])
        from build_candidate_inventory_summary import accepted_cache_identity
        if (registry.get("global_analysis_fingerprint") != expected["global"]
                or registry.get("analysis_fingerprint") != expected["analysis"]
                or registry.get("source_sha") != expected["source"]
                or registry.get("total_candidate_count") != expected["total"]
                or not isinstance(registry.get("candidates"), dict)
                or len(registry["candidates"]) != expected["total"]
                or not accepted_cache_identity(cache.get("identity"))
                or not isinstance(cache.get("metrics"), dict)
                or summary.get("global_analysis_fingerprint") != expected["global"]
                or summary.get("analysis_fingerprint") != expected["analysis"]
                or summary.get("total_candidate_count") != expected["total"]
                or summary.get("completed_candidate_count") != expected["total"]):
            raise ValueError("snapshot fingerprint, catalog coverage or summary cache mismatch")
        candidates = registry["candidates"]
        for cid, proof in reuse.items():
            row = candidates.get(cid)
            metrics = cache["metrics"].get(cid)
            if (not isinstance(row, dict)
                    or not isinstance(metrics, dict)
                    or row.get("candidate_id") != cid
                    or row.get("status") != "completed"
                    or row.get("zip_sha256") != proof.get("zip_sha256")
                    or metrics.get("sha256") != proof.get("zip_sha256")):
                raise ValueError("candidate digest/identity not covered by snapshot: " + cid)
        for cid, row in candidates.items():
            if row.get("candidate_id") != cid or row.get("status") != "completed":
                raise ValueError("snapshot candidate registry is incomplete: " + cid)
            for field, digest_field in (("report", "report_sha256"),
                                        ("evidence_file", "evidence_file_sha256")):
                name = row.get(field)
                if not name:
                    continue
                if not re.fullmatch(r"candidates/[A-Za-z0-9_.-]+", name):
                    raise ValueError("unsafe snapshot report path: " + cid)
                data = archive.read(name)
                if not re.fullmatch(r"[0-9a-f]{64}", str(row.get(digest_field, ""))):
                    raise ValueError("snapshot report missing digest: " + cid)
                if hashlib.sha256(data).hexdigest() != row[digest_field]:
                    raise ValueError("snapshot candidate report digest mismatch: " + cid)
                files[name] = data
        files["candidate_zero_work_receipt.json"] = archive.read("candidate_zero_work_receipt.json")
        return files


def main():
    base = Path("reports/datascrip/business_process")
    headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"}
    api = f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/"
    def get(path):
        with urllib.request.urlopen(urllib.request.Request(api + path, headers=headers), timeout=30) as response:
            return json.load(response)
    hardened = os.environ.get("HARDENED_SNAPSHOT_REUSE") == "true"
    workflow = "datascrip-candidate-inventory-hardened.yml" if hardened else "datascrip-candidate-inventory-testing.yml"
    pending = set(json.loads(os.environ.get("PENDING_CANDIDATE_IDS", "[]")))
    branch = os.environ["GITHUB_REF_NAME"]
    branches = [branch]
    if os.environ.get("ALLOW_BASELINE_DATASCRIP_REUSE") == "true" and branch.startswith("integrate-metadata-aggregate-datascrip-"):
        branches.append("datascrip")
    runs = []
    try:
        for reuse_branch in branches:
            # A successful Aggregate is a reusable producer even if a downstream
            # Stage Knowledge job failed. Never accept an incomplete/running producer.
            runs.extend(get("workflows/" + workflow + "/runs?" + urlencode({
                "branch": reuse_branch, "status": "completed", "per_page": 100
            }))["workflow_runs"])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"[snapshot] Discovery unavailable: {type(exc).__name__}: {exc}")
        return
    for run in runs:
        try:
            if (run.get("head_branch") not in branches or run.get("status") != "completed"
                    or run.get("path") != ".github/workflows/" + workflow):
                continue
            run_id = int(run["id"])
            attempt = int(run.get("run_attempt") or 1)
            artifact_name = f"candidate-aggregate-snapshot-{run_id}-{attempt}"
            # A run with thousands of per-candidate artifacts can hide this snapshot
            # beyond the first page. Query the exact name at repository scope.
            artifacts = get("artifacts?" + urlencode({"name": artifact_name, "per_page": 100}))["artifacts"]
            artifact = next((a for a in artifacts
                             if not a.get("expired") and a.get("name") == artifact_name
                             and a.get("workflow_run", {}).get("id") == run_id), None)
            if not artifact:
                continue
            if run.get("conclusion") != "success":
                # Fail closed for runs where Aggregate did not finish successfully.
                # Historical runs may have a failed downstream staging job only.
                jobs = get(f"runs/{run_id}/jobs?per_page=100")["jobs"]
                if not any(job.get("name") == "aggregate" and
                           job.get("status") == "completed" and
                           job.get("conclusion") == "success" for job in jobs):
                    print(f"[snapshot] Rejected incomplete aggregate producer run {run_id}")
                    continue
            payload = download_artifact(artifact["id"])
            if (len(payload) != artifact.get("size_in_bytes")
                    or artifact.get("digest") != "sha256:" + hashlib.sha256(payload).hexdigest()):
                raise ValueError("Snapshot archive digest mismatch")
            with zipfile.ZipFile(io.BytesIO(payload)) as archive:
                receipt_name = "candidate_zero_work_receipt.json"
                receipt = json.loads(archive.read(receipt_name))
                names = ("candidate_manifest.json", "candidate_inventory_summary.json", "candidate_inventory_summary.md", "candidate_summary_cache.json")
                if not isinstance(receipt, dict) or set(receipt) != set(names):
                    raise ValueError("Invalid publication receipt")
                files = {name: archive.read(name) for name in names}
                if any(not re.fullmatch(r"[0-9a-f]{64}", str(receipt[name])) or hashlib.sha256(data).hexdigest() != receipt[name] for name, data in files.items()):
                    raise ValueError("Snapshot digest mismatch")
                registry = json.loads(files["candidate_manifest.json"])
                if hardened:
                    expected = {"global_analysis_fingerprint": os.environ["EXPECTED_GLOBAL_FINGERPRINT"], "analysis_fingerprint": os.environ["ANALYSIS_FINGERPRINT"], "source_sha": os.environ["SOURCE_SHA"]}
                    summary = json.loads(files["candidate_inventory_summary.json"])
                    if any(doc.get(k) != v for doc in (registry, summary) for k,v in expected.items()):
                        raise ValueError("Snapshot identity mismatch")
                    if (not isinstance(registry.get("candidates"), dict)
                            or registry.get("total_candidate_count") != len(registry["candidates"])
                            or registry.get("completed_candidate_count") != len(registry["candidates"])
                            or summary.get("completed_candidate_count") != len(registry["candidates"])
                            or summary.get("remaining_candidate_count") != 0
                            or (os.environ.get("EXPECTED_CANDIDATE_COUNT") and len(registry["candidates"]) != int(os.environ["EXPECTED_CANDIDATE_COUNT"]))):
                        raise ValueError("Snapshot candidate coverage incomplete")
                    index_path = Path("validated_candidate_artifacts.json")
                    if not index_path.is_file():
                        index_path = Path("candidate-reuse-index/validated_candidate_artifacts.json")
                    index = json.loads(index_path.read_text())
                    if (not set(index).issubset(registry["candidates"])
                            or len(registry["candidates"]) != int(os.environ["EXPECTED_CANDIDATE_COUNT"])
                            or not pending.issubset(registry["candidates"])):
                        raise ValueError("Snapshot candidate coverage differs from reuse/pending decisions")
                    cache = json.loads(files["candidate_summary_cache.json"])
                    from build_candidate_inventory_summary import accepted_cache_identity
                    if (not accepted_cache_identity(cache.get("identity"))
                            or not isinstance(cache.get("metrics"), dict)
                            or set(cache["metrics"]) != set(registry["candidates"])):
                        raise ValueError("Snapshot summary cache identity/coverage mismatch")
                    for cid, row in registry["candidates"].items():
                        if cid in pending:
                            continue
                        verified = index.get(cid, {})
                        if row.get("candidate_id") != cid or row.get("status") != "completed" or not verified.get("zip_sha256") or row.get("zip_sha256") != verified["zip_sha256"] or cache.get("metrics", {}).get(cid, {}).get("sha256") != verified["zip_sha256"]:
                            raise ValueError("Snapshot candidate lacks matching verified artifact: " + cid)
                    # Independent per-report, per-candidate and summary publication validation.
                    # Keep this even when the existing snapshot is compatible with prior registry.
                    # Pending candidates will be replaced by new SHA-verified Worker artifacts.
                    # Their previous ZIP hashes need not match the current rebuild.
                    verified_reuse = {cid: proof for cid, proof in index.items() if cid not in pending}
                    _verify_snapshot(payload, verified_reuse, {
                        "global": expected["global_analysis_fingerprint"],
                        "analysis": expected["analysis_fingerprint"],
                        "source": expected["source_sha"],
                        "total": len(registry["candidates"]),
                    })
                    # A historical snapshot is only a cache, never a replacement for newer canonical data.
                    existing = base / "candidate_manifest.json"
                    if existing.is_file():
                        current = json.loads(existing.read_text())
                        if any(current.get(k) != v for k,v in expected.items()):
                            raise ValueError("Canonical identity differs; retain normal aggregation")
                        for cid, row in current.get("candidates", {}).items():
                            if cid not in pending and registry["candidates"].get(cid) != row:
                                raise ValueError("Snapshot would replace canonical record: " + cid)
                for row in registry["candidates"].values():
                    for field, digest_field in (("report", "report_sha256"), ("evidence_file", "evidence_file_sha256")):
                        if not row.get(field):
                            continue
                        name = row[field]
                        if not re.fullmatch(r"candidates/[A-Za-z0-9_.-]+", name):
                            raise ValueError("Unsafe report path")
                        data = archive.read(name)
                        if hashlib.sha256(data).hexdigest() != row.get(digest_field):
                            raise ValueError("Report digest mismatch")
                        files[name] = data
                files[receipt_name] = archive.read(receipt_name)
            # On selective rebuild, preserve the valid prior metrics for unchanged
            # candidates. New Worker ZIPs/receipts replace only pending entries.
            if pending:
                files.pop("candidate_zero_work_receipt.json", None)
                print(f"[snapshot] Selective cache seed: {len(registry['candidates']) - len(pending)} reusable; {len(pending)} pending replacements", flush=True)
            for name, data in files.items():
                target = base / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
            print(f"[snapshot] Restored verified aggregate {artifact['id']} from {run['head_branch']}; reusable ZIP download=0; verified candidates={len(registry['candidates'])}")
            return
        except (OSError, ValueError, KeyError, TypeError, AttributeError, zipfile.BadZipFile) as exc:
            print(f"[snapshot] Rejected run {run['id']}: {type(exc).__name__}: {exc}; trying older snapshot")
    print("[snapshot] No compatible snapshot; normal candidate recovery")

if __name__ == "__main__":
    main()
