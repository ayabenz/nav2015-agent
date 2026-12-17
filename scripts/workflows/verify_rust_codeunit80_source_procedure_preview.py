#!/usr/bin/env python3
"""Compare native Rust source-backed procedure preview against pinned Python rows.

Read-only reference, streaming by procedure, no canonical values imported into
native output. This test does not grant full candidate canonical acceptance.
"""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile
import ijson

FIELDS=("node","object_node","procedure","depth","call_path","source",
        "is_local","source_line_start","source_line_end")
def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as stream:
        for buf in iter(lambda:stream.read(1024*1024),b""):
            h.update(buf)
    return h.hexdigest()
def run(args):
    root=args.preview/"canonical-preview"
    obj_path=root/"objects/Codeunit_80.json"
    manifest=json.loads((root/"preview-manifest.json").read_text())
    obj=json.loads(obj_path.read_text())
    if (manifest.get("candidate")!="Codeunit 80" or
        manifest.get("canonical_equivalent") is not False or
        obj.get("start")!="Codeunit 80"):
        raise ValueError("Rust source object identity incompatible")
    for name, expected in manifest["file_sha256"].items():
        if digest(root/name)!=expected:
            raise ValueError(f"Rust preview SHA mismatch {name}")
    rows=obj.get("procedures")
    if not isinstance(rows,list):
        raise ValueError("Rust source preview procedures absent")
    by_node={}
    for row in rows:
        node=row.get("node")
        if not isinstance(node,str) or node in by_node:
            raise ValueError(f"Invalid/duplicate Rust procedure node {node!r}")
        by_node[node]=row
    reference_count=0
    missing_nodes=[]
    mismatches=[]
    with zipfile.ZipFile(args.canonical) as archive:
        with archive.open("objects/Codeunit_80.json") as stream:
            for ref in ijson.items(stream,"procedures.item"):
                reference_count+=1
                node=ref.get("node")
                native=by_node.get(node)
                if native is None:
                    if len(missing_nodes)<12:missing_nodes.append(node)
                    continue
                for key in FIELDS:
                    if key not in ref or native.get(key)!=ref[key]:
                        if len(mismatches)<12:
                            mismatches.append({"node":node,"field":key,
                                "rust_present":key in native,"python_present":key in ref})
    result={"candidate":"Codeunit 80","schema_version":1,
            "reference_procedures":reference_count,"native_source_rows":len(rows),
            "missing_nodes_samples":missing_nodes,"mismatches_samples":mismatches,
            "source_fields_checked":list(FIELDS),
            "source_projection_exact":reference_count==len(rows)==998 and
                                      not missing_nodes and not mismatches,
            "source_object_sha256":digest(obj_path),
            "preview_manifest_sha256":digest(root/"preview-manifest.json"),
            "candidate_canonical_accepted":False}
    args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    if not result["source_projection_exact"]:
        raise SystemExit("Source-backed Rust procedure preview differs from pinned Python")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--preview",type=Path,required=True)
    p.add_argument("--canonical",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    run(p.parse_args())
