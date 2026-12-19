#!/usr/bin/env python3
"""Build immutable native per-candidate SQLite evidence plus a small global catalog.

Only verified candidate artifacts are read. Full detail is never inserted into the
global catalog: candidate SQLite remains canonical and lossless.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sqlite3
import tempfile
import zipfile
from pathlib import Path

import ijson

from build_knowledge_index import api, artifacts, read_manifest, targeted_record, verified_outer
from native_candidate_sqlite import write_detail, compress_native_detail, decode_payload

MCP_PROJECTION_VERSION = 2
INTERNAL_ONLY_FIELDS = frozenset({"traversal_checkpoint"})

SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE metadata(key TEXT PRIMARY KEY,value TEXT NOT NULL);
CREATE TABLE candidates(
 candidate_id TEXT PRIMARY KEY, source_sha TEXT NOT NULL,
 analysis_fingerprint TEXT NOT NULL, zip_sha256 TEXT NOT NULL,
 artifact_id INTEGER NOT NULL, detail_path TEXT NOT NULL UNIQUE,
 detail_sha256 TEXT NOT NULL, detail_bytes INTEGER NOT NULL,
 kind TEXT NOT NULL, status TEXT NOT NULL,
 extra_path TEXT, extra_sha256 TEXT);
CREATE TABLE fields(
 candidate_id TEXT NOT NULL REFERENCES candidates(candidate_id),
 section TEXT NOT NULL, kind TEXT NOT NULL, member_count INTEGER NOT NULL,
 PRIMARY KEY(candidate_id,section));
CREATE TABLE symbols(
 id INTEGER PRIMARY KEY, candidate_id TEXT NOT NULL REFERENCES candidates(candidate_id),
 section TEXT NOT NULL, ordinal INTEGER NOT NULL, name TEXT NOT NULL, context TEXT NOT NULL);
CREATE INDEX symbols_candidate_section ON symbols(candidate_id,section,ordinal);
CREATE VIRTUAL TABLE symbols_fts USING fts5(name,context,section,content='symbols',content_rowid='id');
"""

INDEX_SECTIONS = frozenset({
    "procedures", "call_edges", "business_flow", "table_dependencies",
    "origin_transitions", "object_dispatch_targets", "table_usage_summary",
    "unresolved_call_targets", "typed_variable_calls", "trigger_declarations",
    "actions", "controls", "declarations", "dependencies", "variables",
    "event_publishers", "event_subscribers", "dynamic_run_targets",
})
NAME_KEYS = ("node", "procedure", "qualified_name", "name", "caller",
             "callee", "object_node", "target", "table_node", "table_name",
             "expression", "condition", "type", "source_label", "usage")


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def slug(candidate):
    return re.sub(r"[^A-Za-z0-9._-]+","_",candidate).strip("._-")


def terms(value, *, max_terms=14):
    """Only a bounded descriptor goes to the catalog, never the full payload."""
    found=[]
    stack=[value]
    while stack and len(found)<max_terms:
        item=stack.pop()
        if isinstance(item,dict):
            for key in reversed(NAME_KEYS):
                value=item.get(key)
                if isinstance(value,(str,int,float)):
                    found.append(str(value)[:256])
                    if len(found)>=max_terms: break
            if len(found)<max_terms:
                for key in ("calls","targets","edges"):
                    value=item.get(key)
                    if isinstance(value,(dict,list)):
                        stack.append(value)
        elif isinstance(item,list):
            stack.extend(reversed(item[:5]))
        elif isinstance(item,str):
            found.append(item[:256])
    return found[:max_terms]


def create_symbols(db,cid,section,iterator):
    for ordinal,item in iterator:
        labels=terms(item)
        if not labels: continue
        name=labels[0]
        context=" ".join(labels)
        row=db.execute("INSERT INTO symbols(candidate_id,section,ordinal,name,context) VALUES(?,?,?,?,?)",
                       (cid,section,ordinal,name,context))
        db.execute("INSERT INTO symbols_fts(rowid,name,context,section) VALUES(?,?,?,?)",
                   (row.lastrowid,name,context,section))


