"""Read-only GitHub Actions discovery. Never infer compatibility from commit SHA."""
import argparse
import io
import json
import os
import re
import urllib.request
import zipfile
from pathlib import Path
from knowledge_generation import atomic_json
from knowledge_lifecycle import identity

def discover(get, repository, workflow, snapshot):
    base = f"/repos/{repository}/actions"
    matches = []
    for page in range(1, 11):
        runs = get(f"{base}/workflows/{workflow}/runs?branch=datascrip&status=completed&per_page=100&page={page}")["workflow_runs"]
        for run in runs:
            if run["conclusion"] != "success":
                continue
            artifacts = get(f"{base}/runs/{run['id']}/artifacts?per_page=100")["artifacts"]
            for artifact in artifacts:
                if artifact["expired"] or artifact["name"] != f"knowledge-lifecycle-validation-{run['id']}":
                    continue
                raw = get(f"{base}/artifacts/{artifact['id']}/zip", binary=True)
                try:
                    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                        receipt = json.loads(archive.read("orchestration-receipt.json"))
                    if (receipt["schema_version"] == 1
                        and receipt["commit_sha"] == run["head_sha"]
                        and identity(receipt["current_identities"]) == snapshot
                        and receipt["decision"]["snapshot"] == snapshot):
                        matches.append({"run_id": run["id"], "artifact_id": artifact["id"],
                            "snapshot": snapshot, "status": "completed", "conclusion": "success",
                            "scope": "validation_only_not_production"})
                except (KeyError, ValueError, TypeError, zipfile.BadZipFile):
                    continue
        if len(runs) < 100:
            break
    return matches

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repository):
        parser.error("invalid repository")
    token = os.environ["GH_TOKEN"]
    def get(path, binary=False):
        request = urllib.request.Request("https://api.github.com" + path,
            headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(request, timeout=60) as response:
            data = response.read()
        return data if binary else json.loads(data)
    plan = json.loads(args.plan.read_text())
    matches = discover(get, args.repository, "knowledge-lifecycle-validation.yml", plan["decision"]["snapshot"])
    atomic_json(args.output, {"schema_version": 1, "validation_matches": matches,
        "active_runs": [], "production_dispatched": False})

if __name__ == "__main__":
    main()
