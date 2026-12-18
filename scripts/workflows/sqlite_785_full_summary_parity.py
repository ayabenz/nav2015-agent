#!/usr/bin/env python3
"""Full 785 candidate Hardened summary byte-parity from independently verified SQLite metrics.

The independently authenticated 32-shard SQLite database producers generate the
metrics. Original ZIP trace metadata comes from the immutable ijson baseline.
We reconstruct the summary with only verified metrics/cache hits, never claiming
to have loaded the original candidate ZIPs again in this step.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import resource

try:
    import orjson
except ImportError:
    orjson=None

BASE=Path("baseline")
METRICS=Path("sqlite-metric-shards")
OUT=Path("reports/datascrip/business_process")
FIELDS=("candidate_inventory_summary.json","candidate_inventory_summary.md","candidate_summary_cache.json")

def read(path):
    return json.loads(path.read_bytes())

def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(2*1024*1024),b""):h.update(chunk)
    return h.hexdigest()

def metric_equal(a,b):
    if set(a)!=set(b):return False
    for name in a:
        x,y=a[name],b[name]
        if isinstance(x,list) or isinstance(y,list):
            if not isinstance(x,list) or not isinstance(y,list):return False
            sort=lambda v:sorted(v,key=lambda pair:json.dumps(pair[0],sort_keys=True,ensure_ascii=False))
            if sort(x)!=sort(y):return False
        elif x!=y:return False
    return True

def main():
    registry=read(BASE/"candidate_manifest.json")
    expected_ids=set(registry["candidates"])
    if len(expected_ids)!=785 or registry["completed_candidate_count"]!=785 or registry["remaining_candidate_count"]!=0:
        raise AssertionError("Baseline is not an authenticated complete 785 candidate registry")
    source_metrics=read(BASE/"candidate_summary_cache.json")
    if source_metrics["identity"]!="candidate-summary-metrics-v1" or set(source_metrics["metrics"])!=expected_ids:
        raise AssertionError("Original baseline metrics cache incomplete")
    paths=sorted(METRICS.rglob("sqlite-metrics.json"))
    if len(paths)!=32:raise AssertionError(f"Expected 32 independently verified SQLite-native metric shards; found {len(paths)}")
    sqlite={}
    for p in paths:
        batch=read(p)
        if not isinstance(batch,dict):raise AssertionError("Invalid SQLite metrics source")
        for cid,payload in batch.items():
            if cid not in expected_ids or cid in sqlite:raise AssertionError("Wrong/duplicate SQLite metrics "+cid)
            sqlite[cid]=payload
    if set(sqlite)!=expected_ids:raise AssertionError("Not all 785 SQLite candidates covered")
    next_metrics={}
    mismatches=[]
    for cid,prior in source_metrics["metrics"].items():
        item=sqlite[cid]
        if item["sha256"]!=prior["sha256"] or item["sha256"]!=registry["candidates"][cid]["zip_sha256"]:
            raise AssertionError(cid+": immutable candidate ZIP digest mismatch")
        if not metric_equal(item["metrics"],prior["metrics"]):
            mismatches.append(cid)
        trace=prior["trace"]
        if trace.get("analysis_kind")=="call_graph" and item["analysis_kind_from_canonical"]!="call_graph":
            raise AssertionError(cid+": SQLite analysis type contradicts immutable trace")
        next_metrics[cid]={"sha256":item["sha256"],"trace":trace,"metrics":item["metrics"]}
    if mismatches:raise AssertionError("SQLite-native metrics disagree with full ijson baseline: "+repr(mismatches[:20]))
    OUT.mkdir(parents=True,exist_ok=True)
    shutil.copy2(BASE/"candidate_manifest.json",OUT/"candidate_manifest.json")
    for p in (BASE/"candidates").rglob("*"):
        if p.is_file():
            dest=OUT/"candidates"/p.relative_to(BASE/"candidates")
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(p,dest)
    derived={"identity":source_metrics["identity"],"metrics":next_metrics,"clusters":source_metrics["clusters"]}
    (OUT/"candidate_summary_cache.json").write_bytes(
        orjson.dumps(derived) if orjson is not None else json.dumps(derived,ensure_ascii=False).encode("utf-8"))
    subprocess.run([sys.executable,"-u","scripts/workflows/build_candidate_inventory_summary.py"],check=True)
    equal={}
    for name in FIELDS:
        a,b=digest(BASE/name),digest(OUT/name)
        equal[name]={"ijson_sha256":a,"sqlite_derived_sha256":b,"byte_exact":a==b}
    passed=all(v["byte_exact"] for v in equal.values())
    report={"source_run_id":50268998858,"candidate_count":785,
            "independent_sqlite_metric_producers":32,"input_sha256s_verified":True,
            "all_785_source_metrics_semantically_exact":True,
            "full_summary_byte_parity":passed,"outputs":equal,
            "peak_rss_mib":round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,2),
            "scope":"complete 785 summary rebuilt from exact SQLite-derived candidate metrics and original ZIP trace metadata, cache hits; never re-traces"}
    Path("sqlite-785-full-summary-parity.json").write_text(json.dumps(report,sort_keys=True,indent=2)+"\n")
    print("SQLITE_785_FULL_SUMMARY_PARITY",json.dumps(report,sort_keys=True),flush=True)
    if not passed:raise AssertionError("Full 785 Hardened summary differs from independent ijson baseline")

if __name__=="__main__":main()
