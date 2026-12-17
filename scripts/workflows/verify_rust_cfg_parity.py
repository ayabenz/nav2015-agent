#!/usr/bin/env python3
"""Independent Codeunit 80 exact Rust/Python CFG AST value comparison.

Unlike matching condition counts, every nested IF/CASE/BEGIN statement, token
span, path, raw source, and diagnostic must match the reference Python AST.
"""
from __future__ import annotations
import argparse
import json
import subprocess
import tempfile
from pathlib import Path

from nav_ai.analysis.parser import parse_nav_text
from nav_ai.analysis.control_flow import analyze_control_flow
from verify_rust_parser_parity import load_targets,first_difference

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--source",required=True,type=Path)
    parser.add_argument("--rust-bin",required=True,type=Path)
    parser.add_argument("--report",required=True,type=Path)
    args=parser.parse_args()
    matches=load_targets(args.source,{("codeunit",80)}).get(("codeunit",80),[])
    if len(matches)!=1:
        raise SystemExit(f"Need exactly one Codeunit80 source, got {len(matches)}")
    source,label=matches[0]
    parsed=parse_nav_text(source,label)
    rows=[]
    with tempfile.TemporaryDirectory(prefix="nav-cfg-parity-") as work:
        input_file=Path(work)/"input.json"
        output_file=Path(work)/"output.json"
        for procedure in parsed["procedures"]:
            lines=procedure["raw"].splitlines()
            begin=next((i for i,line in enumerate(lines) if line.strip().upper()=="BEGIN"),None)
            if begin is None:
                rows.append({"procedure":procedure["name"],"status":"no_begin"})
                continue
            body="\n".join(lines[begin:])
            line_offset=procedure["line_start"]+begin-1
            request={
                "source":body,
                "object_type":parsed["object"]["type"],
                "object_id":parsed["object"]["id"],
                "object_name":parsed["object"]["name"],
                "procedure":procedure["name"],
                "source_file":label,
                "line_offset":line_offset,
            }
            expected=analyze_control_flow(
                body,request["object_type"],request["object_id"],
                request["object_name"],request["procedure"],
                request["source_file"],line_offset=line_offset)
            input_file.write_text(json.dumps(request,ensure_ascii=False))
            subprocess.run([str(args.rust_bin.resolve()),"analyze-nav-cfg",
                            str(input_file),"--output",str(output_file)],check=True)
            observed=json.loads(output_file.read_text())
            difference=first_difference(expected,observed)
            rows.append({
                "procedure":procedure["name"],
                "status":"exact" if difference is None else "mismatch",
                "first_difference":difference,
                "expected_top_level_nodes":len(expected["nodes"]),
                "observed_top_level_nodes":len(observed.get("nodes",[])),
                "expected_diagnostics":len(expected["diagnostics"]),
                "observed_diagnostics":len(observed.get("diagnostics",[])),
            })
    summary={
        "schema_version":1,"candidate":"Codeunit 80",
        "python_module":"nav_ai.analysis.control_flow.analyze_control_flow",
        "exact_count":sum(x["status"]=="exact" for x in rows),
        "mismatch_count":sum(x["status"]=="mismatch" for x in rows),
        "no_begin_count":sum(x["status"]=="no_begin" for x in rows),
        "mismatches":[x for x in rows if x["status"]=="mismatch"][:40],
        "procedure_count":len(rows),
        "canonical_equivalent":False,
    }
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="mismatches"},sort_keys=True))
    for issue in summary["mismatches"][:10]:
        print(json.dumps(issue,ensure_ascii=False))
    if summary["mismatch_count"]:
        raise SystemExit("Rust/Python Codeunit 80 CFG AST parity failed")

if __name__=="__main__":
    main()
