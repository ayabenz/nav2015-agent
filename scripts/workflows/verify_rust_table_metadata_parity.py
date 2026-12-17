#!/usr/bin/env python3
"""Exact Rust/Python NAV Table metadata equality for pinned sales objects."""
from __future__ import annotations
import argparse,json,subprocess,tempfile
from pathlib import Path
from nav_ai.analysis.semantic_conditions import parse_table_metadata
from verify_rust_parser_parity import load_targets,first_difference

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--source",required=True,type=Path)
    ap.add_argument("--rust-bin",required=True,type=Path)
    ap.add_argument("--report",required=True,type=Path)
    args=ap.parse_args()
    targets={("table",18),("table",36),("table",37),("table",83)}
    found=load_targets(args.source,targets)
    rows=[]
    with tempfile.TemporaryDirectory(prefix="table-parity-") as root:
        inp=Path(root)/"input.json";out=Path(root)/"out.json"
        for key in sorted(targets):
            matches=found.get(key,[])
            if len(matches)!=1:
                rows.append({"object":f"Table {key[1]}",
                             "status":"source_unavailable" if not matches else "ambiguous"})
                continue
            source,label=matches[0]
            expected=parse_table_metadata(source,label)
            inp.write_text(json.dumps({"source":source,"source_file":label},ensure_ascii=False))
            subprocess.run([str(args.rust_bin.resolve()),"parse-table-metadata",
                str(inp),"--output",str(out)],check=True)
            observed=json.loads(out.read_text())
            diff=first_difference(expected,observed)
            rows.append({"object":f"Table {key[1]}",
                         "status":"exact" if diff is None else "mismatch",
                         "first_difference":diff,
                         "expected_field_count":len(expected["fields"]),
                         "rust_field_count":len(observed.get("fields",{}))})
    summary={"schema_version":1,"exact_count":sum(r["status"]=="exact" for r in rows),
             "mismatch_count":sum(r["status"]=="mismatch" for r in rows),
             "results":rows,"canonical_equivalent":False}
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps(summary,ensure_ascii=False))
    if summary["mismatch_count"] or any(r["object"] in ("Table 36","Table 37")
        and r["status"]!="exact" for r in rows):
        raise SystemExit("Native Table metadata is not Python exact")
if __name__=="__main__":main()
