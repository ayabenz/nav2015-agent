import argparse, hashlib, json, re, zipfile
from pathlib import Path
from bpr_source_reconstruction import extract as extract_source, markdown as source_markdown

ROOT=Path("reports/datascrip/business_process")
PROCESSES={
"sales_order":["Page 42","Codeunit 80","Codeunit 82","Codeunit 5763","Codeunit 12","Codeunit 22"],
"purchase_order":["Codeunit 90","Codeunit 5760","Codeunit 12","Codeunit 22"],
"warehouse":["Codeunit 7307","Codeunit 5763","Codeunit 5760","Codeunit 50051"],
"sales_return":["Codeunit 80","Codeunit 5760"],
"p2b":["Codeunit 50100","Codeunit 50051","Page 50062"],
"purchase_return":["Codeunit 90","Codeunit 5763"],
"general_journal":["Codeunit 12","Codeunit 22"],
"cross_cutting":["Page 42","Codeunit 80","Codeunit 90"]}

def sha(data): return hashlib.sha256(data).hexdigest()
def encode(data): return (json.dumps(data,indent=2,sort_keys=True)+"\n").encode()
def save(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix(path.suffix+".tmp")
    temp.write_bytes(data)
    temp.replace(path)

def reconstruct(root=ROOT,archive=Path("data/input/datascrip/datascrip.zip"),mode="incremental",process=None):
    manifest=json.loads((root/"candidate_manifest.json").read_text())
    records=manifest["candidates"]
    source=manifest["source_sha"]
    global_fp=manifest["global_analysis_fingerprint"]
    analysis_fp=manifest["analysis_fingerprint"]
    zip_sha=sha(archive.read_bytes())
    with zipfile.ZipFile(archive) as z:
        names=[i.filename for i in z.infolist() if not i.is_dir()]
        if len(names)!=len(set(names)) or any(n.startswith("/") or ".." in Path(n).parts or "\\" in n for n in names):
            raise ValueError("Unsafe source archive")
        sources={n.lower():n for n in names}
        if not any(n.startswith("codeunit/") for n in sources): raise ValueError("No codeunit sources")
    if any(v.get("source_sha")!=source or v.get("global_analysis_fingerprint")!=global_fp or v.get("analysis_fingerprint")!=analysis_fp for v in records.values()):
        raise ValueError("Candidate fingerprint mismatch")
    if mode=="selected" and not process: raise ValueError("Selected mode requires process")
    state_file=root/"reconstruction_state.json"
    old=json.loads(state_file.read_text()) if state_file.exists() else {}
    results=dict(old.get("processes",{}))
    changed=[]
    for key in ([process] if process else PROCESSES):
        if key not in PROCESSES: raise ValueError("Unknown process")
        verified=[];missing=[]
        for obj in PROCESSES[key]:
            rec=records.get(obj)
            if not rec or rec.get("status")!="completed":
                missing.append(obj);continue
            rel=rec.get("report","")
            if not re.fullmatch(r"candidates/[A-Za-z0-9_.-]+\.md",rel): raise ValueError("Unsafe report path")
            data=(root/rel).read_bytes()
            if sha(data)!=rec.get("report_sha256"): raise ValueError("Report checksum mismatch: "+rel)
            typ,num=obj.split()
            path=typ.lower()+"/"+typ+num+".txt"
            statements=[line.strip() for line in data.decode().splitlines() if 12<=len(line.strip())<=200 and re.search(r"\b(CALL|INSERT|MODIFY|DELETE|COMMIT|ERROR|posting|shipment|validation|reservation|ledger|branch|condition)\b",line,re.I)][:12]
            verified.append((obj,rel,rec["report_sha256"],sources.get(path.lower()),statements))
        fp=sha(encode({"key":key,"zip":zip_sha,"source":source,"global":global_fp,"analysis":analysis_fp,"candidates":[(v[0],v[2]) for v in verified],"missing":missing,"version":27}))
        out=root/"reconstructed"/(key+".md")
        prev=results.get(key,{})
        if mode=="incremental" and prev.get("fingerprint")==fp and out.is_file() and sha(out.read_bytes())==prev.get("output_sha256"):continue
        lines=["# "+key.replace("_"," ").title(),"","Status: PARTIAL SOURCE-LEVEL RECONSTRUCTION; full control-flow coverage and runtime verification pending.","","## Provenance","Source commit: "+source,"Source ZIP SHA256: "+zip_sha,"Global fingerprint: "+global_fp,"Candidate fingerprint: "+analysis_fp,"","## Candidate evidence"]
        for obj,rel,checksum,path,statements in verified:
            lines+=["","### "+obj,"Candidate: "+rel,"Source object: "+str(path or "MISSING"),"Candidate SHA256: "+checksum,"Trace excerpts (not yet source-line verified):"]
            lines+=["- "+s for s in statements] or ["- No relevant excerpt."]
        lines+=["","## Gaps","Missing candidates: "+(", ".join(missing) if missing else "none"),"Branch semantics, ledger effects, document state changes, COMMIT and error paths require original C/AL source-line review.","Static traces do not prove runtime execution.",""]
        source_evidence=extract_source(archive,PROCESSES[key],max_nodes=1200,max_lines=1200)
        lines+=source_markdown(source_evidence)
        lines+=["## Coverage metrics","- Source nodes visited: "+str(source_evidence["visited"]),"- Source call edges: "+str(len(source_evidence["edges"])),"- Source statements: "+str(sum(len(n["statements"]) for n in source_evidence["nodes"])),"- Unresolved source nodes: "+str(len(source_evidence["unresolved"])),"- Discovered procedures: "+str(source_evidence["discovered_procedures"]),"- Visited procedures: "+str(source_evidence["visited_procedures"]),"- Pending at cap: "+str(source_evidence["pending_count"]),"- Source lines verified: "+str(source_evidence["source_lines_checked"]),""]
        data="\n".join(lines).encode()
        save(out,data)
        results[key]={"fingerprint":fp,"output":str(out),"output_sha256":sha(data),"status":("partial_source_traced_with_gaps" if source_evidence["truncated"] or source_evidence["unresolved"] or missing else "partial_source_traced"),"discovered_procedures":source_evidence["discovered_procedures"],"visited_procedures":source_evidence["visited_procedures"],"source_lines_verified":source_evidence["source_lines_checked"],"pending_nodes":source_evidence["pending_count"],"source_nodes":source_evidence["visited"],"source_edges":len(source_evidence["edges"]),"candidate_count":len(verified),"missing":missing}
        changed.append(key)
    save(state_file,encode({"schema_version":1,"source_sha":source,"source_zip_sha256":zip_sha,"global_analysis_fingerprint":global_fp,"analysis_fingerprint":analysis_fp,"processes":results}))
    print(json.dumps({"changed":changed,"skipped":[k for k in ([process] if process else PROCESSES) if k not in changed]}))
    return results

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=ROOT)
    p.add_argument("--archive",type=Path,default=Path("data/input/datascrip/datascrip.zip"))
    p.add_argument("--mode",choices=["incremental","selected","full"],default="incremental")
    p.add_argument("--process",choices=sorted(PROCESSES))
    a=p.parse_args()
    reconstruct(a.root,a.archive,a.mode,a.process)
