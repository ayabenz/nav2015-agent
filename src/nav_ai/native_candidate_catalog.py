"""Read-only MCP retrieval backed by the global catalog and original native candidate SQLite.

Evidence never has to be materialized in a global 14 GB database.
"""
from __future__ import annotations

import functools
import hashlib
import json
import os
import re
import sqlite3
import zipfile
from pathlib import Path
from contextlib import contextmanager

from .native_candidate_archive import catalog_root, candidate_file, catalog_provenance

MAX_RESULTS=50


def storage_diagnostics() -> dict:
    """Read-only, bounded status of known native catalog storage locations.

    Does not activate an unverified catalog or traverse arbitrary paths.
    Exposes existence/aggregate counts, not private directory contents.
    """
    configured = os.environ.get("NAV_CANDIDATE_CATALOG_DIR")
    mount = os.environ.get("RAILWAY_VOLUME_MOUNT_PATH")
    candidates = []
    if configured:
        candidates.append(("configured", Path(configured)))
    if mount:
        volume_root = Path(mount)
        candidates.extend([
            ("volume_root", volume_root),
            ("volume_native", volume_root / "native-candidates"),
            ("volume_knowledge_native", volume_root / "knowledge" / "native-candidates"),
        ])
    candidates.extend([
        ("image_native", Path("/app/native-candidates")),
        ("image_knowledge_native", Path("/app/knowledge/native-candidates")),
    ])
    seen = set()
    inspected = []
    for label, path in candidates:
        normalized = str(path)
        if normalized in seen:
            continue
        seen.add(normalized)
        root_exists = path.is_dir()
        catalog = path / "catalog.sqlite"
        receipt = path / "receipt.json"
        entry = {
            "location": label,
            "directory_exists": root_exists,
            "catalog_exists": catalog.is_file(),
            "receipt_exists": receipt.is_file(),
            "candidate_dir_exists": (path / "candidates").is_dir(),
        }
        if catalog.is_file():
            entry["catalog_bytes"] = catalog.stat().st_size
            try:
                with _open(catalog) as db:
                    table_names = {
                        row[0] for row in db.execute(
                            "SELECT name FROM sqlite_master WHERE type='table'"
                        )
                    }
                    required = {"candidates", "symbols", "fields", "symbols_fts"}
                    entry["schema_valid"] = required.issubset(table_names)
                    if entry["schema_valid"]:
                        entry["candidate_count"] = db.execute(
                            "SELECT count(*) FROM candidates"
                        ).fetchone()[0]
            except (sqlite3.DatabaseError, OSError) as exc:
                entry["catalog_error"] = type(exc).__name__
        if receipt.is_file():
            try:
                payload = json.loads(receipt.read_text(encoding="utf-8"))
                entry["receipt_candidate_count"] = payload.get("candidate_count")
                entry["receipt_producer_run_id"] = payload.get("producer_run_id")
                entry["receipt_projection_version"] = payload.get("mcp_projection_version")
            except (OSError, ValueError):
                entry["receipt_invalid"] = True
        inspected.append(entry)
    volume_inventory = None
    if mount and Path(mount).is_dir():
        # Inspect the mounted volume only. Bound depth and inode count, never
        # follow symlinks or disclose arbitrary file contents.
        pending = [(Path(mount), 0)]
        seen_entries = 0
        checked_dirs = 0
        sqlite_files = 0
        archive_files = 0
        archive_descriptions = []
        discovered_catalogs = []
        while pending and seen_entries < 2000 and checked_dirs < 120:
            directory, depth = pending.pop(0)
            checked_dirs += 1
            try:
                entries = sorted(directory.iterdir(), key=lambda p: p.name)
            except OSError:
                continue
            for entry in entries:
                seen_entries += 1
                if seen_entries > 2000 or entry.is_symlink():
                    break
                if entry.is_file():
                    suffix = entry.suffix.casefold()
                    sqlite_files += suffix in {".sqlite", ".db"}
                    archive_files += suffix in {".zip", ".gz", ".tar"}
                    if suffix == ".zip" and len(archive_descriptions) < 4:
                        detail = {
                            "relative_path": entry.relative_to(Path(mount)).as_posix(),
                            "bytes": entry.stat().st_size,
                        }
                        try:
                            with zipfile.ZipFile(entry) as zf:
                                names = zf.namelist()
                                detail["members"] = len(names)
                                detail["catalog_members"] = [
                                    name for name in names
                                    if name.endswith("/catalog.sqlite")
                                    or name == "catalog.sqlite"
                                ][:4]
                                detail["native_candidate_member_count"] = sum(
                                    name.endswith(".sqlite") and "candidates/" in name
                                    for name in names
                                )
                                detail["native_candidate_uncompressed_bytes"] = sum(
                                    info.file_size for info in zf.infolist()
                                    if info.filename.endswith(".sqlite") and "candidates/" in info.filename
                                )
                                detail["catalog_uncompressed_bytes"] = sum(
                                    info.file_size for info in zf.infolist()
                                    if info.filename in detail["catalog_members"]
                                )
                                receipts = [
                                    name for name in names
                                    if name.endswith("/native-candidates/receipt.json")
                                ]
                                detail["native_receipt_count"] = len(receipts)
                                if len(receipts) == 1:
                                    receipt_info = zf.getinfo(receipts[0])
                                    if receipt_info.file_size < 100000:
                                        info = json.loads(zf.read(receipts[0]))
                                        detail["native_receipt"] = {
                                            key: info.get(key) for key in
                                            ("producer_run_id", "candidate_count",
                                             "indexed_candidates", "mcp_projection_version",
                                             "catalog_sha256", "source_sha",
                                             "analysis_fingerprint")
                                        }
                        except (OSError, zipfile.BadZipFile):
                            detail["zip_readable"] = False
                        archive_descriptions.append(detail)
                    if entry.name == "catalog.sqlite":
                        discovered_catalogs.append(
                            entry.parent.relative_to(Path(mount)).as_posix()
                        )
                elif entry.is_dir() and depth < 3:
                    pending.append((entry, depth + 1))
        volume_inventory = {
            "checked_directories": checked_dirs,
            "seen_entries": min(seen_entries, 2000),
            "sqlite_files": sqlite_files,
            "archive_files": archive_files,
            "archives": archive_descriptions,
            "catalog_directories": discovered_catalogs[:10],
            "scan_truncated": bool(pending or seen_entries >= 2000),
        }
    return {
        "configured": bool(configured),
        "volume_mounted": bool(mount and Path(mount).is_dir()),
        "locations": inspected,
        "volume_inventory": volume_inventory,
        "read_only": True,
    }


