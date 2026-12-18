#!/usr/bin/env python3
"""Two-real-candidate complete summary A/B parity, with original ZIPs and accepted SQLite.

Synthetic two-candidate global catalog/registry is purpose-built to exercise the
entire Hardened summary output writer. It is NOT the immutable 785-candidate
production global analysis or final Aggregate.
"""
from __future__ import annotations
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

ROOT=Path("sqlite-full-summary-experiment")
IDS=("Codeunit 80","Codeunit 90")
SCRIPT=Path("scripts/workflows/build_candidate_inventory_summary.py")

def digest(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(2*1024*1024),b""):h.update(b)
    return h.hexdigest()

def write_json(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def main():
    import zipfile
    for x in ("baseline","sqlite","global","candidate-results","sqlite-source"):
        if (ROOT/x).exists():
            raise ValueError(f"Refuse to overwrite existing fixture: {ROOT/x}")
    repo_manifest=json.loads(Path("manifest/artifact-size-manifest-oom.json").read_text())
    if len(repo_manifest)!=785:raise ValueError("Expected original 785-pinned candidate identity records")
    candidates=[]
    registry={}
    global_fingerprint="isolated-two-candidate-parity-fixture-not-production"
    for name in IDS:
        slug=name.replace(" ","_")
        matching=[r for r in repo_manifest if r["artifact_name"]=="candidate-result-"+slug]
        if len(matching)!=1:raise ValueError("Missing pinned original source "+slug)
        original=list((Path("source")/slug).rglob("*.zip"))
        sqlite_files=list((Path("sqlite-input")/slug).rglob("*.sqlite"))
        reports=list((Path("sqlite-input")/slug).rglob("complete-canonical-report.json"))
        if len(original)!=1 or len(sqlite_files)!=1 or len(reports)!=1:
            raise ValueError("Incomplete exact source and SQLite "+slug)
        zip_file=original[0]
        expected=matching[0]["zip_sha256"]
        if digest(zip_file)!=expected or zip_file.stat().st_size!=matching[0]["zip_bytes"]:
            raise ValueError("ZIP immutable manifest digest or size mismatch "+slug)
        verify=json.loads(reports[0].read_text())
        if verify.get("candidate_id",slug)!=slug or verify.get("exact_canonical_sha256_equal") is not True:
            raise ValueError("Unaccepted SQLite canonical report "+slug)
        if verify.get("source_sha256")!=verify.get("roundtrip_sha256") or verify.get("source_bytes")!=matching[0]["json_uncompressed_bytes"]:
            raise ValueError("Original canonical detail digest/length mismatch "+slug)
        if verify.get("sqlite_bytes")!=sqlite_files[0].stat().st_size:
            raise ValueError("SQLite size mismatch "+slug)
        with zipfile.ZipFile(zip_file) as z:
            from importlib.machinery import SourceFileLoader
            mod=SourceFileLoader("two_candidate_summary",str(SCRIPT)).load_module()
            trace=mod._read_trace(zip_file,name,opened=z)
        if trace.get("analysis_kind")!="call_graph":
            raise ValueError("Not a CALL-graph trace "+slug)
        candidates.append({"object":name,"name":name,"type":"Codeunit","origin":"standard",
                           "score":100 if slug=="Codeunit_80" else 99,"table_ids":[],
                           "procedure_count":verify["procedure_count"],
                           "reachable_procedure_count":verify["procedure_count"],
                           "truncated":False,"unresolved_call_targets":[],
                           "domain_classification":{"primary_domain":"synthetic-comparison",
                                                    "confidence":"fixture",
                                                    "operational_profile":{"role_hint":"unknown"}}})
        registry[name]={"status":"completed","zip_sha256":expected,
                        "trace_status":trace.get("status"),"procedure_count":verify["procedure_count"],
                        "report":"objects/"+slug+".md"}
        dest=ROOT/"candidate-results"/(slug+".zip")
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(zip_file,dest)
        db_dir=ROOT/"sqlite-source"/slug
        db_dir.mkdir(parents=True)
        shutil.copyfile(sqlite_files[0],db_dir/(slug.lower()+"-complete.sqlite"))
        # Add independently checked immutable source ZIP identity to a copy of
        # the existing verified report, not to the accepted original report.
        verify["source_zip_sha256"]=expected
        write_json(db_dir/"complete-canonical-report.json",verify)
        write_json(db_dir/"sqlite-reuse-receipt.json",{
            "schema":"nav-sqlite-canonical-reuse-v1",
            "candidate_id":slug,
            "candidate_zip_sha256":expected,
            "canonical_detail_sha256":verify["source_sha256"],
            "canonical_detail_bytes":verify["source_bytes"],
            "sqlite_sha256":digest(db_dir/(slug.lower()+"-complete.sqlite")),
            "sqlite_bytes":verify["sqlite_bytes"],
            "global_analysis_fingerprint":global_fingerprint,
            "analysis_fingerprint":"isolated-two-candidate-parity-fixture-only",
            "original_candidate_run_id":50207355657,
            "source_sqlite_workflow_run_id":50229640598 if slug=="Codeunit_80" else 50230393361,
            "scope":"verified-pinned-immovable-inputs-synthetic-two-candidate-only",
        })
    catalog={"candidates":candidates,"similarities":[],"min_similarity":0.25}
    write_json(ROOT/"global"/"candidate_catalog.json",catalog)
    write_json(ROOT/"global"/"manifest.json",{
        "complete":True,"global_analysis_fingerprint":global_fingerprint,
        "files":{"candidate_catalog.json":digest(ROOT/"global"/"candidate_catalog.json")}})
    write_json(ROOT/"registry.json",{
        "global_analysis_fingerprint":global_fingerprint,
        "analysis_fingerprint":"isolated-two-candidate-parity-fixture-only",
        "source_sha":"fixture-only-not-production",
        "total_candidate_count":len(IDS),"completed_candidate_count":len(IDS),
        "remaining_candidate_count":0,"candidates":registry})
    results={}
    for mode in ("baseline","sqlite"):
        out=ROOT/mode
        out.mkdir(parents=True)
        env=os.environ.copy()
        env.pop("NAV_SUMMARY_EXPERIMENTAL_SQLITE_DIR",None)
        if mode=="sqlite":
            env["NAV_SUMMARY_EXPERIMENTAL_SQLITE_DIR"]=str((ROOT/"sqlite-source").resolve())
        start=time.monotonic()
        subprocess.run([sys.executable,"-u",str(SCRIPT.resolve())],
             cwd=str(Path.cwd()),env=env,check=False) if False else None
        command=[sys.executable,"-c",(
           "import sys;from pathlib import Path;"
           "sys.path.insert(0,'scripts/workflows');"
           "from build_candidate_inventory_summary import build_inventory_summary;"
           "build_inventory_summary(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]),Path(sys.argv[4]))"),
           str(ROOT/"global"),str(ROOT/"registry.json"),str(ROOT/"candidate-results"),str(out)]
        subprocess.run(command,env=env,check=True)
        results[mode]={"seconds":round(time.monotonic()-start,3)}
    for filename in ("candidate_inventory_summary.json","candidate_inventory_summary.md","candidate_summary_cache.json"):
        first=ROOT/"baseline"/filename
        second=ROOT/"sqlite"/filename
        results[filename]={"baseline_sha256":digest(first),"sqlite_sha256":digest(second),
                           "byte_exact":first.read_bytes()==second.read_bytes()}
        if not results[filename]["byte_exact"]:
            raise AssertionError("SQLite vs ijson complete two-candidate output mismatch: "+filename)
    # Negative controls: mutate a copy of the reuse receipt (fingerprint) and
    # an otherwise valid SQLite DB (content), then ensure the adapter fails
    # before any cached data can influence the summary.
    from importlib.machinery import SourceFileLoader
    summary_mod=SourceFileLoader("nav_negative_summary",str(SCRIPT)).load_module()
    from sqlite_summary_integration import metrics_from_verified_sqlite
    base=ROOT/"sqlite-source"/"Codeunit_80"
    source_sha=registry["Codeunit 80"]["zip_sha256"]
    receipt_path=base/"sqlite-reuse-receipt.json"
    receipt=json.loads(receipt_path.read_text())
    attempts={}
    def ensure_rejected(name):
        try:
            metrics_from_verified_sqlite("Codeunit 80",source_sha,ROOT/"sqlite-source",summary_mod,
                global_fingerprint=global_fingerprint,
                analysis_fingerprint="isolated-two-candidate-parity-fixture-only")
        except ValueError as exc:
            attempts[name]=str(exc)
        else:
            raise AssertionError("Unsafe SQLite reuse accepted: "+name)
    changed=dict(receipt)
    changed["analysis_fingerprint"]="tampered-analysis-fingerprint"
    write_json(receipt_path,changed)
    ensure_rejected("analysis_fingerprint_changed")
    changed=dict(receipt)
    changed["candidate_zip_sha256"]="0"*64
    write_json(receipt_path,changed)
    ensure_rejected("candidate_zip_sha256_changed")
    changed=dict(receipt)
    changed["sqlite_sha256"]="0"*64
    write_json(receipt_path,changed)
    ensure_rejected("sqlite_checksum_changed")
    changed=dict(receipt)
    changed["global_analysis_fingerprint"]="tampered-global-fingerprint"
    write_json(receipt_path,changed)
    ensure_rejected("global_fingerprint_changed")
    write_json(receipt_path,receipt)
    # Mutation test uses only the isolated SQLite copy, never source artifact.
    db_path=base/"codeunit_80-complete.sqlite"
    with db_path.open("r+b") as stream:
        stream.seek(4096)
        original_byte=stream.read(1)
        if len(original_byte)!=1:
            raise ValueError("SQLite fixture unexpectedly short")
        stream.seek(4096)
        stream.write(bytes([original_byte[0]^0x01]))
        stream.flush()
    try:
        ensure_rejected("sqlite_file_content_mutated")
    finally:
        with db_path.open("r+b") as stream:
            stream.seek(4096)
            stream.write(original_byte)
            stream.flush()
    if digest(db_path)!=receipt["sqlite_sha256"]:
        raise AssertionError("Fixture SQLite bytes not restored after negative test")
    # Verify valid receipt still authorizes original exact metrics.
    metrics_from_verified_sqlite("Codeunit 80",source_sha,ROOT/"sqlite-source",summary_mod,
        global_fingerprint=global_fingerprint,
        analysis_fingerprint="isolated-two-candidate-parity-fixture-only")
    results["negative_reuse_controls"]=attempts
    results["scope"]="synthetic two-candidate catalog using original immutable NAV candidate ZIPs, not full 785 production inventory"
    results["complete_two_candidate_summary_exact"]=True
    write_json(ROOT/"full-summary-parity.json",results)
    print("[sqlite full summary] VERIFIED complete JSON, Markdown and metrics cache byte parity",
          json.dumps(results,sort_keys=True),flush=True)

if __name__=="__main__":
    main()
