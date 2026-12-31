"""Immutable private object-store publication and checksum-checked recovery.

This requires S3-compatible private credentials supplied by deployment secrets.
The code never logs keys or writes NAV evidence to GitHub artifacts.
"""
from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import tempfile
from pathlib import Path

def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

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
    # Import only when publishing; no S3 dependency for MCP runtime queries.
    import boto3
    from botocore.config import Config
    opts = credentials()
    bucket = opts.pop("bucket")
    client = boto3.client("s3", config=Config(s3={"addressing_style": "virtual"}),
                          **opts)
    return client, bucket

def active_manifest(s3, bucket: str) -> dict | None:
    try:
        response = s3.get_object(Bucket=bucket, Key="history/active.json")
        payload = response["Body"].read()
    except s3.exceptions.NoSuchKey:
        return None
    return json.loads(payload)

def verify_source_database(path: Path, expected_commit: str) -> tuple[bytes, dict]:
    payload = path.read_bytes()
    with sqlite3.connect(f"file:{path.resolve()}?mode=ro", uri=True) as conn:
        if conn.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Historical SQLite integrity check failed")
        rows = conn.execute(
            "SELECT commit_sha,object_count,zip_sha256 FROM snapshots ORDER BY rowid DESC LIMIT 1"
        ).fetchone()
        count = conn.execute("SELECT COUNT(*) FROM snapshots").fetchone()[0]
    if rows is None or rows[0] != expected_commit:
        raise ValueError("History SQLite HEAD does not match requested immutable commit")
    manifest = {
        "schema_version": 1, "source_commit": expected_commit,
        "snapshot_count": count, "object_count": rows[1],
        "source_zip_sha256": rows[2], "database_sha256": digest(payload),
        "database_size": len(payload), "evidence_status": "verified_structural_history",
        "runtime_impact_verified": False,
    }
    return payload, manifest

def publish(db_path: Path, expected_commit: str) -> dict:
    payload, manifest = verify_source_database(db_path, expected_commit)
    s3, bucket = client_and_bucket()
    key = f"history/generations/{expected_commit}/{manifest['database_sha256']}.sqlite"
    s3.put_object(Bucket=bucket, Key=key, Body=payload,
                  Metadata={"sha256": manifest["database_sha256"]})
    # Remote end-to-end read-back, not ETag equality (multipart ETag differs).
    body = s3.get_object(Bucket=bucket, Key=key)["Body"].read()
    if digest(body) != manifest["database_sha256"]:
        raise ValueError("Uploaded private SQLite verification failed")
    manifest["database_key"] = key
    previous = active_manifest(s3, bucket)
    if previous:
        manifest["previous_source_commit"] = previous.get("source_commit")
        manifest["previous_database_key"] = previous.get("database_key")
    # Last step: update pointer only after immutable upload is verified.
    s3.put_object(Bucket=bucket, Key="history/active.json",
                  Body=json.dumps(manifest, sort_keys=True).encode("utf-8"),
                  ContentType="application/json")
    return manifest

def restore(destination: Path) -> dict | None:
    s3, bucket = client_and_bucket()
    manifest = active_manifest(s3, bucket)
    if manifest is None:
        return None
    key = manifest.get("database_key")
    expected_sha = manifest.get("database_sha256")
    if not isinstance(key, str) or not key.startswith("history/generations/"):
        raise ValueError("Invalid private history manifest key")
    if not isinstance(expected_sha, str) or len(expected_sha) != 64:
        raise ValueError("Invalid private history manifest digest")
    payload = s3.get_object(Bucket=bucket, Key=key)["Body"].read()
    if digest(payload) != expected_sha:
        raise ValueError("Private history checksum mismatch")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".history-",
                                     suffix=".sqlite", delete=False) as output:
        temp = Path(output.name)
        output.write(payload)
    try:
        verify_source_database(temp, manifest["source_commit"])
        os.replace(temp, destination)
    finally:
        temp.unlink(missing_ok=True)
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
    # Only the metadata manifest is printed; no original source or credentials.
    print(json.dumps({"status": "success", "manifest": result},
                     ensure_ascii=True, sort_keys=True))

if __name__ == "__main__":
    main()