def _root():
    configured = os.environ.get("NAV_CANDIDATE_CATALOG_DIR")
    if configured:
        directory = Path(configured).resolve()
        return directory if (directory / "catalog.sqlite").is_file() else None
    # A sealed archive is a separate, read-only storage mode. The source
    # manifest and SQLite are verified before the temporary index is exposed.
    return catalog_root()


def _open(path):
    db=sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True)
    db.execute("PRAGMA query_only=ON")
    return db


@functools.lru_cache(maxsize=32)
def _verified_sha(path,size,mtime_ns):
    with open(path,"rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


@contextmanager
def _candidate(db, root, candidate_id):
    row = db.execute(
        """SELECT detail_path,detail_sha256,detail_bytes,source_sha,
                  analysis_fingerprint,zip_sha256,kind,status
           FROM candidates WHERE candidate_id=?""", (candidate_id,)
    ).fetchone()
    if row is None:
        yield None
        return
    relative = Path(row[0])
    with candidate_file(root, relative, row[2], row[1]) as path:
        yield {
            "path": path, "detail_sha256": row[1], "detail_bytes": row[2],
            "source_sha": row[3], "analysis_fingerprint": row[4],
            "candidate_zip_sha256": row[5], "kind": row[6], "status": row[7],
        }


def _decode(db,payload):
    version=db.execute("PRAGMA user_version").fetchone()[0]
    if version==1:
        return payload.decode("utf-8") if isinstance(payload,bytes) else payload
    if version!=2 or not isinstance(payload,bytes) or not payload:
        raise ValueError("Unsupported native candidate payload")
    if payload[0]==0:
        return payload[1:].decode("utf-8")
    if payload[0]==1:
        import zlib
        return zlib.decompress(payload[1:]).decode("utf-8")
    raise ValueError("Unrecognized compressed candidate payload")

def search(query, *, candidate_id=None, section=None,limit=20):
    root=_root()
    if root is None:
        return {"status":"unavailable","reason":"Native catalog not activated or unavailable","results":[],"storage_diagnostics":storage_diagnostics()}
    words=re.findall(r"\w+",str(query)[:512])[:16]
    if not words:
        return {"status":"invalid_query","results":[]}
    if type(limit) is not int or limit<1:
        return {"status":"invalid_limit","results":[]}
    limit=min(limit,MAX_RESULTS)
    expression=" AND ".join('"'+w+'"' for w in words)
    sql="""SELECT s.candidate_id,s.section,s.ordinal,s.name,s.context,c.source_sha,
                  c.analysis_fingerprint,c.zip_sha256
           FROM symbols_fts JOIN symbols s ON s.id=symbols_fts.rowid
           JOIN candidates c ON c.candidate_id=s.candidate_id WHERE symbols_fts MATCH ?"""
    params=[expression]
    if candidate_id is not None:
        sql+=" AND s.candidate_id=?";params.append(candidate_id)
    if section is not None:
        sql+=" AND s.section=?";params.append(section)
    sql+=" ORDER BY bm25(symbols_fts),s.id LIMIT ?"
    params.append(limit)
    with _open(root/"catalog.sqlite") as db:
        rows=db.execute(sql,params).fetchall()
    results=[{"candidate_id":r[0],"section":r[1],"ordinal":r[2],"name":r[3],
              "context":r[4],"source_sha":r[5],"analysis_fingerprint":r[6],
              "candidate_zip_sha256":r[7]} for r in rows]
    return {"status":"ok","results":results,"runtime_verified":False, "catalog_provenance":catalog_provenance(root)}


def sections(candidate_id):
    root = _root()
    if root is None:
        return {"status": "unavailable", "sections": [], "storage_diagnostics": storage_diagnostics()}
    with _open(root / "catalog.sqlite") as db:
        with _candidate(db, root, candidate_id) as candidate:
            if candidate is None:
                return {"status": "not_found", "sections": []}
            rows = db.execute(
                "SELECT section,kind,member_count FROM fields WHERE candidate_id=? ORDER BY section",
                (candidate_id,),
            ).fetchall()
            return {
                "status": "ok", "candidate_id": candidate_id,
                "sections": [
                    {"section": a, "kind": b, "member_count": c}
                    for a, b, c in rows
                ],
                "detail_sha256": candidate["detail_sha256"],
                "source_sha": candidate["source_sha"], "runtime_verified": False,
                "catalog_provenance": catalog_provenance(root),
            }


def records(candidate_id, section, *, offset=0, limit=50):
    root = _root()
    if root is None:
        return {"status": "unavailable", "records": [], "storage_diagnostics": storage_diagnostics()}
    if type(offset) is not int or offset < 0 or type(limit) is not int or not 1 <= limit <= 100:
        return {"status": "invalid_page", "records": []}
    with _open(root / "catalog.sqlite") as db:
        with _candidate(db, root, candidate_id) as candidate:
            if candidate is None:
                return {"status": "not_found", "records": []}
            with _open(candidate["path"]) as native:
                row = native.execute(
                    "SELECT pos,kind FROM fields WHERE name=?", (section,)
                ).fetchone()
                if row is None:
                    return {"status": "not_found", "records": []}
                total = native.execute(
                    "SELECT count(*) FROM members WHERE field_pos=?", (row[0],)
                ).fetchone()[0]
                items = native.execute(
                    "SELECT pos,name,payload FROM members WHERE field_pos=? ORDER BY pos LIMIT ? OFFSET ?",
                    (row[0], limit, offset),
                ).fetchall()
                output = []
                for pos, name, stored in items:
                    raw = _decode(native, stored)
                    output.append({
                        "ordinal": pos, "member_name": name,
                        "evidence_sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
                        "payload_chars": len(raw),
                    })
            return {
                "status": "ok", "candidate_id": candidate_id,
                "section": section, "records": output,
                "total_records": total,
                "next_offset": offset + len(output) if offset + len(output) < total else None,
                "detail_sha256": candidate["detail_sha256"],
                "runtime_verified": False,
                "catalog_provenance": catalog_provenance(root),
            }


def evidence(candidate_id, section, ordinal, *, offset=0, max_chars=16000, expected_sha256=None):
    root = _root()
    if root is None:
        return {"status": "unavailable", "storage_diagnostics": storage_diagnostics()}
    if type(ordinal) is not int or ordinal < 0 or type(offset) is not int or offset < 0:
        return {"status": "invalid_page"}
    if type(max_chars) is not int or not 1 <= max_chars <= 32000:
        return {"status": "invalid_page"}
    with _open(root / "catalog.sqlite") as db:
        with _candidate(db, root, candidate_id) as candidate:
            if candidate is None:
                return {"status": "not_found"}
            with _open(candidate["path"]) as native:
                row = native.execute(
                    """SELECT m.name,m.payload FROM members m
                       JOIN fields f ON f.pos=m.field_pos
                       WHERE f.name=? AND m.pos=?""",
                    (section, ordinal),
                ).fetchone()
                if row is None:
                    return {"status": "not_found"}
                member_name, stored = row
                # Decode while the connection is open: v2's PRAGMA user_version
                # is part of the decoding contract.
                payload = _decode(native, stored)
            actual = hashlib.sha256(payload.encode("utf-8")).hexdigest()
            if expected_sha256 is not None and actual != expected_sha256:
                return {"status": "digest_mismatch", "evidence_sha256": actual}
            if offset > len(payload):
                return {"status": "invalid_page"}
            end = min(len(payload), offset + max_chars)
            return {
                "status": "ok", "candidate_id": candidate_id,
                "section": section, "ordinal": ordinal,
                "member_name": member_name, "payload_chunk": payload[offset:end],
                "offset": offset, "next_offset": end if end < len(payload) else None,
                "total_chars": len(payload), "complete": end == len(payload),
                "evidence_sha256": actual,
                "detail_sha256": candidate["detail_sha256"],
                "source_sha": candidate["source_sha"],
                "analysis_fingerprint": candidate["analysis_fingerprint"],
                "candidate_zip_sha256": candidate["candidate_zip_sha256"],
                "runtime_verified": False,
                "catalog_provenance": catalog_provenance(root),
            }
