#!/usr/bin/env python3
"""Compare all original candidate result artifacts without retracing or parsing JSON.

Per-run API pagination, outer-artifact digest validation, nested ZIP SHA-256,
and ZIP central-directory uncompressed-size accounting. Checkpoints are
per candidate and can be restored from a prior trusted workflow cache.
"""
from __future__ import annotations
import concurrent.futures
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import urllib.request
import zipfile

REPO = os.environ["GH_REPOSITORY"]
TOKEN = os.environ["GH_TOKEN"]
RUNS = {"success": 49686568745, "oom": 50207355657}
ROOT = Path("artifact-size-inspection")
ROOT.mkdir(exist_ok=True)

def api(url: str, *, binary: bool = False):
    request = urllib.request.Request(
        url, headers={"Authorization": "Bearer " + TOKEN,
        "Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"})
    with urllib.request.urlopen(request, timeout=120) as response:
        data = response.read()
    return data if binary else json.loads(data)

def artifacts_for_run(run_id: int) -> list[dict]:
    found = []
    for page in range(1, 40):
        payload = api(f"https://api.github.com/repos/{REPO}/actions/runs/{run_id}/artifacts?per_page=100&page={page}")
        items = payload["artifacts"]
        found.extend(items)
        if len(items) < 100:
            break
    else:
        raise RuntimeError("Pagination exceeded expected maximum")
    return [x for x in found if x["name"].startswith("candidate-result-")]

def digest_bytes(b: bytes, expected: str, name: str) -> None:
    if not expected.startswith("sha256:") or hashlib.sha256(b).hexdigest() != expected[7:]:
        raise ValueError(f"{name}: outer artifact digest mismatch")

def scan_inner_zip(data: bytes, artifact: dict) -> dict:
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        members = [x for x in z.infolist() if not x.is_dir()]
        detail = [x for x in members if x.filename.startswith("objects/") and x.filename.endswith(".json")]
        if len(detail) != 1:
            raise ValueError(f"{artifact['name']}: expected one objects/*.json, got {len(detail)}")
        info = detail[0]
        return {
            "candidate_id": artifact["name"].removeprefix("candidate-result-").replace("_", " "),
            "artifact_name": artifact["name"],
            "artifact_id": artifact["id"],
            "outer_artifact_bytes": artifact["size_in_bytes"],
            "zip_bytes": len(data),
            "zip_sha256": hashlib.sha256(data).hexdigest(),
            "json_member": info.filename,
            "json_uncompressed_bytes": info.file_size,
            "json_compressed_bytes": info.compress_size,
        }

def inspect_success(artifact: dict) -> dict:
    path = ROOT / "success" / (artifact["name"] + ".json")
    if path.exists():
        cached = json.loads(path.read_text())
        if cached.get("artifact_id") == artifact["id"] and cached.get("outer_artifact_bytes") == artifact["size_in_bytes"]:
            return cached
    # Follow GitHub's artifact redirect without forwarding the bearer token to
    # Azure blob storage (the regular urllib redirect may be rejected with 401).
    from inventory_utils import download_artifact
    archive = download_artifact(int(artifact["id"]), api_timeout=90, redirect_timeout=180)
    if len(archive) != artifact["size_in_bytes"]:
        raise ValueError(f"{artifact['name']}: outer archive size mismatch")
    digest_bytes(archive, artifact.get("digest") or "", artifact["name"])
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        nested = [x for x in z.infolist() if not x.is_dir() and x.filename.endswith(".zip")]
        if len(nested) != 1:
            raise ValueError(f"{artifact['name']}: expected one nested zip")
        inner = z.read(nested[0])
    record = scan_inner_zip(inner, artifact)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, sort_keys=True) + "\n")
    return record

def inspect_oom_bundle(artifacts: list[dict]) -> list[dict]:
    bundle = Path("oom-bundle")
    found = {}
    for file in bundle.rglob("*.zip"):
        name = "candidate-result-" + file.stem
        if name in found:
            raise ValueError("Duplicate bundle ZIP " + name)
        found[name] = file
    expected = {x["name"]: x for x in artifacts}
    if set(found) != set(expected):
        raise ValueError(f"OOM ZIP bundle incomplete: found={len(found)}, expected={len(expected)}, missing={len(set(expected)-set(found))}")
    records = []
    for name, artifact in sorted(expected.items()):
        data = found[name].read_bytes()
        records.append(scan_inner_zip(data, artifact))
    return records

