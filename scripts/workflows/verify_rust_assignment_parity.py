#!/usr/bin/env python3
"""Exact Rust/Python Codeunit80 assignment flow and mutated IF context parity."""
from __future__ import annotations
import argparse,json,subprocess,tempfile
from pathlib import Path
from nav_ai.analysis.parser import parse_nav_text
from nav_ai.analysis.control_flow import analyze_control_flow
from nav_ai.analysis.assignment_flow import analyze_assignment_flow
from verify_rust_parser_parity import load_targets,first_difference

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--source",type=Path,required=True)
    ap.add_argument("--rust-bin",type=Path,required=True)
    ap.add_argument("--report",type=Path,required=True)
    args=ap.parse_args()
    source_list=load_targets(args.source,{("codeunit",80)})[("codeunit",80)]
    if len(source_list)!=1:raise SystemExit("Ambiguous Codeunit 80 source")
    source,label=source_list[0]
    parsed=parse_nav_text(source,label)
    rows=[]
    with tempfile.TemporaryDirectory(prefix="nav-assignment-parity-") as temporary:
        inp=Path(temporary)/"input.json";out=Path(temporary)/"out.json"
        for proc in parsed["procedures"]:
            lines=proc["raw"].splitlines()
            begin=next((i for i,line in enumerate(lines)
                        if line.strip().upper()=="BEGIN"),None)
            if begin is None:
                rows.append({"procedure":proc["name"],"status":"no_begin"})
                continue
            body="\n".join(lines[begin:])
            offset=proc["line_start"]+begin-1
            request={
                "source":body,"source_file":label,
                "object_type":parsed["object"]["type"],
                "object_id":parsed["object"]["id"],
                "object_name":parsed["object"]["name"],
                "procedure":proc["name"],"line_offset":offset,
                "call_effects":{},"max_path_states":128,
            }
            tree=analyze_control_flow(
                body,request["object_type"],request["object_id"],
                request["object_name"],request["procedure"],
                request["source_file"],line_offset=offset)
            flow=analyze_assignment_flow(tree["nodes"],label)
            expected={"tree":tree,"flow":flow}
            inp.write_text(json.dumps(request,ensure_ascii=False))
            subprocess.run([str(args.rust_bin.resolve()),"analyze-assignment-flow",
                            str(inp),"--output",str(out)],check=True)
            observed=json.loads(out.read_text())
            difference=first_difference(expected,observed)
            rows.append({
                "procedure":proc["name"],
                "status":"exact" if difference is None else "mismatch",
                "first_difference":difference,
                "python_events":len(flow["events"]),
                "rust_events":len(observed.get("flow",{}).get("events",[])),
            })
    summary={
        "schema_version":1,"candidate":"Codeunit 80",
        "exact_count":sum(x["status"]=="exact" for x in rows),
        "mismatch_count":sum(x["status"]=="mismatch" for x in rows),
        "no_begin_count":sum(x["status"]=="no_begin" for x in rows),
        "total_procedures":len(rows),
        "python_events":sum(x.get("python_events",0) for x in rows),
        "rust_events":sum(x.get("rust_events",0) for x in rows),
        "mismatches":[x for x in rows if x["status"]=="mismatch"][:40],
        "canonical_equivalent":False,
    }
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="mismatches"}))
    for issue in summary["mismatches"][:10]:print(json.dumps(issue,ensure_ascii=False))
    if summary["mismatch_count"]:
        raise SystemExit("Native assignment and CFG context mismatch")
if __name__=="__main__":main()
