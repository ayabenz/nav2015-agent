#!/usr/bin/env python3
"""Read-only, streamed comparison of SQLite-native procedure origins/lines and
cross-origin CALL transitions against the independently pinned Python object."""
import argparse,hashlib,ijson,json,zipfile
from pathlib import Path

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for piece in iter(lambda:f.read(1024*1024),b""):h.update(piece)
    return h.hexdigest()

def read_rows(stream):
    return {row["node"]:(row.get("origin"),row.get("graph_line"))
            for row in ijson.items(stream,"procedures.item",use_float=True)}

def run(args):
    root=args.preview/"canonical-preview"
    manifest=json.loads((root/"preview-manifest.json").read_text())
    if manifest["candidate"]!="Codeunit 80" or manifest["canonical_equivalent"] is not False:
        raise ValueError("Rust object cannot be accepted without full candidate parity")
    for key,digest in manifest["file_sha256"].items():
        if sha(root/key)!=digest:raise ValueError("SHA mismatch: "+key)
    with (root/"objects/Codeunit_80.json").open("rb") as stream:
        native=read_rows(stream)
    with zipfile.ZipFile(args.canonical) as archive:
        with archive.open("objects/Codeunit_80.json") as stream:
            python=read_rows(stream)
        with archive.open("objects/Codeunit_80.json") as stream:
            expected=list(ijson.items(stream,"origin_transitions.item",use_float=True))
    with (root/"objects/Codeunit_80.json").open("rb") as stream:
        transitions=list(ijson.items(stream,"origin_transitions.item",use_float=True))
    different=[key for key in python.keys() & native.keys()
               if python[key]!=native[key]]
    result={"schema_version":1,"candidate":"Codeunit 80","canonical_equivalent":False,
            "python_nodes":len(python),"rust_nodes":len(native),
            "missing_nodes":len(python.keys()-native.keys()),
            "extra_nodes":len(native.keys()-python.keys()),
            "origin_line_mismatch_count":len(different),
            "origin_line_mismatch_samples":sorted(different)[:15],
            "python_origin_transitions":len(expected),
            "rust_origin_transitions":len(transitions),
            "origin_transitions_exact":expected==transitions,
            "origin_domain_exact":len(python)==len(native)==998
               and not different and expected==transitions,
            "source_object_sha256":sha(root/"objects/Codeunit_80.json"),
            "preview_manifest_sha256":sha(root/"preview-manifest.json")}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2))
    if not result["origin_domain_exact"]:raise SystemExit("Native graph origin parity incomplete")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--preview",type=Path,required=True)
    p.add_argument("--canonical",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    run(p.parse_args())
