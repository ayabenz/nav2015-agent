"""Staging-only authenticated, resumable knowledge transfer; no production endpoints.

A public runtime image contains NO NAV data. GitHub Actions sends a sealed
ZIP in bounded chunks over HTTPS with the existing staging-only static bearer.
Only a fully verified generation can become visible to MCP readers.
"""
from __future__ import annotations

import fcntl
import hashlib
import json
import os
import re
import shutil
import sqlite3
import tempfile
import threading
import time
import zipfile
from pathlib import Path

MAX_ARCHIVE = 1024 * 1024 * 1024
MAX_CHUNK = 4 * 1024 * 1024
MAX_EXPANDED = 3 * 1024 * 1024 * 1024
EXPECTED_PRODUCER = 50504606182
EXPECTED_CATALOG_SHA = "0d5ca5b0f4af10fc87edc51fb89faaa24387fa53f4898a9f55f33935809272ee"
EXPECTED_SOURCE_ZIP = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
PROCESSES = ("sales_order","purchase_order","warehouse","sales_return","p2b",
             "purchase_return","general_journal","cross_cutting")
SHA = re.compile(r"^[a-f0-9]{64}$")


def storage():
    base = Path(os.environ.get("NAV_STAGING_KNOWLEDGE_VOLUME", "/tmp/nav-knowledge")).resolve()
    if not base.is_dir() and _archive_volume() is not None:
        base.mkdir(parents=True, exist_ok=True)
    if not base.is_dir():
        raise ValueError("staging volume missing")
    return base


def _transfer_dir(base: Path) -> Path:
    """Keep the incoming ZIP off the persistent volume to avoid double occupancy."""
    scratch = Path(os.environ.get(
        "NAV_STAGING_UPLOAD_SCRATCH", "/tmp/nav-mcp-staging-transfers")).resolve()
    if scratch == base or scratch.is_relative_to(base):
        raise ValueError("transfer scratch must not reside inside persistent knowledge volume")
    scratch.mkdir(parents=True, exist_ok=True)
    return scratch


_RECOVERY_LOCK = threading.Lock()
_RECOVERY_RETRY_AT = 0.0


def _archive_volume() -> Path | None:
    """Optional staging-only sealed knowledge cache; never create a fake mount."""
    setting = os.environ.get("NAV_STAGING_ARCHIVE_VOLUME", "").strip()
    if not setting:
        return None
    path = Path(setting).resolve()
    if not path.is_dir():
        raise ValueError("staging_archive_volume_not_mounted")
    return path


def _archive_cache_location(volume: Path) -> tuple[Path, Path]:
    return volume / "sealed-active.zip", volume / "sealed-active.json"


def _archive_cache_receipt(volume: Path):
    bundle, metadata = _archive_cache_location(volume)
    if not bundle.is_file() or not metadata.is_file():
        return None
    record = json.loads(metadata.read_text())
    if (record.get("cache_kind") != "staging-verified-private-archive-v1"
            or not SHA.fullmatch(record.get("sha256", ""))
            or record.get("bytes") != bundle.stat().st_size
            or not 0 < bundle.stat().st_size <= MAX_ARCHIVE):
        raise ValueError("invalid_persistent_archive_receipt")
    return bundle, record["sha256"]


def _expanded_archive_fingerprints(path: Path) -> tuple[tuple[str, int, str], ...]:
    """Checksum each expanded member in streaming chunks (never the full ZIP in RAM)."""
    result, total = [], 0
    with zipfile.ZipFile(path) as zf:
        members = [item for item in zf.infolist() if not item.is_dir()]
        if len(members) > 10000:
            raise ValueError("legacy_archive_member_limit")
        for item in members:
            total += item.file_size
            if total > MAX_EXPANDED:
                raise ValueError("legacy_archive_expansion_limit")
            name = Path(item.filename)
            if name.is_absolute() or ".." in name.parts:
                raise ValueError("legacy_archive_unsafe_name")
            h = hashlib.sha256()
            with zf.open(item) as stream:
                for block in iter(lambda: stream.read(1024 * 1024), b""):
                    h.update(block)
            result.append((item.filename, item.file_size, h.hexdigest()))
    return tuple(sorted(result))


