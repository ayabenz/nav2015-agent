#!/usr/bin/env python3
"""Preflight expanded verified staging generation against existing 500MB volume.

Only bytes and a boolean are written; NAV source is not copied to public logs.
This is advisory unless --require-fit is specified for an actual mount.
"""
import argparse
import json
from pathlib import Path

RESERVED_BYTES = 80 * 1000 * 1000
VOLUME_BYTES = 500 * 1000 * 1000


def generation_paths(root: Path):
    native = root / "knowledge/native-candidates"
    bpr = root / "reports/datascrip/business_process/verified_aggregate_bpr"
    essentials = [
        root / "data/input/datascrip/datascrip.zip",
        root / "data/depgraph/datascrip/depgraph.db",
        root / "data/depgraph/datascrip/depgraph_manifest.json",
        root / "data/search/datascrip/search.db",
        root / "data/search/datascrip/knowledge_index_manifest.json",
    ]
    files = [*essentials, *(p for p in native.rglob("*") if p.is_file()),
             *(p for p in bpr.rglob("*") if p.is_file())]
    paths = sorted(set(files))
    for file in paths:
        if not file.is_file() or not file.resolve().is_relative_to(root.resolve()):
            raise ValueError("required staging file absent or outside root")
    return paths


def capacity(root: Path, *, volume_bytes=VOLUME_BYTES, reserved=RESERVED_BYTES):
    if volume_bytes <= reserved or reserved < 0:
        raise ValueError("invalid staging storage capacity")
    files = generation_paths(root)
    needed = sum(f.stat().st_size for f in files)
    return {"expanded_bytes": needed, "file_count": len(files),
            "available_bytes_after_reserve": volume_bytes-reserved,
            "fits": needed <= volume_bytes-reserved,
            "upload_archive_on_persistent_volume": False}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--require-fit",action="store_true")
    args=p.parse_args()
    result=capacity(args.root.resolve())
    Path("mcp-staging-volume-budget.json").write_text(
        json.dumps(result,indent=2,sort_keys=True)+"\n")
    print("STAGING_VOLUME_CAPACITY", "fits",result["fits"],
          "expanded_bytes",result["expanded_bytes"],
          "safe_capacity",result["available_bytes_after_reserve"],
          "files",result["file_count"])
    if args.require_fit and not result["fits"]:
        raise SystemExit("staging persistent volume capacity insufficient")
if __name__=="__main__":
    main()
