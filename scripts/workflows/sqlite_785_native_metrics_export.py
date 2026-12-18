#!/usr/bin/env python3
"""Export exact-order, SQLite-derived metrics for a shard of immutable candidates.

All database bytes and provenance receipts are verified. No NAV tracing or
original candidate JSON deserialization is performed.
"""
from __future__ import annotations
from collections import Counter
import hashlib
import json
from pathlib import Path
import sqlite3
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from sqlite_candidate_aggregate_parity import from_sqlite, blank, load_summary
from sqlite_canonical_bounded import load
from sqlite_summary_integration import sha256_file

EVIDENCE=Path("evidence")
DATABASES=Path("db")
OUT=Path("sqlite-native-metrics")
RUN=50268998858
GLOBAL="17ea0762a4044544cf038cd4587efe45f3598480ae7151307581e32233f2d25b"
ANALYSIS="e348cd5396eeaeb3449e8d2533adfe3f559a4d0bd67b41516f1a8263590f9e2d"

def main():
    OUT.mkdir(exist_ok=True)
    receipts=sorted(EVIDENCE.rglob("sqlite-reuse-receipt.json"))
    if not receipts:raise AssertionError("No SQLite candidate receipts")
    summary=load_summary()
    result={}
    for receipt_path in receipts:
        rec=json.loads(receipt_path.read_text())
        slug=rec["candidate_id"]
        if rec["original_candidate_run_id"]!=RUN or rec["global_analysis_fingerprint"]!=GLOBAL or rec["analysis_fingerprint"]!=ANALYSIS:
            raise AssertionError(slug+": cross-generation SQLite evidence")
        db_path=DATABASES/slug/(slug.lower()+"-complete.sqlite")
        if not db_path.exists():
            candidates=list(DATABASES.rglob(slug.lower()+"-complete.sqlite"))
            if len(candidates)!=1:raise AssertionError(slug+": SQLite database missing or ambiguous")
            db_path=candidates[0]
        if sha256_file(db_path)!=rec["sqlite_sha256"] or db_path.stat().st_size!=rec["sqlite_bytes"]:
            raise AssertionError(slug+": SQLite digest/size mismatch")
        report=json.loads((receipt_path.parent/"complete-canonical-report.json").read_text())
        if report.get("source_sha256")!=rec["canonical_detail_sha256"] or report.get("roundtrip_sha256")!=rec["canonical_detail_sha256"] or not report.get("exact_canonical_sha256_equal"):
            raise AssertionError(slug+": no SHA256 exact canonical proof")
        with sqlite3.connect("file:"+db_path.resolve().as_posix()+"?mode=ro",uri=True) as db:
            if db.execute("PRAGMA integrity_check").fetchone()!=("ok",):
                raise AssertionError(slug+": SQLite integrity failed")
            row=db.execute("SELECT digest FROM top_fields WHERE name='analysis_kind'").fetchone()
            kind=str(load(db,row[0]) or "") if row else ""
            metrics=from_sqlite(db,summary) if kind=="call_graph" else blank()
        metrics={name:list(value.items()) if isinstance(value,Counter) else value for name,value in metrics.items()}
        result[slug.replace("_"," ")]={"sha256":rec["candidate_zip_sha256"],"metrics":metrics,
            "analysis_kind_from_canonical":kind,"sqlite_sha256":rec["sqlite_sha256"]}
    (OUT/"sqlite-metrics.json").write_text(json.dumps(result,sort_keys=True,ensure_ascii=False,indent=2)+"\n")
    print("SQLITE_NATIVE_METRICS_VERIFIED",len(result),flush=True)

if __name__=="__main__":main()
