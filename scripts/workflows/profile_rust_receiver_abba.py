#!/usr/bin/env python3
"""ABBA: whole-process source extraction and receiver CALL scanning on Codeunit 80."""
import argparse
import hashlib
import json
import os
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from verify_rust_receiver_calls import source_block, CALL

def checksum(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def canonical(source):
    body=source_block(source,"Codeunit",80)
    calls=[{"receiver":m.group(1),"method":m.group(2),"byte_offset":len(body[:m.start()].encode("utf-8"))} for m in CALL.finditer(body)]
    return {"object_type":"Codeunit","object_id":80,"calls":calls}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--source",type=Path,required=True)
    ap.add_argument("--rust-binary",type=Path,required=True)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--rounds",type=int,default=3)
    args=ap.parse_args()
    assert args.rounds>0 and args.source.is_file() and args.rust_binary.is_file()
    reference=canonical(args.source)
    expected_digest=checksum(reference)
    program=("import json,sys;from pathlib import Path;"
             "sys.path.insert(0,'scripts/workflows');"
             "from verify_rust_receiver_calls import source_block,CALL;"
             "body=source_block(Path(sys.argv[1]),'Codeunit',80);"
             "calls=[{'receiver':m.group(1),'method':m.group(2),'byte_offset':len(body[:m.start()].encode('utf-8'))} for m in CALL.finditer(body)];"
             "Path(sys.argv[2]).write_text(json.dumps({'object_type':'Codeunit','object_id':80,'calls':calls}))")
    rows=[]
    with tempfile.TemporaryDirectory(prefix="receiver-abba-") as directory:
        for repeat in range(1,args.rounds+1):
            for backend in ("python","rust","rust","python"):
                path=Path(directory)/f"output-{len(rows)}.json"
                meter=path.with_suffix(".time")
                command=([sys.executable,"-c",program,str(args.source),str(path)] if backend=="python"
                    else [str(args.rust_binary),"scan-object",str(args.source),"Codeunit","80","--output",str(path)])
                command=["/usr/bin/time","-f","%U %S %M","-o",str(meter),*command]
                start=time.perf_counter_ns()
                process=subprocess.run(command,capture_output=True,text=True,check=False)
                elapsed=(time.perf_counter_ns()-start)/1e6
                if process.returncode:raise RuntimeError(f"{backend}: {process.returncode}: {process.stderr[-3000:]}")
                result=json.loads(path.read_text())
                if result!=reference:raise RuntimeError(f"Receiver CALLs differ: backend={backend} iteration={repeat}")
                user,system,rss=meter.read_text().split()
                row={"round":repeat,"backend":backend,"wall_ms":round(elapsed,4),
                     "cpu_ms":round((float(user)+float(system))*1000,4),"rss_kb":int(rss),
                     "digest":checksum(result)}
                rows.append(row)
                print("ABBA",json.dumps(row,sort_keys=True),flush=True)
    means={}
    for backend in ("python","rust"):
        values=[r for r in rows if r["backend"]==backend]
        means[backend]={"wall_mean_ms":round(statistics.mean(r["wall_ms"] for r in values),4),
            "wall_median_ms":round(statistics.median(r["wall_ms"] for r in values),4),
            "cpu_mean_ms":round(statistics.mean(r["cpu_ms"] for r in values),4),
            "rss_median_kb":round(statistics.median(r["rss_kb"] for r in values),1),
            "rss_peak_kb":max(r["rss_kb"] for r in values)}
    means["rust_over_python_wall_ratio"]=round(means["rust"]["wall_mean_ms"]/means["python"]["wall_mean_ms"],4)
    means["rust_over_python_cpu_ratio"]=round(means["rust"]["cpu_mean_ms"]/means["python"]["cpu_mean_ms"],4)
    report={"scope":"Cold subprocess loads entire Datascrip ZIP, selects Codeunit 80, scans receiver.method call sites, writes JSON; not regex-only kernel nor full tracing.",
        "parity":True,"object":"Codeunit 80","calls":len(reference["calls"]),"input":str(args.source),
        "digest":expected_digest,"rounds":args.rounds,"measurements":rows,"means":means}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("FINAL_ABBA_REPORT",json.dumps(report,sort_keys=True),flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"],"a") as f:
            f.write(f"### Receiver CALL scanning A/B — Codeunit 80, {len(reference['calls'])} calls, strict output parity PASS\n\n| Backend | Mean wall ms | Mean CPU ms | Median RSS KB |\n|---|---:|---:|---:|\n")
            for backend in ("python","rust"):
                m=means[backend]
                f.write(f"| {backend} | {m['wall_mean_ms']} | {m['cpu_mean_ms']} | {m['rss_median_kb']} |\n")
            f.write(f"Rust/Python ratio: {means['rust_over_python_wall_ratio']}x wall. Includes full ZIP scan + startup; not isolated regex-only throughput.\n")
if __name__=="__main__":
    main()
