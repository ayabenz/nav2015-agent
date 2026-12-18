#!/usr/bin/env python3
"""Compare SQLite-backed conditional metrics with the exact Hardened ijson algorithm.

This adapter reads normalized SQLite condition payloads one procedure at a time;
it never reconstructs the multi-GiB original JSON or runs NAV analysis.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import importlib.util
from functools import lru_cache
import json
from pathlib import Path
import sqlite3
import sys
import time
import zipfile

SCRIPT_DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(SCRIPT_DIR))
from sqlite_canonical_bounded import load, rss_mib

@lru_cache(maxsize=1)
def load_summary():
    spec=importlib.util.spec_from_file_location("nav_candidate_summary",SCRIPT_DIR/"build_candidate_inventory_summary.py")
    module=importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module

def blank():
    return {
        "call_graph_candidate_count":0,
        "procedure_count":0,
        "condition_analysis_count":0,
        "procedures_with_condition_analysis":0,
        "if_node_count":0,
        "case_node_count":0,
        "field_reference_resolution_counts":Counter(),
        "field_references":Counter(),
        "option_member_resolution_counts":Counter(),
        "option_allowed_value_count":0,
        "branch_effect_counts":Counter(),
    }

def from_sqlite(conn, summary):
    metrics=blank()
    metrics["call_graph_candidate_count"]+=1
    for k in ("procedure_count","condition_analysis_count"):
        row=conn.execute("SELECT digest,kind FROM top_fields WHERE name=?",(k,)).fetchone()
        if row is None:
            # The original ijson fold treats absent scalar fields as zero.
            continue
        if row[1]!="value":
            raise ValueError("Invalid canonical field kind "+k)
        metrics[k]+=int(load(conn,row[0]) or 0)
    row=conn.execute("SELECT digest FROM top_fields WHERE name='process_summary'").fetchone()
    for effect,count in ((load(conn,row[0]).get("branch_effect_counts") or {}) if row else {}).items():
        metrics["branch_effect_counts"][str(effect)]+=int(count or 0)
    rows=conn.execute("SELECT pos,condition_hash FROM procedures ORDER BY pos")
    observed=0
    for pos,h in rows:
        if pos!=observed:raise ValueError("Noncontiguous procedure index")
        # The aggregate only needs condition_analysis, not large source/graph.
        summary._accumulate_procedure_metrics({"condition_analysis":load(conn,h) if h else None},metrics)
        observed+=1
    if observed!=metrics["procedure_count"]:
        raise ValueError(f"Procedure counts disagree: rows={observed} canonical={metrics['procedure_count']}")
    return metrics

def normalized(metrics):
    out={}
    for key,v in metrics.items():
        if isinstance(v,Counter):
            out[key]=sorted([(list(k) if isinstance(k,tuple) else k,count) for k,count in v.items()],
                            key=lambda p:json.dumps(p[0],sort_keys=True))
        else:out[key]=v
    return out

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--candidate-id",required=True)
    ap.add_argument("--sqlite",type=Path,required=True)
    ap.add_argument("--candidate-zip",type=Path,required=True)
    ap.add_argument("--expected-zip-sha256",required=True)
    ap.add_argument("--output-dir",type=Path,required=True)
    a=ap.parse_args()
    a.output_dir.mkdir(parents=True,exist_ok=True)
    h=hashlib.sha256()
    with a.candidate_zip.open("rb") as stream:
        for chunk in iter(lambda:stream.read(4*1024*1024),b""):
            h.update(chunk)
    if h.hexdigest()!=a.expected_zip_sha256:
        raise ValueError("Source ZIP fingerprint mismatch")
    summary=load_summary()
    conn=sqlite3.connect("file:"+a.sqlite.resolve().as_posix()+"?mode=ro",uri=True)
    start=time.monotonic()
    sql_metrics=from_sqlite(conn,summary)
    sqlite_seconds=time.monotonic()-start
    conn.close()
    with zipfile.ZipFile(a.candidate_zip) as z:
        start=time.monotonic()
        json_metrics=blank()
        summary._accumulate_condition_metrics_stream(z,a.candidate_id.replace("_"," "),json_metrics)
        ijson_seconds=time.monotonic()-start
    sql_normal=normalized(sql_metrics)
    json_normal=normalized(json_metrics)
    comparison={
        "candidate":a.candidate_id,
        "source_zip_sha256":a.expected_zip_sha256,
        "sqlite_metrics":sql_normal,
        "ijson_metrics":json_normal,
        "exact_aggregate_metric_parity":sql_normal==json_normal,
        "sqlite_metric_seconds":round(sqlite_seconds,4),
        "original_ijson_metric_seconds":round(ijson_seconds,4),
        "peak_rss_mib":rss_mib(),
        "sqlite_bytes":a.sqlite.stat().st_size,
        "scope":"per-candidate Hardened condition metrics; not all-785 aggregate",
    }
    (a.output_dir/(a.candidate_id+"-aggregate-parity.json")).write_text(
        json.dumps(comparison,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    print("[sqlite aggregate] RESULT",json.dumps({
        "candidate":a.candidate_id,
        "exact_metric_parity":comparison["exact_aggregate_metric_parity"],
        "sqlite_seconds":comparison["sqlite_metric_seconds"],
        "ijson_seconds":comparison["original_ijson_metric_seconds"],
        "peak_rss_mib":comparison["peak_rss_mib"],
    },sort_keys=True),flush=True)
    if not comparison["exact_aggregate_metric_parity"]:
        different=[k for k in sql_normal if sql_normal[k]!=json_normal[k]]
        raise AssertionError("Aggregate metric mismatch, fields="+repr(different))
    print("[sqlite aggregate] VERIFIED exact Hardened candidate conditional metric equivalence",flush=True)

if __name__=="__main__":
    main()