def index_detail(db,cid,path):
    with sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True) as src:
        if src.execute("PRAGMA user_version").fetchone()[0] not in (1,2) or src.execute("PRAGMA quick_check").fetchone()!=("ok",):
            raise ValueError("Invalid native candidate SQLite: "+cid)
        cols=src.execute("SELECT pos,name,kind FROM fields ORDER BY pos").fetchall()
        for pos,section,kind in cols:
            count=src.execute("SELECT COUNT(*) FROM members WHERE field_pos=?",(pos,)).fetchone()[0]
            db.execute("INSERT INTO fields VALUES(?,?,?,?)",(cid,section,kind,count))
            if section not in INDEX_SECTIONS:
                continue
            # Stream individual JSON values: never reconstruct a whole candidate document.
            def members():
                for ordinal,payload in src.execute("SELECT pos,payload FROM members WHERE field_pos=? ORDER BY pos",(pos,)):
                    yield ordinal,json.loads(decode_payload(src,payload))
            create_symbols(db,cid,section,members())



def import_worker_projection(db,root,cid,record,rows):
    """Prefer native v2 emitted by a Hardened worker; never redownload its candidate ZIP.

    Legacy or structural-extra candidates fall back to import_one, preserving
    full original sidecars. All fast-path evidence is bound to the validated
    candidate ZIP, source and analysis fingerprint via the worker manifest.
    """
    filename=slug(cid)
    manifests=[r for r in rows.values() if r["name"]=="candidate-manifest-"+filename]
    if len(manifests)!=1:
        return None
    with verified_outer(manifests[0]) as outer:
        members=[x for x in outer.namelist() if x.endswith("candidate-manifest.json")]
        if len(members)!=1:
            raise ValueError("Ambiguous worker manifest: "+cid)
        manifest=json.loads(outer.read(members[0]))
    if manifest.get("mcp_projection_version") is None:
        return None  # Older producer, proven immutable ZIP fallback.
    if (manifest.get("mcp_projection_version")!=MCP_PROJECTION_VERSION
        or manifest.get("candidate_id")!=cid
        or manifest.get("status")!="completed"
        or manifest.get("zip_sha256")!=record["zip_sha256"]
        or int(manifest.get("zip_artifact_id",0))!=int(record["result_artifact_id"])
        or manifest.get("source_commit_sha")!=record["source_commit_sha"]
        or manifest.get("analysis_fingerprint")!=record["legacy_analysis_fingerprint"]
        or manifest.get("global_analysis_fingerprint")!=record["global_analysis_fingerprint"]):
        raise ValueError("Worker MCP source provenance mismatch: "+cid)
    if manifest.get("mcp_has_structural_extra"):
        return None  # Preserve original auxiliary structural evidence.
    identity=int(manifest.get("mcp_evidence_artifact_id",0))
    evidence=rows.get(identity)
    if (evidence is None or evidence.get("expired")
        or evidence["name"]!="nav-mcp-candidate-evidence-"+filename
        or manifest.get("mcp_evidence_artifact_name")!=evidence["name"]):
        raise ValueError("Missing immutable worker MCP artifact: "+cid)
    destination=root/"candidates"/(filename+".sqlite")
    if destination.exists():
        raise ValueError("Refusing overwrite: "+cid)
    with verified_outer(evidence) as outer:
        members=[x for x in outer.namelist() if x.endswith("/"+filename+".sqlite") or x==filename+".sqlite"]
        if len(members)!=1:
            raise ValueError("Ambiguous MCP SQLite artifact: "+cid)
        with outer.open(members[0]) as source,destination.open("wb") as target:
            shutil.copyfileobj(source,target,1024*1024)
    if (sha(destination)!=manifest.get("mcp_evidence_sha256")
        or destination.stat().st_size!=manifest.get("mcp_evidence_bytes")):
        raise ValueError("Worker MCP evidence checksum mismatch: "+cid)
    with sqlite3.connect(destination) as native:
        if native.execute("PRAGMA user_version").fetchone()!=(2,) or native.execute("PRAGMA quick_check").fetchone()!=("ok",):
            raise ValueError("Unsupported worker MCP evidence: "+cid)
        if native.execute("SELECT COUNT(*) FROM fields WHERE name='traversal_checkpoint'").fetchone()!=(0,):
            raise ValueError("Internal checkpoint leaked into MCP: "+cid)
    kind=manifest.get("mcp_analysis_kind")
    status=manifest.get("mcp_trace_status")
    if not isinstance(kind,str) or not kind or not isinstance(status,str) or not status:
        raise ValueError("Worker MCP trace metadata missing: "+cid)
    with db:
        db.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",(
            cid,record["source_commit_sha"],record["legacy_analysis_fingerprint"],
            record["zip_sha256"],int(record["result_artifact_id"]),
            destination.relative_to(root).as_posix(),sha(destination),
            destination.stat().st_size,kind,status,None,None))
        index_detail(db,cid,destination)
    print("[catalog] REUSED_WORKER_MCP "+cid,flush=True)
    return destination.stat().st_size


