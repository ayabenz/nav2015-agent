"""Restore prior, source-pinned full NAV semantic artifact without Railway credentials.

Read-only GitHub artifacts: verify exact checked-out original ZIP SHA,
independent source-body/semantic SQLite SHA and pinned model metadata. Never
pull unverified source from an artifact or publish original source bytes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import tempfile
import zipfile

FILES = ("source_body.db", "source_semantic.db",
         "source_semantic_manifest.json")
ARTIFACT_PREFIX = "aq-datascrip-full-semantic-"


def _run(command: list[str], *, timeout: int = 45) -> bytes:
    result = subprocess.run(command, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, timeout=timeout,
                            check=False)
    if result.returncode:
        # Never print GH_TOKEN or private artifact bytes. gh api stderr
        # contains the HTTP status and public endpoint, not auth credentials.
        detail = result.stderr.decode("utf-8", "replace")[:600]
        raise ValueError("Read-only GitHub artifacts API failed: " + detail)
    return result.stdout


def restore(source: pathlib.Path, output: pathlib.Path,
            repository: str | None = None) -> dict:
    if not os.environ.get("GH_TOKEN"):
        raise ValueError("GitHub Actions read-only artifact token missing")
    source = source.resolve(strict=True)
    if not zipfile.is_zipfile(source):
        raise ValueError("Original NAV source archive is not valid")
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    root = output.resolve()
    if root.exists() and any(root.iterdir()):
        raise ValueError("Previous source staging root must be empty")
    repository = repository or os.environ.get("GITHUB_REPOSITORY", "")
    if repository.count("/") != 1:
        raise ValueError("GitHub source repository context unavailable")
    candidates = []
    for page in range(1, 21):
        response = json.loads(_run([
            "gh", "api", f"/repos/{repository}/actions/artifacts?per_page=100&page={page}"
        ]))
        entries = response.get("artifacts") or []
        candidates.extend(record for record in entries if
                          record.get("name", "").startswith(ARTIFACT_PREFIX)
                          and not record.get("expired", True))
        if len(entries) < 100:
            break
    if not candidates:
        raise ValueError("Verified original semantic artifact unavailable")
    with tempfile.TemporaryDirectory(prefix="p11-original-artifact-") as folder:
        temp = pathlib.Path(folder)
        for record in sorted(candidates, key=lambda x:x["created_at"], reverse=True):
            archive = temp / "previous.zip"
            with archive.open("wb") as stream:
                subprocess.run([
                    "gh", "api",
                    f"/repos/{repository}/actions/artifacts/{record['id']}/zip",
                ], stdout=stream, stderr=subprocess.DEVNULL,
                    timeout=300, check=True)
            with zipfile.ZipFile(archive) as files:
                expected = {f"data/search/datascrip/{name}" for name in FILES}
                if not expected.issubset(files.namelist()):
                    continue
                manifest_bytes = files.read(
                    "data/search/datascrip/source_semantic_manifest.json")
                manifest = json.loads(manifest_bytes)
                if manifest.get("original_source_zip_sha256") != digest:
                    continue
                expected_sizes = (files.getinfo(name).file_size for name in expected)
                if sum(expected_sizes) > 1024 * 1024 * 1024:
                    raise ValueError("Unbounded semantic evidence ZIP")
                for name in expected:
                    target = root / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with files.open(name) as infile, target.open("wb") as dest:
                        shutil.copyfileobj(infile, dest, length=1024 * 1024)
                source_copy = root / "data/input/datascrip/datascrip.zip"
                source_copy.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, source_copy)
                from verify_prebuilt_semantic import verify
                try:
                    result = verify(
                        root, expected_producer_commit=manifest["workflow_commit_sha"]
                    )
                except Exception:
                    shutil.rmtree(root, ignore_errors=True)
                    raise
                if result["source_sha256"] != digest:
                    raise ValueError("Original semantic generation source mismatch")
                receipt = {
                    "schema": "nav-verified-previous-original-semantic-v1",
                    "source_sha256": digest,
                    "artifact_id": record["id"],
                    "unit_count": result["unit_count"],
                    "vector_count": result["vector_count"],
                    "publication_authorized": False,
                }
                print("P11_ORIGINAL_SOURCE_SEMANTIC_ARTIFACT_VERIFIED",
                      json.dumps(receipt, sort_keys=True))
                return receipt
    raise ValueError("No retained semantic artifact matches original source SHA")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=pathlib.Path, required=True)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    options = parser.parse_args()
    restore(options.source, options.output)


if __name__ == "__main__":
    main()
