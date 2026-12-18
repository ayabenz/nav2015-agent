#!/usr/bin/env python3
"""Isolated, read-only SQLite pilot for one immutable NAV candidate.

This is a PROCEDURE-LEVEL normalized store, not a canonical artifact replacement.
The original ZIP remains authoritative. No tracing, migration, or publication occurs.
"""
from __future__ import annotations
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import resource
import sqlite3
import sys
import time
import zipfile
import zlib

import ijson

def rss_mib():
    n=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return n / (1024*1024 if sys.platform=="darwin" else 1024)

def encode(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")

def blob_insert(conn, value):
    data=encode(value)
    digest=hashlib.sha256(data).hexdigest()
    conn.execute("INSERT OR IGNORE INTO blobs(digest,original_bytes,compressed) VALUES (?,?,?)",
                 (digest,len(data),zlib.compress(data,3)))
    return digest

def blob_read(conn,digest):
    row=conn.execute("SELECT compressed FROM blobs WHERE digest=?",(digest,)).fetchone()
    if row is None:
        raise ValueError("Missing content-addressed payload "+str(digest))
    data=zlib.decompress(row[0])
    if hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError("Blob digest mismatch "+digest)
    return json.loads(data)

def schema(conn):
    conn.executescript("""
      PRAGMA foreign_keys=ON;
      PRAGMA journal_mode=OFF;
      PRAGMA synchronous=OFF;
      CREATE TABLE blobs (
        digest TEXT PRIMARY KEY,
        original_bytes INTEGER NOT NULL,
        compressed BLOB NOT NULL
      ) WITHOUT ROWID;
      CREATE TABLE procedures (
        ordinal INTEGER PRIMARY KEY,
        node TEXT,
        source_hash TEXT NOT NULL REFERENCES blobs(digest),
        condition_hash TEXT REFERENCES blobs(digest),
        base_hash TEXT NOT NULL REFERENCES blobs(digest),
        semantic_hash TEXT NOT NULL
      );
      CREATE INDEX procedure_by_node ON procedures(node);
      CREATE TABLE condition_cache (
        node TEXT PRIMARY KEY,
        cache_key TEXT,
        condition_hash TEXT NOT NULL REFERENCES blobs(digest)
      ) WITHOUT ROWID;
      CREATE TABLE local_cache (
        cache_key TEXT PRIMARY KEY,
        value_hash TEXT NOT NULL REFERENCES blobs(digest)
      ) WITHOUT ROWID;
      CREATE TABLE identity(key TEXT PRIMARY KEY,value TEXT NOT NULL) WITHOUT ROWID;
    """)

def load_candidate(archive,member,db_path):
    started=time.perf_counter()
    conn=sqlite3.connect(db_path)
    schema(conn)
    count=0
    total_source_bytes=0
    total_condition_bytes=0
    raw_procedure_bytes=0
    try:
        with archive.open(member) as stream:
            for proc in ijson.items(stream,"procedures.item",use_float=True):
                if not isinstance(proc,dict):
                    raise ValueError("Expected procedure object")
                original_hash=hashlib.sha256(encode(proc)).hexdigest()
                source=proc.pop("source",None)
                condition=proc.pop("condition_analysis",None)
                # Distinct source and condition content are stored only once.
                source_hash=blob_insert(conn,source)
                condition_hash=blob_insert(conn,condition) if condition is not None else None
                base_hash=blob_insert(conn,proc)
                conn.execute("INSERT INTO procedures VALUES (?,?,?,?,?,?)",
                             (count,str(proc.get("node") or ""),source_hash,condition_hash,base_hash,original_hash))
                total_source_bytes+=len(encode(source))
                total_condition_bytes+=len(encode(condition)) if condition is not None else 0
                raw_procedure_bytes+=len(encode(proc))
                count+=1
                if count%100==0:
                    conn.commit()
                    print(f"[sqlite] procedures={count} rss_mib={rss_mib():.1f}",flush=True)
        conn.commit()
        # One additional streaming pass for checkpoint caches; never duplicate
        # condition results stored in procedures when hashes match.
        with archive.open(member) as stream:
            for node,descriptor in ijson.kvitems(stream,"traversal_checkpoint.condition_cache",use_float=True):
                if not isinstance(descriptor,dict) or "result" not in descriptor:
                    raise ValueError("Invalid condition cache descriptor")
                digest=blob_insert(conn,descriptor["result"])
                conn.execute("INSERT INTO condition_cache VALUES (?,?,?)",
                             (node,str(descriptor.get("key") or ""),digest))
        conn.commit()
        with archive.open(member) as stream:
            for key,value in ijson.kvitems(stream,"traversal_checkpoint.local_analysis_cache",use_float=True):
                digest=blob_insert(conn,value)
                conn.execute("INSERT INTO local_cache VALUES (?,?)",(key,digest))
        conn.commit()
        conn.execute("INSERT INTO identity VALUES (?,?)",("scope","procedure_normalization_pilot_not_canonical"))
        conn.execute("INSERT INTO identity VALUES (?,?)",("candidate","Codeunit 80"))
        conn.commit()
        ingest_seconds=time.perf_counter()-started
        validation_started=time.perf_counter()
        # Compare every original procedure to the reconstructed SQLite record.
        verify_count=0
        with archive.open(member) as stream:
            for original in ijson.items(stream,"procedures.item",use_float=True):
                record=conn.execute("SELECT base_hash,source_hash,condition_hash,semantic_hash FROM procedures WHERE ordinal=?",(verify_count,)).fetchone()
                if record is None:
                    raise ValueError("Missing procedure "+str(verify_count))
                base=blob_read(conn,record[0])
                base["source"]=blob_read(conn,record[1])
                if record[2] is not None:
                    base["condition_analysis"]=blob_read(conn,record[2])
                if base!=original or hashlib.sha256(encode(base)).hexdigest()!=record[3]:
                    raise ValueError("Procedure semantic mismatch at "+str(verify_count))
                verify_count+=1
        if verify_count!=count:
            raise ValueError("Procedure coverage mismatch")
        # Verify all cache entries independently against original source.
        for prefix,table in [("traversal_checkpoint.condition_cache","condition_cache"),
                             ("traversal_checkpoint.local_analysis_cache","local_cache")]:
            observed=0
            with archive.open(member) as stream:
                for key,value in ijson.kvitems(stream,prefix,use_float=True):
                    if table=="condition_cache":
                        row=conn.execute("SELECT cache_key,condition_hash FROM condition_cache WHERE node=?",(key,)).fetchone()
                        if row is None or row[0]!=str(value.get("key") or "") or blob_read(conn,row[1])!=value["result"]:
                            raise ValueError("Condition cache parity mismatch: "+key)
                    else:
                        row=conn.execute("SELECT value_hash FROM local_cache WHERE cache_key=?",(key,)).fetchone()
                        if row is None or blob_read(conn,row[0])!=value:
                            raise ValueError("Local cache parity mismatch: "+key)
                    observed+=1
            stored=conn.execute("SELECT COUNT(*) FROM "+table).fetchone()[0]
            if observed!=stored:
                raise ValueError(table+" entry count mismatch")
        verification_seconds=time.perf_counter()-validation_started
        read_started=time.perf_counter()
        rows=conn.execute("SELECT ordinal,base_hash,source_hash,condition_hash FROM procedures ORDER BY ordinal LIMIT 100").fetchall()
        for _,a,b,c in rows:
            blob_read(conn,a);blob_read(conn,b)
            if c:blob_read(conn,c)
        sample_read_seconds=time.perf_counter()-read_started
        query_started=time.perf_counter()
        metrics={
            "procedure_count":conn.execute("SELECT COUNT(*) FROM procedures").fetchone()[0],
            "condition_cache_entries":conn.execute("SELECT COUNT(*) FROM condition_cache").fetchone()[0],
            "local_cache_entries":conn.execute("SELECT COUNT(*) FROM local_cache").fetchone()[0],
            "distinct_blobs":conn.execute("SELECT COUNT(*) FROM blobs").fetchone()[0],
            "blob_uncompressed_bytes":conn.execute("SELECT COALESCE(SUM(original_bytes),0) FROM blobs").fetchone()[0],
            "raw_procedure_base_bytes":raw_procedure_bytes,
            "repeated_source_bytes":total_source_bytes,
            "repeated_condition_bytes":total_condition_bytes,
        }
        metrics_query_seconds=time.perf_counter()-query_started
        conn.close()
        return metrics | {
            "ingest_seconds":round(ingest_seconds,3),
            "verification_seconds":round(verification_seconds,3),
            "sample_100_procedure_read_seconds":round(sample_read_seconds,3),
            "metrics_query_seconds":round(metrics_query_seconds,6),
            "peak_rss_mib":round(rss_mib(),1),
        }
    finally:
        conn.close()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--candidate-zip",type=Path,required=True)
    ap.add_argument("--output-dir",type=Path,required=True)
    ap.add_argument("--expected-zip-sha256",required=True)
    args=ap.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    zip_path=args.candidate_zip
    h=hashlib.sha256()
    with zip_path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(4*1024*1024),b""):
            h.update(chunk)
    actual=h.hexdigest()
    if actual!=args.expected_zip_sha256:
        raise ValueError(f"Source ZIP SHA256 mismatch {actual} != {args.expected_zip_sha256}")
    with zipfile.ZipFile(zip_path) as archive:
        member="objects/Codeunit_80.json"
        info=archive.getinfo(member)
        db=args.output_dir/"codeunit80-pilot.sqlite"
        if db.exists():
            raise ValueError("Refusing to overwrite existing pilot DB")
        values=load_candidate(archive,member,db)
    values |= {
        "scope":"procedure_and_checkpoint_cache_exact_pilot_not_full_canonical",
        "candidate":"Codeunit 80",
        "source_zip_sha256":actual,
        "source_zip_bytes":zip_path.stat().st_size,
        "source_detail_json_bytes":info.file_size,
        "sqlite_bytes":db.stat().st_size,
        "byte_ratio_sqlite_vs_json":round(db.stat().st_size/info.file_size,4),
        "byte_ratio_sqlite_vs_candidate_zip":round(db.stat().st_size/zip_path.stat().st_size,4),
        "procedure_and_cache_semantic_parity":True,
        "full_canonical_equivalence":False,
    }
    (args.output_dir/"sqlite-pilot-report.json").write_text(json.dumps(values,indent=2,sort_keys=True)+"\n")
    print("[sqlite pilot] VERIFIED procedure/cache semantic parity",json.dumps(values,sort_keys=True),flush=True)

if __name__=="__main__":
    main()
