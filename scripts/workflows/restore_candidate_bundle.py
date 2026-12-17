#!/usr/bin/env python3
"""Optional transport bundle; individual validated artifacts remain authoritative."""
import hashlib
import json
import os
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path
from inventory_utils import write_cached_artifact

NAME = "candidate-reusable-bundle"

def shard(cid):
    return int(hashlib.sha256(cid.encode()).hexdigest()[:8], 16) % 32


def restore(selected=None):
    index = Path("candidate-reuse-index/validated_candidate_artifacts.json")
    if not index.exists():
        return
    records = json.loads(index.read_text())
    pending = set(json.loads(os.environ.get("PENDING_CANDIDATE_IDS") or "[]"))
    records = {cid: row for cid, row in records.items() if cid not in pending}
    if selected is not None:
        records = {cid: row for cid, row in records.items() if cid in selected}
    if not records:
        return
    if selected is not None:
        from inventory_utils import download_artifact
        for bucket in sorted({shard(cid) for cid in records}):
            name = f"candidate-result-bundle-{bucket:02d}"
            try:
                req = urllib.request.Request(f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/artifacts?name={name}&per_page=10", headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"})
                with urllib.request.urlopen(req, timeout=30) as response:
                    artifacts = json.load(response)["artifacts"]
                artifact = next((a for a in artifacts if not a["expired"]), None)
                if not artifact:
                    continue
                import io
                with zipfile.ZipFile(io.BytesIO(download_artifact(artifact["id"]))) as outer:
                    with zipfile.ZipFile(io.BytesIO(outer.read(f"{name}.zip"))) as archive:
                        for cid, row in records.items():
                            if shard(cid) != bucket:
                                continue
                            try:
                                payload = archive.read(f"candidates/{row['zip_sha256']}.zip")
                                if len(payload) == int(row["zip_size_bytes"]) and hashlib.sha256(payload).hexdigest() == row["zip_sha256"]:
                                    write_cached_artifact("results", int(row["result_artifact_id"]), payload)
                            except KeyError:
                                continue
                print(f"[shard bundle] Restored shard {bucket:02d}")
            except Exception as exc:
                print(f"[shard bundle] Unavailable shard {bucket:02d}: {type(exc).__name__}")
        return
    try:
        repo = os.environ["GH_REPOSITORY"]
        headers = {"Authorization": "Bearer " + os.environ["GH_TOKEN"],
                   "Accept": "application/vnd.github+json"}
        url = f"https://api.github.com/repos/{repo}/actions/artifacts?name={NAME}&per_page=10"
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
            artifacts = json.load(response)["artifacts"]
        artifact = next((a for a in artifacts if not a["expired"] and str(a["workflow_run"]["id"]) != os.environ["GITHUB_RUN_ID"]), None)
        if artifact is None:
            print("[bundle] No previous bundle; individual fallback")
            return
        # Obtain a signed blob URL without forwarding the API token to storage.
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, newurl):
                return None
        endpoint = f"https://api.github.com/repos/{repo}/actions/artifacts/{artifact['id']}/zip"
        try:
            urllib.request.build_opener(NoRedirect()).open(urllib.request.Request(endpoint, headers=headers), timeout=30)
            raise ValueError("Expected artifact redirect")
        except urllib.error.HTTPError as exc:
            if exc.code != 302:
                raise
            location = exc.headers["Location"]
        if not location.startswith("https://"):
            raise ValueError("Invalid artifact redirect")
        import shutil
        with tempfile.TemporaryDirectory() as directory:
            outer = Path(directory) / "outer.zip"
            inner = Path(directory) / "bundle.zip"
            with urllib.request.urlopen(location, timeout=180) as response, outer.open("wb") as out:
                shutil.copyfileobj(response, out)
            with zipfile.ZipFile(outer) as archive, archive.open("candidate-bundle.zip") as source, inner.open("wb") as out:
                shutil.copyfileobj(source, out)
            count = 0
            with zipfile.ZipFile(inner) as archive:
                for cid, row in records.items():
                    member = f"candidates/{row['zip_sha256']}.zip"
                    try:
                        info = archive.getinfo(member)
                        if info.file_size != int(row["zip_size_bytes"]):
                            continue
                        payload = archive.read(info)
                        if hashlib.sha256(payload).hexdigest() != row["zip_sha256"]:
                            continue
                        write_cached_artifact("results", int(row["result_artifact_id"]), payload)
                        count += 1
                    except (KeyError, OSError, ValueError, zipfile.BadZipFile):
                        continue
            print(f"[bundle] Restored {count}/{len(records)} verified candidates from artifact {artifact['id']}")
    except Exception as exc:
        print(f"[bundle] Unavailable ({type(exc).__name__}); individual fallback")

def build():
    base = Path("reports/datascrip/business_process")
    partial = "--partial" in sys.argv
    index = Path("candidate-reuse-index/validated_candidate_artifacts.json")
    if partial and not index.exists():
        return
    registry = json.loads(index.read_text()) if partial else json.loads((base / "candidate_manifest.json").read_text())["candidates"]
    expected = {row["zip_sha256"] for row in registry.values() if row.get("zip_sha256")}
    found = {}
    paths = list(Path("candidate-results").rglob("*.zip"))
    if partial:
        paths += list(Path(".cache/nav-artifacts/results").glob("*.zip"))
    for path in paths:
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if digest in expected:
            found[digest] = path
    if not found or (not partial and set(found) != expected):
        print(f"[bundle] Incomplete local ZIP coverage {len(found)}/{len(expected)}; preserve previous bundle")
        return
    with zipfile.ZipFile("candidate-bundle.zip.tmp", "w", compression=zipfile.ZIP_STORED) as archive:
        for digest, path in sorted(found.items()):
            archive.write(path, f"candidates/{digest}.zip")
        archive.writestr("bundle_manifest.json", json.dumps({"schema_version": 1, "digests": sorted(found)}))
    Path("candidate-bundle.zip.tmp").replace("candidate-bundle.zip")
    print(f"[bundle] Built {len(found)} verified ZIPs")
    if not partial:
        root = Path("candidate-shard-bundles")
        root.mkdir(exist_ok=True)
        for bucket in range(32):
            digests = {row.get("zip_sha256") for cid, row in registry.items() if shard(cid) == bucket}
            if not digests or not digests.issubset(found):
                continue
            with zipfile.ZipFile(root / f"candidate-result-bundle-{bucket:02d}.zip", "w", compression=zipfile.ZIP_STORED) as archive:
                for digest in sorted(digests):
                    archive.write(found[digest], f"candidates/{digest}.zip")

if __name__ == "__main__":
    build() if "--build" in sys.argv else restore()
