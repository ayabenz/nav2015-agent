"""Read-only opt-in knowledge retrieval; never executes user-provided SQL."""
import json
import os
import re
import sqlite3
from pathlib import Path

def search_knowledge(query, *, candidate_id=None, section=None, limit=20):
    configured=os.environ.get("NAV_KNOWLEDGE_DB")
    if not configured:
        return {"status":"unavailable","reason":"NAV_KNOWLEDGE_DB not configured","results":[]}
    path=Path(configured).resolve()
    if not path.is_file():
        return {"status":"unavailable","reason":"Knowledge index missing","results":[]}
    terms=re.findall(r"\w+",str(query)[:512])[:16]
    if not terms:
        return {"status":"invalid_query","results":[]}
    match=" AND ".join('"'+term+'"' for term in terms)
    limit=max(1,min(50,int(limit)))
    sql="""SELECT r.candidate_id,r.section,r.procedure,r.object_node,r.digest,
    substr(e.payload,1,16000),length(e.payload),c.source_sha,c.analysis_fingerprint,c.zip_sha256
    FROM search_fts JOIN records r ON r.id=search_fts.rowid
    JOIN evidence e ON e.digest=r.digest JOIN candidates c ON c.candidate_id=r.candidate_id
    WHERE search_fts MATCH ?"""
    args=[match]
    if candidate_id is not None:
        sql+=" AND r.candidate_id=?";args.append(candidate_id)
    if section is not None:
        sql+=" AND r.section=?";args.append(section)
    sql+=" ORDER BY bm25(search_fts),r.id LIMIT ?";args.append(limit)
    with sqlite3.connect(path.as_uri()+"?mode=ro",uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        meta=dict(db.execute("SELECT key,value FROM metadata"))
        rows=db.execute(sql,args).fetchall()
    results=[]
    budget=60000
    for cid,sect,proc,obj,digest,payload,size,source,analysis,zip_sha in rows:
        text=payload[:budget]
        results.append({"candidate_id":cid,"section":sect,"procedure":proc,"object_node":obj,
            "evidence_sha256":digest,"source_sha":source,"analysis_fingerprint":analysis,
            "candidate_zip_sha256":zip_sha,"payload":text,"payload_truncated":len(text)<size})
        budget-=len(text)
        if budget<=0:break
    return {"status":"ok","scope":json.loads(meta.get("scope","null")),"producer_run_id":json.loads(meta.get("producer_run_id","null")),"runtime_verified":False,"results":results}
