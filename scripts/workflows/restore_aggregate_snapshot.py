import hashlib
import io
import json
import os
from pathlib import Path
import re
import urllib.request
import zipfile
from inventory_utils import download_artifact

def main():
    base = Path("reports/datascrip/business_process")
    headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"}
    try:
        # Query successful runs of this exact workflow/branch, then their artifacts.
        from urllib.parse import urlencode
        branch = os.environ["GITHUB_REF_NAME"]
        runs_url = f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/workflows/datascrip-candidate-inventory-testing.yml/runs?" + urlencode({"branch": branch, "status": "success", "per_page": 10})
        with urllib.request.urlopen(urllib.request.Request(runs_url, headers=headers), timeout=30) as response:
            runs = json.load(response)["workflow_runs"]
        for run in runs:
            # Full builds publish >1,500 candidate artifacts. Reading only the
            # first page of 100 silently missed the latest aggregate snapshot.
            artifact = None
            for attempt in range(int(run.get("run_attempt") or 1), 0, -1):
                name = f"candidate-aggregate-snapshot-{run['id']}-{attempt}"
                from urllib.parse import urlencode
                artifact_url = (f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/artifacts?"
                                + urlencode({"name": name, "per_page": 10}))
                with urllib.request.urlopen(urllib.request.Request(artifact_url, headers=headers), timeout=30) as response:
                    matches = json.load(response)["artifacts"]
                artifact = next((a for a in matches if a.get("name") == name
                                 and not a.get("expired")
                                 and (a.get("workflow_run") or {}).get("id") == run["id"]), None)
                if artifact:
                    break
            if not artifact:
                continue
            with zipfile.ZipFile(io.BytesIO(download_artifact(artifact["id"]))) as archive:
                receipt_name = "candidate_zero_work_receipt.json"
                receipt = json.loads(archive.read(receipt_name))
                names = ("candidate_manifest.json", "candidate_inventory_summary.json", "candidate_inventory_summary.md", "candidate_summary_cache.json")
                if set(receipt) != set(names):
                    raise ValueError("Invalid publication receipt")
                files = {name: archive.read(name) for name in names}
                if any(hashlib.sha256(data).hexdigest() != receipt[name] for name, data in files.items()):
                    raise ValueError("Snapshot digest mismatch")
                registry = json.loads(files["candidate_manifest.json"])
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
            print(f"[snapshot] Restored verified aggregate {artifact['id']}")
            return
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile) as exc:
        print(f"[snapshot] Restore unavailable: {type(exc).__name__}; normal candidate recovery")
if __name__ == "__main__":
    main()
