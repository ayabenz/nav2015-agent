"""Immutable private NAV history generation publication and bounded recovery.

Only the private S3-compatible bucket holds historical source and SQLite.
Streaming read/write/attestation prevents archive-sized in-memory buffers.
Activation is fail-closed: an incomplete or non-descendant generation never
replaces history/active.json.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import tempfile

MAX_DB_BYTES = 3_000_000_000
MANIFEST_BYTES = 32768
SHA = re.compile(r"^[a-f0-9]{64}$")
GIT_SHA = re.compile(r"^[a-f0-9]{40,64}$")

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def digest_file(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            value.update(chunk)
    return value.hexdigest()

def credentials() -> dict:
    names = {
        "endpoint_url": "NAV_HISTORY_S3_ENDPOINT",
        "bucket": "NAV_HISTORY_S3_BUCKET",
        "region_name": "NAV_HISTORY_S3_REGION",
        "aws_access_key_id": "NAV_HISTORY_S3_ACCESS_KEY_ID",
        "aws_secret_access_key": "NAV_HISTORY_S3_SECRET_ACCESS_KEY",
    }
    values = {k: os.getenv(env, "") for k, env in names.items()}
    missing = [env for k, env in names.items() if not values[k]]
    if missing:
        raise RuntimeError("Missing private object-store settings: " + ", ".join(missing))
    if not values["endpoint_url"].startswith("https://"):
        raise RuntimeError("Private evidence object-store endpoint must use HTTPS")
    return values

def client_and_bucket():
    import boto3
    from botocore.config import Config
    opts = credentials()
    bucket = opts.pop("bucket")
    return boto3.client("s3", config=Config(s3={"addressing_style": "virtual"}), **opts), bucket

def history_prefix() -> str:
    """Restrict generation namespaces to the NAV history hierarchy."""
    prefix = os.environ.get("NAV_HISTORY_S3_PREFIX", "history")
    if not re.fullmatch(r"history(?:/[a-z0-9_-]+)*", prefix):
        raise ValueError("Invalid private history namespace")
    return prefix

def active_manifest(s3, bucket: str, name: str = 'active') -> dict | None:
    if name not in {'active', 'checkpoint'}:
        raise ValueError('Invalid history manifest kind')
    try:
        value = s3.get_object(Bucket=bucket, Key=f"{history_prefix()}/{name}.json")["Body"].read(MANIFEST_BYTES + 1)
    except Exception as exc:
        if (getattr(exc, "response", {}).get("Error", {}).get("Code")
                in {"NoSuchKey", "404", "NotFound"}
                or type(exc).__name__ == "NoSuchKey"):
            return None
        raise
    if len(value) > MANIFEST_BYTES:
        raise ValueError("NAV history manifest exceeds safety bound")
    manifest = json.loads(value)
    if not isinstance(manifest, dict):
        raise ValueError("Invalid NAV history manifest type")
    return manifest

def verify_source_database(path: Path, expected_commit: str) -> dict:
    if not GIT_SHA.fullmatch(expected_commit):
        raise ValueError("Invalid immutable history source commit")
    size = path.stat().st_size
    if not 0 < size <= MAX_DB_BYTES:
        raise ValueError("Private history SQLite exceeds bounded disk budget")
    with sqlite3.connect(f"file:{path.resolve()}?mode=ro", uri=True) as db:
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Historical SQLite integrity check failed")
        row = db.execute(
            "SELECT commit_sha,object_count,zip_sha256 FROM snapshots ORDER BY rowid DESC LIMIT 1"
        ).fetchone()
        snapshot_count = db.execute("SELECT COUNT(*) FROM snapshots").fetchone()[0]
    if row is None or row[0] != expected_commit:
        raise ValueError("History SQLite HEAD does not match immutable source commit")
    return {
        "schema_version": 1, "source_commit": expected_commit,
        "snapshot_count": snapshot_count, "object_count": row[1],
        "source_zip_sha256": row[2],
        "database_sha256": digest_file(path), "database_size": size,
        "evidence_status": "verified_structural_history",
        "runtime_impact_verified": False,
    }

def _receive(s3, bucket: str, key: str, folder: Path, sha: str, size: int) -> Path:
    if (not SHA.fullmatch(sha) or type(size) is not int
            or not 0 < size <= MAX_DB_BYTES):
        raise ValueError("Invalid private evidence digest or size")
    folder.mkdir(parents=True, exist_ok=True)
    temp = None
    try:
        with tempfile.NamedTemporaryFile(dir=folder, prefix=".history-",
                                         suffix=".partial", delete=False) as output:
            temp = Path(output.name)
            value = hashlib.sha256()
            received = 0
            source = s3.get_object(Bucket=bucket, Key=key)["Body"]
            while chunk := source.read(1024 * 1024):
                received += len(chunk)
                if received > size or received > MAX_DB_BYTES:
                    raise ValueError("Private history payload exceeds declared byte size")
                value.update(chunk)
                output.write(chunk)
        if received != size or value.hexdigest() != sha:
            raise ValueError("Private history evidence SHA-256/size mismatch")
        return temp
    except BaseException:
        if temp:
            temp.unlink(missing_ok=True)
        raise

def _check_active_ancestor(database: Path, manifest: dict, previous: dict | None):
    if not previous:
        return
    old = previous.get("source_commit")
    if not GIT_SHA.fullmatch(str(old)):
        raise ValueError("Unrecognized prior history generation")
    with sqlite3.connect(f"file:{database.resolve()}?mode=ro", uri=True) as db:
        if not db.execute("SELECT 1 FROM snapshots WHERE commit_sha=?", (old,)).fetchone():
            raise ValueError("New history generation does not contain active checkpoint")

def verify_current_source_generation(s3, bucket: str, expected_source_sha: str):
    """Require the already-active full MCP evidence to match the new ZIP."""
    try:
        body = s3.get_object(Bucket=bucket, Key="nav2015/active.json")["Body"].read(
            MANIFEST_BYTES + 1
        )
    except Exception as exc:
        raise ValueError("Current NAV evidence manifest could not be read") from exc
    if len(body) > MANIFEST_BYTES:
        raise ValueError("Current NAV evidence manifest oversized")
    current = json.loads(body)
    if (not isinstance(current, dict) or current.get("status") != "VERIFIED"
            or current.get("source_sha256") != expected_source_sha):
        raise ValueError("Current MCP evidence generation source mismatch")
    return {"current_source_sha256": current["source_sha256"],
            "full_generation_status": "verified_source_match"}


def publish(db_path: Path, expected_commit: str) -> dict:
    """Stage every verified snapshot privately; promote only after current source matches."""
    manifest = verify_source_database(db_path, expected_commit)
    s3, bucket = client_and_bucket()
    previous_active = active_manifest(s3, bucket)
    previous_checkpoint = active_manifest(s3, bucket, "checkpoint")
    for prior in (previous_active, previous_checkpoint):
        _check_active_ancestor(db_path, manifest, prior)
    key = f"{history_prefix()}/generations/{expected_commit}/{manifest['database_sha256']}.sqlite"
    if hasattr(s3, "upload_file"):
        s3.upload_file(str(db_path), bucket, key,
                       ExtraArgs={"Metadata": {"sha256": manifest["database_sha256"]}})
    else:
        with db_path.open("rb") as body:
            s3.put_object(Bucket=bucket, Key=key, Body=body,
                          Metadata={"sha256": manifest["database_sha256"]})
    temporary = _receive(s3, bucket, key, db_path.parent,
                         manifest["database_sha256"], manifest["database_size"])
    try:
        verify_source_database(temporary, expected_commit)
    finally:
        temporary.unlink(missing_ok=True)
    manifest["database_key"] = key
    if previous_active:
        manifest["previous_source_commit"] = previous_active.get("source_commit")
        manifest["previous_database_key"] = previous_active.get("database_key")
    # The checkpoint is independent from the MCP active history pointer.
    # Preserve a verified new snapshot even when current source generation
    # cannot yet be promoted, allowing resume without full ZIP replay.
    s3.put_object(
        Bucket=bucket, Key=f"{history_prefix()}/checkpoint.json",
        Body=json.dumps({**manifest, "activation_status": "checkpointed"}, sort_keys=True).encode("utf-8"),
        ContentType="application/json",
    )
    if os.environ.get("NAV_HISTORY_REQUIRE_CURRENT_SOURCE") == "1":
        try:
            verify_current_source_generation(s3, bucket, manifest["source_zip_sha256"])
        except ValueError:
            manifest["activation_status"] = "pending_full_evidence"
            return manifest
    manifest["activation_status"] = "active"
    s3.put_object(Bucket=bucket, Key=f"{history_prefix()}/active.json",
                  Body=json.dumps(manifest, sort_keys=True).encode("utf-8"),
                  ContentType="application/json")
    return manifest

def restore(destination: Path) -> dict | None:
    s3, bucket = client_and_bucket()
    manifest = active_manifest(s3, bucket, "checkpoint") or active_manifest(s3, bucket)
    if manifest is None:
        return None
    key = manifest.get("database_key")
    expected_sha = manifest.get("database_sha256")
    size = manifest.get("database_size")
    if (not isinstance(key, str)
            or not key.startswith(f"{history_prefix()}/generations/")
            or not key.endswith(".sqlite")):
        raise ValueError("Invalid private history manifest key")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = _receive(s3, bucket, key, destination.parent, expected_sha, size)
    try:
        verify_source_database(temporary, manifest["source_commit"])
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)
    return manifest

def main() -> None:
    import argparse
    p = argparse.ArgumentParser(description="NAV private history storage")
    p.add_argument("operation", choices=["restore", "publish"])
    p.add_argument("--database", required=True, type=Path)
    p.add_argument("--commit")
    args = p.parse_args()
    if args.operation == "restore":
        result = restore(args.database)
    else:
        if not args.commit:
            p.error("--commit is required for publish")
        result = publish(args.database, args.commit)
    print(json.dumps({"status": "success" if not result or result.get("activation_status") != "pending_full_evidence" else "pending",
                      "manifest": result}, ensure_ascii=True, sort_keys=True))
    if args.operation == "publish" and result.get("activation_status") == "pending_full_evidence":
        raise SystemExit(3)

if __name__ == "__main__":
    main()