def _legacy_transfer_candidates(volume: Path) -> list[Path]:
    folder = volume / "transfers"
    if not folder.is_dir():
        return []
    return [p for p in sorted(folder.glob("*.zip"))[:4]
            if SHA.fullmatch(p.stem) and p.is_file()]


def _persist_verified_archive(artifact: Path, digest: str) -> str:
    """Cache exactly one sealed ZIP. Never destroy previous immutable bytes."""
    volume = _archive_volume()
    if volume is None:
        return "not_configured"
    current = _archive_cache_receipt(volume)
    if current:
        old, old_sha = current
        if (_sha(old) == old_sha and
                _uploaded_receipt_digests(old) == _uploaded_receipt_digests(artifact)):
            return "verified_existing_exact_generation"
        raise ValueError("different_archive_generation_requires_additional_storage")
    file, metadata = _archive_cache_location(volume)
    if file.exists() or metadata.exists():
        raise ValueError("incomplete_persistent_archive_receipt")
    # Old Trial importer saved full verified transfer ZIPs on the attached
    # volume. Migrate only if *every decompressed member and checksum* equals
    # the currently verified canonical upload. Never erase unmatched legacy data.
    for legacy in _legacy_transfer_candidates(volume):
        if _uploaded_receipt_digests(legacy) != _uploaded_receipt_digests(artifact):
            continue
        if _sha(legacy) != legacy.stem:
            continue
        if _expanded_archive_fingerprints(legacy) != _expanded_archive_fingerprints(artifact):
            continue
        os.replace(legacy, file)
        metadata.write_text(json.dumps({
            "cache_kind": "staging-verified-private-archive-v1",
            "sha256": legacy.stem, "bytes": file.stat().st_size,
            "producer_run_id": EXPECTED_PRODUCER,
            "catalog_sha256": EXPECTED_CATALOG_SHA,
        }, sort_keys=True))
        return "legacy_verified_archive_adopted"
    available = shutil.disk_usage(volume).free
    if available < artifact.stat().st_size + 30 * 1024 * 1024:
        raise ValueError("persistent_archive_capacity_insufficient")
    pending = volume / (".sealed-" + digest + ".part")
    try:
        with artifact.open("rb") as src, pending.open("xb") as dst:
            shutil.copyfileobj(src, dst, 1024 * 1024)
            dst.flush()
            os.fsync(dst.fileno())
        if _sha(pending) != digest:
            raise ValueError("persistent_archive_checksum_mismatch")
        os.replace(pending, file)
        meta_tmp = volume / (".receipt-" + digest + ".part")
        meta_tmp.write_text(json.dumps({
            "cache_kind": "staging-verified-private-archive-v1",
            "sha256": digest, "bytes": file.stat().st_size,
            "producer_run_id": EXPECTED_PRODUCER, "catalog_sha256": EXPECTED_CATALOG_SHA,
        }, sort_keys=True))
        os.replace(meta_tmp, metadata)
        return "sealed_archive_persisted"
    finally:
        pending.unlink(missing_ok=True)


def _restore_archive_volume(base: Path) -> None:
    """Restore verified private source in ephemeral workspace, not public image."""
    volume = _archive_volume()
    if volume is None:
        return
    entry = _archive_cache_receipt(volume)
    if entry is None:
        return
    artifact, digest = entry
    generations = base / "generations"
    generations.mkdir(parents=True, exist_ok=True)
    with (base / ".restore.lock").open("a+b") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        if _current(base) is not None:
            return
        if _sha(artifact) != digest:
            raise ValueError("sealed_archive_checksum_mismatch")
        target = generations / digest
        if not target.is_dir():
            staging = Path(tempfile.mkdtemp(prefix=".restore-", dir=generations))
            try:
                _extract_sealed(artifact, staging)
                verified = _verify(staging)
                (staging / "import-receipt.json").write_text(json.dumps({
                    **verified, "archive_sha256": digest}, sort_keys=True))
                staging.rename(target)
            except BaseException:
                shutil.rmtree(staging, ignore_errors=True)
                raise
        else:
            _verify(target)
        link = base / (".current-" + digest)
        link.symlink_to(target)
        os.replace(link, base / "current")


