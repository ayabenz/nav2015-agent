"""Read-only opt-in knowledge retrieval; never executes user-provided SQL."""
import json
import os
import re
import sqlite3
from pathlib import Path

def search_knowledge(query, *, candidate_id=None, section=None, limit=20):
    # Prefer complete, immutable per-candidate evidence when the native catalog is installed.
    # The monolithic Knowledge SQLite remains available for historical compatibility.
    if os.environ.get("NAV_CANDIDATE_CATALOG_DIR"):
        from .native_candidate_catalog import search as native_search
        return native_search(query, candidate_id=candidate_id, section=section, limit=limit)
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


def list_knowledge_sections(candidate_id: str, limit: int = 100) -> dict:
    """Enumerate indexed evidence sections so MCP can inspect beyond FTS matches."""
    if not isinstance(candidate_id, str) or not candidate_id.strip():
        return {"status": "invalid_candidate_id", "sections": []}
    configured = os.environ.get("NAV_KNOWLEDGE_DB")
    if not configured or not Path(configured).is_file():
        return {"status": "unavailable", "sections": []}
    limit = max(1, min(200, int(limit)))
    path = Path(configured).resolve()
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        row = db.execute("SELECT source_sha,analysis_fingerprint,zip_sha256 FROM candidates WHERE candidate_id=?", (candidate_id,)).fetchone()
        if row is None:
            return {"status": "not_found", "sections": []}
        sections = db.execute(
            "SELECT section,COUNT(*) FROM records WHERE candidate_id=? GROUP BY section ORDER BY section LIMIT ?",
            (candidate_id, limit + 1),
        ).fetchall()
    return {"status": "ok", "candidate_id": candidate_id, "source_sha": row[0],
            "analysis_fingerprint": row[1], "candidate_zip_sha256": row[2],
            "sections": [{"section": section, "records": count} for section, count in sections[:limit]],
            "has_more_sections": len(sections) > limit, "runtime_verified": False}


def get_knowledge_evidence(candidate_id: str, evidence_sha256: str, offset: int = 0, max_chars: int = 16000) -> dict:
    """Fetch any indexed evidence by digest, with explicit lossless pagination and provenance."""
    import hashlib
    if not isinstance(candidate_id, str) or not candidate_id.strip() or not isinstance(evidence_sha256, str) or not re.fullmatch(r"[a-f0-9]{64}", evidence_sha256):
        return {"status": "invalid_identity"}
    if type(offset) is not int or offset < 0 or type(max_chars) is not int or not 1 <= max_chars <= 32000:
        return {"status": "invalid_page"}
    configured = os.environ.get("NAV_KNOWLEDGE_DB")
    if not configured or not Path(configured).is_file():
        return {"status": "unavailable"}
    path = Path(configured).resolve()
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        row = db.execute(
            """SELECT e.payload,r.section,r.ordinal,r.procedure,r.object_node,
                      c.source_sha,c.analysis_fingerprint,c.zip_sha256
               FROM records r JOIN evidence e ON e.digest=r.digest
               JOIN candidates c ON c.candidate_id=r.candidate_id
               WHERE r.candidate_id=? AND r.digest=?
               ORDER BY r.id LIMIT 1""",
            (candidate_id, evidence_sha256),
        ).fetchone()
    if row is None:
        return {"status": "not_found", "candidate_id": candidate_id, "evidence_sha256": evidence_sha256}
    payload, section, ordinal, procedure, object_node, source_sha, analysis_fp, zip_sha = row
    if hashlib.sha256(payload.encode("utf-8")).hexdigest() != evidence_sha256:
        return {"status": "integrity_error", "candidate_id": candidate_id, "evidence_sha256": evidence_sha256}
    end = min(len(payload), offset + max_chars)
    if offset > len(payload):
        return {"status": "invalid_page"}
    return {"status": "ok", "candidate_id": candidate_id, "section": section, "ordinal": ordinal,
            "procedure": procedure, "object_node": object_node, "evidence_sha256": evidence_sha256,
            "source_sha": source_sha, "analysis_fingerprint": analysis_fp,
            "candidate_zip_sha256": zip_sha, "payload_chunk": payload[offset:end],
            "offset": offset, "next_offset": end if end < len(payload) else None,
            "total_chars": len(payload), "complete": end == len(payload),
            "runtime_verified": False}


def list_knowledge_records(candidate_id: str, section: str, offset: int = 0, limit: int = 50) -> dict:
    """Enumerate every indexed record, including non-FTS cache/analysis fields."""
    if not isinstance(candidate_id, str) or not candidate_id.strip() or not isinstance(section, str) or not section.strip():
        return {"status": "invalid_identity", "records": []}
    if type(offset) is not int or offset < 0 or type(limit) is not int or not 1 <= limit <= 100:
        return {"status": "invalid_page", "records": []}
    configured = os.environ.get("NAV_KNOWLEDGE_DB")
    if not configured or not Path(configured).is_file():
        return {"status": "unavailable", "records": []}
    path = Path(configured).resolve()
    with sqlite3.connect(path.as_uri() + "?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        provenance = db.execute("SELECT source_sha,analysis_fingerprint,zip_sha256 FROM candidates WHERE candidate_id=?", (candidate_id,)).fetchone()
        if provenance is None:
            return {"status": "not_found", "records": []}
        rows = db.execute(
            """SELECT ordinal,procedure,object_node,digest FROM records
               WHERE candidate_id=? AND section=? ORDER BY ordinal LIMIT ? OFFSET ?""",
            (candidate_id, section, limit + 1, offset),
        ).fetchall()
    more = len(rows) > limit
    return {"status": "ok", "candidate_id": candidate_id, "section": section,
            "source_sha": provenance[0], "analysis_fingerprint": provenance[1],
            "candidate_zip_sha256": provenance[2],
            "records": [{"ordinal": i, "procedure": procedure, "object_node": node,
                         "evidence_sha256": sha} for i, procedure, node, sha in rows[:limit]],
            "next_offset": offset + limit if more else None, "runtime_verified": False}
