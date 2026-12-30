"""Publish verified NAV evidence to PRIVATE Railway S3; activate manifest LAST.

Never upload private NAV source to GitHub artifacts, GHCR Public or logs.
Run only in manually triggered staging CI with scoped Railway credentials.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sqlite3
import zipfile

PREFIX = "nav2015/generations/"
SCHEMA = "nav-private-evidence-bucket-v1"


def sha(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def publish(repository: Path, archive: Path, sealed_receipt: Path, credentials: Path) -> dict:
    import boto3
    from boto3.s3.transfer import TransferConfig
    from botocore.config import Config
    from verify_prebuilt_semantic import verify
    repository = repository.resolve()
    archive = archive.resolve()
    metadata = json.loads(sealed_receipt.read_text(encoding="utf-8"))
    if (archive.stat().st_size != metadata["bytes"]
            or sha(archive) != metadata["sha256"]):
        raise ValueError("Sealed private NAV archive SHA-256 mismatch")
    with zipfile.ZipFile(archive) as zf:
        if zf.testzip() is not None:
            raise ValueError("Native sealed evidence CRC check failed")
        names = set(zf.namelist())
        if not (any(x.endswith("native-candidates/catalog.sqlite") for x in names)
                and any("native-candidates/candidates/" in x and x.endswith(".sqlite") for x in names)
                and "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json" in names):
            raise ValueError("Sealed private NAV archive is incomplete")
    verified = verify(repository)
    if verified["status"] != "VERIFIED_PREBUILT_DATASCRIP_SOURCE_INDEX":
        raise ValueError("Source/semantic provenance mismatch")
    paths = {
        "sealed-active.zip": archive,
        "source_body.db": repository / "data/search/datascrip/source_body.db",
        "source_semantic.db": repository / "data/search/datascrip/source_semantic.db",
        "source_semantic_manifest.json": repository / "data/search/datascrip/source_semantic_manifest.json",
    }
    creds = json.loads(credentials.read_text(encoding="utf-8"))
    # Never print or artifact this file: it contains private bucket credentials.
    if (not creds.get("endpoint", "").startswith("https://")
            or not str(creds.get("urlStyle", "")).startswith("virtual")):
        raise ValueError("Railway S3 endpoint requires HTTPS virtual host routing")
    bucket = creds["bucketName"]
    client = boto3.client("s3", endpoint_url=creds["endpoint"],
        region_name=creds["region"], aws_access_key_id=creds["accessKeyId"],
        aws_secret_access_key=creds["secretAccessKey"],
        config=Config(s3={"addressing_style": "virtual"}, retries={"max_attempts": 3}))
    digests = {name: {"sha256": sha(path), "bytes": path.stat().st_size}
               for name, path in paths.items()}
    source_id = verified["source_sha256"]
    generation_id = hashlib.sha256(json.dumps(
        {"source": source_id, "objects": digests}, sort_keys=True
    ).encode()).hexdigest()
    objects = {}
    for name, path in paths.items():
        entry = digests[name]
        key = f"{PREFIX}{generation_id}/{name}"
        objects[name] = {"key": key, **entry}
        try:
            found = client.head_object(Bucket=bucket, Key=key)
        except client.exceptions.ClientError as exc:
            if exc.response.get("Error", {}).get("Code") not in ("404", "NoSuchKey", "NotFound"):
                raise
            found = None
        if found is None:
            client.upload_file(
                str(path), bucket, key,
                ExtraArgs={"Metadata": {"sha256": entry["sha256"]}},
                Config=TransferConfig(multipart_threshold=8*1024*1024,
                                      multipart_chunksize=8*1024*1024,
                                      max_concurrency=3),
            )
        actual = client.head_object(Bucket=bucket, Key=key)
        if (actual["ContentLength"] != entry["bytes"]
                or actual.get("Metadata", {}).get("sha256") != entry["sha256"]):
            raise ValueError("S3 upload size/hash metadata mismatch: " + name)
    manifest = {
        "schema": SCHEMA,
        "status": "VERIFIED",
        "source_sha256": source_id,
        "semantic_producer_commit": verified["producer_commit"],
        "native_catalog_sha256": metadata["catalog_sha256"],
        "generation": generation_id,
        "objects": objects,
    }
    # Reader fetches active.json only after all immutable artifacts were written
    # and the hash/size receipts were independently checked.
    client.put_object(Bucket=bucket, Key="nav2015/active.json",
                      Body=(json.dumps(manifest,sort_keys=True)+"\n").encode(),
                      ContentType="application/json", CacheControl="no-store")
    check = json.loads(client.get_object(Bucket=bucket,
                                        Key="nav2015/active.json")["Body"].read())
    if check != manifest:
        raise ValueError("S3 active generation manifest read-back mismatch")
    return {"status": "PRIVATE_BUCKET_EVIDENCE_PUBLISHED",
            "generation": generation_id,
            "object_count": len(objects),
            "total_bytes": sum(x["bytes"] for x in digests.values()),
            "semantic_units": verified["unit_count"],
            "semantic_vectors": verified["vector_count"],
            "source_sha256": source_id,
            "sealed_archive_sha256": metadata["sha256"],
            "private_bucket": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    parser.add_argument("--credentials", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(publish(args.repository,args.archive,args.receipt,args.credentials),sort_keys=True))
