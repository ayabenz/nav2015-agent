#!/usr/bin/env python3
"""Build an isolated, evidence-preserving retrieval index from verified candidate ZIPs."""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import os
import re
import sqlite3
import tempfile
import shutil
import urllib.request
import zipfile
from pathlib import Path

import ijson
from download_reusable_zips import download_artifact_with_retry

SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE metadata(key TEXT PRIMARY KEY,value TEXT NOT NULL);
CREATE TABLE candidates(candidate_id TEXT PRIMARY KEY,artifact_id INTEGER NOT NULL,
 zip_sha256 TEXT NOT NULL,source_sha TEXT NOT NULL,analysis_fingerprint TEXT NOT NULL,
 global_fingerprint TEXT NOT NULL,semantic_fingerprint TEXT,trace_status TEXT,analysis_kind TEXT);
CREATE TABLE evidence(digest TEXT PRIMARY KEY,payload TEXT NOT NULL CHECK(json_valid(payload))) WITHOUT ROWID;
CREATE TABLE records(id INTEGER PRIMARY KEY,candidate_id TEXT NOT NULL REFERENCES candidates ON DELETE CASCADE,
 section TEXT NOT NULL,ordinal INTEGER NOT NULL,procedure TEXT,object_node TEXT,digest TEXT NOT NULL REFERENCES evidence,
 UNIQUE(candidate_id,section,ordinal));
