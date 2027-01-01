"""Incremental, source-backed NAV C/AL ZIP history indexing.

Only Git-tracked ZIP snapshots are accepted. This module never modifies a branch,
publishes source to a public image, or interprets static dependencies as runtime facts.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import io
import json
import re
import sqlite3
import subprocess
import zipfile
from pathlib import Path

from src.nav_history.procedure_diff import (symbol_sections, field_declarations, structural_delta)
from src.nav_history.temporal_analysis import compare_versions

OBJECT = re.compile(r"(?m)^OBJECT\s+(Table|Page|Codeunit|Report|Query|XMLport|Form|Dataport|MenuSuite)\s+(\d+)\b[^\r\n]*")
PROPERTY = re.compile(r"(?m)^\s*(Date|Time|Modified|Version List)\s*=\s*([^;\r\n]*);")
PROCEDURE = re.compile(r"(?im)^\s*(?:LOCAL\s+)?PROCEDURE\s+([A-Za-z_][A-Za-z_0-9]*)\s*\(")
CALL = re.compile(r"\b(?:CODEUNIT|REPORT|PAGE|XMLPORT)\s*\.\s*(?:RUN|RUNMODAL|EXECUTE|PRINT|SAVEAS)\s*\(", re.I)
EFFECT = re.compile(r"\b(?:ERROR|TESTFIELD|VALIDATE|INSERT|MODIFY|DELETE|COMMIT|SETRANGE|SETFILTER)\s*\(", re.I)
MAX_MEMBER = 100 * 1024 * 1024
MAX_TOTAL = 8 * 1024 * 1024 * 1024
SCHEMA = """
CREATE TABLE IF NOT EXISTS snapshots(
 commit_sha TEXT PRIMARY KEY, parent_snapshot TEXT, zip_blob TEXT NOT NULL,
 commit_time TEXT NOT NULL, author TEXT NOT NULL, message TEXT NOT NULL,
 zip_sha256 TEXT NOT NULL, object_count INTEGER NOT NULL, created_utc TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS object_versions(
 source_sha256 TEXT PRIMARY KEY, object_type TEXT NOT NULL, object_id INTEGER NOT NULL,
 code_sha256 TEXT NOT NULL, metadata_json TEXT NOT NULL,
 procedures_json TEXT NOT NULL, operations_json TEXT NOT NULL,
 procedure_map_json TEXT NOT NULL, field_map_json TEXT NOT NULL,
 source_data BLOB NOT NULL);
CREATE TABLE IF NOT EXISTS snapshot_objects(
 commit_sha TEXT NOT NULL, object_key TEXT NOT NULL, source_sha256 TEXT NOT NULL,
 PRIMARY KEY(commit_sha, object_key),
 FOREIGN KEY(commit_sha) REFERENCES snapshots(commit_sha));
CREATE TABLE IF NOT EXISTS changes(
 commit_sha TEXT NOT NULL, object_key TEXT NOT NULL, kind TEXT NOT NULL,
 old_sha256 TEXT, new_sha256 TEXT, semantic_status TEXT NOT NULL,
 details_json TEXT NOT NULL, PRIMARY KEY(commit_sha, object_key));
CREATE TABLE IF NOT EXISTS checkpoints(
 name TEXT PRIMARY KEY, commit_sha TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS history_fts_sources(
 rowid INTEGER PRIMARY KEY, object_key TEXT NOT NULL, source_sha256 TEXT NOT NULL UNIQUE);
CREATE VIRTUAL TABLE IF NOT EXISTS history_source_fts USING fts5(
 body, content='', tokenize='unicode61');
"""

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def git(*args: str, binary: bool = False) -> str | bytes:
    result = subprocess.run(["git", *args], capture_output=True, check=True)
    return result.stdout if binary else result.stdout.decode("utf-8").strip()

def decode_source(data: bytes) -> str:
    for codec in ("utf-8-sig", "cp1252"):
        try:
            return data.decode(codec)
        except UnicodeDecodeError:
            continue
    raise ValueError("NAV source encoding cannot be decoded")

def canonical_code(source: str) -> str:
    # Preserve executable syntax and comments: never treat a syntactic hash
    # as a proof of semantic equivalence.
    source = re.sub(r"(?m)^\s*(Date|Time|Modified|Version List)\s*=\s*[^;\r\n]*;", "", source)
    return source.replace("\r\n", "\n").strip()

def segments(source: str):
    matches = list(OBJECT.finditer(source))
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(source)
        yield match.group(1), int(match.group(2)), source[match.start():end]

def extract(zip_bytes: bytes) -> dict[str, dict]:
    """Stream large combined NAV source members, bounding peak object memory.

    Archive members can contain one or more OBJECT blocks.
    Do not stage the decompressed entire file in memory.
    """
    results = {}
    total = 0

    def record(body: str, obj_type: str, object_id: int):
        key = f"{obj_type}{object_id}"
        if key in results:
            raise ValueError("Duplicate object identity: " + key)
        if len(body) > MAX_MEMBER:
            raise ValueError("Oversized individual NAV object: " + key)
        meta = dict(PROPERTY.findall(body))
        sections = symbol_sections(body)
        procedures = sorted((item["name"] for item in sections.values()
                             if item["kind"] == "procedure"), key=str.casefold)
        operations = sorted(set(x.upper() for x in EFFECT.findall(body)))
        calls = sorted(set(x.upper().replace(" ", "") for x in CALL.findall(body)))
        encoded = body.encode("utf-8", "surrogateescape")
        results[key] = {
            "type": obj_type, "id": object_id,
            "source_sha256": sha256(encoded), "source_data": encoded,
            "code_sha256": sha256(canonical_code(body).encode("utf-8", "surrogateescape")),
            "metadata": meta, "procedures": procedures,
            "operations": operations, "dynamic_calls": calls,
            "procedure_map": sections,
            "field_map": field_declarations(body, obj_type),
        }

    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as archive:
        for item in archive.infolist():
            if item.is_dir() or not item.filename.lower().endswith((".txt", ".cal")):
                continue
            total += item.file_size
            if total > MAX_TOTAL:
                raise ValueError("Total uncompressed source exceeds safety limit")
            lines = []
            current = None
            current_size = 0
            # NAV 2015 exported text commonly uses Windows encoding; stream
            # without allocating the full decompressed member.
            with archive.open(item) as stream:
                reader = io.TextIOWrapper(stream, encoding="utf-8", errors="surrogateescape", newline="")
                for line in reader:
                    match = OBJECT.match(line)
                    if match:
                        if current is not None:
                            record("".join(lines), *current)
                        current = (match.group(1), int(match.group(2)))
                        lines = [line]
                        current_size = len(line)
                    elif current is not None:
                        lines.append(line)
                        current_size += len(line)
                        if current_size > MAX_MEMBER:
                            raise ValueError("Oversized individual NAV object: " + str(current))
            if current is not None:
                record("".join(lines), *current)
    if not results:
        raise ValueError("ZIP has no recognizable NAV OBJECT source")
    return results

def validate_split_archive(zip_bytes: bytes) -> dict:
    """Require one source object per text member for current/post-baseline ZIP.

    The history engine deliberately does not reconstruct older archive formats.
    This check is independent of the member's folder naming convention.
    """
    count = 0
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as archive:
        for item in archive.infolist():
            if item.is_dir() or not item.filename.lower().endswith((".txt", ".cal")):
                continue
            headings = 0
            with archive.open(item) as reader:
                for line in io.TextIOWrapper(
                    reader, encoding="utf-8", errors="surrogateescape", newline=""
                ):
                    if OBJECT.match(line):
                        headings += 1
                        if headings > 1:
                            raise ValueError(
                                "Source ZIP member contains multiple NAV objects; "
                                "expected split-per-object layout"
                            )
            if headings == 1:
                count += 1
    if count < 1:
        raise ValueError("Source ZIP lacks per-object NAV TXT members")
    return {"layout": "split_per_object_verified", "object_files": count}


def init_db(db: sqlite3.Connection):
    """Create or upgrade content-addressed history FTS without losing snapshots."""
    columns = {
        row[1] for row in db.execute("PRAGMA table_info(history_source_fts)")
    }
    if columns and columns != {"body"}:
        # The old FTS stored the complete source body a second time.
        # Object versions remain immutable; rebuild only the FTS derivative.
        db.execute("DROP TABLE history_source_fts")
        db.execute("DROP TABLE IF EXISTS history_fts_sources")
    db.executescript(SCHEMA)
    db.execute("PRAGMA foreign_keys=ON")
    current = db.execute("SELECT COUNT(*) FROM history_fts_sources").fetchone()[0]
    total = db.execute("SELECT COUNT(*) FROM object_versions").fetchone()[0]
    if current != total:
        db.execute("DELETE FROM history_fts_sources")
        db.execute(
            "INSERT INTO history_source_fts(history_source_fts) VALUES('delete-all')"
        )
        for object_type, object_id, source_sha, original in db.execute(
            "SELECT object_type,object_id,source_sha256,source_data FROM object_versions"
        ):
            key = f"{object_type}{object_id}"
            row = db.execute(
                "INSERT INTO history_fts_sources(object_key,source_sha256) VALUES(?,?)",
                (key, source_sha),
            )
            db.execute(
                "INSERT INTO history_source_fts(rowid,body) VALUES(?,?)",
                (row.lastrowid, original.decode("utf-8", errors="replace")),
            )
    db.execute("PRAGMA user_version=2")
    db.commit()

def snapshot_map(db: sqlite3.Connection, commit: str | None):
    if not commit:
        return {}
    return dict(db.execute(
        "SELECT object_key,source_sha256 FROM snapshot_objects WHERE commit_sha=?", (commit,)
    ).fetchall())

def change_details(old: dict | None, new: dict | None) -> dict:
    if old is None or new is None:
        return {
            "classification": "object_added_or_removed",
            "metadata_before": old["metadata"] if old is not None else None,
            "metadata_after": new["metadata"] if new is not None else None,
            "date_provenance": "NAV_OBJECT_PROPERTIES_not_Git_commit_or_deployment",
        }
    old_procs, new_procs = set(old["procedures"]), set(new["procedures"])
    old_ops, new_ops = set(old["operations"]), set(new["operations"])
    procedure_delta = structural_delta(old["procedure_map"], new["procedure_map"])
    changing_symbols = (procedure_delta["added"] + procedure_delta["removed"] +
                        procedure_delta["code_token_modified"])
    try:
        timeline = compare_versions(old["original_source"], new["original_source"],
                                    changing_symbols)
    except (ValueError, TypeError, RecursionError) as exc:
        timeline = {
            "partial": True, "reason": type(exc).__name__,
            "semantic_impact_verified": False,
        }
    return {
        "classification": "source_modified",
        "versioned_control_dataflow": timeline,
        "procedures_added": sorted(new_procs - old_procs),
        "procedures_removed": sorted(old_procs - new_procs),
        "operations_added": sorted(new_ops - old_ops),
        "operations_removed": sorted(old_ops - new_ops),
        "metadata_before": old["metadata"],
        "metadata_after": new["metadata"],
        "procedure_changes": procedure_delta,
        "field_changes": structural_delta(old["field_map"], new["field_map"]),
        "limitation": "Structural change hints only; behavior, callers and runtime impact unverified.",
    }

def get_version(db: sqlite3.Connection, digest: str | None) -> dict | None:
    if not digest:
        return None
    row = db.execute(
        "SELECT code_sha256,metadata_json,procedures_json,operations_json,procedure_map_json,field_map_json,source_data FROM object_versions WHERE source_sha256=?",
        (digest,),
    ).fetchone()
    if row is None:
        raise ValueError("Missing prior object version " + digest)
    return {
        "code_sha256": row[0], "metadata": json.loads(row[1]),
        "procedures": json.loads(row[2]), "operations": json.loads(row[3]),
        "procedure_map": json.loads(row[4]), "field_map": json.loads(row[5]),
        "original_source": row[6].decode("utf-8", "surrogateescape"),
    }

def ingest_snapshot(db: sqlite3.Connection, commit: str, parent: str | None,
                    blob: str, zip_bytes: bytes, commit_time: str,
                    author: str, message: str) -> dict:
    if db.execute("SELECT 1 FROM snapshots WHERE commit_sha=?", (commit,)).fetchone():
        return {"commit": commit, "status": "already_indexed"}
    objects = extract(zip_bytes)
    old_map = snapshot_map(db, parent)
    if parent and not old_map:
        raise ValueError("Previous snapshot missing: " + parent)
    before = set(old_map)
    after = set(objects)
    added, removed, modified = after - before, before - after, set()
    with db:
        db.execute("INSERT INTO snapshots VALUES(?,?,?,?,?,?,?,?,?)", (
            commit, parent, blob, commit_time, author, message, sha256(zip_bytes),
            len(objects), dt.datetime.now(dt.timezone.utc).isoformat()
        ))
        for key, record in objects.items():
            digest = record["source_sha256"]
            inserted = db.execute(
                "INSERT OR IGNORE INTO object_versions VALUES(?,?,?,?,?,?,?,?,?,?)",
                (digest, record["type"], record["id"], record["code_sha256"],
                 json.dumps(record["metadata"], sort_keys=True),
                 json.dumps(record["procedures"]),
                 json.dumps(record["operations"]),
                 json.dumps(record["procedure_map"], sort_keys=True),
                 json.dumps(record["field_map"], sort_keys=True),
                 record["source_data"])
            )
            if inserted.rowcount:
                # FTS is textual retrieval evidence, not proof of business logic.
                searchable = record["source_data"].decode("utf-8", errors="replace")
                cursor = db.execute(
                    "INSERT INTO history_fts_sources(object_key,source_sha256) VALUES(?,?)",
                    (key, digest),
                )
                db.execute(
                    "INSERT INTO history_source_fts(rowid,body) VALUES(?,?)",
                    (cursor.lastrowid, searchable),
                )
            db.execute("INSERT INTO snapshot_objects VALUES(?,?,?)", (commit, key, digest))
            if key in old_map and old_map[key] != digest:
                modified.add(key)
        for key in sorted(added | removed | modified):
            before_record = get_version(db, old_map.get(key))
            after_record = get_version(db, objects[key]["source_sha256"]) if key in objects else None
            kind = ("baseline" if parent is None else
                    "added" if key in added else "removed" if key in removed else "modified")
            code_changed = not (before_record and after_record and
                                before_record["code_sha256"] == after_record["code_sha256"])
            semantic_status = (
                "verified_initial_snapshot" if kind == "baseline" else
                "unverified_structural_change" if code_changed else "metadata_only"
            )
            db.execute("INSERT INTO changes VALUES(?,?,?,?,?,?,?)", (
                commit, key, kind, old_map.get(key),
                objects.get(key, {}).get("source_sha256"),
                semantic_status, json.dumps(change_details(before_record, after_record), sort_keys=True)
            ))
        db.execute("INSERT OR REPLACE INTO checkpoints VALUES(?,?)", ("last_indexed", commit))
    return {"commit": commit, "status": "indexed", "objects": len(objects),
            "added": len(added), "removed": len(removed), "modified": len(modified)}

def resolve_lfs(data: bytes, commit: str) -> bytes:
    """Resolve historical LFS content and verify its declared SHA-256."""
    if not data.startswith(b"version https://git-lfs.github.com/spec/v1"):
        return data
    match_oid = re.search(rb"(?m)^oid sha256:([0-9a-f]{64})$", data)
    match_size = re.search(rb"(?m)^size ([0-9]+)$", data)
    if not match_oid or not match_size:
        raise ValueError("Malformed historical Git LFS pointer at " + commit)
    try:
        proc = subprocess.run(["git", "lfs", "smudge"], input=data, capture_output=True, check=True)
    except (FileNotFoundError, subprocess.CalledProcessError) as exc:
        raise ValueError("Historical Git LFS object cannot be resolved at " + commit) from exc
    resolved = proc.stdout
    if sha256(resolved) != match_oid.group(1).decode("ascii") or len(resolved) != int(match_size.group(1)):
        raise ValueError("Historical Git LFS checksum/size mismatch at " + commit)
    return resolved

def zip_commits(ref: str, path: str) -> list[str]:
    # Full ancestry and chronological topological order for the specific ZIP path.
    raw = git("log", "--full-history", "--reverse", "--topo-order",
              "--format=%H", ref, "--", path)
    return [x for x in raw.splitlines() if x]

def index_history(db_path: Path, ref: str, zip_path: str,
                  baseline_commit: str) -> list[dict]:
    """Start at the explicitly pinned split-object baseline, never old ZIP history.

    Every newer ZIP-changing commit is processed in ancestry order. Commits
    before the baseline are excluded even if they contain a legacy export.
    """
    if not re.fullmatch(r"[a-f0-9]{40,64}", baseline_commit):
        raise ValueError("Baseline must be immutable Git commit SHA")
    # Ensure the configured baseline is on the requested source branch.
    subprocess.run(["git", "merge-base", "--is-ancestor", baseline_commit, ref],
                   check=True, capture_output=True)
    # Walk every first-parent revision after baseline and inspect ZIP *blob*
    # identity. This avoids path-limited Git log simplification around merges
    # and prevents silently dropping a snapshot that changed on a merge.
    raw = git("rev-list", "--first-parent", "--reverse",
              f"{baseline_commit}..{ref}")
    commits = [baseline_commit]
    last_blob = git("rev-parse", f"{baseline_commit}:{zip_path}")
    for revision in raw.splitlines():
        if not revision:
            continue
        blob = git("rev-parse", f"{revision}:{zip_path}")
        if blob != last_blob:
            commits.append(revision)
            last_blob = blob
    # No-op replay must be strictly read-only: opening an already-indexed
    # database for schema initialization can change its file SHA even when
    # there is no new source. That would waste private Railway storage.
    if db_path.is_file():
        with sqlite3.connect(f"file:{db_path.resolve()}?mode=ro&immutable=1",
                             uri=True) as existing_db:
            prior_versions = existing_db.execute(
                "PRAGMA user_version"
            ).fetchone()[0]
            if prior_versions == 2:
                recorded = existing_db.execute(
                    "SELECT commit_sha,parent_snapshot,zip_blob FROM snapshots ORDER BY rowid"
                ).fetchall()
                if len(recorded) == len(commits):
                    compatible = all(
                        row == (commit, commits[idx - 1] if idx else None,
                                git("rev-parse", f"{commit}:{zip_path}"))
                        for idx, (row, commit) in enumerate(zip(recorded, commits))
                    )
                    if not compatible:
                        raise ValueError("Restored history differs from requested source lineage")
                    if existing_db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
                        raise ValueError("Restored historical SQLite integrity check failed")
                    source_rows = existing_db.execute(
                        "SELECT COUNT(*) FROM object_versions"
                    ).fetchone()[0]
                    fts_rows = existing_db.execute(
                        "SELECT COUNT(*) FROM history_fts_sources"
                    ).fetchone()[0]
                    if source_rows != fts_rows:
                        raise ValueError("Restored history FTS source mapping incomplete")
                    from .history_integrity import verify_history_database
                    verify_history_database(db_path, expected_commit=commits[-1])
                    return [{"commit": revision, "status": "already_indexed"}
                            for revision in commits]
    db_path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(db_path)
    try:
        init_db(db)
        # Restored checkpoints must be an exact prefix of the requested Git
        # ZIP transitions. Never silently reuse a future/stale database after
        # a branch reset or a change of source ref.
        persisted = db.execute(
            "SELECT commit_sha, parent_snapshot, zip_blob FROM snapshots ORDER BY rowid"
        ).fetchall()
        if len(persisted) > len(commits):
            raise ValueError("Restored history is ahead of requested source revision")
        for index, (stored_commit, stored_parent, stored_blob) in enumerate(persisted):
            expected_parent = commits[index - 1] if index else None
            expected_blob = git("rev-parse", f"{commits[index]}:{zip_path}")
            if (stored_commit, stored_parent, stored_blob) != (
                    commits[index], expected_parent, expected_blob):
                raise ValueError("Restored history differs from requested source lineage")
        output = []
        previous = None
        for commit in commits:
            blob = git("rev-parse", f"{commit}:{zip_path}")
            if not re.fullmatch(r"[a-f0-9]{40,64}", blob):
                raise ValueError("Invalid Git blob identity")
            existing = db.execute(
                "SELECT parent_snapshot, zip_blob FROM snapshots WHERE commit_sha=?",
                (commit,),
            ).fetchone()
            if existing is not None:
                if existing != (previous, blob):
                    raise ValueError("Persisted snapshot ancestry or blob mismatch")
                output.append({"commit": commit, "status": "already_indexed"})
                previous = commit
                continue
            meta = git("show", "-s", "--format=%cI%n%an%n%s", commit).splitlines()
            if len(meta) != 3:
                raise ValueError("Invalid Git commit metadata")
            data = resolve_lfs(git("show", f"{commit}:{zip_path}", binary=True), commit)
            validate_split_archive(data)
            output.append(ingest_snapshot(db, commit, previous, blob, data, *meta))
            previous = commit
        return output
    finally:
        db.close()

def main():
    parser = argparse.ArgumentParser(description="Index Git history of NAV source ZIP")
    parser.add_argument("--ref", default="HEAD")
    parser.add_argument("--zip-path", default="data/input/datascrip/datascrip.zip")
    parser.add_argument("--database", type=Path, required=True)
    parser.add_argument("--baseline-commit", required=True,
                        help="Immutable Git SHA of current split-object datascrip.zip")
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    results = index_history(args.database, args.ref, args.zip_path, args.baseline_commit)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps({"snapshots": results, "evidence_status": "structural_only",
                                      "semantic_impact_verified": False}, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
