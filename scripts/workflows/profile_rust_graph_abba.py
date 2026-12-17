#!/usr/bin/env python3
"""Same-runner ABBA: whole-process Python/Rust SQLite CALL reachability."""
import argparse,hashlib,json,os,statistics,subprocess,sys,tempfile,time
from pathlib import Path
from verify_rust_graph_reachability import reference

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--graph",type=Path,required=True)
    p.add_argument("--rust-binary",type=Path,required=True)
    p.add_argument("--rounds",type=int,default=3)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    assert a.rounds>0 and a.graph.is_file() and a.rust_binary.is_file()
    expected=reference(a.graph,"Codeunit 80",3,5000)
    sha=digest(expected)
    py_code=("import sys,json;from pathlib import Path;"
             "sys.path.insert(0,'scripts/workflows');"
             "from verify_rust_graph_reachability import reference;"
             "Path(sys.argv[2]).write_text(json.dumps(reference(Path(sys.argv[1]),'Codeunit 80',3,5000)))")
    results=[]
    with tempfile.TemporaryDirectory() as temporary:
        for repeat in range(a.rounds):
            for backend in ("python","rust","rust","python"):
                target=Path(temporary)/f"{len(results)}.json"
                metric=target.with_suffix(".time")
                if backend=="python":
                    command=[sys.executable,"-c",py_code,str(a.graph),str(target)]
                else:
                    command=[str(a.rust_binary),"graph-call-reachability",str(a.graph),"Codeunit 80","--max-depth","3","--max-nodes","5000",str(target)]
                command=["/usr/bin/time","-f","%U %S %M","-o",str(metric),*command]
                start=time.perf_counter_ns()
                run=subprocess.run(command,check=False,capture_output=True,text=True)
                wall_ms=(time.perf_counter_ns()-start)/1e6
                if run.returncode: raise RuntimeError(f"{backend}: {run.stderr[-2000:]}")
                user,system,rss=metric.read_text().split()
                output=json.loads(target.read_text())
                if output!=expected: raise RuntimeError(f"{backend} semantic output parity failed")
                row={"backend":backend,"round":repeat+1,"wall_ms":round(wall_ms,4),"cpu_ms":round((float(user)+float(system))*1000,4),"rss_kb":int(rss),"digest":digest(output)}
                results.append(row)
                print("ABBA",json.dumps(row,sort_keys=True),flush=True)
    means={}
    for backend in ("python","rust"):
        xs=[r for r in results if r["backend"]==backend]
        means[backend]={"wall_mean_ms":round(statistics.mean(x["wall_ms"] for x in xs),4),"cpu_mean_ms":round(statistics.mean(x["cpu_ms"] for x in xs),4),"rss_median_kb":round(statistics.median(x["rss_kb"] for x in xs),0),"rss_peak_kb":max(x["rss_kb"] for x in xs)}
    means["rust_over_python_wall_ratio"]=round(means["rust"]["wall_mean_ms"]/means["python"]["wall_mean_ms"],4)
    means["rust_over_python_cpu_ratio"]=round(means["rust"]["cpu_mean_ms"]/means["python"]["cpu_mean_ms"],4)
    report={"scope":"Codeunit 80 graph SQLite load, CALL BFS depth3, JSON output, process startup; not full candidate analysis","provenance_run_id":49434873295,"strict_parity":True,"nodes":len(expected["nodes"]),"edges":len(expected["edges"]),"rounds":a.rounds,"digest":sha,"results":results,"means":means}
    a.output.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("FINAL_ABBA_REPORT",json.dumps(report,sort_keys=True),flush=True)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"],"a") as f:
            f.write(f"### Rust vs Python Codeunit 80 CALL graph A/B\n479 nodes/610 edges target (actual {len(expected['nodes'])}/{len(expected['edges'])}), output parity PASS.\n\n| Backend | Mean wall ms | Mean CPU ms | Median RSS KB |\n|---|---:|---:|---:|\n")
            for b in ("python","rust"):
                m=means[b];f.write(f"| {b} | {m['wall_mean_ms']} | {m['cpu_mean_ms']} | {m['rss_median_kb']} |\n")
            f.write(f"Rust/Python wall ratio: {means['rust_over_python_wall_ratio']}x. Includes startup, SQLite load, BFS, JSON write; not all NAV tracing.\n")
if __name__=="__main__":main()
