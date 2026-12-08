"""Build and verify a versioned NAV source-object snapshot for Actions cache."""
from __future__ import annotations
import argparse, hashlib, json, re, shutil, sys, time, zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
ROOT = Path(__file__).resolve().parents[1]
for import_root in (ROOT / "src", ROOT):
    if str(import_root) not in sys.path:
        sys.path.insert(0, str(import_root))
from nav_ai.analysis.parser import OBJECT_RE, split_objects
FORMAT_VERSION = 2
TYPE_RE = re.compile(r"[^A-Za-z0-9_-]+")
def log(event: str, **fields: Any) -> None:
    print(json.dumps({"timestamp": datetime.now(timezone.utc).isoformat(timespec="seconds"), "event": event, **fields}, ensure_ascii=False, default=str), flush=True)
def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""): digest.update(chunk)
    return digest.hexdigest()
def build(source: Path, cache_dir: Path, expected_sha: str, commit_sha: str) -> None:
    started = time.perf_counter()
    if not source.is_file(): raise FileNotFoundError(source)
    actual_sha = sha256_file(source)
    if actual_sha != expected_sha: raise ValueError(f"Source SHA-256 mismatch: expected {expected_sha}, got {actual_sha}")
    if cache_dir.exists(): shutil.rmtree(cache_dir)
    (cache_dir / "objects").mkdir(parents=True, exist_ok=True)
    counts: Counter[str] = Counter(); records = []; seen = set()
    txt_members = decoded_bytes = object_number = 0
    log("SOURCE_ARCHIVE_OPEN", source=str(source), size_bytes=source.stat().st_size, source_sha256=actual_sha)
    with zipfile.ZipFile(source, "r") as archive:
        members = [item for item in archive.infolist() if not item.is_dir() and item.filename.casefold().endswith(".txt")]
        log("SOURCE_MEMBER_LIST_READY", txt_member_count=len(members))
        for member_index, info in enumerate(members, start=1):
            raw = archive.read(info)
            try:
                text = raw.decode("utf-8-sig")
                source_encoding = "utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8"
            except UnicodeDecodeError:
                text = raw.decode("cp1252", errors="replace")
                source_encoding = "cp1252"
            normalized = text.replace("\r\n", "\n").replace("\r", "\n")
            txt_members += 1; decoded_bytes += len(raw); found_in_member = 0
            source_line_count = len(normalized.splitlines())
            last_line_offset = 0
            current_source_line = 1
            for match, block in split_objects(normalized):
                current_source_line += normalized.count("\n", last_line_offset, match.start())
                source_line = current_source_line
                last_line_offset = match.start()
                header = OBJECT_RE.match(match.group(0).strip())
                if not header: continue
                object_type = header.group(1).title().replace("Xmlport", "XMLport")
                object_id = int(header.group(2)); identity = (object_type.casefold(), object_id)
                if identity in seen: raise ValueError(f"Duplicate NAV object {object_type} {object_id}; duplicate encountered in {info.filename}")
                seen.add(identity)
                safe_type = TYPE_RE.sub("_", object_type).strip("_") or "Unknown"
                member_basename = Path(info.filename).name or f"member-{member_index}.txt"
                relative = Path("objects") / safe_type / str(object_id) / member_basename
                target = cache_dir / relative; target.parent.mkdir(parents=True, exist_ok=True)
                payload = block.encode("utf-8"); target.write_bytes(payload)
                records.append({"type": object_type, "id": object_id, "name": header.group(3).strip(), "path": relative.as_posix(), "source_member": info.filename, "source_line": source_line, "source_line_count": source_line_count, "source_encoding": source_encoding, "size_bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest()})
                counts[object_type] += 1; object_number += 1; found_in_member += 1
            if member_index == 1 or member_index % 25 == 0 or member_index == len(members):
                log("SOURCE_MEMBER_PROGRESS", members_read=member_index, total_members=len(members), objects_extracted=object_number, decoded_mb=round(decoded_bytes / 1048576, 2), latest_member=info.filename, objects_in_member=found_in_member)
    if not records: raise ValueError("No NAV objects were extracted from TXT members")
    records.sort(key=lambda row: (row["type"].casefold(), row["id"], row["path"]))
    manifest = {"schema_version": FORMAT_VERSION, "cache_kind": "nav-source-object-snapshot", "source_sha256": actual_sha, "source_commit_sha": commit_sha, "source_archive": source.as_posix(), "source_archive_size_bytes": source.stat().st_size, "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "txt_member_count": txt_members, "object_count": len(records), "object_counts_by_type": dict(sorted(counts.items(), key=lambda item: item[0].casefold())), "decoded_source_bytes": decoded_bytes, "objects": records, "complete": True}
    temporary = cache_dir / "manifest.json.tmp"
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(cache_dir / "manifest.json")
    log("SNAPSHOT_BUILD_COMPLETE", object_count=len(records), txt_member_count=txt_members, object_counts_by_type=manifest["object_counts_by_type"], cache_bytes=sum(row["size_bytes"] for row in records), elapsed_seconds=round(time.perf_counter() - started, 2), manifest=str(cache_dir / "manifest.json"))
def verify(cache_dir: Path, expected_sha: str) -> None:
    manifest_path = cache_dir / "manifest.json"
    if not manifest_path.is_file(): raise FileNotFoundError(f"Snapshot manifest is missing: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != FORMAT_VERSION: raise ValueError("Unsupported NAV source-object cache schema version")
    if manifest.get("cache_kind") != "nav-source-object-snapshot" or manifest.get("complete") is not True: raise ValueError("Snapshot manifest is incomplete or has an unexpected cache kind")
    if manifest.get("source_sha256") != expected_sha: raise ValueError(f"Snapshot source SHA mismatch: expected {expected_sha}, got {manifest.get('source_sha256')}")
    objects = manifest.get("objects")
    if not isinstance(objects, list) or len(objects) != manifest.get("object_count"): raise ValueError("Snapshot object count does not match its manifest")
    seen = set()
    for index, record in enumerate(objects, start=1):
        identity = (str(record.get("type", "")).casefold(), int(record.get("id", -1)))
        if identity in seen: raise ValueError(f"Duplicate object identity in manifest: {identity}")
        seen.add(identity); relative = Path(str(record.get("path", "")))
        if relative.is_absolute() or ".." in relative.parts: raise ValueError(f"Unsafe object path in manifest: {relative}")
        path = cache_dir / relative
        if not path.is_file(): raise FileNotFoundError(f"Cached object is missing: {relative}")
        payload = path.read_bytes()
        if len(payload) != record.get("size_bytes"): raise ValueError(f"Cached object size mismatch: {relative}")
        if hashlib.sha256(payload).hexdigest() != record.get("sha256"): raise ValueError(f"Cached object checksum mismatch: {relative}")
        if index == 1 or index % 500 == 0 or index == len(objects): log("CACHE_VERIFY_PROGRESS", objects_verified=index, total_objects=len(objects))
    if not objects: raise ValueError("Snapshot contains no NAV objects")
    log("CACHE_VERIFY_COMPLETE", source_sha256=expected_sha, object_count=len(objects), txt_member_count=manifest.get("txt_member_count"), object_counts_by_type=manifest.get("object_counts_by_type"))
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__); sub = parser.add_subparsers(dest="command", required=True)
    bp = sub.add_parser("build"); bp.add_argument("--source", type=Path, required=True); bp.add_argument("--cache-dir", type=Path, required=True); bp.add_argument("--expected-source-sha256", required=True); bp.add_argument("--source-commit-sha", default="")
    vp = sub.add_parser("verify"); vp.add_argument("--cache-dir", type=Path, required=True); vp.add_argument("--expected-source-sha256", required=True)
    args = parser.parse_args()
    if args.command == "build": build(args.source, args.cache_dir, args.expected_source_sha256, args.source_commit_sha)
    else: verify(args.cache_dir, args.expected_source_sha256)
    return 0
if __name__ == "__main__": raise SystemExit(main())