CREATE INDEX records_section ON records(section,candidate_id);
CREATE INDEX records_procedure ON records(procedure,object_node);
CREATE INDEX records_digest ON records(digest);
CREATE VIRTUAL TABLE search_fts USING fts5(procedure,object_node,section,content);
"""
SECTIONS = ("procedures","call_edges","business_flow","table_dependencies","table_usage_summary",
            "unresolved_call_targets","object_dispatch_targets")

def encode(value):
    return json.dumps(value,ensure_ascii=False,separators=(",",":"),sort_keys=True,allow_nan=False)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def api(path):
    url = f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}/{path}"
    req=urllib.request.Request(url,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],
      "Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
    with urllib.request.urlopen(req,timeout=60) as response:
        return json.load(response)

def artifacts(run_id):
    out={}
    for page in range(1,101):
        rows=api(f"actions/runs/{run_id}/artifacts?per_page=100&page={page}")["artifacts"]
        for row in rows:
            if not row["expired"]:
                out[int(row["id"])]=row
        if len(rows)<100:
            return out
    raise ValueError("Artifact pagination exceeded limit")

def verified_outer(row):
    data=download_artifact_with_retry(int(row["id"]))
    if len(data)!=row["size_in_bytes"] or row.get("digest")!="sha256:"+digest(data):
        raise ValueError("GitHub artifact integrity mismatch: "+row["name"])
    return zipfile.ZipFile(io.BytesIO(data))

def read_manifest(rows):
    matches=[r for r in rows.values() if r["name"]=="consolidated-candidate-manifest"]
    if len(matches)!=1:
        raise ValueError("Expected exactly one compact manifest")
    with verified_outer(matches[0]) as archive:
        raw=archive.read("consolidated-candidate-manifest.json")
    doc=json.loads(raw)
    if doc.get("schema_version")!=3 or not isinstance(doc.get("entries"),dict):
        raise ValueError("Unsupported compact manifest")
    entries={}
    for entry in doc["entries"].values():
        record=entry["validated_record"]
        cid=entry["candidate_id"]
        if cid in entries or cid!=record["candidate_id"]:
            raise ValueError("Duplicate or inconsistent candidate identity")
        entries[cid]=record
    return entries,digest(raw)

def add(db,cid,section,ordinal,item,procedure=None,object_node=None,search=False):
    payload=encode(item)
    h=digest(payload.encode())
    db.execute("INSERT OR IGNORE INTO evidence VALUES(?,?)",(h,payload))
    if isinstance(item,dict):
        procedure=procedure or item.get("procedure") or item.get("qualified_name") or item.get("node") or item.get("name")
        object_node=object_node or item.get("object_node")
    procedure=procedure if isinstance(procedure,str) else None
    object_node=object_node if isinstance(object_node,str) else None
    cursor=db.execute("INSERT INTO records(candidate_id,section,ordinal,procedure,object_node,digest) VALUES(?,?,?,?,?,?)",
                      (cid,section,ordinal,procedure,object_node,h))
    if search:
        # Only index bounded retrieval text, not complete nested analysis/cache blobs.
        words=[procedure or "",object_node or ""]
        if section=="structural_detail":
            words.append(payload[:16000])
        if section=="structural_report" and isinstance(item,str):
            words.append(item[:16000])
        if isinstance(item,dict):
            for key in ("expression","condition","action","table_node","table_name","usage","source_label","caller","callee","type"):
                val=item.get(key)
                if isinstance(val,(str,int,float)):
                    words.append(str(val)[:4096])
        db.execute("INSERT INTO search_fts(rowid,procedure,object_node,section,content) VALUES(?,?,?,?,?)",
                   (cursor.lastrowid,procedure,object_node,section," ".join(words)))
    return h

def walk_conditions(nodes):
    stack=list(reversed(nodes)) if isinstance(nodes,list) else []
    while stack:
        node=stack.pop()
        if isinstance(node,dict):
            if node.get("type") in ("if","case"):
                yield node
            for value in reversed(list(node.values())):
                if isinstance(value,(dict,list)):
                    stack.append(value)
        elif isinstance(node,list):
            stack.extend(reversed(node))

def import_detail(db,cid,archive,member):
    counts={}
    # Stream top-level members. Large arrays are streamed item by item.
    with archive.open(member) as stream:
        fields=[]
        for prefix,event,value in ijson.parse(stream,use_float=True):
            if prefix=="" and event=="map_key":
                fields.append(value)
    if len(fields)!=len(set(fields)):
        raise ValueError("Duplicate detail fields: "+cid)
    for key in fields:
        if key=="traversal_checkpoint":
            # Checkpoint is operational state, not retrieval evidence; original ZIP remains canonical.
            continue
        with archive.open(member) as stream:
            kind=None
            for prefix,event,value in ijson.parse(stream,use_float=True):
                if prefix==key:
                    kind=event
                    break
        if kind=="start_array":
            with archive.open(member) as stream:
                count=0
                for i,item in enumerate(ijson.items(stream,key+".item",use_float=True)):
                    add(db,cid,key,i,item,search=key in SECTIONS)
                    count+=1
                    if key=="procedures" and isinstance(item,dict):
                        proc=item.get("procedure") or item.get("qualified_name") or item.get("name") or item.get("node")
                        obj=item.get("object_node")
                        analysis=item.get("condition_analysis") or {}
                        for node in walk_conditions(analysis.get("nodes",[])):
                            pos=counts.get("conditions",0)
                            add(db,cid,"conditions",pos,node,proc,obj,True)
                            counts["conditions"]=pos+1
                counts[key]=count
        else:
            with archive.open(member) as stream:
                for item in ijson.items(stream,key,use_float=True):
                    add(db,cid,"field:"+key,0,item)
                    counts["field:"+key]=1
    return counts

def targeted_record(rows,cid):
    slug=re.sub(r"[^A-Za-z0-9._-]+","_",cid).strip("._-")
    matches=[r for r in rows.values() if r["name"]=="candidate-manifest-"+slug]
    if len(matches)!=1:
        raise ValueError("Missing targeted candidate manifest")
    with verified_outer(matches[0]) as archive:
        names=[n for n in archive.namelist() if n.endswith("candidate-manifest.json")]
        if len(names)!=1:
            raise ValueError("Invalid targeted manifest")
        raw=archive.read(names[0])
    m=json.loads(raw)
    if m["candidate_id"]!=cid or m["status"]!="completed" or not m["batch_complete"]:
        raise ValueError("Incomplete targeted manifest")
    m.update(result_artifact_id=m["zip_artifact_id"],result_artifact_name=m["zip_artifact_name"],
             legacy_analysis_fingerprint=m["analysis_fingerprint"])
    if m["result_artifact_id"] not in rows:
        raise ValueError("Targeted ZIP not produced by selected run")
    return {cid:m},digest(raw)

def import_native_detail(db,cid,path):
    from native_candidate_sqlite import iter_members,field_value
    counts={}
    with sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True) as src:
        if src.execute("PRAGMA user_version").fetchone()!=(1,) or src.execute("PRAGMA quick_check").fetchone()!=("ok",):
            raise ValueError("Invalid native detail")
        for key,kind in src.execute("SELECT name,kind FROM fields ORDER BY pos"):
            if key=="traversal_checkpoint":
                continue
            if kind!="array":
                add(db,cid,"field:"+key,0,field_value(src,key))
                counts["field:"+key]=1
                continue
            count=0
            for i,(_,item) in enumerate(iter_members(src,key)):
                add(db,cid,key,i,item,search=key in SECTIONS)
                count+=1
                if key=="procedures" and isinstance(item,dict):
                    proc=item.get("node") or item.get("procedure") or item.get("name")
                    for node in walk_conditions((item.get("condition_analysis") or {}).get("nodes",[])):
                        j=counts.get("conditions",0)
                        add(db,cid,"conditions",j,node,proc,item.get("object_node"),True)
                        counts["conditions"]=j+1
            counts[key]=count
    return counts

def import_candidate(db,cid,record,row):
    if row["name"]!=record["result_artifact_name"] or int(row["id"])!=record["result_artifact_id"]:
        raise ValueError("Artifact identity mismatch: "+cid)
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/"candidate.zip"
        with verified_outer(row) as outer:
            members=[n for n in outer.namelist() if n.lower().endswith(".zip") and not n.endswith("/")]
            if len(members)!=1:
                raise ValueError("Expected nested candidate ZIP: "+cid)
            with outer.open(members[0]) as source,path.open("wb") as target:
                shutil.copyfileobj(source,target,1024*1024)
        with path.open("rb") as stream:
            actual=hashlib.file_digest(stream,"sha256").hexdigest()
        if actual!=record["zip_sha256"] or path.stat().st_size!=record["zip_size_bytes"]:
            raise ValueError("Candidate ZIP checksum/size mismatch: "+cid)
        with zipfile.ZipFile(path) as archive:
            slug=re.sub(r"[^A-Za-z0-9._-]+","_",cid).strip("._-")
            member="objects/"+slug+".json"
            native=member.removesuffix(".json")+".sqlite"
            # Stream lookup of the candidate's own trace without loading unrelated data.
            with archive.open("process_inventory.json") as stream:
                trace=next(ijson.items(stream,"traces."+cid,use_float=True),None)
            if not isinstance(trace,dict):
                raise ValueError("Missing trace identity: "+cid)
            detail_count=archive.namelist().count(member)+archive.namelist().count(native)
            if archive.namelist().count(member)>1 or archive.namelist().count(native)>1 or (detail_count!=1 and trace.get("analysis_kind")=="call_graph"):
                raise ValueError(f"Missing or ambiguous candidate detail: {cid}; kind={trace.get('analysis_kind')}; members={archive.namelist()[:30]}")
            if detail_count==0:
                report="objects/"+slug+".md"
                if archive.namelist().count(report)!=1 or not trace.get("analysis_kind") or not trace.get("status"):
                    raise ValueError(f"Missing structural report or trace identity: {cid}")
            with db:
                db.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?,?)",
                    (cid,int(row["id"]),actual,record["source_commit_sha"],record["legacy_analysis_fingerprint"],
                     record["global_analysis_fingerprint"],record.get("semantic_fingerprint"),trace.get("status"),trace.get("analysis_kind")))
                add(db,cid,"trace",0,trace)
                if native in archive.namelist():
                    native_path=Path(tmp)/"detail.sqlite"
                    with archive.open(native) as source,native_path.open("wb") as target:
                        shutil.copyfileobj(source,target,1024*1024)
                    counts=import_native_detail(db,cid,native_path)
                    if member in archive.namelist():
                        with archive.open(member) as source:
                            structural=json.load(source)
                        add(db,cid,"structural_detail",0,structural,procedure=cid,search=True)
                        counts["structural_detail"]=1
                        print(f"[knowledge] preserved dual structural projections {cid}",flush=True)
                elif detail_count:
                    counts=import_detail(db,cid,archive,member)
                else:
                    add(db,cid,"structural_report",0,archive.read(report).decode("utf-8"),procedure=cid,search=True)
                    counts={"structural_report":1}
                    print(f"[knowledge] structural-only candidate {cid}; kind={trace.get('analysis_kind')}",flush=True)
    return counts

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--run-id",type=int,required=True)
    parser.add_argument("--candidate",default="")
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    run=api(f"actions/runs/{args.run_id}")
    if (run.get("status"),run.get("conclusion"))!=("completed","success") or run.get("repository",{}).get("full_name")!=os.environ["GH_REPOSITORY"] or run.get("path") not in (".github/workflows/datascrip-candidate-inventory-testing.yml",".github/workflows/datascrip-candidate-inventory-hardened.yml"):
        raise ValueError("Untrusted producer run")
    rows=artifacts(args.run_id)
    if args.candidate and not any(r["name"]=="consolidated-candidate-manifest" for r in rows.values()):
        entries,manifest_hash=targeted_record(rows,args.candidate)
    else:
        entries,manifest_hash=read_manifest(rows)
    if not entries:
        raise ValueError("Empty candidate inventory")
    identities={(r["source_commit_sha"],r["legacy_analysis_fingerprint"],r["global_analysis_fingerprint"]) for r in entries.values()}
    if len(identities)!=1:
        raise ValueError("Mixed source/analysis generations not supported by initial builder")
    chosen={args.candidate:entries[args.candidate]} if args.candidate else entries
    args.output.parent.mkdir(parents=True,exist_ok=True)
    temporary=args.output.with_suffix(".building")
    if args.output.exists():
        raise ValueError("Refusing to overwrite database generation")
    resume_identity=encode({"manifest":manifest_hash,"producer":args.run_id,"candidate":args.candidate,"builder":digest(Path(__file__).read_bytes())})
    resumed=temporary.exists()
    with sqlite3.connect(temporary) as db:
        if not resumed:
            db.executescript(SCHEMA)
            db.execute("INSERT INTO metadata VALUES(?,?)",("build_identity",resume_identity))
            db.commit()
        else:
            if db.execute("SELECT value FROM metadata WHERE key='build_identity'").fetchone()!=(resume_identity,):
                raise ValueError("Incompatible knowledge checkpoint")
            if db.execute("PRAGMA quick_check").fetchone()!=("ok",) or db.execute("PRAGMA foreign_key_check").fetchone():
                raise ValueError("Invalid knowledge checkpoint")
        db.execute("PRAGMA foreign_keys=ON")
        completed=dict(db.execute("SELECT candidate_id,zip_sha256 FROM candidates"))
        if any(cid not in chosen or chosen[cid]["zip_sha256"]!=sha for cid,sha in completed.items()):
            raise ValueError("Checkpoint candidate identity mismatch")
        totals=dict(db.execute("SELECT section,count(*) FROM records WHERE section!='trace' GROUP BY section"))
        print(f"[knowledge] restored {len(completed)} committed candidates",flush=True)
        db.execute("PRAGMA cache_size=-32768")
        db.execute("PRAGMA temp_store=FILE")
        for index,(cid,record) in enumerate(sorted(chosen.items()),1):
            if cid in completed:
                continue
            row=rows.get(record["result_artifact_id"])
            if row is None:
                # Selective manifests may refer to immutable artifacts from prior runs.
                row=api(f"actions/artifacts/{int(record['result_artifact_id'])}")
                if row.get("expired"):
                    raise ValueError("Expired candidate artifact: "+cid)
            counts=import_candidate(db,cid,record,row)
            for section,count in counts.items():
                totals[section]=totals.get(section,0)+count
            print(f"[knowledge] {index}/{len(chosen)} {cid} records={sum(counts.values())}",flush=True)
            abort_after=int(os.environ.get("NAV_KNOWLEDGE_ABORT_AFTER","0"))
            if abort_after and len(completed)+index >= abort_after:
                raise RuntimeError("INTENTIONAL_KNOWLEDGE_RECOVERY_TEST after committed candidate "+cid)
        metadata={"schema_version":1,"producer_run_id":args.run_id,"producer_head_sha":run["head_sha"],
                  "manifest_sha256":manifest_hash,"scope":"targeted" if args.candidate else "full",
                  "candidate_count":len(chosen),"inventory_count":len(entries),"section_counts":totals,
                  "checkpoint_indexed":False}
        db.executemany("INSERT OR REPLACE INTO metadata VALUES(?,?)",[(k,encode(v)) for k,v in metadata.items()])
        db.commit()
        assert db.execute("SELECT count(*) FROM candidates").fetchone()[0]==len(chosen)
        if db.execute("PRAGMA integrity_check").fetchall()!=[("ok",)] or db.execute("PRAGMA foreign_key_check").fetchone():
            raise ValueError("SQLite integrity failure")
        db.execute("INSERT INTO search_fts(search_fts) VALUES('integrity-check')")
        db.commit()
    temporary.replace(args.output)
    with args.output.open("rb") as stream:
        metadata["database_sha256"]=hashlib.file_digest(stream,"sha256").hexdigest()
    metadata["database_bytes"]=args.output.stat().st_size
    args.output.with_suffix(".receipt.json").write_text(encode(metadata)+"\n")
    print("[knowledge] VERIFIED "+encode(metadata),flush=True)

if __name__=="__main__":
    main()
