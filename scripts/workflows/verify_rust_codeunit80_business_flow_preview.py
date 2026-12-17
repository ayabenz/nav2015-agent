#!/usr/bin/env python3
"""Strict streaming Python oracle for Rust-authored canonical business flow."""
import argparse,hashlib,ijson,json,zipfile
from pathlib import Path

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as inp:
        for buf in iter(lambda:inp.read(1<<20),b""):h.update(buf)
    return h.hexdigest()

def fingerprint(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False,
       separators=(",",":"),allow_nan=False).encode()).hexdigest()

def inventory(stream):
    results={}
    order=[]
    for row in ijson.items(stream,"business_flow.item",use_float=True):
        node=row["procedure"]
        if node in results:raise ValueError("Duplicate canonical business-flow procedure")
        results[node]=fingerprint(row)
        order.append(node)
    return results,order

def run(args):
    root=args.preview/"canonical-preview"
    manifest=json.loads((root/"preview-manifest.json").read_text())
    if manifest["candidate"]!="Codeunit 80" or manifest["canonical_equivalent"] is not False:
        raise ValueError("Canonical preview identity mismatch")
    for key,digest in manifest["file_sha256"].items():
        if sha(root/key)!=digest:raise ValueError("Preview SHA256 mismatch: "+key)
    with (root/"objects/Codeunit_80.json").open("rb") as source:
        native,order=inventory(source)
    with zipfile.ZipFile(args.canonical) as archive:
        with archive.open("objects/Codeunit_80.json") as src:
            python,ref_order=inventory(src)
        with archive.open("objects/Codeunit_80.json") as src:
            ref_summary=next(ijson.items(src,"process_summary",use_float=True))
    with (root/"objects/Codeunit_80.json").open("rb") as source:
        rust_summary=next(ijson.items(source,"process_summary",use_float=True))
    mismatches=[n for n in python.keys() & native.keys() if python[n]!=native[n]]
    exact=(len(native)==len(python)==998 and not mismatches and order==ref_order
           and ref_summary==rust_summary)
    result={"schema_version":1,"candidate":"Codeunit 80",
            "canonical_equivalent":False,
            "python_business_flow_procedures":len(python),
            "rust_business_flow_procedures":len(native),
            "business_flow_mismatch_count":len(mismatches),
            "business_flow_mismatch_samples":sorted(mismatches)[:12],
            "procedure_order_exact":order==ref_order,
            "process_summary_exact":ref_summary==rust_summary,
            "business_flow_domain_exact":exact,
            "source_object_sha256":sha(root/"objects/Codeunit_80.json"),
            "preview_manifest_sha256":sha(root/"preview-manifest.json")}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2))
    if not exact:raise SystemExit("Rust business_flow/process_summary NOT canonical-exact")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--preview",required=True,type=Path)
    p.add_argument("--canonical",required=True,type=Path)
    p.add_argument("--output",required=True,type=Path)
    run(p.parse_args())
