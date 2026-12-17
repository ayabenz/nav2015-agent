#!/usr/bin/env python3
"""Rust Python exact filter_local value parity for real Codeunit 80 procedure AST.

Table metadata is generated independently from source Table 36/37 for both
engines. Other table definitions do not count as verified by this test.
"""
from __future__ import annotations
import argparse,json,subprocess,tempfile
from pathlib import Path
from nav_ai.analysis.parser import parse_nav_text
from nav_ai.analysis.control_flow import analyze_control_flow
from nav_ai.analysis.record_filters import analyze_record_filter_paths
from nav_ai.analysis.semantic_conditions import parse_table_metadata,parse_record_variables
from verify_rust_parser_parity import load_targets,first_difference

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source",required=True,type=Path)
    p.add_argument("--rust-bin",required=True,type=Path)
    p.add_argument("--report",required=True,type=Path)
    args=p.parse_args()
    found=load_targets(args.source,{("codeunit",80),("table",36),("table",37)})
    if any(len(found.get(key,[]))!=1 for key in
           (("codeunit",80),("table",36),("table",37))):
        raise SystemExit("Pinned Codeunit 80 and Table 36/37 sources required")
    code,label=found[("codeunit",80)][0]
    parsed=parse_nav_text(code,label)
    tables={}
    for key in (("table",36),("table",37)):
        source,path=found[key][0]
        tables[key[1]]=parse_table_metadata(source,path)
    outcomes=[]
    with tempfile.TemporaryDirectory(prefix="nav-filters-") as temp:
        inp=Path(temp)/"input.json"
        out=Path(temp)/"out.json"
        for proc in parsed["procedures"]:
            lines=proc["raw"].splitlines()
            begin=next((i for i,line in enumerate(lines)
                        if line.strip().upper()=="BEGIN"),None)
            if begin is None:
                outcomes.append({"procedure":proc["name"],"status":"no_begin"})
                continue
            body="\n".join(lines[begin:])
            offset=proc["line_start"]+begin-1
            vars_source="\n".join(v["raw"] for v in parsed["variables"])+"\n"+proc["raw"]
            variables=parse_record_variables(vars_source)
            request={
                "source":body,"object_type":parsed["object"]["type"],
                "object_id":parsed["object"]["id"],
                "object_name":parsed["object"]["name"],
                "procedure":proc["name"],"source_file":label,
                "line_offset":offset,
                "variables":variables,"tables":tables,
                "filter_effects":{},"max_path_states":128,
            }
            expected_tree=analyze_control_flow(body,request["object_type"],request["object_id"],
                request["object_name"],request["procedure"],label,line_offset=offset)
            expected_filters=analyze_record_filter_paths(expected_tree["nodes"],variables,tables,label)
            inp.write_text(json.dumps(request,ensure_ascii=False))
            subprocess.run([str(args.rust_bin.resolve()),"analyze-record-filter",
                            str(inp),"--output",str(out)],check=True)
            observed=json.loads(out.read_text())
            difference=first_difference({"tree":expected_tree,"filters":expected_filters},observed)
            if difference and difference.get("path", "").startswith("$.filters.events["):
                index=int(difference["path"].split("events[",1)[1].split("]",1)[0])
                expected_event=expected_filters["events"][index]
                observed_event=observed.get("filters",{}).get("events",[])[index]
                difference["event_context"]={
                    "python_event":expected_event,
                    "rust_event":observed_event,
                    "python_filter_order":[x.get("field") for x in expected_event.get("filters_after",[])],
                    "rust_filter_order":[x.get("field") for x in observed_event.get("filters_after",[])],
                    "same_filter_set":sorted(x.get("field") for x in expected_event.get("filters_after",[])) == sorted(x.get("field") for x in observed_event.get("filters_after",[])),
                    "preceding_python_events":[{"line":e.get("line"),"field":e.get("field"),"operation":e.get("operation")} for e in expected_filters["events"][max(0,index-8):index+1]],
                    "preceding_rust_events":[{"line":e.get("line"),"field":e.get("field"),"operation":e.get("operation")} for e in observed.get("filters",{}).get("events",[])[max(0,index-8):index+1]],
                }
            outcomes.append({
                "procedure":proc["name"],"status":"exact" if difference is None else "mismatch",
                "first_difference":difference,
                "python_filter_events":len(expected_filters["events"]),
                "rust_filter_events":len(observed.get("filters",{}).get("events",[])),
                "python_lookups":len(expected_filters["lookups"]),
                "rust_lookups":len(observed.get("filters",{}).get("lookups",[])),
            })
    summary={
        "schema_version":1,"source_table_ids":[36,37],
        "exact_count":sum(row["status"]=="exact" for row in outcomes),
        "mismatch_count":sum(row["status"]=="mismatch" for row in outcomes),
        "no_begin_count":sum(row["status"]=="no_begin" for row in outcomes),
        "python_filter_events":sum(row.get("python_filter_events",0) for row in outcomes),
        "rust_filter_events":sum(row.get("rust_filter_events",0) for row in outcomes),
        "mismatch_examples":[row for row in outcomes if row["status"]=="mismatch"][:30],
        "canonical_equivalent":False,
    }
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in summary.items() if k!="mismatch_examples"}))
    for row in summary["mismatch_examples"][:10]:print(json.dumps(row,ensure_ascii=False))
    if summary["mismatch_count"]:
        raise SystemExit("Rust record-filter path flow differs from Python")
if __name__=="__main__":main()
