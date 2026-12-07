"""Generate the indexed NAV source bundle during Vercel builds."""
from __future__ import annotations

import hashlib
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.tests.nav_source_object_cache import build as build_snapshot
from scripts.package_nav_source_bundle import build_bundle


def main() -> int:
    source = ROOT / "data" / "input" / "datascrip" / "datascrip.zip"
    output = ROOT / "data" / "input" / "datascrip" / "nav2015-source-bundle.zip"
    if not source.is_file():
        raise FileNotFoundError(f"NAV source ZIP is missing: {source}")
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    commit = os.environ.get("VERCEL_GIT_COMMIT_SHA", "")
    with tempfile.TemporaryDirectory(prefix="nav-source-objects-") as temporary:
        cache = Path(temporary) / "cache"
        build_snapshot(source, cache, digest, commit)
        result = build_bundle(source, cache, output, commit)
    print({
        "event": "VERCEL_SOURCE_BUNDLE_READY",
        "output": str(output.relative_to(ROOT)),
        "object_count": result["object_count"],
        "output_size_bytes": result["output_size_bytes"],
        "output_sha256": result["output_sha256"],
    })
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
