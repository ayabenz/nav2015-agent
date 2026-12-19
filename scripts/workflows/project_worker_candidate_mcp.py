#!/usr/bin/env python3
"""Create lossless MCP v2 candidate detail from a Hardened worker output.

Keeps the original candidate ZIP/SQLite intact. Output is staged separately.
"""
import argparse
import hashlib
import json
import re
import shutil
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from native_candidate_sqlite import write_detail, compress_native_detail

EXCLUDED = frozenset({"traversal_checkpoint"})

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def project(source, candidate, destination):
    slugged = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate).strip("._-")
    if not slugged:
        raise ValueError("Invalid candidate identity")
    objects = source / "objects"
    native = objects / (slugged + ".sqlite")
    legacy = objects / (slugged + ".json")
    report = objects / (slugged + ".md")
    if destination.exists():
        raise ValueError("Refusing to overwrite MCP evidence")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if native.is_file():
        shutil.copyfile(native, destination)
    elif legacy.is_file():
        with legacy.open(encoding="utf-8") as f:
            detail = json.load(f)
        if not isinstance(detail, dict):
            raise ValueError("Invalid candidate detail")
        write_detail(destination, detail)
    elif report.is_file():
        write_detail(destination, {"structural_report":report.read_text(encoding="utf-8")})
    else:
        raise ValueError("Candidate detail unavailable: " + candidate)
    with sqlite3.connect(destination) as db:
        version = db.execute("PRAGMA user_version").fetchone()[0]
        if db.execute("PRAGMA quick_check").fetchone() != ("ok",):
            raise ValueError("Invalid native candidate SQLite")
        fields = {name for (name,) in db.execute("SELECT name FROM fields")}
    if version == 1:
        compression = compress_native_detail(destination, excluded_fields=EXCLUDED & fields)
    elif version == 2 and not (EXCLUDED & fields):
        compression = {"already_compressed":True}
    else:
        raise ValueError("Unsupported or unsafe MCP source schema")
    with sqlite3.connect(destination) as db:
        if db.execute("PRAGMA user_version").fetchone() != (2,) or db.execute("PRAGMA quick_check").fetchone() != ("ok",):
            raise ValueError("MCP projection integrity failure")
        if EXCLUDED & {name for (name,) in db.execute("SELECT name FROM fields")}:
            raise ValueError("Internal checkpoint leaked into MCP evidence")
    receipt = {"candidate_id":candidate,"projection_version":2,"detail_sha256":digest(destination),"detail_bytes":destination.stat().st_size,"excluded_fields":sorted(EXCLUDED),"compression":compression}
    path = destination.with_suffix(".receipt.json")
    path.write_text(json.dumps(receipt,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8")
    return receipt

if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--source-dir",type=Path,required=True)
    p.add_argument("--candidate",required=True)
    p.add_argument("--destination",type=Path,required=True)
    args=p.parse_args()
    print("WORKER_NATIVE_MCP_PASS",json.dumps(project(args.source_dir,args.candidate,args.destination),sort_keys=True),flush=True)
