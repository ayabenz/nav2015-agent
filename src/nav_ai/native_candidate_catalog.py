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

_NAV_SOURCE_TARGET = re.compile(
    r"\b(Table|Page|Codeunit|Report|Query|XMLport|MenuSuite|Form|Dataport)"
    r"\s*(\d+)(?:\s*\.\s*(@?[A-Za-z_][A-Za-z0-9_]*(?::[A-Za-z0-9_]+)?))?",
    re.IGNORECASE,
)


def _indexed_source_targets(*labels: str) -> list[str]:
    """Parse only explicit NAV identities present in indexed descriptors.

    A candidate is an analysis inventory unit; it must never silently become
    a guessed NAV procedure. Multiple referenced procedures remain ambiguous.
    """
    targets = []
    for label in labels:
        for match in _NAV_SOURCE_TARGET.finditer(label or ""):
            value = f"{match.group(1).capitalize()} {match.group(2)}"
            if match.group(3):
                value += "." + match.group(3)
            if value not in targets:
                targets.append(value)
    return targets[:12]


def _catalog_search_rows(db, expression, candidate_id, section, budget):
    sql = """SELECT s.id,s.candidate_id,s.section,s.ordinal,s.name,s.context,
                    c.source_sha,c.analysis_fingerprint,c.zip_sha256,
                    bm25(symbols_fts)
             FROM symbols_fts JOIN symbols s ON s.id=symbols_fts.rowid
             JOIN candidates c ON c.candidate_id=s.candidate_id
             WHERE symbols_fts MATCH ?"""
    args = [expression]
    if candidate_id is not None:
        sql += " AND s.candidate_id=?"
        args.append(candidate_id)
    if section is not None:
        sql += " AND s.section=?"
        args.append(section)
    sql += " ORDER BY bm25(symbols_fts),s.id LIMIT ?"
    args.append(budget)
    return db.execute(sql, args).fetchall()


