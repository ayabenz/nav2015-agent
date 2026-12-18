#!/usr/bin/env python3
"""Complete, byte-exact canonical candidate SQLite roundtrip from immutable ZIP.

Single SAX pass over JSON using ijson; content-addressed deduplication of per-
procedure source and condition analyses and checkpoint condition cache results.
All other canonical fields are retained, including graph, lineage, process and
metadata. A reconstructed canonical JSON is SHA-256 compared to original bytes.
This script is experimental; it does not change Hardened producer/consumer.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import resource
import re
import sqlite3
import sys
import time
import zipfile
import zlib

import ijson
from ijson.common import ObjectBuilder


def compact(x):
    return json.dumps(x,ensure_ascii=False,separators=(",",":"),default=str).encode("utf-8")

def rss_mib():
    r=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return round(r/(1024*1024 if sys.platform=="darwin" else 1024),1)

def schema(db):
    db.executescript("""
    PRAGMA foreign_keys=ON;
    PRAGMA journal_mode=OFF;
    PRAGMA synchronous=OFF;
    CREATE TABLE blobs (digest TEXT PRIMARY KEY,raw_bytes INTEGER NOT NULL,payload BLOB NOT NULL) WITHOUT ROWID;
    CREATE TABLE top_fields (pos INTEGER PRIMARY KEY,name TEXT UNIQUE NOT NULL,kind TEXT NOT NULL,digest TEXT);
    CREATE TABLE checkpoint_fields (pos INTEGER PRIMARY KEY,name TEXT UNIQUE NOT NULL,kind TEXT NOT NULL,digest TEXT);
    CREATE TABLE procedures (pos INTEGER PRIMARY KEY,layout TEXT NOT NULL,base_hash TEXT NOT NULL,source_hash TEXT,condition_hash TEXT);
    CREATE TABLE cache_items (section TEXT NOT NULL,pos INTEGER NOT NULL,name TEXT NOT NULL,layout TEXT,base_hash TEXT,condition_hash TEXT,PRIMARY KEY(section,pos),UNIQUE(section,name));
    CREATE INDEX cache_by_section ON cache_items(section);
    CREATE INDEX procedure_by_condition ON procedures(condition_hash);
    CREATE TABLE split_members (path TEXT NOT NULL,pos INTEGER NOT NULL,name TEXT,kind TEXT NOT NULL,digest TEXT,PRIMARY KEY(path,pos)) WITHOUT ROWID;
    CREATE INDEX split_members_by_path ON split_members(path);
    """)
def store(db,x):
    b=compact(x)
    h=hashlib.sha256(b).hexdigest()
    db.execute("INSERT OR IGNORE INTO blobs VALUES (?,?,?)",(h,len(b),zlib.compress(b,3)))
    return h

def load(db,h):
    if h is None:return None
    row=db.execute("SELECT payload FROM blobs WHERE digest=?",(h,)).fetchone()
    if not row:raise ValueError("Absent content hash "+h)
    b=zlib.decompress(row[0])
    if hashlib.sha256(b).hexdigest()!=h:raise ValueError("Invalid content digest "+h)
    return json.loads(b)

def insert_procedure(db,pos,p):
    if not isinstance(p,dict):raise ValueError("Procedure is not an object")
    keys=list(p)
    base={k:v for k,v in p.items() if k not in ("source","condition_analysis")}
    source=store(db,p["source"]) if "source" in p else None
    condition=store(db,p["condition_analysis"]) if "condition_analysis" in p else None
    db.execute("INSERT INTO procedures VALUES (?,?,?,?,?)",
               (pos,json.dumps(keys),store(db,base),source,condition))

def insert_cache(db,section,pos,name,value):
    if section=="condition_cache":
        if not isinstance(value,dict) or "result" not in value:
            raise ValueError("Invalid checkpoint condition cache descriptor")
        layout=list(value)
        base={k:v for k,v in value.items() if k!="result"}
        digest=store(db,value["result"])
        db.execute("INSERT INTO cache_items VALUES (?,?,?,?,?,?)",
                   (section,pos,name,json.dumps(layout),store(db,base),digest))
    else:
        db.execute("INSERT INTO cache_items VALUES (?,?,?,?,?,?)",
                   (section,pos,name,None,store(db,value),None))

def restore_order(base,layout,extra):
    found={}
    for k in layout:
        if k in extra:found[k]=extra[k]
        else:found[k]=base[k]
    if set(found)!=set(base)|set(extra):
        raise ValueError("Stored field layout inconsistent")
    return found

def restored_procedure(db,row):
    _,layout,base_h,source_h,condition_h=row
    extras={}
    names=json.loads(layout)
    if "source" in names:extras["source"]=load(db,source_h)
    if "condition_analysis" in names:extras["condition_analysis"]=load(db,condition_h)
    return restore_order(load(db,base_h),names,extras)

def restored_cache(db,row):
    section,pos,name,layout,base_h,cond_h=row
    if section=="condition_cache":
        return restore_order(load(db,base_h),json.loads(layout),{"result":load(db,cond_h)})
    return load(db,base_h)

SPLIT_TOP_ARRAYS = {
    "business_flow", "origin_transitions", "call_edges", "table_dependencies",
    "table_usage_summary", "object_dispatch_targets", "unresolved_call_targets",
}
SPLIT_TOP_MAPS = {"interprocedural_analysis", "interprocedural_filter_analysis"}
SPLIT_NESTED = {"edges": "split_array", "procedure_summaries": "split_array"}

def ingest(db,archive,member):
    root_name=None
    checkpoint_name=None
    cache_name=None
    root_pos=checkpoint_pos=procedure_pos=0
    cache_pos={"condition_cache":0,"local_analysis_cache":0}
    split_pos={}
    split_keys={}
    def add_split(path, name, kind, value=None):
        pos=split_pos.get(path,0)
        digest=store(db,value) if kind=="value" else None
        db.execute("INSERT INTO split_members VALUES (?,?,?,?,?)",(path,pos,name,kind,digest))
        split_pos[path]=pos+1
    active=None
    last_report=time.monotonic()
    # One streaming parse across entire JSON; ObjectBuilder holds only one
    # procedure/cache entry or one top-level non-repeated field at a time.
    with archive.open(member) as stream:
        for prefix,event,value in ijson.parse(stream,use_float=True):
            if active is not None:
                active["builder"].event(event,value)
                if event in ("start_map","start_array"):active["depth"]+=1
                elif event in ("end_map","end_array"):active["depth"]-=1
                if active["depth"]==0:
                    v=active["builder"].value
                    kind=active["kind"]
                    if kind=="procedure":
                        insert_procedure(db,active["pos"],v)
                        procedure_pos+=1
                    elif kind=="cache":
                        insert_cache(db,active["section"],active["pos"],active["name"],v)
                        cache_pos[active["section"]]+=1
                    elif kind=="split_item":
                        add_split(active["path"],active.get("name"),"value",v)
                    elif kind=="checkpoint":
                        db.execute("UPDATE checkpoint_fields SET digest=? WHERE pos=?",(store(db,v),active["pos"]))
                    else:
                        db.execute("UPDATE top_fields SET digest=? WHERE pos=?",(store(db,v),active["pos"]))
                    active=None
                    if procedure_pos%100==0 and procedure_pos>0 and (time.monotonic()-last_report>2):
                        db.commit()
                        print(f"[canonical sqlite] procedures={procedure_pos} condition_cache={cache_pos['condition_cache']} local_cache={cache_pos['local_analysis_cache']} rss_mib={rss_mib()}",flush=True)
                        last_report=time.monotonic()
                continue
            if event=="map_key" and prefix=="":
                root_name=str(value)
                if root_name=="procedures":kind="procedures"
                elif root_name=="traversal_checkpoint":kind="checkpoint"
                elif root_name in SPLIT_TOP_ARRAYS:kind="split_array"
                elif root_name in SPLIT_TOP_MAPS:kind="split_map"
                else:kind="value"
                db.execute("INSERT INTO top_fields VALUES (?,?,?,NULL)",(root_pos,root_name,kind))
                root_pos+=1
                continue
            if prefix=="traversal_checkpoint" and event=="map_key":
                checkpoint_name=str(value)
                kind="cache" if checkpoint_name in cache_pos else "value"
                db.execute("INSERT INTO checkpoint_fields VALUES (?,?,?,NULL)",(checkpoint_pos,checkpoint_name,kind))
                checkpoint_pos+=1
                continue
            if prefix in ("traversal_checkpoint.condition_cache","traversal_checkpoint.local_analysis_cache") and event=="map_key":
                cache_name=str(value)
                continue
            # Split large nested collections into independently compressed
            # content-addressed rows instead of materializing multi-GiB maps.
            if root_name in SPLIT_TOP_ARRAYS and prefix==root_name and event in ("start_array","end_array"):
                continue
            if root_name in SPLIT_TOP_MAPS:
                if prefix==root_name and event in ("start_map","end_map"):
                    continue
                if prefix==root_name and event=="map_key":
                    split_keys[root_name]=str(value)
                    continue
                child=split_keys.get(root_name)
                if child in SPLIT_NESTED:
                    path=root_name+"."+child
                    expected_start="start_array" if SPLIT_NESTED[child]=="split_array" else "start_map"
                    expected_end="end_array" if SPLIT_NESTED[child]=="split_array" else "end_map"
                    if prefix==path and event in (expected_start,expected_end):
                        if event==expected_start:
                            add_split(root_name,child,SPLIT_NESTED[child])
                        continue
                    if SPLIT_NESTED[child]=="split_map" and prefix==path and event=="map_key":
                        split_keys[path]=str(value)
                        continue
            target=None
            if root_name in SPLIT_TOP_ARRAYS and prefix==root_name+".item" and event not in ("end_map","end_array"):
                target={"kind":"split_item","path":root_name}
            elif root_name in SPLIT_TOP_MAPS and prefix==root_name+"."+split_keys.get(root_name,"") and event not in ("end_map","end_array") and split_keys.get(root_name) not in SPLIT_NESTED:
                target={"kind":"split_item","path":root_name,"name":split_keys[root_name]}
            elif root_name in SPLIT_TOP_MAPS and split_keys.get(root_name) in SPLIT_NESTED:
                child=split_keys[root_name]
                path=root_name+"."+child
                if SPLIT_NESTED[child]=="split_array" and prefix==path+".item" and event not in ("end_map","end_array"):
                    target={"kind":"split_item","path":path}
                elif SPLIT_NESTED[child]=="split_map" and prefix==path+"."+split_keys.get(path,"") and event not in ("end_map","end_array"):
                    target={"kind":"split_item","path":path,"name":split_keys[path]}
            if target is None and prefix=="procedures.item" and event in ("start_map","start_array"):
                target={"kind":"procedure","pos":procedure_pos}
            elif (root_name is not None and prefix==root_name
                  and root_name not in ("procedures","traversal_checkpoint")
                  and root_name not in SPLIT_TOP_ARRAYS and root_name not in SPLIT_TOP_MAPS
                  and event not in ("end_map","end_array")):
                target={"kind":"root","pos":root_pos-1}
            elif target is None and (checkpoint_name is not None and
                  prefix=="traversal_checkpoint."+checkpoint_name
                  and checkpoint_name not in cache_pos
                  and event not in ("end_map","end_array")):
                target={"kind":"checkpoint","pos":checkpoint_pos-1}
            elif target is None and (checkpoint_name in cache_pos and cache_name is not None
                  and prefix=="traversal_checkpoint."+checkpoint_name+"."+cache_name
                  and event not in ("end_map","end_array")):
                target={"kind":"cache","section":checkpoint_name,"name":cache_name,
                        "pos":cache_pos[checkpoint_name]}
            if target:
                b=ObjectBuilder()
                b.event(event,value)
                target.update(builder=b,depth=1 if event in ("start_map","start_array") else 0)
                if target["depth"]==0:
                    v=b.value
                    if target["kind"]=="root":
                        db.execute("UPDATE top_fields SET digest=? WHERE pos=?",(store(db,v),target["pos"]))
                    elif target["kind"]=="checkpoint":
                        db.execute("UPDATE checkpoint_fields SET digest=? WHERE pos=?",(store(db,v),target["pos"]))
                    elif target["kind"]=="split_item":
                        add_split(target["path"],target.get("name"),"value",v)
                    elif target["kind"]=="cache":
                        insert_cache(db,target["section"],target["pos"],target["name"],v)
                        cache_pos[target["section"]]+=1
                    else:
                        raise ValueError("Unsupported streamed component "+target["kind"])
                else:active=target
    db.commit()
    # Some valid NAV objects have zero traversed procedures. The canonical
    # "procedures": [] array is mandatory, but nonempty content is not.
    # Valid candidate-result JSON may omit traversal-specific collections for
    # candidates without a completed trace. Preserve the exact field layout;
    # schema/coverage acceptance is performed separately, never fabricated here.
    if not root_pos:
        raise ValueError("Empty canonical candidate object")
    for path in sorted(split_pos):
        print(f"[canonical sqlite split] {path}={split_pos[path]} entries",flush=True)
    for table in ("top_fields","checkpoint_fields"):
        bad=db.execute(f"SELECT COUNT(*) FROM {table} WHERE kind='value' AND digest IS NULL").fetchone()[0]
        if bad:raise ValueError(f"{table}: {bad} fields without content")
    return {"top_level_fields":root_pos,"checkpoint_fields":checkpoint_pos,
            "procedure_count":procedure_pos,**{k+"_entries":v for k,v in cache_pos.items()}}

class HashedWriter:
    def __init__(self,original_stream=None):
        self.hash=hashlib.sha256()
        self.length=0
        self.original_stream=original_stream
    def write(self,s):
        b=s.encode("utf-8")
        if self.original_stream is not None:
            expected=self.original_stream.read(len(b))
            if expected!=b:
                common=min(len(b),len(expected))
                at=next((i for i in range(common) if b[i]!=expected[i]),common)
                start=max(0,at-90)
                end=at+150
                raise ValueError(
                    f"First canonical byte difference at absolute offset {self.length+at}; "
                    f"expected={expected[start:end]!r} actual={b[start:end]!r}; "
                    f"written_before={self.length} chunk_bytes={len(b)}")
        self.hash.update(b)
        self.length+=len(b)
    def hexdigest(self):return self.hash.hexdigest()

def pretty_value(writer,x,indent):
    # json.dumps(..., indent=2) is the canonical writer in business_docs.py.
    text=json.dumps(x,ensure_ascii=False,indent=2,default=str)
    writer.write(text.replace("\n","\n"+" "*indent))

def json_object(writer,items,indent):
    writer.write("{")
    first=True
    for name,callback in items:
        writer.write(("\n" if first else ",\n")+" "*(indent+2))
        writer.write(json.dumps(name,ensure_ascii=False)+": ")
        callback()
        first=False
    if not first:writer.write("\n"+" "*indent)
    writer.write("}")

def json_array(writer,values,indent):
    writer.write("[")
    first=True
    for emit in values:
        writer.write(("\n" if first else ",\n")+" "*(indent+2))
        emit()
        first=False
    if not first:writer.write("\n"+" "*indent)
    writer.write("]")

def render_split(db,writer,path,kind,indent):
    def rows():
        return db.execute("SELECT path,pos,name,kind,digest FROM split_members WHERE path=? ORDER BY pos",(path,))
    def callback(row):
        _,_,name,member_kind,digest=row
        if member_kind=="value":
            return lambda h=digest:pretty_value(writer,load(db,h),indent+2)
        if member_kind in ("split_array","split_map"):
            return lambda p=path+"."+name,k=member_kind:render_split(db,writer,p,k,indent+2)
        raise ValueError("Unsupported split member kind "+member_kind)
    if kind=="split_map":
        json_object(writer,((row[2],callback(row)) for row in rows()),indent)
    elif kind=="split_array":
        json_array(writer,(callback(row) for row in rows()),indent)
    else:
        raise ValueError("Unexpected split field kind "+kind)

def render_checkpoint(db,writer,indent):
    def fields():
        for _,name,kind,digest in db.execute("SELECT * FROM checkpoint_fields ORDER BY pos"):
            if kind=="cache":
                def emit(section=name):
                    def entries():
                        for row in db.execute("SELECT * FROM cache_items WHERE section=? ORDER BY pos",(section,)):
                            yield row[2],lambda r=row:pretty_value(writer,restored_cache(db,r),indent+2+2)
                    json_object(writer,entries(),indent+2)
                yield name,emit
            else:
                yield name,lambda h=digest:pretty_value(writer,load(db,h),indent+2)
    json_object(writer,fields(),indent)

def render_original(db,original_stream=None):
    writer=HashedWriter(original_stream)
    def top():
        for _,name,kind,digest in db.execute("SELECT * FROM top_fields ORDER BY pos"):
            if kind=="checkpoint":
                yield name,lambda:render_checkpoint(db,writer,2)
            elif kind in ("split_array","split_map"):
                yield name,lambda p=name,k=kind:render_split(db,writer,p,k,2)
            elif kind=="procedures":
                def procedures():
                    def all_rows():
                        for row in db.execute("SELECT * FROM procedures ORDER BY pos"):
                            yield lambda r=row:pretty_value(writer,restored_procedure(db,r),4)
                    json_array(writer,all_rows(),2)
                yield name,procedures
            else:
                yield name,lambda h=digest:pretty_value(writer,load(db,h),2)
    json_object(writer,top(),0)
    writer.write("\n")
    return writer.hexdigest(),writer.length

def checksum_zip_member(archive,member):
    hash=hashlib.sha256()
    length=0
    with archive.open(member) as stream:
        for chunk in iter(lambda:stream.read(4*1024*1024),b""):
            hash.update(chunk)
            length+=len(chunk)
    return hash.hexdigest(),length

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--candidate-zip",type=Path,required=True)
    p.add_argument("--candidate-id",required=True,help="Exact slug from verified candidate catalog")
    p.add_argument("--expected-zip-sha256",required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    args=p.parse_args()
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*_[0-9]+", args.candidate_id):
        raise ValueError("Unsafe candidate ID: must be exact NAV type_number slug")
    args.output_dir.mkdir(parents=True,exist_ok=True)
    dest=args.output_dir/(args.candidate_id.lower()+"-complete.sqlite")
    if dest.exists():raise ValueError("Refusing to overwrite existing DB")
    h=hashlib.sha256()
    with args.candidate_zip.open("rb") as stream:
        for b in iter(lambda:stream.read(4*1024*1024),b""):h.update(b)
    if h.hexdigest()!=args.expected_zip_sha256:raise ValueError("Immutable source ZIP SHA256 mismatch")
    with zipfile.ZipFile(args.candidate_zip) as archive:
        member=f"objects/{args.candidate_id}.json"
        original_len=archive.getinfo(member).file_size
        db=sqlite3.connect(dest)
        schema(db)
        start=time.monotonic()
        counts=ingest(db,archive,member)
        ingest_time=time.monotonic()-start
        source_hash,source_len=checksum_zip_member(archive,member)
        start=time.monotonic()
        try:
            with archive.open(member) as original_stream:
                result_hash,result_len=render_original(db,original_stream)
                if original_stream.read(1):
                    raise ValueError("Reconstruction shorter than original, first trailing offset "+str(result_len))
        except ValueError as exc:
            (args.output_dir/"first-canonical-mismatch.txt").write_text(str(exc)+"\n")
            print("[canonical sqlite] FIRST DIFFERENCE",str(exc),flush=True)
            raise
        reconstruction_time=time.monotonic()-start
        metrics={
            **counts,"candidate_id":args.candidate_id,"source_zip_sha256":args.expected_zip_sha256,"source_sha256":source_hash,"roundtrip_sha256":result_hash,
            "source_bytes":source_len,"roundtrip_bytes":result_len,
            "exact_canonical_sha256_equal":source_hash==result_hash,
            "ingest_seconds":round(ingest_time,3),
            "roundtrip_seconds":round(reconstruction_time,3),
            "sqlite_bytes":dest.stat().st_size,"zip_bytes":args.candidate_zip.stat().st_size,
            "sqlite_vs_zip_ratio":round(dest.stat().st_size/args.candidate_zip.stat().st_size,4),
            "peak_rss_mib":rss_mib(),
            "distinct_content_blobs":db.execute("SELECT COUNT(*) FROM blobs").fetchone()[0],
            "split_members":db.execute("SELECT COUNT(*) FROM split_members").fetchone()[0],
            "scope":"all candidate canonical detail fields and checkpoint caches, byte-exact",
        }
        (args.output_dir/"complete-canonical-report.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
        print("[canonical sqlite] REPORT",json.dumps(metrics,sort_keys=True),flush=True)
        if not metrics["exact_canonical_sha256_equal"] or source_len!=result_len:
            raise AssertionError("Canonical JSON byte parity failed; original artifact unchanged")
        print("[canonical sqlite] VERIFIED original JSON byte-for-byte SHA-256",flush=True)
        db.close()

if __name__=="__main__":
    main()
