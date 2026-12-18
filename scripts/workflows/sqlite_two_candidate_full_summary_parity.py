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
    results["scope"]="synthetic two-candidate catalog using original immutable NAV candidate ZIPs, not full 785 production inventory"
    results["complete_two_candidate_summary_exact"]=True
    write_json(ROOT/"full-summary-parity.json",results)
    print("[sqlite full summary] VERIFIED complete JSON, Markdown and metrics cache byte parity",
          json.dumps(results,sort_keys=True),flush=True)

if __name__=="__main__":
    main()
