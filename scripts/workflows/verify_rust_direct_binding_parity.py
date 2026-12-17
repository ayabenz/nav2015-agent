#!/usr/bin/env python3
"""Independent exact JSON parity for Rust Python direct CALL argument bindings.

The fixture is real immutable Datascrip source, NOT generated Python canonical
binding results used as implementation inputs.
"""
from __future__ import annotations
import argparse,json,subprocess,tempfile
from pathlib import Path
from nav_ai.analysis.parser import parse_nav_text
from nav_ai.analysis.interprocedural import analyze_direct_call_bindings
from verify_rust_parser_parity import load_targets,first_difference

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--source",required=True,type=Path)
    parser.add_argument("--rust-bin",required=True,type=Path)
    parser.add_argument("--report",required=True,type=Path)
    args=parser.parse_args()
    found=load_targets(args.source,{("codeunit",80),("table",36)})
    if any(len(found.get(key,[]))!=1 for key in [("codeunit",80),("table",36)]):
        raise SystemExit("Pinned Codeunit80/Table36 source missing or ambiguous")
    caller,caller_file=found[("codeunit",80)][0]
    table,table_file=found[("table",36)][0]
    parsed_codeunit=parse_nav_text(caller,caller_file)
    parsed_table=parse_nav_text(table,table_file)
    # Check every actual callee signature, not only a prefix that can hide mismatches.
    scenarios=[(caller,caller_file,caller,caller_file,row["name"])
        for row in parsed_codeunit["procedures"]]
    scenarios.extend((caller,caller_file,table,table_file,row["name"])
        for row in parsed_table["procedures"])
    rows=[]
    with tempfile.TemporaryDirectory(prefix="nav-call-bindings-parity-") as directory:
        inp=Path(directory)/"input.json"
        out=Path(directory)/"output.json"
        for c,cf,t,tf,proc in scenarios:
            request={
                "caller_source":c,"callee_source":t,
                "callee_procedure":proc,"caller_file":cf,"callee_file":tf,
            }
            inp.write_text(json.dumps(request,ensure_ascii=False))
            expected=analyze_direct_call_bindings(c,t,proc,cf,tf)
            subprocess.run([str(args.rust_bin.resolve()),"analyze-direct-binding",
                            str(inp),"--output",str(out)],check=True)
            observed=json.loads(out.read_text())
            diff=first_difference(expected,observed)
            rows.append({
                "target":f"{'Codeunit 80' if c==t else 'Table 36'}.{proc}",
                "status":"exact" if diff is None else "mismatch",
                "first_difference":diff,
                "python_call_sites":len(expected["call_sites"]),
                "rust_call_sites":len(observed.get("call_sites",[])),
            })
    summary={
        "schema_version":1,"candidate":"Codeunit 80",
        "sample_count":len(rows),
        "exact_count":sum(r["status"]=="exact" for r in rows),
        "mismatch_count":sum(r["status"]=="mismatch" for r in rows),
        "python_matched_call_sites":sum(r["python_call_sites"] for r in rows),
        "rust_matched_call_sites":sum(r["rust_call_sites"] for r in rows),
        "mismatch_examples":[r for r in rows if r["status"]=="mismatch"][:30],
        "canonical_equivalent":False,
    }
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="mismatch_examples"}))
    for row in summary["mismatch_examples"][:8]:print(json.dumps(row,ensure_ascii=False))
    if summary["mismatch_count"]:
        raise SystemExit("Native direct CALL binding differs from Python reference")
if __name__=="__main__":main()
