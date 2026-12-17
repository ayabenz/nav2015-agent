#!/usr/bin/env python3
"""Strict read-only Rust Table context projection parity against pinned Python.
Only source-side Rust phase is permitted to populate native preview. This script
uses Python solely as an oracle and does not claim complete candidate parity.
"""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path
import ijson

FIELDS=("table_usage_summary","table_metadata_count","table_source_status",
        "table_dependency_coverage_complete")
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()
def run(args):
    root=args.preview/"canonical-preview"
    obj=json.loads((root/"objects/Codeunit_80.json").read_text())
    manifest=json.loads((root/"preview-manifest.json").read_text())
    if manifest["candidate"]!="Codeunit 80" or manifest["canonical_equivalent"] is not False:
        raise ValueError("Rust Table preview provenance invalid")
    for name,digest in manifest["file_sha256"].items():
        if sha(root/name)!=digest:
            raise ValueError("Rust Table preview file digest differs: "+name)
    expected={}
    reference_rows={}
    with zipfile.ZipFile(args.canonical) as archive:
        for key in FIELDS:
            with archive.open("objects/Codeunit_80.json") as stream:
                iterator=ijson.items(stream,key)
                expected[key]=next(iterator,None)
        with archive.open("objects/Codeunit_80.json") as stream:
            for row in ijson.items(stream,"procedures.item"):
                reference_rows[row["node"]]=row.get("table_usage")
    # Audit remaining table fields and every reached procedure's graph Table usage.
    native_rows={x["node"]:x.get("table_usage") for x in obj["procedures"]}
    mismatched=[name for name in FIELDS if name not in expected or
                name not in obj or expected[name]!=obj[name]]
    missing=set(reference_rows)-set(native_rows)
    extra=set(native_rows)-set(reference_rows)
    value_bad=[node for node in reference_rows.keys() & native_rows.keys()
               if reference_rows[node]!=native_rows[node]]
    result={"candidate":"Codeunit 80","schema_version":1,"field_count":len(FIELDS),
            "top_level_exact_fields":len(FIELDS)-len(mismatched),
            "different_top_level_fields":mismatched,
            "procedure_rows_python":len(reference_rows),
            "procedure_rows_native":len(native_rows),
            "table_usage_exact_procedures":len(reference_rows)-len(missing)-len(value_bad),
            "table_usage_value_mismatches":len(value_bad),
            "table_usage_value_mismatch_samples":sorted(value_bad)[:12],
            "missing_nodes":len(missing),"extra_nodes":len(extra),
            "source_table_sha256":sha(root/"objects/Codeunit_80.json"),
            "preview_manifest_sha256":sha(root/"preview-manifest.json"),
            "table_domain_exact":not (mismatched or missing or extra or value_bad)
                    and len(reference_rows)==len(native_rows)==998,
            "full_candidate_canonical_accepted":False}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2))
    if not result["table_domain_exact"]:
        raise SystemExit("Rust Table context differs; canonical candidate remains OPEN")
if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--preview",type=Path,required=True)
    ap.add_argument("--canonical",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    run(ap.parse_args())
