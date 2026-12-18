#!/usr/bin/env python3
"""Restore immutable worker-generated SQLite artifacts without retracing or conversion.

Current-run artifacts are discovered in one paginated listing, while cross-run
SQLite is reused only from authenticated candidate manifest-index references.
The original ZIP is still the digest-bound source of truth.
"""
from __future__ import annotations

import concurrent.futures
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import zipfile

try:
    from .download_current_run_candidate_zips import _fetch_artifact_page, verified_artifact_run_id, verify_recovery_run_with_github
    from .download_reusable_zips import download_artifact_with_retry
except ImportError:  # direct workflow invocation
    from download_current_run_candidate_zips import _fetch_artifact_page, verified_artifact_run_id, verify_recovery_run_with_github
    from download_reusable_zips import download_artifact_with_retry

HEX64 = re.compile(r"^[0-9a-f]{64}$")
NAME = re.compile(r"^candidate-sqlite-([A-Za-z][A-Za-z0-9]*_[0-9]+)$")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def candidate_ids():
    raw = os.environ.get("PENDING_CANDIDATE_IDS", "[]")
    ids = json.loads(raw)
    if not isinstance(ids, list) or any(not isinstance(x, str) for x in ids):
        raise ValueError("Invalid immutable pending candidate selection")
    return ids


def discover_current_sqlite(run_id: str) -> dict[str, dict]:
    result = {}
    page = 1
    while True:
        data = _fetch_artifact_page(page)
        rows = data.get("artifacts", [])
        if not isinstance(rows, list):
            raise ValueError("Malformed authenticated artifact index")
        for artifact in rows:
            name = artifact.get("name", "")
            if not name.startswith("candidate-sqlite-"):
                continue
            match = NAME.fullmatch(name)
            if not match or artifact.get("expired") or artifact.get("workflow_run", {}).get("id", int(run_id)) != int(run_id):
                raise ValueError("Untrusted current-run SQLite artifact")
            slug = match.group(1)
            if slug in result:
                raise ValueError(f"Duplicate worker SQLite artifact: {slug}")
            result[slug] = artifact
        if len(rows) < 100:
            break
        page += 1
    return result


def unpack_one(candidate_id: str, artifact: dict, expected_bundle_sha: str | None, destination: Path) -> dict:
    slug = candidate_id.replace(" ", "_")
    if not NAME.fullmatch("candidate-sqlite-" + slug):
        raise ValueError(f"Unsafe candidate ID {candidate_id}")
    if artifact.get("name") != f"candidate-sqlite-{slug}":
        raise ValueError(f"{candidate_id}: artifact identity mismatch")
    raw = download_artifact_with_retry(int(artifact["id"]))
    actual_outer = sha256_bytes(raw)
    github_digest = str(artifact.get("digest") or "")
    if github_digest and github_digest != "sha256:" + actual_outer:
        raise ValueError(f"{candidate_id}: GitHub outer artifact digest mismatch")
    with zipfile.ZipFile(io.BytesIO(raw)) as wrapper:
        members = [z for z in wrapper.infolist() if not z.is_dir()]
        if len(members) != 1 or Path(members[0].filename).name != f"{slug}-sqlite.zip":
            raise ValueError(f"{candidate_id}: expected one immutable SQLite bundle")
        with wrapper.open(members[0]) as stream:
            bundle = stream.read()
    if expected_bundle_sha and sha256_bytes(bundle) != expected_bundle_sha:
        raise ValueError(f"{candidate_id}: source manifest SQLite bundle digest mismatch")
    with zipfile.ZipFile(io.BytesIO(bundle)) as archive:
        expected = {
            f"{slug}/{slug.lower()}-complete.sqlite",
            f"{slug}/complete-canonical-report.json",
            f"{slug}/sqlite-reuse-receipt.json",
        }
        if {x.filename for x in archive.infolist()} != expected:
            raise ValueError(f"{candidate_id}: invalid SQLite bundle members")
        out = destination / slug
        out.mkdir(parents=True, exist_ok=False)
        try:
            for name in sorted(expected):
                member = archive.getinfo(name)
                if member.file_size <= 0:
                    raise ValueError(f"{candidate_id}: empty SQLite payload")
                target = out / name.rsplit("/", 1)[1]
                with archive.open(member) as source, target.open("xb") as result:
                    shutil.copyfileobj(source, result, length=1024 * 1024)
            receipt = json.loads((out / "sqlite-reuse-receipt.json").read_text())
            report = json.loads((out / "complete-canonical-report.json").read_text())
            if receipt.get("candidate_id") != slug or report.get("candidate_id") != slug:
                raise ValueError(f"{candidate_id}: source candidate identity differs")
            db = out / (slug.lower() + "-complete.sqlite")
            with db.open("rb") as stream:
                db_digest = hashlib.file_digest(stream, "sha256").hexdigest()
            if receipt.get("sqlite_sha256") != db_digest:
                raise ValueError(f"{candidate_id}: sqlite payload hash mismatch")
            if receipt.get("source_commit_sha") is None:
                raise ValueError(f"{candidate_id}: missing worker source generation provenance")
            return {"candidate_id": candidate_id, "sqlite_sha256": db_digest, "bundle_sha256": sha256_bytes(bundle)}
        except BaseException:
            shutil.rmtree(out)
            raise


