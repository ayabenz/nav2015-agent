#!/usr/bin/env python3
"""Inspect actual historical Hardened source generation before production promotion.

Never create compatibility assertions from an unrelated published registry or
synthetic test. Any mismatch blocks reuse, not source reconstruction.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def audit():
    original=read("manifest/artifact-size-manifest-oom.json")
    if len(original)!=785:
        raise ValueError("Pinned artifact coverage not 785")
    by_name={x["artifact_name"].removeprefix("candidate-result-"):x for x in original}
    if len(by_name)!=785:
        raise ValueError("Pinned original source names not unique")
    production=read("reports/datascrip/business_process/candidate_manifest.json")
    report={
        "scope":"real-generation-cross-check-not-acceptance",
        "original_source_run_id":50207355657,
        "source_manifest_sha256":sha("manifest/artifact-size-manifest-oom.json"),
        "source_candidate_count":785,
        "production_global_fingerprint":production.get("global_analysis_fingerprint"),
        "production_analysis_fingerprint":production.get("analysis_fingerprint"),
        "production_registry_candidate_count":len(production.get("candidates",{})),
        "original_global_manifest_found":False,
        "original_consolidated_manifest_found":False,
        "candidate_zip_differences":[],
        "status":"blocked",
        "production_sqlite_reuse_authorized":False,
    }
    mismatch=[]
    for slug,item in by_name.items():
        name=slug.replace("_"," ")
        candidate=production.get("candidates",{}).get(name)
        if not candidate or item["zip_sha256"]!=candidate.get("zip_sha256"):
            mismatch.append(slug)
    report["candidate_zip_differences"]=mismatch[:30]
    report["candidate_zip_difference_count"]=len(mismatch)
    original_globals=list(Path("original-global").rglob("candidate_catalog.json"))
    for catalog in original_globals:
        manifest=catalog.parent/"manifest.json"
        if manifest.is_file():
            value=read(manifest)
            report["original_global_manifest_found"]=True
            report["original_global_fingerprint"]=value.get("global_analysis_fingerprint") or value.get("source_fingerprint")
            report["original_global_catalog_checksum_valid"]=(value.get("complete") is True and value.get("files",{}).get("candidate_catalog.json")==sha(catalog))
            if report["original_global_catalog_checksum_valid"]:
                report["original_global_candidate_count"]=len(read(catalog).get("candidates",[]))
            break
    archives=list(Path("original-consolidated").rglob("consolidated-candidate-manifest.json"))
    if archives:
        value=read(archives[0])
        report["original_consolidated_manifest_found"]=True
        report["original_consolidated_keys"]=sorted(value.keys())[:40]
        report["original_consolidated_candidate_count"]=len(value.get("candidates",{}))
        report["original_consolidated_global_fingerprint"]=value.get("global_analysis_fingerprint")
        report["original_consolidated_analysis_fingerprint"]=value.get("analysis_fingerprint")
    if (not mismatch and report.get("original_global_catalog_checksum_valid")
            and report.get("original_global_fingerprint")==report["production_global_fingerprint"]
            and report.get("original_consolidated_global_fingerprint")==report["production_global_fingerprint"]
            and report.get("original_consolidated_analysis_fingerprint")==report["production_analysis_fingerprint"]):
        report["status"]="original_candidate_identity_matches_published_registry"
        # Still requires independent proven full canonical and Stage15 gate.
    else:
        report["reason"]="Existing production registry is not an exact compatible receipt for historical OOM source, or original manifests incomplete"
    return report

def main():
    result=audit()
    output=Path("integration-gate")
    output.mkdir(exist_ok=True)
    (output/"real-generation-provenance.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print("[production generation gate]",json.dumps({
        k:v for k,v in result.items() if k not in ("candidate_zip_differences",)
    },sort_keys=True),flush=True)
    if result["status"]=="blocked":
        print("[production generation gate] BLOCKED: cannot reuse historical OOM SQLite for the datascrip generation",flush=True)

if __name__=="__main__":
    main()