def import_one(db,root,cid,record,row):
    if int(row["id"])!=int(record["result_artifact_id"]) or row["name"]!=record["result_artifact_name"]:
        raise ValueError("Artifact identity mismatch: "+cid)
    filename=slug(cid)
    if not filename:
        raise ValueError("Invalid candidate identity")
    with tempfile.TemporaryDirectory() as folder:
        nested=Path(folder)/"candidate.zip"
        with verified_outer(row) as outer:
            members=[name for name in outer.namelist() if name.endswith(".zip") and not name.endswith("/")]
            if len(members)!=1:
                raise ValueError("Ambiguous nested candidate ZIP: "+cid)
            with outer.open(members[0]) as source,nested.open("wb") as target:
                shutil.copyfileobj(source,target,1024*1024)
        if sha(nested)!=record["zip_sha256"] or nested.stat().st_size!=record["zip_size_bytes"]:
            raise ValueError("Candidate ZIP provenance mismatch: "+cid)
        with zipfile.ZipFile(nested) as archive:
            names=archive.namelist()
            native=f"objects/{filename}.sqlite"
            legacy=f"objects/{filename}.json"
            report=f"objects/{filename}.md"
            with archive.open("process_inventory.json") as stream:
                trace=next(ijson.items(stream,"traces."+cid,use_float=True),None)
            if not isinstance(trace,dict) or not trace.get("analysis_kind"):
                raise ValueError("Candidate trace missing: "+cid)
            destination=root/"candidates"/(filename+".sqlite")
            if destination.exists():
                raise ValueError("Refusing to overwrite candidate: "+cid)
            if names.count(native)==1:
                with archive.open(native) as stream,destination.open("wb") as target:
                    shutil.copyfileobj(stream,target,1024*1024)
            elif names.count(legacy)==1:
                # Structural or older JSON detail; convert losslessly to native schema.
                with archive.open(legacy) as stream:
                    detail=json.load(stream)
                if not isinstance(detail,dict):
                    raise ValueError("Invalid JSON candidate detail: "+cid)
                write_detail(destination,detail)
            elif names.count(report)==1:
                write_detail(destination,{"structural_report":archive.read(report).decode("utf-8")})
            else:
                raise ValueError("Missing candidate detail: "+cid)
            extra_path=None
            extra_sha=None
            if native in names and legacy in names:
                # Some structural objects have an additional JSON projection.
                extra=root/"structural"/(filename+".json")
                with archive.open(legacy) as source,extra.open("wb") as target:
                    shutil.copyfileobj(source,target,1024*1024)
                extra_path=extra.relative_to(root).as_posix()
                extra_sha=sha(extra)
            with sqlite3.connect(destination) as existing:
                native_version=existing.execute("PRAGMA user_version").fetchone()[0]
                present={name for (name,) in existing.execute("SELECT name FROM fields")}
            if native_version==1:
                excluded=INTERNAL_ONLY_FIELDS & present
                compression=compress_native_detail(destination,excluded_fields=excluded)
                print("[catalog] MCP_PROJECTION "+cid+" "+json.dumps(compression,sort_keys=True),flush=True)
            elif native_version!=2:
                raise ValueError("Unsupported native projection schema: "+cid)
            with db:
                db.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",(
                    cid,record["source_commit_sha"],record["legacy_analysis_fingerprint"],
                    record["zip_sha256"],int(row["id"]),destination.relative_to(root).as_posix(),
                    sha(destination),destination.stat().st_size,trace["analysis_kind"],trace.get("status","unknown"),
                    extra_path,extra_sha))
                index_detail(db,cid,destination)
    return destination.stat().st_size



