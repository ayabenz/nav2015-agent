#!/usr/bin/env python3
"""Compare native Rust-authored Table dependency list against Python oracle.
Only the SHA-sealed Rust source phase may supply native values.
"""
import argparse,hashlib,ijson,json,zipfile
from pathlib import Path

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as inp:
        for chunk in iter(lambda:inp.read(1048576),b""):h.update(chunk)
    return h.hexdigest()

def run(args):
    root=args.preview/"canonical-preview"
    manifest=json.loads((root/"preview-manifest.json").read_text())
    if manifest["candidate"]!="Codeunit 80" or manifest["canonical_equivalent"] is not False:
        raise ValueError("Unaccepted/incorrect Rust provenance")
    for name,digest in manifest["file_sha256"].items():
        if sha(root/name)!=digest:raise ValueError("Rust preview digest mismatch: "+name)
    with (root/"objects/Codeunit_80.json").open("rb") as inp:
        native=list(ijson.items(inp,"table_dependencies.item",use_float=True))
    with zipfile.ZipFile(args.canonical) as archive:
        with archive.open("objects/Codeunit_80.json") as inp:
            reference=list(ijson.items(inp,"table_dependencies.item",use_float=True))
    canonical_set={json.dumps(x,sort_keys=True,ensure_ascii=False) for x in reference}
    native_set={json.dumps(x,sort_keys=True,ensure_ascii=False) for x in native}
    exact=reference==native
    result={"candidate":"Codeunit 80","schema_version":1,
            "canonical_equivalent":False,
            "reference_table_dependencies":len(reference),
            "native_table_dependencies":len(native),
            "missing_entries":len(canonical_set-native_set),
            "extra_entries":len(native_set-canonical_set),
            "missing_samples":sorted(canonical_set-native_set)[:8],
            "extra_samples":sorted(native_set-canonical_set)[:8],
            "order_exact":exact,
            "table_dependencies_exact":exact,
            "native_object_sha256":sha(root/"objects/Codeunit_80.json"),
            "manifest_sha256":sha(root/"preview-manifest.json")}
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,indent=2))
    if not exact:raise SystemExit("Native source-backed Table dependencies not exact")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--preview",type=Path,required=True)
    p.add_argument("--canonical",type=Path,required=True)
    p.add_argument("--output",type=Path,required=True)
    run(p.parse_args())
