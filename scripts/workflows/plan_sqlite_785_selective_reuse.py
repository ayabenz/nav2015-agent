#!/usr/bin/env python3
"""Plan 785-candidate selective SQLite reuse without downloads or analysis.

This is a deterministic, fail-closed coverage planner, NOT aggregate acceptance.
It reads a pinned inventory of candidate ZIP hashes plus optional content-addressed
SQLite receipts. Missing/unverified candidates require original source processing.
No candidate is marked reusable without a matching generation fingerprint and
cryptographically validated SQLite receipt and payload.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

def digest(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda:stream.read(2*1024*1024),b""):
            h.update(chunk)
    return h.hexdigest()

def manifest_rows(path):
    rows=json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(rows,list) or len(rows)!=785:
        raise ValueError("Immutable comparison manifest must contain exactly 785 candidates")
    by_name={}
    for row in rows:
        if not isinstance(row,dict):
            raise ValueError("Invalid source manifest row")
        name=row.get("artifact_name")
        if not isinstance(name,str) or not name.startswith("candidate-result-"):
            raise ValueError("Missing/invalid candidate source identity")
        candidate_id=name.removeprefix("candidate-result-")
        if (not candidate_id or candidate_id in by_name
                or any(ch not in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789._-" for ch in candidate_id)
                or candidate_id in (".","..")):
            raise ValueError("Duplicate or unsafe candidate source identity")
        h=row.get("zip_sha256")
        if not isinstance(h,str) or len(h)!=64 or any(c not in "0123456789abcdef" for c in h):
            raise ValueError(name+": missing/invalid original source ZIP digest")
        if not isinstance(row.get("zip_bytes"),int) or row["zip_bytes"]<=0:
            raise ValueError(name+": missing ZIP byte length")
        if not isinstance(row.get("json_uncompressed_bytes"),int) or row["json_uncompressed_bytes"]<=0:
            raise ValueError(name+": missing canonical JSON byte length")
        by_name[candidate_id]=row
    return by_name


def generation_identity(source_manifest, candidate_manifest, global_manifest, catalog):
    """Authenticate generation fingerprints and 785 identities before planning.

    The source ZIP size manifest does NOT contain Global/Analysis fingerprints,
    so it cannot independently authorize generation-specific reuse.
    """
    candidates=manifest_rows(source_manifest)
    registry=json.loads(Path(candidate_manifest).read_text(encoding="utf-8"))
    global_info=json.loads(Path(global_manifest).read_text(encoding="utf-8"))
    catalog_raw=Path(catalog).read_bytes()
    catalog_info=json.loads(catalog_raw)
    if global_info.get("complete") is not True:
        raise ValueError("Global Analysis generation is not complete")
    if hashlib.sha256(catalog_raw).hexdigest()!=global_info.get("files",{}).get("candidate_catalog.json"):
        raise ValueError("Global Analysis catalog checksum mismatch")
    global_fp=registry.get("global_analysis_fingerprint")
    analysis_fp=registry.get("analysis_fingerprint")
    if not isinstance(global_fp,str) or not global_fp or not isinstance(analysis_fp,str) or not analysis_fp:
        raise ValueError("Candidate registry missing Global/Analysis fingerprints")
    live_fp=global_info.get("global_analysis_fingerprint") or global_info.get("source_fingerprint")
    if global_fp!=live_fp:
        raise ValueError("Candidate/Global Analysis generation fingerprint mismatch")
    records=registry.get("candidates")
    catalog_rows=catalog_info.get("candidates")
    if not isinstance(records,dict) or not isinstance(catalog_rows,list):
        raise ValueError("Candidate registry or Global catalog invalid")
    indexed=[row.get("object") for row in catalog_rows if isinstance(row,dict)]
    if len(indexed)!=785 or len(set(indexed))!=785:
        raise ValueError("Global candidate catalog must contain 785 unique identities")
    if len(records)!=785 or registry.get("total_candidate_count")!=785 or set(records)!=set(indexed):
        raise ValueError("Candidate registry incomplete or mismatched Global catalog")
    if set(candidates)!={name.replace(" ","_") for name in records}:
        raise ValueError("Source ZIP manifest identity coverage differs from candidate registry")
    for name,record in records.items():
        if not isinstance(record,dict) or record.get("status")!="completed":
            raise ValueError("Candidate registry contains incomplete candidate "+name)
        digest_expected=record.get("zip_sha256")
        if not digest_expected or candidates[name.replace(" ","_")]["zip_sha256"]!=digest_expected:
            raise ValueError("Candidate registry/source ZIP checksum mismatch "+name)
    return global_fp,analysis_fp

def decide(name,row,root,global_fp,analysis_fp,source_run):
    location=Path(root)/name
    receipt_path=location/"sqlite-reuse-receipt.json"
    report_path=location/"complete-canonical-report.json"
    sqlite_path=location/(name.lower()+"-complete.sqlite")
    if not receipt_path.is_file() or not report_path.is_file() or not sqlite_path.is_file():
        return "build_required","verified SQLite receipt/database absent"
    try:
        receipt=json.loads(receipt_path.read_text(encoding="utf-8"))
        report=json.loads(report_path.read_text(encoding="utf-8"))
    except (OSError,ValueError) as exc:
        return "blocked_invalid_receipt","receipt/report unreadable: "+type(exc).__name__
    required={
        "schema":"nav-sqlite-canonical-reuse-v1",
        "candidate_id":name,
        "candidate_zip_sha256":row["zip_sha256"],
        "global_analysis_fingerprint":global_fp,
        "analysis_fingerprint":analysis_fp,
        "original_candidate_run_id":source_run,
        "canonical_detail_sha256":report.get("source_sha256"),
        "canonical_detail_bytes":row["json_uncompressed_bytes"],
        "sqlite_sha256":digest(sqlite_path),
        "sqlite_bytes":sqlite_path.stat().st_size,
    }
    for key,expected in required.items():
        if expected is None or receipt.get(key)!=expected:
            return "blocked_invalid_receipt","receipt "+key+" mismatch"
    if report.get("source_sha256")!=report.get("roundtrip_sha256") or report.get("exact_canonical_sha256_equal") is not True:
        return "blocked_invalid_receipt","canonical SHA256 equivalence missing"
    if report.get("source_bytes")!=row["json_uncompressed_bytes"] or report.get("roundtrip_bytes")!=row["json_uncompressed_bytes"]:
        return "blocked_invalid_receipt","original canonical byte length mismatch"
    if report.get("sqlite_bytes")!=sqlite_path.stat().st_size or report.get("zip_bytes")!=row["zip_bytes"]:
        return "blocked_invalid_receipt","source ZIP/SQLite bytes mismatch"
    if report.get("candidate_id",name)!=name:
        return "blocked_invalid_receipt","canonical candidate ID mismatch"
    if report.get("source_zip_sha256",row["zip_sha256"])!=row["zip_sha256"]:
        return "blocked_invalid_receipt","canonical source ZIP identity mismatch"
    # Complete canonical parity report is a signed-off evidence input from the
    # original immutable workflow. The planner does not re-run >2GB reconstruction.
    return "reuse_exact","all pinned source/canonical/SQLite identities verified"

def plan(manifest,root,global_fp,analysis_fp,source_run):
    if not global_fp or not analysis_fp or source_run<=0:
        raise ValueError("Nonempty generation fingerprints and positive source run ID required")
    candidates=manifest_rows(manifest)
    entries=[]
    counts={"reuse_exact":0,"build_required":0,"blocked_invalid_receipt":0}
    for name in sorted(candidates):
        status,reason=decide(name,candidates[name],root,global_fp,analysis_fp,source_run)
        counts[status]+=1
        entries.append({"candidate_id":name,
                        "source_zip_sha256":candidates[name]["zip_sha256"],
                        "source_json_bytes":candidates[name]["json_uncompressed_bytes"],
                        "decision":status,"reason":reason})
    if sum(counts.values())!=785:
        raise AssertionError("Coverage failure")
    return {
        "schema":"nav-sqlite-selective-plan-v1",
        "scope":"source-manifest-only selective planning; NOT full 785 parity or stage acceptance",
        "source_manifest_sha256":digest(manifest),
        "global_analysis_fingerprint":global_fp,
        "analysis_fingerprint":analysis_fp,
        "original_candidate_run_id":source_run,
        "candidate_count":785,
        "decisions":counts,
        "candidates":entries,
        "production_rebuild_authorized":False,
    }

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--manifest",type=Path,required=True)
    parser.add_argument("--sqlite-root",type=Path,required=True)
    parser.add_argument("--candidate-manifest",type=Path,required=True)
    parser.add_argument("--global-manifest",type=Path,required=True)
    parser.add_argument("--global-catalog",type=Path,required=True)
    parser.add_argument("--source-run-id",type=int,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    global_fp,analysis_fp=generation_identity(args.manifest,args.candidate_manifest,args.global_manifest,args.global_catalog)
    result=plan(args.manifest,args.sqlite_root,global_fp,analysis_fp,args.source_run_id)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    if args.output.exists():
        raise ValueError("Refusing to overwrite immutable selective reuse plan")
    args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print("[sqlite 785 planner]",json.dumps({
        "total":result["candidate_count"],"decisions":result["decisions"],
        "manifest_sha256":result["source_manifest_sha256"]},sort_keys=True),flush=True)

if __name__=="__main__":
    main()
