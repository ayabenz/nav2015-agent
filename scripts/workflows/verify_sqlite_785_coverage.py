#!/usr/bin/env python3
"""Fail-closed 785-candidate coverage audit of authenticated SQLite shard receipts."""
import hashlib
import json
from pathlib import Path

ROOT=Path("all-evidence")
EXPECTED_RUN=50268998858
EXPECTED_GLOBAL="17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b"
EXPECTED_ANALYSIS="e348cd5396eeaeb3449e8d2533adfe3f559a4d0bd67b41516f1a8263590f9e2d"
EXPECTED_SOURCE="79c09836866bd2e68fd27e1cf2d9cb5d28ed04e4"

def read(path):
    return json.loads(path.read_text())

def require(cond,msg):
    if not cond: raise AssertionError(msg)

def main():
    catalog=read(Path("global-analysis/candidate_catalog.json"))
    ids={str(v["object"]) for v in catalog["candidates"]}
    require(len(ids)==785,"Global catalog not exactly 785")
    receipts=sorted(ROOT.glob("shard-receipt-*.json"))
    require(len(receipts)==32,"Sharded evidence incomplete")
    covered={}
    native_sparse=[]
    for shard in receipts:
        r=read(shard)
        i=r["shard"]
        require(shard.name==f"shard-receipt-{i}.json" and r["shards"]==32,"Incorrect shard identity")
        require(r["all_exact"] is True and r["source_run_id"]==EXPECTED_RUN,"Unverified source")
        require(r["source_sha"]==EXPECTED_SOURCE and r["global_fingerprint"]==EXPECTED_GLOBAL and r["analysis_fingerprint"]==EXPECTED_ANALYSIS,"Fingerprint mismatch")
        require(r["candidate_count"]==len(r["candidates"]) and len(r["candidates"]) in (24,25),"Unexpected shard candidate cardinality")
        for row in r["candidates"]:
            cid=row["candidate_id"]
            require(cid in ids and cid not in covered,"Unknown or duplicate candidate")
            covered[cid]=row
            slug=cid.replace(" ","_")
            base=ROOT/slug
            report=read(base/"complete-canonical-report.json")
            parity=read(base/(slug+"-aggregate-parity.json"))
            receipt=read(base/"sqlite-reuse-receipt.json")
            require(report["exact_canonical_sha256_equal"] is True,"Canonical mismatch "+cid)
            require(report["source_sha256"]==report["roundtrip_sha256"]==row["canonical_sha256"],"Canonical checksum "+cid)
            require(report["source_zip_sha256"]==row["zip_sha256"]==receipt["candidate_zip_sha256"],"Original ZIP mismatch "+cid)
            require(report["top_level_fields"]>0 and report["checkpoint_fields"] in (0,17),"Unsupported native canonical field coverage "+cid)
            if report["top_level_fields"]!=27 or report["checkpoint_fields"]!=17:
                native_sparse.append({"candidate_id":cid,"top_level_fields":report["top_level_fields"],"checkpoint_fields":report["checkpoint_fields"]})
            require(parity["exact_aggregate_metric_parity"] is True,"Aggregate metric difference "+cid)
            require(receipt["original_candidate_run_id"]==EXPECTED_RUN and receipt["global_analysis_fingerprint"]==EXPECTED_GLOBAL and receipt["analysis_fingerprint"]==EXPECTED_ANALYSIS,"Wrong production provenance "+cid)
            require(row["sqlite_sha256"]==receipt["sqlite_sha256"] and row["sqlite_bytes"]==receipt["sqlite_bytes"],"SQLite receipt discrepancy "+cid)
    require(set(covered)==ids,"Missing 785 candidate coverage: "+repr(sorted(ids-set(covered))[:20]))
    digest=hashlib.sha256(json.dumps(sorted(covered.items()),sort_keys=True,separators=(",",":")).encode()).hexdigest()
    output={"status":"785_of_785_canonical_sqlite_and_metrics_exact","source_run_id":EXPECTED_RUN,
       "source_sha":EXPECTED_SOURCE,"global_fingerprint":EXPECTED_GLOBAL,
       "analysis_fingerprint":EXPECTED_ANALYSIS,"candidate_count":785,
       "source_candidate_receipts_sha256":digest,
       "full_27_17_schema_count":785-len(native_sparse),
       "native_sparse_schema_count":len(native_sparse),
       "native_sparse_candidates":sorted(native_sparse,key=lambda x:x["candidate_id"]),
       "scope":"exact byte-for-byte native source canonical and aggregate conditional metrics; sparse original schema reported, full summary and Stage15 acceptance separate"}
    Path("sqlite-785-coverage.json").write_text(json.dumps(output,sort_keys=True,indent=2)+"\n")
    print("SQLITE_785_EXACT_ACCEPTED",json.dumps(output,sort_keys=True),flush=True)

if __name__=="__main__":main()
