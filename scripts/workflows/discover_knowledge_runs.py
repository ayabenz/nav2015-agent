"""Read-only GitHub Actions discovery. Never infer compatibility from commit SHA."""
import argparse
import io
import json
import os
import re
import urllib.request
import urllib.error
import urllib.parse
import zipfile
from pathlib import Path
from knowledge_generation import atomic_json
from knowledge_lifecycle import identity

def discover(get, repository, workflow, snapshot):
    base = f"/repos/{repository}/actions"
    matches = []
    incomplete = False
    scanned = 0
    # Bound historical discovery; absence of a match is not proof of no active build.
    for page in range(1, 11):
        runs = get(f"{base}/workflows/{workflow}/runs?branch=datascrip&status=completed&per_page=100&page={page}")["workflow_runs"]
        for run in runs:
            scanned += 1
            if run["conclusion"] != "success":
                continue
            artifacts_response = get(f"{base}/runs/{run['id']}/artifacts?per_page=100")
            artifacts = artifacts_response["artifacts"]
            if artifacts_response.get("total_count", len(artifacts)) > len(artifacts):
                incomplete = True
            for artifact in artifacts:
                if artifact["expired"] or artifact["name"] != f"knowledge-lifecycle-validation-{run['id']}":
                    continue
                try:
                    raw = get(f"{base}/artifacts/{artifact['id']}/zip", binary=True)
                    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                        receipt = json.loads(archive.read("orchestration-receipt.json"))
                        audit = json.loads(archive.read("lifecycle-audit.json"))
                        generation = json.loads(archive.read("generation-receipt.json"))
                    if (receipt["schema_version"] == 1
                        and receipt["commit_sha"] == run["head_sha"]
                        and identity(receipt["current_identities"]) == snapshot
                        and receipt["decision"]["snapshot"] == snapshot
                        and receipt.get("production_dispatched") is False
                        and audit.get("current_identities") == receipt["current_identities"]
                        and generation.get("status") == "passed"):
                        matches.append({"run_id": run["id"], "artifact_id": artifact["id"],
                            "snapshot": snapshot, "status": "completed", "conclusion": "success",
                            "scope": "validation_only_not_production"})
                except urllib.error.HTTPError as error:
                    if error.code not in (404, 410):
                        raise
                    continue
                except (KeyError, ValueError, TypeError, zipfile.BadZipFile):
                    continue
        if len(runs) < 100:
            break
    else:
        incomplete = True
    return {"matches": matches, "history_complete": not incomplete, "scanned_runs": scanned}

class ArtifactRedirect(urllib.request.HTTPRedirectHandler):
    """Do not forward GitHub credentials to signed storage URLs."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if redirected and urllib.parse.urlsplit(newurl).netloc != urllib.parse.urlsplit(req.full_url).netloc:
            redirected.remove_header("Authorization")
        return redirected

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", required=True)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repository):
        parser.error("invalid repository")
    token = os.environ["GH_TOKEN"]
    opener = urllib.request.build_opener(ArtifactRedirect())
    def get(path, binary=False):
        request = urllib.request.Request("https://api.github.com" + path,
            headers={"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"})
        with opener.open(request, timeout=60) as response:
            data = response.read()
        return data if binary else json.loads(data)
    plan = json.loads(args.plan.read_text())
    result = discover(get, args.repository, "knowledge-lifecycle-validation.yml", plan["decision"]["snapshot"])
    # Validation receipts are never equivalent to production build receipts.
    atomic_json(args.output, {"schema_version": 2, "validation_matches": result["matches"],
        "history_complete": result["history_complete"], "scanned_runs": result["scanned_runs"],
        "active_runs": [], "production_dispatched": False})

if __name__ == "__main__":
    main()