def reuse_one(db,root,reuse_root,prior,cid,record):
    """Copy a prior immutable native candidate only on exact source/fingerprint/ZIP identity."""
    version=prior.execute("SELECT value FROM metadata WHERE key='mcp_projection_version'").fetchone()
    if version is None or json.loads(version[0])!=MCP_PROJECTION_VERSION:
        return None
    old=prior.execute(
        """SELECT detail_path,detail_sha256,detail_bytes,source_sha,analysis_fingerprint,
                  zip_sha256,kind,status,extra_path,extra_sha256
           FROM candidates WHERE candidate_id=?""",(cid,)).fetchone()
    if old is None or old[3]!=record["source_commit_sha"] or old[4]!=record["legacy_analysis_fingerprint"] or old[5]!=record["zip_sha256"]:
        return None
    def verified_path(relative,expected,size=None):
        path=Path(relative)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError("Unsafe prior catalog path: "+cid)
        resolved=(reuse_root/path).resolve()
        if not resolved.is_relative_to(reuse_root) or not resolved.is_file():
            raise ValueError("Missing prior candidate: "+cid)
        if (size is not None and resolved.stat().st_size!=size) or sha(resolved)!=expected:
            raise ValueError("Invalid prior candidate SHA-256: "+cid)
        return resolved
    previous=verified_path(old[0],old[1],old[2])
    destination=root/old[0]
    destination.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(previous,destination)
    if old[8] is not None:
        supplement=verified_path(old[8],old[9])
        extra=root/old[8]
        extra.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(supplement,extra)
    with db:
        db.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?,?,?,?,?)",(
            cid,record["source_commit_sha"],record["legacy_analysis_fingerprint"],
            record["zip_sha256"],int(record["result_artifact_id"]),
            old[0],old[1],old[2],old[6],old[7],old[8],old[9]))
        index_detail(db,cid,destination)
    return old[2]


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--run-id",type=int,required=True)
    parser.add_argument("--candidate",default="")
    parser.add_argument("--shard-index",type=int,default=None)
    parser.add_argument("--shard-size",type=int,default=25)
    parser.add_argument("--output-dir",type=Path,required=True)
    parser.add_argument("--reuse-dir",type=Path,default=None,help="Verified prior catalog generation, for exact per-candidate reuse")
    args=parser.parse_args()
    if args.shard_size < 1 or args.shard_size > 50:
        raise ValueError("Invalid shard size")
    if args.candidate and args.shard_index is not None:
        raise ValueError("Candidate and shard selectors are mutually exclusive")
    if args.shard_index is not None and args.shard_index < 0:
        raise ValueError("Invalid shard index")
    run=api(f"actions/runs/{args.run_id}")
    if (run.get("status"),run.get("conclusion"))!=("completed","success") or run.get("repository",{}).get("full_name")!=os.environ["GH_REPOSITORY"]:
        raise ValueError("Untrusted candidate producer")
    if run.get("path") not in (".github/workflows/datascrip-candidate-inventory-testing.yml",
                              ".github/workflows/datascrip-candidate-inventory-hardened.yml"):
        raise ValueError("Unsupported producer workflow")
    rows=artifacts(args.run_id)
    if args.candidate and not any(x["name"]=="consolidated-candidate-manifest" for x in rows.values()):
        entries,manifest_sha=targeted_record(rows,args.candidate)
    else:
        entries,manifest_sha=read_manifest(rows)
    identity={(r["source_commit_sha"],r["legacy_analysis_fingerprint"],r["global_analysis_fingerprint"]) for r in entries.values()}
    if len(identity)!=1 or not entries:
        raise ValueError("Empty or mixed candidate generation")
    selected_ids=sorted(entries)
    if args.shard_index is not None:
        start=args.shard_index*args.shard_size
        if start>=len(selected_ids):
            raise ValueError("Shard index exceeds inventory")
        selected_ids=selected_ids[start:start+args.shard_size]
    elif args.candidate:
        if args.candidate not in entries:
            raise ValueError("Candidate missing from verified manifest")
        selected_ids=[args.candidate]
    chosen={cid:entries[cid] for cid in selected_ids}
    selected_ids_sha256=hashlib.sha256(
        json.dumps(selected_ids,sort_keys=True,separators=(",",":")).encode()
    ).hexdigest()
    root=args.output_dir
    if root.exists():
        raise ValueError("Refusing overwrite of immutable candidate generation")
    (root/"candidates").mkdir(parents=True)
    (root/"structural").mkdir()
    (root/"internal").mkdir()
    try:
        with sqlite3.connect(root/"catalog.sqlite") as db:
            db.executescript(SCHEMA)
            db.execute("PRAGMA foreign_keys=ON")
            size=0
            reused=0
            prior=None
            reuse_root=args.reuse_dir.resolve() if args.reuse_dir else None
            if reuse_root is not None:
                if not (reuse_root/"catalog.sqlite").is_file():
                    raise ValueError("Prior catalog missing")
                prior=sqlite3.connect((reuse_root/"catalog.sqlite").resolve().as_uri()+"?mode=ro",uri=True)
                if prior.execute("PRAGMA quick_check").fetchone()!=("ok",):
                    raise ValueError("Prior catalog integrity failure")
                schema=prior.execute("SELECT value FROM metadata WHERE key='schema_version'").fetchone()
                if schema is None or json.loads(schema[0])!=1:
                    raise ValueError("Prior catalog schema mismatch")
            try:
                for i,(cid,record) in enumerate(sorted(chosen.items()),1):
                    consumed=reuse_one(db,root,reuse_root,prior,cid,record) if prior is not None else None
                    if consumed is not None:
                        reused+=1
                    else:
                        row=rows.get(int(record["result_artifact_id"]))
                        if row is None:
                            row=api(f"actions/artifacts/{int(record['result_artifact_id'])}")
                        if row.get("expired"):
                            raise ValueError("Expired candidate: "+cid)
                        consumed=import_worker_projection(db,root,cid,record,rows)
                        if consumed is None:
                            consumed=import_one(db,root,cid,record,row)
                    size+=consumed
                    print(f"[catalog] {i}/{len(chosen)} {cid} native_bytes_total={size} reused={reused}",flush=True)
            finally:
                if prior is not None:
                    prior.close()
            meta={"schema_version":1,"mcp_projection_version":MCP_PROJECTION_VERSION,
                  "shard_index":args.shard_index,"shard_size":args.shard_size if args.shard_index is not None else None,
                  "selected_ids_sha256":selected_ids_sha256,
                  "internal_only_fields":sorted(INTERNAL_ONLY_FIELDS),
                  "producer_run_id":args.run_id,"producer_sha":run["head_sha"],
                  "manifest_sha256":manifest_sha,"candidate_count":len(chosen),
                  "inventory_count":len(entries),"scope":"shard" if args.shard_index is not None else "targeted" if args.candidate else "full",
                  "source_sha":next(iter(identity))[0]}
            db.executemany("INSERT INTO metadata VALUES(?,?)",((k,json.dumps(v)) for k,v in meta.items()))
            db.commit()
            if db.execute("PRAGMA integrity_check").fetchone()!=("ok",) or db.execute("PRAGMA foreign_key_check").fetchone():
                raise ValueError("Catalog integrity failure")
            db.execute("INSERT INTO symbols_fts(symbols_fts) VALUES('integrity-check')")
            db.commit()
        internal_manifest={
            "schema_version":1,
            "purpose":"internal worker resume/debug only; never mount this artifact in MCP runtime",
            "producer_run_id":args.run_id,
            "manifest_sha256":manifest_sha,
            "records":[{
                "candidate_id":cid,
                "source_commit_sha":rec["source_commit_sha"],
                "analysis_fingerprint":rec["legacy_analysis_fingerprint"],
                "candidate_zip_sha256":rec["zip_sha256"],
                "worker_artifact_id":int(rec["result_artifact_id"]),
                "internal_sections":sorted(INTERNAL_ONLY_FIELDS)
            } for cid,rec in sorted(chosen.items())]
        }
        (root/"internal"/"artifact-references.json").write_text(
            json.dumps(internal_manifest,sort_keys=True,separators=(",",":"))+"\n")
        receipt={**meta,"catalog_sha256":sha(root/"catalog.sqlite"),
                 "catalog_bytes":(root/"catalog.sqlite").stat().st_size,
                 "candidate_bytes":size,"indexed_candidates":len(chosen),"reused_candidates":reused}
        (root/"receipt.json").write_text(json.dumps(receipt,sort_keys=True,separators=(",",":"))+"\n")
        print("[catalog] VERIFIED "+json.dumps(receipt,sort_keys=True),flush=True)
    except Exception:
        # Keep committed per-candidate outputs for root-cause analysis; do not publish.
        raise


if __name__=="__main__":
    main()
