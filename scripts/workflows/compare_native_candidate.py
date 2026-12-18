"""Compare authenticated JSON and native SQLite candidate artifacts without retracing."""
import argparse
import hashlib
import json
import shutil
import sqlite3
import tempfile
import zipfile
from pathlib import Path

import ijson
from build_knowledge_index import api, artifacts, targeted_record, verified_outer
from native_candidate_sqlite import field_value

def fetch(run_id,cid,directory):
    run=api(f"actions/runs/{run_id}")
    if (run["status"],run["conclusion"])!=("completed","success") or run["path"]!=".github/workflows/datascrip-candidate-inventory-testing.yml":
        raise ValueError("Invalid producer run")
    rows=artifacts(run_id)
    entries,_=targeted_record(rows,cid)
    record=entries[cid]
    row=rows[record["result_artifact_id"]]
    if row["name"]!=record["result_artifact_name"]:
        raise ValueError("Artifact name mismatch")
    path=directory/f"{run_id}.zip"
    with verified_outer(row) as outer:
        names=[n for n in outer.namelist() if n.endswith(".zip")]
        if len(names)!=1:
            raise ValueError("Invalid nested ZIP")
        with outer.open(names[0]) as source,path.open("wb") as dest:
            shutil.copyfileobj(source,dest,1024*1024)
    with path.open("rb") as f:
        if hashlib.file_digest(f,"sha256").hexdigest()!=record["zip_sha256"] or path.stat().st_size!=record["zip_size_bytes"]:
            raise ValueError("ZIP mismatch")
    return path,record

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--baseline",type=int,required=True)
    p.add_argument("--native",type=int,required=True)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    cid="Codeunit 80"
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        b,bm=fetch(a.baseline,cid,root)
        n,nm=fetch(a.native,cid,root)
        keys=("source_commit_sha","analysis_fingerprint","global_analysis_fingerprint","semantic_fingerprint","run_policy")
        identity={k:bm.get(k)==nm.get(k) for k in keys}
        print("PROVENANCE",identity,flush=True)
        with zipfile.ZipFile(b) as bz,zipfile.ZipFile(n) as nz:
            member="objects/Codeunit_80"
            dbpath=root/"native.sqlite"
            with nz.open(member+".sqlite") as source,dbpath.open("wb") as dest:
                shutil.copyfileobj(source,dest,1024*1024)
            with sqlite3.connect(dbpath.resolve().as_uri()+"?mode=ro",uri=True) as db:
                if db.execute("PRAGMA quick_check").fetchone()!=("ok",):
                    raise ValueError("Native SQLite integrity failure")
                expected={name for name, in db.execute("SELECT name FROM fields")}
                matches={}
                with bz.open(member+".json") as f:
                    for name,value in ijson.kvitems(f,"",use_float=True):
                        matches[name]=name in expected and value==field_value(db,name)
                        print("FIELD",name,"MATCH" if matches[name] else "MISMATCH",flush=True)
                        del value
                missing=sorted(expected-set(matches))
            checkpoint="checkpoints/Codeunit_80.json"
            checkpoint_fields={}
            if "checkpoints/Codeunit_80.sqlite" in nz.namelist():
                cp=root/"checkpoint.sqlite"
                with nz.open("checkpoints/Codeunit_80.sqlite") as source,cp.open("wb") as dest:
                    shutil.copyfileobj(source,dest,1024*1024)
                with sqlite3.connect(cp.resolve().as_uri()+"?mode=ro",uri=True) as db:
                    if db.execute("PRAGMA quick_check").fetchone()!=("ok",):
                        raise ValueError("Native checkpoint integrity failure")
                    expected={name for name, in db.execute("SELECT name FROM fields")}
                    with bz.open(checkpoint) as bf:
                        for name,value in ijson.kvitems(bf,"",use_float=True):
                            checkpoint_fields[name]=name in expected and value==field_value(db,name)
                            print("CHECKPOINT FIELD",name,checkpoint_fields[name],flush=True)
                    if expected!=set(checkpoint_fields):
                        raise ValueError("Native checkpoint field coverage mismatch")
                checkpoint_byte_exact=False
            else:
                with bz.open(checkpoint) as bf,nz.open(checkpoint) as nf:
                    checkpoint_byte_exact=hashlib.file_digest(bf,"sha256").hexdigest()==hashlib.file_digest(nf,"sha256").hexdigest()
                with bz.open(checkpoint) as bf,nz.open(checkpoint) as nf:
                    from itertools import zip_longest
                    for left,right in zip_longest(ijson.kvitems(bf,"",use_float=True),ijson.kvitems(nf,"",use_float=True)):
                        if left is None or right is None or left[0]!=right[0]:
                            raise ValueError("Checkpoint field order or coverage mismatch")
                        checkpoint_fields[left[0]]=left[1]==right[1]
                        print("CHECKPOINT FIELD",left[0],checkpoint_fields[left[0]],flush=True)
            checkpoint_value_exact=bool(checkpoint_fields) and all(checkpoint_fields.values())
        report={"checkpoint_fields":checkpoint_fields,"checkpoint_value_exact":checkpoint_value_exact,"baseline_run":a.baseline,"native_run":a.native,"identity":identity,"fields":matches,"extra_native_fields":missing,"checkpoint_byte_exact":checkpoint_byte_exact,
                "exact":all(identity.values()) and all(matches.values()) and not missing and checkpoint_value_exact}
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(json.dumps(report,indent=2)+"\n")
        print("PARITY",json.dumps(report),flush=True)
        if not report["exact"]:
            raise SystemExit("Candidate parity not established")

if __name__=="__main__":
    main()
