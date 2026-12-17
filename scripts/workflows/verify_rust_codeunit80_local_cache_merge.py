#!/usr/bin/env python3
"""Assemble independent Rust Codeunit80 local cache evidence and compare to Python.
Python canonical checkpoint is strictly an oracle, never a source of output entries.
"""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

IDENTITY="e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321"
GRAPH="ec2133579b21e3153974d202c17f96d45b775c8b51733967a5555ac19d4c54d6"
EXPECTED={"source_parse":128,"var_local":953,"direct_binding":1070,"filter_local":953}

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()

def run(args):
    phase=json.loads(args.phase.read_text())
    upstream=json.loads(args.upstream_receipt.read_text())
    filt=json.loads(args.filter_checkpoint.read_text())
    filter_receipt=json.loads(args.filter_receipt.read_text())
    native=args.native_checkpoint
    native_manifest=json.loads(args.native_manifest.read_text())
    if (phase.get("candidate")!="Codeunit 80" or phase.get("semantic_fingerprint")!=IDENTITY
        or phase.get("canonical_equivalent") is not False
        or upstream.get("schema_version")!=1
        or upstream.get("data_sha256")!=sha(args.phase)
        or upstream.get("phase_key")!=phase.get("phase_key")
        or upstream.get("canonical_equivalent") is not False):
        raise ValueError("Immutable Rust upstream phase checksum/identity mismatch")
    if (filt.get("start")!="Codeunit 80" or filt.get("identity")!=IDENTITY
        or filt.get("depgraph_sha256")!=GRAPH
        or filt.get("canonical_equivalent") is not False
        or filt.get("complete_local_analysis_cache") is not False
        or filter_receipt.get("filter_local_exact") is not True
        or filter_receipt.get("exact_values")!=953
        or filter_receipt.get("partial_checkpoint_sha256")!=sha(args.filter_checkpoint)
        or filter_receipt.get("graph_source_sha256")!=GRAPH):
        raise ValueError("Pinned Rust filter_local receipt mismatch")
    if (native_manifest.get("candidate")!="Codeunit 80"
        or native_manifest.get("canonical_equivalent") is not False
        or native_manifest.get("file_sha256",{}).get("checkpoints/Codeunit_80.json")!=sha(native)):
        raise ValueError("Immutable Rust condition-attached checkpoint manifest mismatch")
    previous=json.loads(native.read_text())
    if (previous.get("start")!="Codeunit 80" or previous.get("identity")!=IDENTITY
        or previous.get("analysis_cache_version")!=2
        or previous.get("condition_cache_domain_verified") is not True
        or len(previous.get("condition_cache",{}))!=998
        or "local_analysis_cache" in previous):
        raise ValueError("Rust preview missing independently verified condition cache")
    procedures=phase.get("procedures",{})
    merged={}
    counts={}
    for kind,raw in (
        ("source_parse",procedures.get("source_parse_cache_evidence")),
        ("var_local",procedures.get("var_local_cache_evidence")),
        ("direct_binding",procedures.get("direct_binding_cache_evidence")),
        ("filter_local",filt.get("local_analysis_cache"))):
        if not isinstance(raw,dict):
            raise ValueError(f"Rust {kind} evidence unavailable, refuse Python fallback")
        counts[kind]=len(raw)
        for key,value in raw.items():
            if len(key)!=64 or any(c not in "0123456789abcdef" for c in key.lower()):
                raise ValueError(f"Invalid Rust {kind} cache key")
            if not isinstance(value,(list,dict)):
                raise ValueError(f"Invalid Rust {kind} cache value")
            if key in merged:
                raise ValueError(f"Duplicate cache key across independent Rust domains: {key}")
            merged[key]=value
    payload={"schema_version":1,"candidate":"Codeunit 80","identity":IDENTITY,
             "domain":"local_analysis_cache","canonical_equivalent":False,
             "domain_counts":counts,"source_run":50049903982,
             "filter_run":50016031262,"local_analysis_cache":merged}
    args.output_sidecar.write_text(json.dumps(payload,sort_keys=True,separators=(",",":"),ensure_ascii=False)+"\n")
    with zipfile.ZipFile(args.canonical) as archive:
        canonical=json.loads(archive.read("checkpoints/Codeunit_80.json"))
        metadata=json.loads(archive.read("candidate_metadata.json"))
    if canonical.get("identity")!=IDENTITY or metadata.get("semantic_fingerprint")!=IDENTITY:
        raise ValueError("Pinned Python oracle identity mismatch")
    expected=canonical.get("local_analysis_cache")
    if not isinstance(expected,dict) or len(expected)!=3104:
        raise ValueError("Python reference cache invalid")
    missing=set(expected)-set(merged)
    extra=set(merged)-set(expected)
    mismatched=[key for key in set(expected)&set(merged) if expected[key]!=merged[key]]
    exact_keys=len(expected)-len(missing)
    exact_values=len(expected)-len(missing)-len(mismatched)
    domain_exact=(counts==EXPECTED and len(merged)==3104 and
                  not missing and not extra and not mismatched)
    report={"candidate":"Codeunit 80","domain":"local_analysis_cache",
            "domain_exact":domain_exact,"expected_count":3104,
            "actual_count":len(merged),"domain_counts":counts,
            "exact_keys":exact_keys,"exact_values":exact_values,
            "missing_count":len(missing),"extra_count":len(extra),
            "value_mismatch_count":len(mismatched),
            "missing_samples":sorted(missing)[:5],"extra_samples":sorted(extra)[:5],
            "value_mismatch_samples":sorted(mismatched)[:5],
            "sidecar_sha256":sha(args.output_sidecar),
            "upstream_phase_sha256":sha(args.phase),
            "filter_checkpoint_sha256":sha(args.filter_checkpoint),
            "previous_condition_checkpoint_sha256":sha(native),
            "canonical_equivalent":False}
    args.output_report.write_text(json.dumps(report,sort_keys=True,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if not k.endswith("_samples")},indent=2),flush=True)
    if not domain_exact:
        raise SystemExit("Rust 3104 local cache evidence differs from Python; no attachment")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("phase","upstream_receipt","filter_checkpoint","filter_receipt",
                 "native_checkpoint","native_manifest","canonical",
                 "output_sidecar","output_report"):
        p.add_argument("--"+name.replace("_","-"),dest=name,required=True,type=Path)
    run(p.parse_args())
