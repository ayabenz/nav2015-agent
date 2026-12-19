"""Restore a fingerprint- and digest-verified Aggregate snapshot without candidate ZIPs.

The snapshot is a materialized view; Prepare's immutable per-candidate receipts
remain authoritative for all reuse decisions.
"""
import hashlib
import io
import json
import os
from pathlib import Path
import re
import urllib.request
import zipfile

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


def main() -> None:
    base = Path("reports/datascrip/business_process")
    index_path = Path("candidate-reuse-index/validated_candidate_artifacts.json")
    if not index_path.is_file():
        index_path = Path("validated_candidate_artifacts.json")
    if not index_path.is_file():
        print("[snapshot] No Prepare reuse index; not restoring an unproven view", flush=True)
        return
    reuse = json.loads(index_path.read_text())
    expected = {
        "global": os.environ["EXPECTED_GLOBAL_FINGERPRINT"],
        "analysis": os.environ["ANALYSIS_FINGERPRINT"],
        "source": os.environ["SOURCE_SHA"],
        "total": int(os.environ["EXPECTED_CANDIDATE_COUNT"]),
    }
    headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"],
               "Accept": "application/vnd.github+json"}
    from urllib.parse import urlencode
    branch = os.environ["GITHUB_REF_NAME"]
    workflow = "datascrip-candidate-inventory-hardened.yml"
    runs_url = (f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/workflows/{workflow}/runs?"
                + urlencode({"branch": branch, "status": "success", "per_page": 30}))
    try:
        with urllib.request.urlopen(urllib.request.Request(runs_url, headers=headers), timeout=30) as response:
            runs = json.load(response)["workflow_runs"]
    except (OSError, ValueError, KeyError) as exc:
        print(f"[snapshot] Discovery unavailable: {type(exc).__name__}: {exc}", flush=True)
        return
    for run in runs:
        try:
            name = f"candidate-aggregate-snapshot-{run['id']}-{run['run_attempt']}"
            query = urlencode({"name": name, "per_page": 100})
            url = f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/runs/{run['id']}/artifacts?{query}"
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
                artifacts = json.load(response)["artifacts"]
            artifact = next((a for a in artifacts if not a["expired"] and a["name"] == name), None)
            if not artifact:
                continue
            raw = download_artifact(artifact["id"])
            if (len(raw) != artifact["size_in_bytes"]
                    or "sha256:" + hashlib.sha256(raw).hexdigest() != artifact.get("digest")):
                raise ValueError("snapshot archive SHA-256 mismatch")
            files = _verify_snapshot(raw, reuse, expected)
            for filename, data in files.items():
                target = base / filename
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
            print(f"[snapshot] RESTORED verified {artifact['id']} from run {run['id']}; reuse={len(reuse)}; candidate ZIP downloads=0", flush=True)
            return
        except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as exc:
            print(f"[snapshot] Rejected run {run.get('id')}: {type(exc).__name__}: {exc}", flush=True)
    print("[snapshot] No compatible materialized view; selective ZIP recovery required", flush=True)


if __name__ == "__main__":
    main()
