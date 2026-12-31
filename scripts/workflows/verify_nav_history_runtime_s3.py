"""Verify private history activation path using actual staged S3 evidence.

Runs only in an ephemeral staging CI runner. This is not a Railway
deployment and does not modify the currently deployed MCP.
"""
from __future__ import annotations

import argparse
import asyncio
from pathlib import Path
import tempfile

from nav_history.railway_bucket_bridge import configure
from nav_history.private_store import active_manifest, client_and_bucket
from nav_history.runtime_install import install_history
from verify_nav_history_mcp_stdio import verify

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--credentials", required=True, type=Path)
    parser.add_argument("--expected-bucket", required=True)
    args = parser.parse_args()
    configure(args.credentials, args.expected_bucket)
    client, bucket = client_and_bucket()
    active = active_manifest(client, bucket)
    if active is None or active.get("schema_version") != 1:
        raise ValueError("Staging history manifest missing or incompatible")
    with tempfile.TemporaryDirectory(prefix="nav-history-s3-runtime-") as tmp:
        result = install_history(
            client, bucket, Path(tmp), active["source_zip_sha256"]
        )
        if result.get("status") != "verified":
            raise ValueError("Runtime history installer did not verify private source")
        from os import environ
        database = Path(environ["NAV_HISTORY_DATABASE"])
        asyncio.run(verify(database))
    print("NAV_HISTORY_PRIVATE_S3_RUNTIME_INSTALL_VERIFIED")

if __name__ == "__main__":
    main()
