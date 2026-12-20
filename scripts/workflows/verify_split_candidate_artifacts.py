#!/usr/bin/env python3
"""Authenticate actual Hardened Worker ZIP, internal SQLite, and MCP SQLite artifacts."""
import argparse
import hashlib
import io
import json
import os
import re
import sqlite3
import tempfile
import urllib.request
import zipfile
from pathlib import Path

from inventory_utils import download_artifact
from native_candidate_sqlite import read_detail


def verify(run_id: int, candidate_id: str):
    repo = os.environ["GH_REPOSITORY"]
    token = os.environ["GH_TOKEN"]
    slug = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate_id).strip("._-")
    prefix = "https://api.github.com/repos/" + repo + "/actions"
    headers = {"Authorization": "Bearer " + token, "Accept": "application/vnd.github+json"}
    def get(path):
        with urllib.request.urlopen(urllib.request.Request(prefix + path, headers=headers), timeout=60) as response:
            return json.load(response)
    run = get(f"/runs/{run_id}")
    if (run["status"] != "completed" or run["head_branch"] != "integrate-metadata-aggregate-datascrip-20261219"
            or run["path"] != ".github/workflows/datascrip-candidate-inventory-hardened.yml"):
        raise ValueError("Untrusted Worker source workflow/run")
    jobs = get(f"/runs/{run_id}/jobs?per_page=100")["jobs"]
    if not any(j["name"].startswith("worker(") and j["conclusion"] == "success" for j in jobs):
        raise ValueError("Missing completed successful Worker")
    found = {}
    for page in range(1, 20):
        artifacts = get(f"/runs/{run_id}/artifacts?per_page=100&page={page}")["artifacts"]
        for artifact in artifacts:
            if artifact["name"] in {
                "candidate-result-" + slug, "candidate-manifest-" + slug,
                "nav-internal-candidate-references-" + slug, "nav-mcp-candidate-evidence-" + slug,
            }:
                if artifact["name"] in found or artifact.get("expired"):
                    raise ValueError("Duplicate/expired candidate artifact")
                found[artifact["name"]] = artifact
        if len(artifacts) < 100:
            break
    assert len(found) == 4, ("Missing one of the four isolated Worker artifacts", list(found))
    content = {}
    for name, artifact in found.items():
        outer = download_artifact(artifact["id"])
        if len(outer) != artifact["size_in_bytes"] or artifact.get("digest") != "sha256:" + hashlib.sha256(outer).hexdigest():
            raise ValueError("GitHub artifact archive SHA-256 mismatch: " + name)
        with zipfile.ZipFile(io.BytesIO(outer)) as container:
            files = [member for member in container.namelist() if not member.endswith("/")]
            if len(files) != 1:
                raise ValueError("Unexpected or duplicated archive files: " + name)
            data = container.read(files[0])
            if name.startswith("nav-") and Path(files[0]).name != slug + ".sqlite":
                raise ValueError("Unexpected SQLite artifact payload name")
            content[name] = data
    manifest = json.loads(content["candidate-manifest-" + slug])
    if (manifest["candidate_id"] != candidate_id
            or manifest["status"] != "completed"
            or manifest["internal_projection_version"] != 1
            or manifest["mcp_projection_version"] != 2
            or manifest["internal_artifact_id"] != found["nav-internal-candidate-references-" + slug]["id"]
            or manifest["mcp_evidence_artifact_id"] != found["nav-mcp-candidate-evidence-" + slug]["id"]
            or manifest["zip_artifact_id"] != found["candidate-result-" + slug]["id"]):
        raise ValueError("Worker manifest does not bind the three independent artifacts")
    source_zip = content["candidate-result-" + slug]
    if manifest["zip_sha256"] != hashlib.sha256(source_zip).hexdigest():
        raise ValueError("Canonical result ZIP mismatch")
    original_name = "objects/" + slug
    with zipfile.ZipFile(io.BytesIO(source_zip)) as candidate_archive:
        names = set(candidate_archive.namelist())
        # Native-first call-graph tracing intentionally emits only .sqlite,
        # not a redundant full JSON; byte parity against its immutable ZIP
        # native member is the authoritative equivalence proof in that case.
        original = (json.loads(candidate_archive.read(original_name + ".json"))
                    if original_name + ".json" in names else None)
        if original_name + ".sqlite" not in names:
            raise ValueError("Native internal SQLite was not packaged in canonical ZIP")
        embedded = candidate_archive.read(original_name + ".sqlite")
        if embedded != content["nav-internal-candidate-references-" + slug]:
            raise ValueError("Internal native artifact not identical to canonical ZIP native member")
        if "checkpoints/" + slug + ".sqlite" in names:
            with tempfile.TemporaryDirectory() as cpdir:
                checkpoint_path = Path(cpdir) / "checkpoint.sqlite"
                checkpoint_path.write_bytes(candidate_archive.read("checkpoints/" + slug + ".sqlite"))
                if not isinstance(read_detail(checkpoint_path), dict):
                    raise ValueError("Native traversal checkpoint malformed")
    internal_data = content["nav-internal-candidate-references-" + slug]
    mcp_data = content["nav-mcp-candidate-evidence-" + slug]
    if (manifest["internal_sqlite_sha256"] != hashlib.sha256(internal_data).hexdigest()
            or manifest["mcp_evidence_sha256"] != hashlib.sha256(mcp_data).hexdigest()
            or manifest["internal_sqlite_bytes"] != len(internal_data)
            or manifest["mcp_evidence_bytes"] != len(mcp_data)):
        raise ValueError("Internal/MCP manifest SHA-256 or sizes differ")
    with tempfile.TemporaryDirectory() as tmp:
        internal = Path(tmp) / "internal.sqlite"
        mcp = Path(tmp) / "mcp.sqlite"
        internal.write_bytes(internal_data)
        mcp.write_bytes(mcp_data)
        with sqlite3.connect(internal) as db:
            if db.execute("PRAGMA quick_check").fetchone() != ("ok",):
                raise ValueError("Invalid internal SQLite")
            if db.execute("PRAGMA user_version").fetchone()[0] != 1:
                raise ValueError("Internal schema must remain full native v1")
        with sqlite3.connect(mcp) as db:
            if db.execute("PRAGMA quick_check").fetchone() != ("ok",):
                raise ValueError("Invalid MCP SQLite")
            if db.execute("PRAGMA user_version").fetchone()[0] != 2:
                raise ValueError("MCP schema must be compressed v2")
            if db.execute("SELECT COUNT(*) FROM fields WHERE name='traversal_checkpoint'").fetchone()[0]:
                raise ValueError("Private traversal checkpoint leaked into MCP")
        internal_detail = read_detail(internal)
        mcp_detail = read_detail(mcp)
    if original is not None and internal_detail != original:
        missing = set(original) - set(internal_detail)
        extra = set(internal_detail) - set(original)
        differing = [key for key in set(original) & set(internal_detail) if original[key] != internal_detail[key]]
        for key in differing[:20]:
            left, right = original[key], internal_detail[key]
            print("INTERNAL_PARITY_DIAGNOSTIC", key, "original_type", type(left).__name__,
                  "native_type", type(right).__name__, "original_count", len(left) if hasattr(left,"__len__") else None,
                  "native_count", len(right) if hasattr(right,"__len__") else None, flush=True)
        raise ValueError(f"Internal SQLite not lossless: missing={sorted(missing)} extra={sorted(extra)} differs={sorted(differing)}")
    if mcp_detail != {key: value for key, value in internal_detail.items() if key != "traversal_checkpoint"}:
        raise ValueError("MCP SQLite differs from projected canonical evidence")
    print(f"SPLIT_NATIVE_SQLITE_REAL_ARTIFACT_PASS run={run_id} candidate={candidate_id} internal_bytes={len(internal_data)} mcp_bytes={len(mcp_data)} verified=4", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-id", required=True, type=int)
    parser.add_argument("--candidate", required=True)
    args = parser.parse_args()
    verify(args.run_id, args.candidate)