def save_report(success: list[dict], oom: list[dict]):
    left = {x["artifact_name"]: x for x in success}
    right = {x["artifact_name"]: x for x in oom}
    if len(left) != 785 or len(right) != 785 or set(left) != set(right):
        raise ValueError(f"Unmatched candidate set: success={len(left)} oom={len(right)}")
    rows = []
    for name in sorted(left):
        a, b = left[name], right[name]
        rows.append({
            "candidate": name.removeprefix("candidate-result-"),
            "success_zip_bytes": a["zip_bytes"], "oom_zip_bytes": b["zip_bytes"],
            "zip_delta_bytes": b["zip_bytes"]-a["zip_bytes"],
            "zip_ratio": round(b["zip_bytes"]/a["zip_bytes"], 4) if a["zip_bytes"] else None,
            "success_json_bytes": a["json_uncompressed_bytes"],
            "oom_json_bytes": b["json_uncompressed_bytes"],
            "json_delta_bytes": b["json_uncompressed_bytes"]-a["json_uncompressed_bytes"],
            "json_ratio": round(b["json_uncompressed_bytes"]/a["json_uncompressed_bytes"], 4) if a["json_uncompressed_bytes"] else None,
            "same_zip_sha256": a["zip_sha256"] == b["zip_sha256"],
        })
    (ROOT/"artifact-size-comparison.json").write_text(json.dumps(rows, indent=2)+"\n")
    with (ROOT/"artifact-size-comparison.csv").open("w", newline="") as f:
        writer=csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader();writer.writerows(rows)
    totals = {}
    for name, results in [("success",success),("oom",oom)]:
        totals[name]={"count":len(results),"zip_bytes":sum(r["zip_bytes"] for r in results),
            "json_uncompressed_bytes":sum(r["json_uncompressed_bytes"] for r in results),
            "outer_artifact_bytes":sum(r["outer_artifact_bytes"] for r in results)}
        (ROOT/f"artifact-size-manifest-{name}.json").write_text(json.dumps(results,indent=2)+"\n")
    top=sorted(rows,key=lambda r:r["json_delta_bytes"],reverse=True)
    md=["# Hardened artifact comparison", "",
        "SUCCESS run: 49686568745; OOM run: 50207355657.",
        "Data: authenticated GitHub artifact listings and verified candidate ZIP central directories.",
        "", "| Run | ZIP bytes | Uncompressed detail JSON bytes | Candidates |",
        "|---|---:|---:|---:|"]
    for name in ("success","oom"):
        x=totals[name];md.append(f"| {name} | {x['zip_bytes']:,} | {x['json_uncompressed_bytes']:,} | {x['count']} |")
    md += ["","## Largest increases in uncompressed detail JSON",
        "| Candidate | SUCCESS bytes | OOM bytes | Delta bytes | Ratio |",
        "|---|---:|---:|---:|---:|"]
    for r in top[:30]:
        md.append(f"| {r['candidate']} | {r['success_json_bytes']:,} | {r['oom_json_bytes']:,} | {r['json_delta_bytes']:,} | {r['json_ratio']} |")
    (ROOT/"artifact-size-comparison.md").write_text("\n".join(md)+"\n")
    print("[comparison] VERIFIED",json.dumps(totals,sort_keys=True),flush=True)
    for row in top[:10]:
        print("[comparison top]",row["candidate"],row["json_delta_bytes"],row["json_ratio"],flush=True)

def main():
    inventories={}
    for name,run_id in RUNS.items():
        run=api(f"https://api.github.com/repos/{REPO}/actions/runs/{run_id}")
        if run.get("id") != run_id or run.get("conclusion") not in ("success","failure"):
            raise ValueError("Unexpected run metadata")
        items=artifacts_for_run(run_id)
        if len(items)!=785 or len({x["name"] for x in items})!=785 or any(x.get("expired") for x in items):
            raise ValueError(f"{name} artifact coverage/expiration mismatch: {len(items)}")
        inventories[name]=items
        (ROOT/f"artifact-api-{name}.json").write_text(json.dumps(items,indent=2)+"\n")
        print(f"[metadata] {name} run={run_id} head_sha={run.get('head_sha')} candidates={len(items)} bytes={sum(x['size_in_bytes'] for x in items)}",flush=True)
    # Save metadata even if the expensive inspection later encounters an error.
    print("[inspection] Validated both complete metadata sets. Inspecting SUCCESS nested ZIPs with 4 workers",flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        success=list(executor.map(inspect_success,inventories["success"]))
    oom=inspect_oom_bundle(inventories["oom"])
    save_report(success,oom)

if __name__=="__main__":
    main()
