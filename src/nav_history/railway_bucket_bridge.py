"""Use ephemeral Railway staging bucket credentials without exposing secrets.

Only call this from authenticated CI after obtaining a JSON credentials file.
No secret value is printed, persisted in git or included in report artifacts.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from .private_store import publish, restore, client_and_bucket, prune_generations

REQUIRED = {
    "endpoint": "NAV_HISTORY_S3_ENDPOINT",
    "bucketName": "NAV_HISTORY_S3_BUCKET",
    "region": "NAV_HISTORY_S3_REGION",
    "accessKeyId": "NAV_HISTORY_S3_ACCESS_KEY_ID",
    "secretAccessKey": "NAV_HISTORY_S3_SECRET_ACCESS_KEY",
}

def configure(credentials_json: Path, expected_bucket: str) -> None:
    document = json.loads(credentials_json.read_text(encoding="utf-8"))
    if not isinstance(document, dict):
        raise ValueError("Railway bucket credentials must be an object")
    if document.get("bucketName") != expected_bucket or document.get("urlStyle") not in ("virtual", "virtual-host"):
        raise ValueError("Unexpected Railway staging bucket identity or addressing style")
    for key, env in REQUIRED.items():
        value = document.get(key)
        if not isinstance(value, str) or not value:
            raise ValueError("Railway credential response missing required field " + key)
        os.environ[env] = value
    if not os.environ["NAV_HISTORY_S3_ENDPOINT"].startswith("https://"):
        raise ValueError("Railway staging bucket must use HTTPS")

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("operation", choices=["restore", "publish", "probe", "prune-plan", "prune-apply"])
    p.add_argument("--credentials", type=Path, required=True)
    p.add_argument("--expected-bucket", required=True)
    p.add_argument("--database", required=True, type=Path)
    p.add_argument("--commit")
    p.add_argument("--retain", type=int, default=2)
    args = p.parse_args()
    configure(args.credentials, args.expected_bucket)
    if args.operation in ("prune-plan", "prune-apply"):
        result = prune_generations(args.retain, execute=args.operation == "prune-apply")
    elif args.operation == "probe":
        client, bucket = client_and_bucket()
        client.list_objects_v2(Bucket=bucket, Prefix="history/", MaxKeys=1)
        result = {"bucket_access": "verified", "writes_performed": False}
    elif args.operation == "restore":
        result = restore(args.database)
    else:
        if not args.commit:
            p.error("--commit is required for publish")
        result = publish(args.database, args.commit)
    state = ("pending" if args.operation == "publish" and
             result.get("activation_status") == "pending_full_evidence" else "success")
    print(json.dumps({"status": state, "manifest": result}, sort_keys=True))
    if state == "pending":
        # Checkpoint remains private and valid, but the full MCP source has
        # NOT been promoted. CI must not report a successful activation.
        raise SystemExit(3)

if __name__ == "__main__":
    main()
