#!/usr/bin/env python3
"""Reference Rust receiver CALL site scanner to existing canonical Python regex."""
import argparse
import json
import re
import zipfile
from pathlib import Path
from nav_ai.analysis.parser import split_objects

CALL = re.compile(r"\b([A-Za-z_][\w]*)\s*\.\s*([A-Za-z_][\w]*)\s*(?:\(|;)",re.I)

def source_block(path,kind,obj_id):
    matches=[]
    def scan(raw):
        text=raw.decode("utf-8-sig",errors="replace")
        for match,body in split_objects(text):
            if match.group(1).casefold()==kind.casefold() and int(match.group(2))==obj_id:
                matches.append(body)
    if path.suffix.lower()==".zip":
        with zipfile.ZipFile(path) as z:
            for name in sorted(z.namelist()):
                if name.lower().endswith(".txt"):
                    scan(z.read(name))
    else:
        scan(path.read_bytes())
    if len(matches)!=1:
        raise ValueError(f"Source ambiguity for {kind} {obj_id}: {len(matches)} blocks")
    return matches[0]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source",required=True,type=Path)
    p.add_argument("--rust",required=True,type=Path)
    p.add_argument("--kind",default="Codeunit")
    p.add_argument("--object-id",type=int,default=80)
    p.add_argument("--report",required=True,type=Path)
    args=p.parse_args()
    body=source_block(args.source,args.kind,args.object_id)
    expected=[{"receiver":m.group(1),"method":m.group(2),"byte_offset":len(body[:m.start()].encode("utf-8"))}
              for m in CALL.finditer(body)]
    actual=json.loads(args.rust.read_text())
    match=(actual.get("object_id")==args.object_id
           and actual.get("object_type")==args.kind
           and actual.get("calls")==expected)
    diffs=[]
    for i,(a,b) in enumerate(zip(actual.get("calls",[]),expected)):
        if a!=b:
            diffs.append({"index":i,"rust":a,"python":b})
            if len(diffs)>=5:break
    result={"match":match,"rust_calls":len(actual.get("calls",[])),"python_calls":len(expected),
            "object":f"{args.kind} {args.object_id}","mismatches":diffs}
    args.report.parent.mkdir(parents=True,exist_ok=True)
    args.report.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    if not match:
        raise SystemExit("Receiver call scanner mismatch")

if __name__=="__main__":
    main()
