#!/usr/bin/env python3
"""Read-only full-value comparison of 998 Rust condition projections.

Memory bounded per procedure. The Python candidate is only an oracle; native
condition results must originate in SHA-sealed Rust cache. Noncanonical gate.
"""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path
import ijson

def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for piece in iter(lambda:f.read(1024*1024),b""):
            h.update(piece)
    return h.hexdigest()

def shape_fingerprint(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,
        separators=(",",":"),allow_nan=False).encode()).hexdigest()

def run(args):
    root=args.preview/"canonical-preview"
    manifest=json.loads((root/"preview-manifest.json").read_text())
    if manifest["candidate"]!="Codeunit 80" or manifest["canonical_equivalent"] is not False:
        raise ValueError("Accepted canonical candidate must not be modified")
    for name,want in manifest["file_sha256"].items():
        if digest(root/name)!=want:
            raise ValueError("Rust evidence manifest mismatch: "+name)
    with (root/"checkpoints/Codeunit_80.json").open("rb") as f:
        checkpoint_meta={}
        # Iterate only scalar header fields; skip huge caches.
        for prefix,event,value in ijson.parse(f):
            if prefix=="" and event=="map_key" and value in (
                "start","identity","condition_cache_domain_verified",
                "local_analysis_cache_domain_verified"):
                checkpoint_meta[value]=None
            elif prefix in checkpoint_meta and checkpoint_meta[prefix] is None and event in ("boolean","string","number"):
                checkpoint_meta[prefix]=value
    if checkpoint_meta!={"start":"Codeunit 80",
       "identity":"e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321",
       "condition_cache_domain_verified":True,
       "local_analysis_cache_domain_verified":True}:
        raise ValueError("Missing accepted Rust cache identity")
    with (root/"objects/Codeunit_80.json").open("rb") as stream:
        native_rows={}
        for row in ijson.items(stream,"procedures.item",use_float=True):
            node=row.get("node")
            if not isinstance(node,str) or node in native_rows:raise ValueError("Duplicate Rust node")
            native_rows[node]=shape_fingerprint(row.get("condition_analysis"))
    mismatches=[]
    count=0
    with zipfile.ZipFile(args.canonical) as archive:
        with archive.open("objects/Codeunit_80.json") as stream:
            for row in ijson.items(stream,"procedures.item",use_float=True):
                count+=1
                node=row.get("node")
                if native_rows.get(node)!=shape_fingerprint(row.get("condition_analysis")):
                    if len(mismatches)<15:mismatches.append(node)
        with archive.open("objects/Codeunit_80.json") as stream:
            ref_count=next(ijson.items(stream,"condition_analysis_count"))
        with archive.open("objects/Codeunit_80.json") as stream:
            ref_enabled=next(ijson.items(stream,"conditions_analyzed"))
        with archive.open("objects/Codeunit_80.json") as stream:
            ref_semantics=next(ijson.items(stream,"semantics"))
    with (root/"objects/Codeunit_80.json").open("rb") as stream:
        rust_semantics=next(ijson.items(stream,"semantics"))
    with (root/"objects/Codeunit_80.json").open("rb") as stream:
        rust_count=next(ijson.items(stream,"condition_analysis_count"))
    with (root/"objects/Codeunit_80.json").open("rb") as stream:
        rust_enabled=next(ijson.items(stream,"conditions_analyzed"))
    exact=(count==998 and len(native_rows)==998 and ref_count==rust_count==998 and
           ref_enabled is rust_enabled is True and ref_semantics==rust_semantics and not mismatches)
    result={"schema_version":1,"candidate":"Codeunit 80",
        "reference_procedure_count":count,"native_procedure_count":len(native_rows),
        "condition_analysis_count_python":ref_count,
        "condition_analysis_count_rust":rust_count,
        "conditions_analyzed_exact":ref_enabled is rust_enabled is True,
        "canonical_semantics_exact":ref_semantics==rust_semantics,
        "condition_value_mismatch_samples":mismatches,
        "condition_object_projection_exact":exact,
        "rust_object_sha256":digest(root/"objects/Codeunit_80.json"),
        "rust_manifest_sha256":digest(root/"preview-manifest.json"),
        "full_canonical_accepted":False}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2))
    if not exact:raise SystemExit("Rust condition object projection NOT EXACT")
if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--canonical",type=Path,required=True)
    ap.add_argument("--preview",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    run(ap.parse_args())
