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

def main():
    base = Path("reports/datascrip/business_process")
    headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"}
    api = f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/"
    def get(path):
        with urllib.request.urlopen(urllib.request.Request(api + path, headers=headers), timeout=30) as response:
            return json.load(response)
    hardened = os.environ.get("HARDENED_SNAPSHOT_REUSE") == "true"
    workflow = "datascrip-candidate-inventory-hardened.yml" if hardened else "datascrip-candidate-inventory-testing.yml"
    branch = os.environ["GITHUB_REF_NAME"]
    branches = [branch]
    if os.environ.get("ALLOW_BASELINE_DATASCRIP_REUSE") == "true" and branch.startswith("integrate-metadata-aggregate-datascrip-"):
        branches.append("datascrip")
    runs = []
    try:
        for reuse_branch in branches:
            runs.extend(get("workflows/" + workflow + "/runs?" + urlencode({"branch": reuse_branch, "status": "success", "per_page": 25}))["workflow_runs"])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"[snapshot] Discovery unavailable: {type(exc).__name__}: {exc}")
        return
    for run in runs:
        try:
            if run.get("head_branch") not in branches or run.get("conclusion") != "success" or run.get("path") != ".github/workflows/" + workflow:
                continue
            artifacts = get(f"runs/{run['id']}/artifacts?per_page=100")["artifacts"]
            artifact = next((a for a in artifacts if not a["expired"] and a["name"].startswith("candidate-aggregate-snapshot-")), None)
            if not artifact:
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
                    pending = set(json.loads(os.environ.get("PENDING_CANDIDATE_IDS", "[]")))
                    if set(registry["candidates"]) != set(index) | pending:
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
