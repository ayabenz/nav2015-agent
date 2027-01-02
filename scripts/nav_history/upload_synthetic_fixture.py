"""Upload *only* offline synthetic ZIP test fixtures to segregated private S3.

Never writes history/staging, history/active, nav2015/active, official source,
production, or the immutable indexed generations namespace. The upload has
explicit sha256 readback and refuses to overwrite existing different bytes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path

from nav_history.railway_bucket_bridge import configure
from nav_history.private_store import client_and_bucket

EXPECTED_BUCKET = "nav2015-private-evidence-djrjpe"
FILES = ("datascrip-history-v1.zip", "datascrip.zip", "expected-history-changes.json")
EXPANDED_FILES = ("datascrip-expanded-v1.zip", "datascrip-expanded-v2.zip",
                  "datascrip-expanded-v3.zip", "expanded-history-matrix.json")


def _hash_file(path: Path) -> tuple[str, int]:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest(), path.stat().st_size


def _hash_stream(stream) -> tuple[str, int]:
    digest = hashlib.sha256()
    size = 0
    while block := stream.read(1024 * 1024):
        size += len(block)
        digest.update(block)
    return digest.hexdigest(), size


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--credentials", required=True, type=Path)
    parser.add_argument("--dir", required=True, type=Path)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--mode", choices=("basic", "expanded"), default="basic")
    args = parser.parse_args()

    if not args.run_id.isdecimal() or len(args.run_id) > 25:
        raise SystemExit("Invalid isolated test run ID")
    root = args.dir.resolve(strict=True)
    manifest_name = ("expanded-history-matrix.json" if args.mode == "expanded"
                     else "expected-history-changes.json")
    manifest = json.loads((root / manifest_name).read_text())
    if (manifest.get("simulation_only") is not True
            or manifest.get("never_deploy_or_publish") is not True):
        raise SystemExit("Only untrusted, clearly labeled QA fixtures can be uploaded")
    if args.mode == "expanded":
        from scripts.nav_history.build_expanded_matrix import EXPECTED_BASELINE_SHA
        if (manifest.get("source_zip_sha256") != EXPECTED_BASELINE_SHA
                or manifest.get("case_count") != 40):
            raise ValueError("Expanded fixture must reference pinned real Datascrip and 40 cases")
        for name in EXPANDED_FILES[:-1]:
            digest, size = _hash_file(root / name)
            if manifest.get("files", {}).get(name) != {"sha256": digest, "size_bytes": size}:
                raise ValueError("Expanded file does not match pinned synthetic manifest")
    configure(args.credentials, EXPECTED_BUCKET)
    s3, bucket = client_and_bucket()
    if bucket != EXPECTED_BUCKET:
        raise SystemExit("Unexpected private bucket")
    prefix = f"history/synthetic_qa/{args.run_id}" + (
        "/expanded" if args.mode == "expanded" else "")
    receipts = {}
    for name in (EXPANDED_FILES if args.mode == "expanded" else FILES):
        path = root / name
        assert path.resolve().parent == root and path.is_file()
        digest, size = _hash_file(path)
        key = f"{prefix}/{name}"
        try:
            response = s3.get_object(Bucket=bucket, Key=key)
        except Exception as exc:
            missing = (
                getattr(exc, "response", {}).get("Error", {}).get("Code")
                in {"NoSuchKey", "404", "NotFound"}
                or type(exc).__name__ == "NoSuchKey"
            )
            if not missing:
                raise
            s3.upload_file(str(path), bucket, key)
        else:
            old_sha, old_size = _hash_stream(response["Body"])
            if old_sha != digest or old_size != size:
                raise ValueError("Refusing to overwrite a populated QA fixture key")
        returned = s3.get_object(Bucket=bucket, Key=key)
        remote_sha, remote_size = _hash_stream(returned["Body"])
        if (remote_sha, remote_size) != (digest, size):
            raise ValueError("Synthetic history QA upload readback checksum mismatch")
        receipts[name] = {"key": key, "sha256": digest, "size_bytes": size}
    report = {
        "status": "verified_private_qa_only",
        "simulation_only": True,
        "never_activate_history": True,
        "run_id": args.run_id,
        "mode": args.mode,
        "files": receipts,
    }
    (root / "private-upload-receipt.json").write_text(json.dumps(
        report, indent=2, sort_keys=True) + "\n")
    # Public CI logs only contain key hashes and sizes. No source bytes,
    # temporary presigned URLs or bucket credentials are printed.
    print("NAV_HISTORY_PRIVATE_QA_UPLOADED", json.dumps(report, sort_keys=True))


if __name__ == "__main__":
    main()