def _recover_in_thread(base: Path) -> None:
    # Never leak private source or bearer in logs.
    try:
        _restore_archive_volume(base)
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, sqlite3.DatabaseError):
        pass


def _begin_staging_recovery(base: Path) -> None:
    global _RECOVERY_RETRY_AT
    if not os.environ.get("NAV_STAGING_ARCHIVE_VOLUME"):
        return
    with _RECOVERY_LOCK:
        now = time.monotonic()
        if now < _RECOVERY_RETRY_AT:
            return
        _RECOVERY_RETRY_AT = now + 120
        threading.Thread(target=_recover_in_thread, args=(base,), daemon=True,
                         name="nav-staging-sealed-knowledge-restore").start()


def _sha(path):
    with open(path, "rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _verify(root):
    native = root / "knowledge/native-candidates"
    if (native / "internal").exists():
        raise ValueError("internal worker references prohibited")
    receipt = json.loads((native / "receipt.json").read_text())
    bpr = json.loads((root / "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json").read_text())
    if (receipt.get("producer_run_id") != EXPECTED_PRODUCER
            or receipt.get("candidate_count") != 785
            or receipt.get("indexed_candidates") != 785
            or receipt.get("accepted_checkpoints") != 32
            or receipt.get("mcp_projection_version") != 2
            or receipt.get("catalog_sha256") != EXPECTED_CATALOG_SHA
            or _sha(native / "catalog.sqlite") != EXPECTED_CATALOG_SHA
            or bpr.get("producer_run_id") != EXPECTED_PRODUCER
            or set(bpr.get("reports", {})) != set(PROCESSES)
            or bpr.get("source_zip_sha256") != EXPECTED_SOURCE_ZIP):
        raise ValueError("candidate/BPR canonical provenance mismatch")
    if _sha(root / "data/input/datascrip/datascrip.zip") != EXPECTED_SOURCE_ZIP:
        raise ValueError("original NAV source checksum mismatch")
    graph = root / "data/depgraph/datascrip/depgraph.db"
    graph_manifest = json.loads((graph.parent / "depgraph_manifest.json").read_text())
    if (graph_manifest.get("schema_version") != 1
            or graph_manifest.get("source_zip_sha256") != EXPECTED_SOURCE_ZIP
            or _sha(graph) != graph_manifest.get("graph_sha256")):
        raise ValueError("incompatible dependency graph")
    search = root / "data/search/datascrip/search.db"
    search_manifest = json.loads((search.parent / "knowledge_index_manifest.json").read_text())
    if (search_manifest.get("source_zip_sha256") != EXPECTED_SOURCE_ZIP
            or _sha(search) != search_manifest.get("index_sha256")):
        raise ValueError("incompatible symbol index")
    with sqlite3.connect(search.as_uri() + "?mode=ro", uri=True) as db:
        if db.execute("SELECT COUNT(*) FROM symbols WHERE kind='object'").fetchone()[0] < 4000:
            raise ValueError("symbol index incomplete")
    for process in PROCESSES:
        path = root / "reports/datascrip/business_process/verified_aggregate_bpr/reconstructed" / (process + ".md")
        if _sha(path) != bpr["reports"][process]:
            raise ValueError("verified BPR report mismatch: " + process)
    with sqlite3.connect((native / "catalog.sqlite").as_uri() + "?mode=ro", uri=True) as db:
        if db.execute("PRAGMA integrity_check").fetchone() != ("ok",):
            raise ValueError("catalog integrity check failed")
        rows = db.execute("SELECT detail_path,detail_sha256,detail_bytes FROM candidates").fetchall()
        if len(rows) != 785:
            raise ValueError("missing candidates")
    for rel, sha, size in rows:
        relative = Path(rel)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("unsafe candidate path")
        path = (native / relative).resolve()
        if not path.is_relative_to(native.resolve()) or path.stat().st_size != size or _sha(path) != sha:
            raise ValueError("native candidate checksum mismatch: " + str(rel))
    return {"status":"verified","producer_run_id":EXPECTED_PRODUCER,
            "catalog_sha256":EXPECTED_CATALOG_SHA,"candidate_count":785,"bpr_count":8}


def _extract_sealed(archive, output):
    count, total = 0, 0
    allowed = ("knowledge/native-candidates/", "data/", "reports/")
    with zipfile.ZipFile(archive) as zf:
        for item in zf.infolist():
            if item.is_dir():
                continue
            rel = Path(item.filename)
            if (not any(item.filename.startswith(prefix) for prefix in allowed)
                    or rel.is_absolute() or ".." in rel.parts or len(rel.parts) > 25):
                raise ValueError("unsafe archive member")
            if (item.external_attr >> 16) & 0o170000 == 0o120000:
                raise ValueError("symlink prohibited in archive")
            count += 1
            total += item.file_size
            if count > 10000 or total > MAX_EXPANDED:
                raise ValueError("archive extraction budget exceeded")
            dest = (output / rel).resolve()
            if not dest.is_relative_to(output.resolve()):
                raise ValueError("archive path escape")
            dest.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(item) as source, open(dest, "xb") as target:
                shutil.copyfileobj(source, target, length=1024 * 1024)


# These immutable receipts cover the catalog, BPR, graph and symbol-index
# generations. Reusing an already-verified active generation must be an
# *exact receipt match*, not merely a matching company name or source ZIP.
RECEIPT_MEMBERS = (
    "knowledge/native-candidates/receipt.json",
    "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json",
    "data/depgraph/datascrip/depgraph_manifest.json",
    "data/search/datascrip/knowledge_index_manifest.json",
)


def _generation_receipt_digests(root: Path) -> tuple[str, ...]:
    return tuple(hashlib.sha256((root / name).read_bytes()).hexdigest()
                 for name in RECEIPT_MEMBERS)


def _uploaded_receipt_digests(archive: Path) -> tuple[str, ...]:
    with zipfile.ZipFile(archive) as zf:
        return tuple(hashlib.sha256(zf.read(name)).hexdigest()
                     for name in RECEIPT_MEMBERS)


def _current(base):
    current = base / "current"
    if not current.is_symlink():
        return None
    path = current.resolve()
    if not path.is_relative_to((base / "generations").resolve()):
        raise ValueError("invalid active generation link")
    return path if path.is_dir() else None


def current_ready():
    try:
        active = _current(storage())
        if active is None:
            _begin_staging_recovery(storage())
            return False
        return bool((active / "knowledge/native-candidates/catalog.sqlite").is_file()
                    and (active / "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json").is_file())
    except (OSError, ValueError):
        return False


def _headers(scope):
    return {k.decode("latin1").lower():v.decode("latin1") for k,v in scope.get("headers",[])}


async def _send(send, status, data):
    body = json.dumps(data, separators=(",",":")).encode()
    await send({"type":"http.response.start","status":status,"headers":[
        (b"content-type",b"application/json"),
        (b"content-length",str(len(body)).encode()),
        (b"cache-control",b"no-store")]})
    await send({"type":"http.response.body","body":body})


async def handle(scope, receive, send):
    """Called only after static bearer authentication and staging flag guard."""
    method = scope.get("method")
    path = scope.get("path")
    headers = _headers(scope)
    digest = headers.get("x-nav-archive-sha256","")
    try:
        base = storage()
        if not SHA.fullmatch(digest):
            raise ValueError("invalid archive identity")
        transfer = _transfer_dir(base)
        artifact = transfer / (digest + ".zip")
        with open(transfer / ".lock", "a+b") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            if method == "GET" and path == "/_nav/staging/status":
                current = _current(base)
                volume = _archive_volume()
                cached = _archive_cache_receipt(volume) if volume else None
                return await _send(send, 200, {
                    "offset":artifact.stat().st_size if artifact.exists() else 0,
                    "active":bool(current),
                    "catalog_sha256":EXPECTED_CATALOG_SHA if current else None,
                    "persistent_archive_mounted":volume is not None,
                    "persistent_archive_cached":cached is not None,
                    "legacy_transfer_candidates":len(_legacy_transfer_candidates(volume)) if volume else 0,
                    "persistent_archive_free_bytes":(
                        shutil.disk_usage(volume).free if volume else None)})
            if method == "POST" and path == "/_nav/staging/chunk":
                total = int(headers.get("x-nav-archive-size","-1"))
                offset = int(headers.get("x-nav-offset","-1"))
                if total <= 0 or total > MAX_ARCHIVE or offset < 0:
                    raise ValueError("invalid length/offset")
                previous = artifact.stat().st_size if artifact.exists() else 0
                if previous != offset:
                    return await _send(send,409,{"error":"offset_mismatch","offset":previous})
                received = 0
                with open(artifact,"ab") as dest:
                    while True:
                        event = await receive()
                        if event.get("type") == "http.disconnect":
                            raise ValueError("upload disconnected")
                        part = event.get("body",b"")
                        received += len(part)
                        if received > MAX_CHUNK or offset + received > total:
                            raise ValueError("upload chunk limit exceeded")
                        dest.write(part)
                        if not event.get("more_body",False):
                            break
                    dest.flush()
                    os.fsync(dest.fileno())
                return await _send(send,200,{"offset":offset+received})
            if method == "POST" and path == "/_nav/staging/finalize":
                if not artifact.is_file() or artifact.stat().st_size > MAX_ARCHIVE or _sha(artifact) != digest:
                    raise ValueError("incomplete or corrupted archive")
                generations = base / "generations"
                generations.mkdir(parents=True, exist_ok=True)
                target = generations / digest
                # A different ZIP compression timestamp must never duplicate
                # an already accepted 785/8 generation on a limited volume.
                # Check all four exact generation receipts and independently
                # verify the active files before reuse. Incompatible content
                # still follows immutable new-generation staging below.
                active = _current(base)
                if active and _generation_receipt_digests(active) == _uploaded_receipt_digests(artifact):
                    result = _verify(active)
                    cache_state = _persist_verified_archive(artifact, digest)
                    artifact.unlink(missing_ok=True)
                    return await _send(send, 200, {
                        **result, "active": True, "reused_verified_generation": True,
                        "persistent_cache": cache_state})
                if not target.is_dir():
                    staging = Path(tempfile.mkdtemp(prefix=".staging-",dir=generations))
                    try:
                        _extract_sealed(artifact,staging)
                        result = _verify(staging)
                        (staging / "import-receipt.json").write_text(json.dumps(
                            {**result,"archive_sha256":digest},sort_keys=True))
                        staging.rename(target)
                    except BaseException:
                        shutil.rmtree(staging,ignore_errors=True)
                        raise
                else:
                    result = _verify(target)
                cache_state = _persist_verified_archive(artifact, digest)
                link = base / (".current-" + digest)
                link.symlink_to(target)
                os.replace(link,base / "current")
                artifact.unlink(missing_ok=True)
                return await _send(send,200,{
                    **result,"active":True,"persistent_cache":cache_state})
        return await _send(send,405,{"error":"method_not_allowed"})
    except (OSError,ValueError,KeyError,zipfile.BadZipFile,sqlite3.DatabaseError) as exc:
        return await _send(send,422,{"error":type(exc).__name__})
