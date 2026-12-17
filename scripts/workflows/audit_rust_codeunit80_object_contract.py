#!/usr/bin/env python3
"""Read-only streaming audit of pinned Python Codeunit80 vs SHA-bound Rust preview.

No candidate computation and no copying canonical object fields into native output.
Use ijson to avoid loading the >1GB Python object into memory.
"""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile
import ijson

EXPECTED_ID = "e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321"
REQUIRED = {"objects/Codeunit_80.json", "checkpoints/Codeunit_80.json", "candidate_metadata.json"}

def digest(file):
    h = hashlib.sha256()
    with file.open("rb") as inp:
        for chunk in iter(lambda: inp.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def inventory(stream):
    """Stream top-level JSON attributes; sample procedure row shapes without value materialization."""
    fields = {}
    procedure_fields = set()
    procedure_count = 0
    stack = []
    first = True
    for prefix, event, value in ijson.parse(stream):
        if first:
            if prefix != "" or event != "start_map":
                raise ValueError("Canonical object must be JSON map")
            first = False
        if event == "map_key" and prefix == "":
            if value in fields:
                raise ValueError("Duplicate canonical top-level field: " + value)
            fields[value] = None
        elif event in ("start_map", "start_array", "string", "number", "boolean", "null") and prefix in fields and fields[prefix] is None:
            fields[prefix] = {"start_map":"object","start_array":"array",
                              "string":"string","number":"number","boolean":"boolean","null":"null"}[event]
        if prefix == "procedures.item" and event == "start_map":
            procedure_count += 1
        elif prefix == "procedures.item" and event == "map_key":
            procedure_fields.add(value)
    return fields, sorted(procedure_fields), procedure_count

def run(args):
    with zipfile.ZipFile(args.canonical_zip) as archive:
        members = archive.namelist()
        if len(members) != len(set(members)):
            raise ValueError("Duplicate paths inside canonical ZIP")
        missing = REQUIRED - set(members)
        if missing:
            raise ValueError(f"Pinned candidate missing {sorted(missing)}")
        with archive.open("candidate_metadata.json") as reader:
            meta = json.load(reader)
        if meta.get("candidate_id")!="Codeunit 80" or meta.get("semantic_fingerprint")!=EXPECTED_ID:
            raise ValueError("Python candidate source identity mismatch")
        with archive.open("objects/Codeunit_80.json") as reader:
            fields, procedure_fields, procedure_count = inventory(reader)
        with archive.open("checkpoints/Codeunit_80.json") as reader:
            checkpoint_fields = sorted(v for prefix, event, v in ijson.parse(reader) if prefix == "" and event == "map_key")
    candidates = list(args.preview.rglob("preview-manifest.json"))
    if len(candidates) != 1 or candidates[0].parent.name != "canonical-preview":
        raise ValueError(f"Exactly one Rust preview manifest required; found {len(candidates)}")
    preview_root = candidates[0].parent
    manifest_path = preview_root / "preview-manifest.json"
    preview_path = preview_root / "objects/Codeunit_80.json"
    manifest = json.loads(manifest_path.read_text())
    preview = json.loads(preview_path.read_text())
    if manifest.get("candidate") != "Codeunit 80" or manifest.get("canonical_equivalent") is not False:
        raise ValueError("Only immutable noncanonical Rust preview is accepted")
    for name, expected_hash in manifest["file_sha256"].items():
        p = preview_root / name
        if not p.is_file() or digest(p) != expected_hash:
            raise ValueError(f"Rust preview missing or modified: {name}")
    if preview.get("start") != "Codeunit 80":
        raise ValueError("Rust preview root differs")
    covered = sorted(set(fields) & set(preview))
    missing_fields = sorted(set(fields) - set(preview))
    extras = sorted(set(preview) - set(fields))
    mismatched_types = [{"field": k, "reference": fields[k], "native": type(preview[k]).__name__}
                        for k in covered if (("array" if isinstance(preview[k],list) else
                        "object" if isinstance(preview[k],dict) else
                        "null" if preview[k] is None else
                        "boolean" if isinstance(preview[k],bool) else
                        "number" if isinstance(preview[k],(int,float)) else "string") != fields[k])]
    # Values of an artifact may be nested, and not every JSON/MD file is part of the eight-file
    # contract. Report every archive path, excluding only the ZIP container itself.
    paths = sorted(n for n in members if not n.endswith("/"))
    result = {
        "schema_version": 1, "candidate": "Codeunit 80",
        "source_run": 49839514020, "rust_checkpoint_run": 50068596389,
        "semantic_fingerprint": EXPECTED_ID,
        "canonical_object_fields": fields,
        "canonical_field_count": len(fields),
        "native_object_fields": sorted(preview),
        "native_field_count": len(preview),
        "field_names_present": covered,
        "field_names_missing": missing_fields,
        "native_only_fields": extras,
        "top_level_type_mismatches": mismatched_types,
        "canonical_procedure_row_fields": procedure_fields,
        "canonical_procedure_count": procedure_count,
        "canonical_checkpoint_other_fields": checkpoint_fields,
        "candidate_archive_members": paths,
        "candidate_archive_member_count": len(paths),
        "preview_manifest_sha256": digest(manifest_path),
        "native_object_sha256": digest(preview_path),
        "canonical_equivalent": False,
        "full_candidate_accepted": False,
        "condition_and_local_cache_reused": True,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("canonical_object_fields","candidate_archive_members","canonical_procedure_row_fields","canonical_checkpoint_other_fields")}, indent=2))
    print("CANONICAL_FIELDS:", json.dumps(fields, sort_keys=True))
    print("ARCHIVE_MEMBERS:",json.dumps(paths))
    if len(fields)!=27:
        raise ValueError(f"Expected exactly 27 canonical object fields; found {len(fields)}")

if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--canonical-zip", type=Path, required=True)
    ap.add_argument("--preview", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    run(ap.parse_args())