def main() -> None:
    output = Path("candidate-sqlite")
    output.mkdir(parents=True, exist_ok=True)
    pending = candidate_ids()
    if os.environ.get("CANDIDATE_ARTIFACT_RUN_ID") and os.environ["CANDIDATE_ARTIFACT_RUN_ID"] != os.environ.get("GITHUB_RUN_ID"):
        verify_recovery_run_with_github(os.environ)
    run_id = verified_artifact_run_id(os.environ)
    found = discover_current_sqlite(run_id)
    wanted = {cid.replace(" ", "_"): cid for cid in pending}
    if set(found) != set(wanted):
        raise RuntimeError(f"Worker SQLite coverage mismatch: expected={len(wanted)}, discovered={len(found)}; "
                           f"missing={sorted(set(wanted)-set(found))[:10]}")
    index_path = Path("candidate-reuse-index/validated_candidate_artifacts.json")
    reuse = json.loads(index_path.read_text()) if index_path.exists() else {}
    jobs = []
    for slug, artifact in found.items():
        jobs.append((wanted[slug], artifact, None))
    # Only restore SQLite for historical ZIPs actually needed by this Aggregate.
    # Verified cache hits do not need database downloads in warm runs.
    available_zip_slugs = {p.stem for p in Path("candidate-results").rglob("*.zip")}
    # Reuse exact SQLite artifact ID stored in the separately verified candidate manifest.
    for cid, entry in reuse.items():
        if cid in pending or cid.replace(" ", "_") not in available_zip_slugs or not isinstance(entry, dict):
            continue
        artifact_id = entry.get("sqlite_artifact_id")
        bundle_sha = entry.get("sqlite_bundle_sha256")
        if artifact_id is None:
            continue  # Legacy ZIP remains readable; never regenerate SQLite in Aggregate.
        if not isinstance(artifact_id, int) or artifact_id <= 0 or not HEX64.fullmatch(str(bundle_sha)):
            raise ValueError(f"{cid}: invalid authenticated historical SQLite manifest receipt")
        jobs.append((cid, {"id": artifact_id, "name": "candidate-sqlite-" + cid.replace(" ", "_")}, bundle_sha))
    all_rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(unpack_one, cid, artifact, digest, output): cid for cid, artifact, digest in jobs}
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            all_rows.append(result)
            if len(all_rows) % 25 == 0 or len(all_rows) == len(jobs):
                print(f"[worker sqlite] downloaded and verified {len(all_rows)}/{len(jobs)}", flush=True)
    (output / "download-receipt.json").write_text(
        json.dumps({"source_run_id": int(run_id), "count": len(all_rows), "candidates": sorted(all_rows, key=lambda x:x["candidate_id"])},
                   sort_keys=True, indent=2) + "\n"
    )
    print(f"[worker sqlite] VERIFIED persistent worker SQLite available={len(all_rows)} pending={len(pending)}", flush=True)


if __name__ == "__main__":
    main()
