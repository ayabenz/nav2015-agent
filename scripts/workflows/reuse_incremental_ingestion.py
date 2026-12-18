"""Reuse unchanged ingestion outputs only with a content-bound prior receipt."""
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
import sys

PARSED = Path("data/parsed/datascrip")
SNAPSHOTS = Path("data/snapshots/datascrip")
RECEIPT = Path("data/incremental-reuse-receipt.json")
INPUT = Path(".cache/nav-source-objects/objects")
REQUIRED = ("inventory.json", "inventory.csv", "dependencies.csv", "symbols.csv", "run_manifest.json")

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def identity():
    return {k: os.environ[k] for k in ("SOURCE_FINGERPRINT", "ANALYZER_FINGERPRINT", "SOURCE_OBJECT_FINGERPRINT")}

def files():
    for root in (PARSED, SNAPSHOTS):
        if not root.is_dir():
            raise ValueError(f"Missing {root}")
    for name in REQUIRED:
        if not (PARSED / name).is_file():
            raise ValueError(f"Missing parsed output {name}")
    paths = sorted(p for root in (PARSED, SNAPSHOTS) for p in root.rglob("*") if p.is_file())
    return {p.as_posix(): digest(p) for p in paths}

def record():
    from nav_ai.analysis.parser import PARSER_VERSION
    manifest = json.loads((PARSED / "run_manifest.json").read_text())
    inventory = json.loads((PARSED / "inventory.json").read_text())
    source = json.loads((INPUT.parent / "manifest.json").read_text())
    if manifest.get("schema_version") != "2.0" or manifest.get("parser_version") != PARSER_VERSION or inventory.get("schema_version") != "1.0" or inventory.get("parser_version") != PARSER_VERSION:
        raise ValueError("Invalid ingestion schemas")
    if manifest.get("input_directory") != str(INPUT.resolve()):
        raise ValueError("Ingestion input path mismatch")
    expected = {Path(row["path"]).relative_to("objects").as_posix(): row["sha256"] for row in source["objects"]}
    actual = {row["file"]: row["sha256"] for row in manifest["files"]}
    if expected != actual or len(actual) != len(manifest["files"]):
        raise ValueError("Verified source files differ from ingestion manifest")
    ids = sorted(f'{row["object"]["type"]}:{int(row["object"]["id"])}' for row in inventory["objects"])
    if len(ids) != len(set(ids)) or len(ids) != inventory["object_count"] or len(ids) != manifest["summary"]["total_objects"]:
        raise ValueError("Ingestion object coverage mismatch")
    RECEIPT.write_text(json.dumps({"schema": 1, "identity": identity(), "parser_version": PARSER_VERSION, "input_directory": str(INPUT.resolve()), "object_ids": ids, "files": files()}, sort_keys=True) + "\n")

def reuse():
    from nav_ai.analysis.parser import PARSER_VERSION
    if os.environ.get("ANALYSIS_MODE") != "incremental" or not RECEIPT.is_file():
        return False
    receipt = json.loads(RECEIPT.read_text())
    if receipt.get("schema") != 1 or receipt.get("identity") != identity() or receipt.get("parser_version") != PARSER_VERSION or receipt.get("input_directory") != str(INPUT.resolve()) or receipt.get("files") != files():
        return False
    manifest_path = PARSED / "run_manifest.json"
    inventory_path = PARSED / "inventory.json"
    manifest = json.loads(manifest_path.read_text())
    ids = receipt["object_ids"]
    if len(ids) != manifest["summary"]["total_objects"] or len(ids) != len(set(ids)):
        return False
    # Only the run metadata changes. Preserve byte-identical parsed objects and CSVs.
    raw = inventory_path.read_text(encoding="utf-8")
    now = datetime.now(timezone.utc).isoformat()
    raw, count = re.subn(r'^(  "generated_at": )"[^"]+"', lambda m: m[1] + json.dumps(now), raw, count=1, flags=re.M)
    if count != 1:
        return False
    manifest.update(generated_at=datetime.now(timezone.utc).isoformat(), mode="incremental", cache_compatible=True)
    manifest["summary"] = {"total_objects": len(ids), "added_objects": [], "changed_objects": [], "removed_objects": [], "unchanged_objects": ids, "reused_files": sorted(row["file"] for row in manifest["files"]), "parsed_files": [], "removed_files": []}
    inventory_path.write_text(raw, encoding="utf-8")
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return True

if __name__ == "__main__":
    if sys.argv[1] == "record":
        record()
    else:
        try:
            ok = reuse()
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print("Receipt verification failed:", exc)
            ok = False
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            out.write(f"reuse={str(ok).lower()}\n")
        print("Verified unchanged ingestion reuse:", ok)
