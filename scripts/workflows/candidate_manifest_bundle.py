#!/usr/bin/env python3
"""Transport immutable manifest ZIPs; existing validation remains authoritative."""
import hashlib
import io
import json
import os
import sys
import urllib.request
import zipfile
from pathlib import Path
from inventory_utils import artifact_cache_path, download_artifact, write_cached_artifact

NAME = "candidate-manifest-bundle"

def restore():
    rows = json.loads(Path("existing_candidate_artifacts.json").read_text())
    expected = {int(r["id"]): r for r in rows if r["name"].startswith("candidate-manifest-")}
    try:
        url = f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/actions/artifacts?name={NAME}&per_page=10"
        req = urllib.request.Request(url, headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"], "Accept": "application/vnd.github+json"})
        with urllib.request.urlopen(req, timeout=30) as response:
            artifacts = json.load(response)["artifacts"]
        artifact = next((a for a in artifacts if not a["expired"]), None)
        if not artifact:
            print("[manifest bundle] No seed yet")
            return
        with zipfile.ZipFile(io.BytesIO(download_artifact(artifact["id"]))) as outer:
            with zipfile.ZipFile(io.BytesIO(outer.read("candidate-manifest-bundle.zip"))) as bundle:
                count = 0
                for name in bundle.namelist():
                    if not name.endswith(".zip") or not name[:-4].isdigit():
                        continue
                    aid = int(name[:-4])
                    row = expected.get(aid)
                    if not row:
                        continue
                    payload = bundle.read(name)
                    if len(payload) != int(row["size_in_bytes"]):
                        continue
                    with zipfile.ZipFile(io.BytesIO(payload)) as manifest:
                        if manifest.testzip() is not None:
                            continue
                    write_cached_artifact("manifests", aid, payload)
                    count += 1
                print(f"[manifest bundle] Restored {count} immutable manifest ZIPs")
    except Exception as exc:
        print(f"[manifest bundle] Fallback: {type(exc).__name__}")

def build():
    rows = json.loads(Path("existing_candidate_artifacts.json").read_text())
    paths = []
    for row in rows:
        if not row["name"].startswith("candidate-manifest-"):
            continue
        path = artifact_cache_path("manifests", int(row["id"]))
        if path.is_file() and path.stat().st_size == int(row["size_in_bytes"]):
            paths.append(path)
    if not paths:
        return
    with zipfile.ZipFile("candidate-manifest-bundle.zip", "w", compression=zipfile.ZIP_STORED) as bundle:
        for path in sorted(set(paths)):
            bundle.write(path, path.name)
    print(f"[manifest bundle] Built {len(set(paths))} manifest ZIPs")

if __name__ == "__main__":
    build() if "--build" in sys.argv else restore()