def search(query, *, candidate_id=None, section=None, limit=20):
    """Bounded exact-first FTS retrieval with generic partial-term recovery.

    Read the small global catalog only. Open individual candidate SQLite files
    later, after the model chooses an actual (candidate, section, ordinal).
    """
    root = _root()
    if root is None:
        return {"status": "unavailable", "reason": "Native catalog not activated or unavailable",
                "results": [], "storage_diagnostics": storage_diagnostics()}
    if not isinstance(query, str):
        return {"status": "invalid_query", "results": []}
    words = list(dict.fromkeys(w.casefold() for w in re.findall(r"\w+", query[:512])))[:16]
    if not words:
        return {"status": "invalid_query", "results": []}
    if type(limit) is not int or not 1 <= limit <= MAX_RESULTS:
        return {"status": "invalid_limit", "results": [],
                "reason": f"limit must be an integer between 1 and {MAX_RESULTS}"}
    if candidate_id is not None and (not isinstance(candidate_id, str) or not candidate_id.strip()):
        return {"status": "invalid_candidate_id", "results": []}
    if section is not None and (not isinstance(section, str) or not section.strip()):
        return {"status": "invalid_section", "results": []}

    tokens = ['"' + w + '"' for w in words]
    exact_expression = " AND ".join(tokens)
    # The relaxed query remains fully parameterized. No synonym mapping,
    # object-id ranking, or question-specific SQL is used.
    relaxed_expression = " OR ".join(tokens)
    budget = min(600, max(80, limit * 12))
    with _open(root / "catalog.sqlite") as db:
        exact = _catalog_search_rows(
            db, exact_expression, candidate_id, section, budget
        )
        relaxed = []
        if len(words) > 1 and len(exact) < limit:
            relaxed = _catalog_search_rows(
                db, relaxed_expression, candidate_id, section, budget
            )

    hits = {}
    for match_kind, rows in (("all_terms", exact), ("partial_terms", relaxed)):
        for row in rows:
            # Stable FTS row ID prevents duplicate (candidate, section, ordinal)
            # references across exact and broader retrieval.
            if row[0] not in hits:
                labels = (row[4], row[5])
                indexed_words = set(
                    w.casefold() for text in labels for w in re.findall(r"\w+", text)
                )
                matched = [word for word in words if word in indexed_words]
                if not matched:
                    continue
                targets = _indexed_source_targets(*labels)
                procedures = [value for value in targets if "." in value]
                source_target = procedures[0] if len(procedures) == 1 else None
                candidate = row[1]
                section_name, ordinal = row[2], row[3]
                hits[row[0]] = {
                    "candidate_id": candidate, "section": section_name,
                    "ordinal": ordinal, "name": row[4], "context": row[5],
                    "source_sha": row[6], "analysis_fingerprint": row[7],
                    "candidate_zip_sha256": row[8],
                    "matched_terms": matched, "match_kind": match_kind,
                    "referenced_source_targets": targets,
                    "procedure_target": source_target,
                    "source_target_unambiguous": source_target is not None,
                    "next_tool_arguments": {
                        "list_native_candidate_sections": {"candidate_id": candidate},
                        "list_native_candidate_records": {
                            "candidate_id": candidate, "section": section_name,
                            "offset": ordinal, "limit": 1,
                        },
                        "read_native_candidate_evidence_by_ordinal": {
                            "candidate_id": candidate, "section": section_name,
                            "ordinal": ordinal,
                        },
                        **({"read_nav_procedure_cal_source": {
                            "company": "datascrip", "target": source_target,
                        }} if source_target else {}),
                    },
                    "_score": row[9],
                    "_id": row[0],
                }
    ranked = sorted(
        hits.values(),
        key=lambda item: (
            0 if item["match_kind"] == "all_terms" else 1,
            -len(item["matched_terms"]),
            item["_score"],
            item["_id"],
        ),
    )
    results = []
    for hit in ranked[:limit]:
        results.append({key: value for key, value in hit.items()
                        if key not in {"_score", "_id"}})
    return {
        "status": "ok", "results": results,
        "search_strategy": "exact_then_partial_terms",
        "query_terms": words,
        "exact_match_count_in_budget": len(exact),
        "partial_match_recovery_used": bool(relaxed),
        "search_budget_per_pass": budget,
        "search_truncated": len(exact) == budget or len(relaxed) == budget,
        "search_limit": limit,
        "evidence_scope": "catalog_symbol_descriptors_only",
        "source_claims_verified": False,
        "runtime_verified": False,
        "catalog_provenance": catalog_provenance(root),
    }


def sections(candidate_id):
    """List catalog-attested section metadata without opening large candidate SQLite.

    This listing proves catalog membership only. Full candidate SHA-256 and
    actual payload integrity remain mandatory in records()/evidence().
    """
    root = _root()
    if root is None:
        return {"status": "unavailable", "sections": [],
                "storage_diagnostics": storage_diagnostics()}
    with _open(root / "catalog.sqlite") as db:
        row = db.execute(
            "SELECT detail_sha256,source_sha,analysis_fingerprint,zip_sha256 "
            "FROM candidates WHERE candidate_id=?", (candidate_id,)
        ).fetchone()
        if row is None:
            return {"status": "not_found", "sections": []}
        rows = db.execute(
            "SELECT section,kind,member_count FROM fields "
            "WHERE candidate_id=? ORDER BY section", (candidate_id,)
        ).fetchall()
    return {
        "status": "ok", "candidate_id": candidate_id,
        "sections": [
            {"section": name, "kind": kind, "member_count": count}
            for name, kind, count in rows
        ],
        "detail_sha256": row[0], "source_sha": row[1],
        "analysis_fingerprint": row[2], "candidate_zip_sha256": row[3],
        "candidate_file_verified": False,
        "evidence_scope": "verified_catalog_metadata_only",
        "next_investigation": "read_native_candidate_evidence_by_ordinal",
        "runtime_verified": False, "catalog_provenance": catalog_provenance(root),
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
