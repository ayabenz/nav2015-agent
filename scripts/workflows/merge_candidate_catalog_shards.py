#!/usr/bin/env python3
"""Verify and merge resume-safe native candidate shard checkpoints.

The assembled global catalog stores only search symbols and record provenance.
The original native SQLite evidence remains in immutable per-candidate files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sqlite3
from pathlib import Path

from build_candidate_catalog import SCHEMA, sha
from build_knowledge_index import api, artifacts, read_manifest

def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))

def connect_readonly(path):
    db=sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)
    db.execute("PRAGMA query_only=ON")
    return db

def verify_shard(root,entries,manifest_hash,producer,expected_index,shard_size):
    receipt=read_json(root/"receipt.json")
    count=len(entries)
    sorted_ids=sorted(entries)
    expected=sorted_ids[expected_index*shard_size:(expected_index+1)*shard_size]
    if not expected:
        raise ValueError("Empty or out-of-bounds shard")
    expected_hash=hashlib.sha256(
        json.dumps(expected,sort_keys=True,separators=(",",":")).encode()
    ).hexdigest()
    if (receipt.get("schema_version")!=1 or receipt.get("mcp_projection_version")!=2
        or receipt.get("scope")!="shard" or receipt.get("shard_index")!=expected_index
        or receipt.get("shard_size")!=shard_size
        or receipt.get("selected_ids_sha256")!=expected_hash
        or receipt.get("producer_run_id")!=producer
        or receipt.get("manifest_sha256")!=manifest_hash
        or receipt.get("inventory_count")!=count
        or receipt.get("candidate_count")!=len(expected)
        or receipt.get("indexed_candidates")!=len(expected)
        or receipt.get("internal_only_fields")!=["traversal_checkpoint"]):
        raise ValueError(f"Shard receipt identity mismatch: {expected_index}")
    catalog=root/"catalog.sqlite"
    if catalog.stat().st_size!=receipt.get("catalog_bytes") or sha(catalog)!=receipt.get("catalog_sha256"):
        raise ValueError("Shard catalog digest mismatch")
    with connect_readonly(catalog) as db:
        if db.execute("PRAGMA integrity_check").fetchone()!=("ok",):
            raise ValueError("Shard integrity failed")
        if db.execute("PRAGMA foreign_key_check").fetchone() is not None:
            raise ValueError("Shard FK integrity failed")
        stored={row[0]:row for row in db.execute(
            """SELECT candidate_id,source_sha,analysis_fingerprint,zip_sha256,
                      artifact_id,detail_path,detail_sha256,detail_bytes,
                      kind,status,extra_path,extra_sha256 FROM candidates""")}
        if sorted(stored)!=expected:
            raise ValueError("Shard candidate coverage mismatch")
        total=0
        for cid in expected:
            record=stored[cid]
            source=entries[cid]
            if (record[1]!=source["source_commit_sha"] or
                record[2]!=source["legacy_analysis_fingerprint"] or
                record[3]!=source["zip_sha256"] or
                record[4]!=int(source["result_artifact_id"])):
                raise ValueError("Shard source fingerprint mismatch: "+cid)
            relative=Path(record[5])
            if relative.is_absolute() or ".." in relative.parts:
                raise ValueError("Unsafe candidate file path")
            detail=(root/relative).resolve()
            if not detail.is_relative_to(root.resolve()) or not detail.is_file():
                raise ValueError("Missing shard candidate")
            if detail.stat().st_size!=record[7] or sha(detail)!=record[6]:
                raise ValueError("Shard candidate detail digest mismatch: "+cid)
            with connect_readonly(detail) as native:
                if native.execute("PRAGMA user_version").fetchone()!=(2,) or native.execute("PRAGMA quick_check").fetchone()!=("ok",):
                    raise ValueError("Invalid projection: "+cid)
                fields={row[0] for row in native.execute("SELECT name FROM fields")}
                if "traversal_checkpoint" in fields:
                    raise ValueError("Internal state leaked into MCP projection: "+cid)
            total+=record[7]
            if record[10] is not None:
                extra=Path(record[10])
                if extra.is_absolute() or ".." in extra.parts:
                    raise ValueError("Unsafe structural projection")
                original=(root/extra).resolve()
                if not original.is_relative_to(root.resolve()) or sha(original)!=record[11]:
                    raise ValueError("Structural sidecar digest mismatch")
        if total!=receipt.get("candidate_bytes"):
            raise ValueError("Shard payload byte count mismatch")
    refs=read_json(root/"internal"/"artifact-references.json")
    if (refs.get("producer_run_id")!=producer or refs.get("manifest_sha256")!=manifest_hash
        or sorted(x["candidate_id"] for x in refs.get("records",[]))!=expected):
        raise ValueError("Shard internal references mismatch")
    return receipt,stored,refs

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--producer-run-id",type=int,required=True)
    parser.add_argument("--shard-root",type=Path,required=True)
    parser.add_argument("--output-dir",type=Path,required=True)
    parser.add_argument("--shard-size",type=int,default=25)
    parser.add_argument("--expected-count",type=int,default=785)
    args=parser.parse_args()
    if args.shard_size<1 or args.expected_count<1:
        raise ValueError("Invalid merge scope")
    run=api(f"actions/runs/{args.producer_run_id}")
    if (run.get("status"),run.get("conclusion"))!=("completed","success"):
        raise ValueError("Untrusted producer")
    rows=artifacts(args.producer_run_id)
    entries,manifest_hash=read_manifest(rows)
    if len(entries)!=args.expected_count:
        raise ValueError(f"Expected {args.expected_count} candidates; got {len(entries)}")
    count=(len(entries)+args.shard_size-1)//args.shard_size
    root=args.output_dir
    if root.exists():
        raise ValueError("Output generation already exists")
    (root/"candidates").mkdir(parents=True)
    (root/"structural").mkdir()
    (root/"internal").mkdir()
    total_size=0
    all_refs=[]
    try:
        with sqlite3.connect(root/"catalog.sqlite") as output:
            output.executescript(SCHEMA)
            output.execute("PRAGMA foreign_keys=ON")
            for index in range(count):
                source=args.shard_root/f"nav-native-checkpoint-{args.producer_run_id}-{index}"
                receipt,records,refs=verify_shard(source,entries,manifest_hash,args.producer_run_id,index,args.shard_size)
                with connect_readonly(source/"catalog.sqlite") as shard:
                    for row in shard.execute(
                        """SELECT candidate_id,source_sha,analysis_fingerprint,zip_sha256,
                                  artifact_id,detail_path,detail_sha256,detail_bytes,
                                  kind,status,extra_path,extra_sha256
                           FROM candidates ORDER BY candidate_id"""):
                        cid=row[0]
                        for relative, expected_sha in ((row[5],row[6]),(row[10],row[11])):
                            if relative is None:
                                continue
                            destination=root/relative
                            if destination.exists():
                                raise ValueError("Duplicate destination: "+relative)
                            destination.parent.mkdir(parents=True,exist_ok=True)
                            shutil.copyfile(source/relative,destination)
                            if sha(destination)!=expected_sha:
                                raise ValueError("Merged candidate digest mismatch: "+cid)
                        output.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",row)
                    output.executemany("INSERT INTO fields VALUES(?,?,?,?)",
                                       shard.execute("SELECT candidate_id,section,kind,member_count FROM fields"))
                    for cid,section,ordinal,name,context in shard.execute(
                        "SELECT candidate_id,section,ordinal,name,context FROM symbols ORDER BY id"):
                        cursor=output.execute(
                            "INSERT INTO symbols(candidate_id,section,ordinal,name,context) VALUES(?,?,?,?,?)",
                            (cid,section,ordinal,name,context))
                        output.execute("INSERT INTO symbols_fts(rowid,name,context,section) VALUES(?,?,?,?)",
                                       (cursor.lastrowid,name,context,section))
                total_size+=receipt["candidate_bytes"]
                all_refs.extend(refs["records"])
                output.commit()
                print(f"[merge] CHECKPOINT_ACCEPTED {index+1}/{count} candidates={len(records)}",flush=True)
            provenance=next(iter(entries.values()))
            meta={
                "schema_version":1,"mcp_projection_version":2,
                "internal_only_fields":["traversal_checkpoint"],
                "producer_run_id":args.producer_run_id,
                "producer_sha":run["head_sha"],
                "manifest_sha256":manifest_hash,
                "candidate_count":len(entries),"inventory_count":len(entries),
                "scope":"full","source_sha":provenance["source_commit_sha"],
                "shard_count":count,"shard_size":args.shard_size}
            output.executemany("INSERT INTO metadata VALUES(?,?)",
                               ((key,json.dumps(value)) for key,value in meta.items()))
            output.commit()
            if output.execute("SELECT COUNT(*) FROM candidates").fetchone()!=(len(entries),):
                raise ValueError("Incomplete merge")
            if output.execute("PRAGMA integrity_check").fetchone()!=("ok",):
                raise ValueError("Global catalog integrity failure")
            if output.execute("PRAGMA foreign_key_check").fetchone() is not None:
                raise ValueError("Global catalog FK failure")
            output.execute("INSERT INTO symbols_fts(symbols_fts) VALUES('integrity-check')")
            output.commit()
        if len(all_refs)!=len(entries):
            raise ValueError("Internal reference count mismatch")
        (root/"internal"/"artifact-references.json").write_text(json.dumps({
            "schema_version":1,"purpose":"internal worker references only",
            "producer_run_id":args.producer_run_id,
            "manifest_sha256":manifest_hash,
            "records":sorted(all_refs,key=lambda x:x["candidate_id"])
        },separators=(",",":"),sort_keys=True)+"\n",encoding="utf-8")
        receipt={
            **meta,
            "catalog_sha256":sha(root/"catalog.sqlite"),
            "catalog_bytes":(root/"catalog.sqlite").stat().st_size,
            "candidate_bytes":total_size,
            "indexed_candidates":len(entries),
            "accepted_checkpoints":count}
        (root/"receipt.json").write_text(json.dumps(receipt,sort_keys=True,separators=(",",":"))+"\n")
        print("[merge] FULL_ACCEPTANCE "+json.dumps(receipt,sort_keys=True),flush=True)
    except Exception:
        raise

if __name__=="__main__":
    main()
