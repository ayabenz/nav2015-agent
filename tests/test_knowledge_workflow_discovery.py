import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/workflows"))
from discover_knowledge_runs import ArtifactRedirect, discover
from knowledge_lifecycle import identity

def test_redirect_does_not_forward_credentials():
    request = urllib.request.Request("https://api.github.com/artifact",
        headers={"Authorization": "Bearer test"})
    redirected = ArtifactRedirect().redirect_request(request, None, 302, "", {},
        "https://storage.example.com/signed")
    assert redirected.get_header("Authorization") is None

def test_discovery_requires_exact_snapshot_and_success():
    identities = {"source": "source-a"}
    snapshot = identity(identities)
    receipt = {"schema_version": 1, "commit_sha": "commit-a",
        "current_identities": identities, "decision": {"snapshot": snapshot},
        "production_dispatched": False}
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("orchestration-receipt.json", json.dumps(receipt))
        archive.writestr("lifecycle-audit.json", json.dumps({"current_identities": identities}))
        archive.writestr("generation-receipt.json", json.dumps({"status": "passed"}))
    def get(path, binary=False):
        if binary:
            return buffer.getvalue()
        if "/workflows/" in path:
            return {"workflow_runs": [
                {"id": 1, "head_sha": "commit-a", "conclusion": "success"},
                {"id": 2, "head_sha": "commit-a", "conclusion": "failure"},
                {"id": 3, "head_sha": "commit-b", "conclusion": "success"}]}
        run = int(path.split("/runs/")[1].split("/")[0])
        return {"artifacts": [{"id": run, "expired": False,
            "name": f"knowledge-lifecycle-validation-{run}"}]}
    matches = discover(get, "owner/repo", "validation.yml", snapshot)
    assert matches["history_complete"] is True
    assert matches["scanned_runs"] == 3
    assert [match["run_id"] for match in matches["matches"]] == [1]
    assert matches["matches"][0]["scope"] == "validation_only_not_production"
    assert discover(get, "owner/repo", "validation.yml", "different")["matches"] == []

def test_truncated_artifact_listing_is_not_complete():
    def get(path, binary=False):
        if "/workflows/" in path:
            return {"workflow_runs": [{"id": 7, "head_sha": "x", "conclusion": "success"}]}
        return {"artifacts": [], "total_count": 101}
    result = discover(get, "owner/repo", "validation.yml", "unused")
    assert result["matches"] == []
    assert result["history_complete"] is False
    assert result["scanned_runs"] == 1
