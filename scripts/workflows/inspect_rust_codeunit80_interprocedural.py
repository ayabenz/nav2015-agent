#!/usr/bin/env python3
"""Read-only contract inspection for the two remaining Codeunit 80 interprocedural fields.

Never treats Python candidate values as Rust output or claims acceptance.
"""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

import ijson

FIELDS = ("interprocedural_analysis", "interprocedural_filter_analysis")


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def describe(value):
    if isinstance(value, dict):
        return {
            "type": "object", "keys": sorted(value),
            "members": {
                key: {"type": type(item).__name__,
                      "count": len(item) if isinstance(item, (dict, list)) else None,
                      "first_keys": sorted(item[0]) if isinstance(item, list) and item and isinstance(item[0], dict) else None}
                for key, item in value.items()
            },
        }
    if isinstance(value, list):
        return {
            "type": "array", "count": len(value),
            "first_keys": sorted(value[0]) if value and isinstance(value[0], dict) else None,
        }
    return {"type": type(value).__name__}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--oracle", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.baseline / "assembled" / "canonical-preview"
    manifest_path = root / "preview-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    if manifest["candidate"] != "Codeunit 80" or manifest["canonical_equivalent"] is not False:
        raise SystemExit("Wrong or promoted preview provenance")
    for name, digest in manifest["file_sha256"].items():
        target = root / name
        if not target.is_file() or sha256(target) != digest:
            raise SystemExit("Baseline SHA mismatch: " + name)
    object_path = root / "objects/Codeunit_80.json"
    with object_path.open("rb") as stream:
        native = next(ijson.items(stream, "", use_float=True))
    with zipfile.ZipFile(args.oracle) as archive:
        with archive.open("objects/Codeunit_80.json") as stream:
            reference = next(ijson.items(stream, "", use_float=True))
    result = {
        "candidate": "Codeunit 80",
        "baseline_object_sha256": sha256(object_path),
        "baseline_manifest_sha256": sha256(manifest_path),
        "canonical_equivalent": False,
        "fields": {},
    }
    for field in FIELDS:
        ref = reference.get(field)
        rust = native.get(field)
        if ref is None:
            raise SystemExit("Missing Python oracle field: " + field)
        result["fields"][field] = {
            "rust_present": field in native,
            "python_contract": describe(ref),
            "rust_contract": describe(rust) if field in native else None,
            "exact": field in native and rust == ref,
        }
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if any(info["exact"] for info in result["fields"].values()):
        print("Accepted fields only when independently exact; incomplete Rust preview is not promoted.")


if __name__ == "__main__":
    main()
