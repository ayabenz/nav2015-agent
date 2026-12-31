"""Read-only lazy access to a sealed native-candidate ZIP.

The source ZIP remains immutable on its mounted volume. Only the validated
catalog is cached on the container's ephemeral disk; one candidate SQLite is
materialized per request, verified against the catalog, then deleted.
"""
from __future__ import annotations

from contextlib import contextmanager
from collections import OrderedDict
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile
import threading
import zipfile

_LOCK = threading.Lock()
_STORES = {}
_ROOTS = {}
# Verified read-only cache on ephemeral disk, scoped to each immutable catalog.
_CACHE = OrderedDict()
_CACHE_LOCK = threading.RLock()
_CACHE_MAX_FILES = 8
_CACHE_MAX_BYTES = 128 * 1024 * 1024
_CACHE_MAX_MEMBER_BYTES = 32 * 1024 * 1024


def _evict_locked():
    total = sum(entry["size"] for entry in _CACHE.values())
    for key, entry in list(_CACHE.items()):
        if len(_CACHE) <= _CACHE_MAX_FILES and total <= _CACHE_MAX_BYTES:
            break
        if entry["active"]:
            continue
        _CACHE.pop(key)
        total -= entry["size"]
        shutil.rmtree(entry["directory"], ignore_errors=True)


def cache_diagnostics() -> dict:
    with _CACHE_LOCK:
        return {"cached_files": len(_CACHE),
                "cached_bytes": sum(entry["size"] for entry in _CACHE.values()),
                "max_files": _CACHE_MAX_FILES, "max_bytes": _CACHE_MAX_BYTES}



class EvidenceIntegrityError(ValueError):
    """An immutable native/source artifact failed integrity checks.

    This is not an invalid model-supplied NAV identifier.
    """


def _digest_file(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _extract_member(zf: zipfile.ZipFile, member: str, destination: Path,
                    expected_size: int, expected_sha: str) -> None:
    info = zf.getinfo(member)
    if info.file_size != expected_size or not (0 <= info.file_size <= 1024 * 1024 * 1024):
        raise EvidenceIntegrityError("Sealed native SQLite size mismatch or unbounded member")
    digest = hashlib.sha256()
    with zf.open(info) as source, destination.open("wb") as output:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
            output.write(chunk)
    if digest.hexdigest() != expected_sha:
        destination.unlink(missing_ok=True)
        raise EvidenceIntegrityError("Sealed native SQLite SHA-256 mismatch")


def _candidate_archives():
    explicit = os.environ.get("NAV_CANDIDATE_ARCHIVE_PATH")
    if explicit:
        return [Path(explicit)]
    mount = os.environ.get("RAILWAY_VOLUME_MOUNT_PATH")
    if not mount or not Path(mount).is_dir():
        return []
    # A fixed bound prevents arbitrary archive discovery outside the volume.
    return sorted(Path(mount).glob("*.zip"))[:10]


def _locate_archive():
    found = []
    for candidate in _candidate_archives():
        if not candidate.is_file() or candidate.is_symlink():
            continue
        try:
            with zipfile.ZipFile(candidate) as zf:
                names = set(zf.namelist())
                suffix = "native-candidates/catalog.sqlite"
                for member in names:
                    if not member.endswith(suffix):
                        continue
                    prefix = member[:-len("catalog.sqlite")]
                    if prefix + "receipt.json" in names:
                        found.append((candidate.resolve(), prefix))
        except (OSError, zipfile.BadZipFile):
            continue
    if len(found) > 1:
        raise ValueError("Ambiguous sealed native catalogs: explicit archive selection required")
    return found[0] if found else None


def _validate_catalog(catalog: Path, receipt: dict, archive: zipfile.ZipFile,
                      prefix: str) -> None:
    if (receipt.get("mcp_projection_version") != 2
            or type(receipt.get("candidate_count")) is not int
            or receipt["candidate_count"] <= 0
            or receipt.get("indexed_candidates") != receipt["candidate_count"]
            or receipt.get("catalog_sha256") != _digest_file(catalog)):
        raise EvidenceIntegrityError("Sealed native receipt or catalog SHA-256 mismatch")

    # The deployed original NAV/BPR generation must agree with the sealed
    # artifact. Never activate a catalog from an unrelated producer/source.
    bpr_file = Path("reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json")
    if not bpr_file.is_file():
        raise ValueError("Original BPR generation receipt is unavailable")
    bpr = json.loads(bpr_file.read_text(encoding="utf-8"))
    if (receipt.get("producer_run_id") != bpr.get("producer_run_id")
            or receipt.get("source_sha") != bpr.get("source_sha")):
        raise EvidenceIntegrityError("Sealed native catalog source/provenance disagrees with deployed BPR")
    detail_prefix = prefix + "candidates/"
    files = [
        info for info in archive.infolist()
        if info.filename.startswith(detail_prefix)
        and info.filename.endswith(".sqlite") and not info.is_dir()
    ]
    if len(files) != receipt["candidate_count"]:
        raise EvidenceIntegrityError("Sealed archive does not contain the complete candidate inventory")
    with sqlite3.connect(catalog.resolve().as_uri() + "?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        if db.execute("PRAGMA integrity_check").fetchone() != ("ok",):
            raise EvidenceIntegrityError("Sealed native catalog SQLite integrity check failed")
        names = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not {"candidates", "symbols", "fields", "symbols_fts"} <= names:
            raise EvidenceIntegrityError("Sealed native catalog schema is incomplete")
        if db.execute("SELECT count(*) FROM candidates").fetchone()[0] != receipt["candidate_count"]:
            raise EvidenceIntegrityError("Sealed native catalog candidate count mismatch")
        if db.execute(
            "SELECT count(*) FROM candidates WHERE source_sha IS NULL OR source_sha != ? "
            "OR analysis_fingerprint IS NULL OR analysis_fingerprint != ?",
            (bpr["source_sha"], bpr["analysis_fingerprint"]),
        ).fetchone()[0]:
            raise EvidenceIntegrityError("Sealed native catalog contains mixed source/analysis generations")


def catalog_root() -> Path | None:
    """Return an ephemeral catalog root only after immutable provenance checks."""
    located = _locate_archive()
    if located is None:
        return None
    archive, prefix = located
    stat = archive.stat()
    key = (str(archive), stat.st_size, stat.st_mtime_ns, prefix)
    with _LOCK:
        existing = _STORES.get(key)
        if existing and (existing["root"] / "catalog.sqlite").is_file():
            return existing["root"]
        root = Path(tempfile.mkdtemp(prefix="nav-mcp-verified-catalog-"))
        try:
            with zipfile.ZipFile(archive) as zf:
                member = prefix + "catalog.sqlite"
                receipt_member = prefix + "receipt.json"
                receipt_info = zf.getinfo(receipt_member)
                if receipt_info.file_size > 1024 * 1024:
                    raise ValueError("Sealed native receipt is oversized")
                receipt = json.loads(zf.read(receipt_member))
                expected = zf.getinfo(member)
                if expected.file_size > 256 * 1024 * 1024:
                    raise ValueError("Sealed native catalog is oversized")
                _extract_member(
                    zf, member, root / "catalog.sqlite",
                    expected.file_size, receipt["catalog_sha256"],
                )
                _validate_catalog(root / "catalog.sqlite", receipt, zf, prefix)
            store = {"root": root, "archive": archive, "prefix": prefix,
                     "candidate_count": receipt["candidate_count"],
                     "producer_run_id": receipt["producer_run_id"],
                     "catalog_sha256": receipt["catalog_sha256"]}
            _STORES[key] = store
            _ROOTS[str(root)] = store
            return root
        except BaseException:
            shutil.rmtree(root, ignore_errors=True)
            raise


@contextmanager
def candidate_file(root: Path, relative: Path, expected_size: int, expected_sha: str):
    """Yield a validated native SQLite path; delete transient extracted files."""
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError("Unsafe native candidate path")
    store = _ROOTS.get(str(root))
    if store is None:
        path = (root / relative).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            raise ValueError("Missing immutable candidate file")
        stat = path.stat()
        if stat.st_size != expected_size or _digest_file(path) != expected_sha:
            raise EvidenceIntegrityError("Native candidate SHA-256 mismatch")
        yield path
        return
    member = store["prefix"] + relative.as_posix()
    if expected_size <= _CACHE_MAX_MEMBER_BYTES:
        key = (str(root.resolve()), relative.as_posix(), expected_size, expected_sha)
        with _CACHE_LOCK:
            cached = _CACHE.get(key)
            if cached is not None:
                file_path = Path(cached["path"])
                # Rehash even on warm reads; reusing a corrupted file is forbidden.
                if (not file_path.is_file() or file_path.stat().st_size != expected_size
                        or _digest_file(file_path) != expected_sha):
                    raise EvidenceIntegrityError("Verified candidate cache SHA-256 mismatch")
                cached["active"] += 1
                _CACHE.move_to_end(key)
        if cached is not None:
            try:
                yield Path(cached["path"])
            finally:
                with _CACHE_LOCK:
                    cached["active"] -= 1
                    _evict_locked()
            return

        # Concurrent independent misses are never serialized on unzip work.
        directory = tempfile.mkdtemp(prefix="nav-mcp-verified-candidate-")
        file_path = Path(directory) / "candidate.sqlite"
        retained = False
        try:
            with zipfile.ZipFile(store["archive"]) as zf:
                if member not in zf.namelist():
                    raise ValueError("Native candidate missing from sealed archive")
                _extract_member(zf, member, file_path, expected_size, expected_sha)
            file_path.chmod(0o400)
            with _CACHE_LOCK:
                cached = _CACHE.get(key)
                if cached is None:
                    cached = {"directory": directory, "path": str(file_path),
                              "size": expected_size, "active": 0}
                    _CACHE[key] = cached
                    retained = True
                else:
                    existing = Path(cached["path"])
                    if (not existing.is_file() or existing.stat().st_size != expected_size
                            or _digest_file(existing) != expected_sha):
                        raise EvidenceIntegrityError("Verified candidate cache SHA-256 mismatch")
                cached["active"] += 1
                _CACHE.move_to_end(key)
                _evict_locked()
            try:
                yield Path(cached["path"])
            finally:
                with _CACHE_LOCK:
                    cached["active"] -= 1
                    _evict_locked()
        finally:
            if not retained:
                shutil.rmtree(directory, ignore_errors=True)
        return

    # Very large candidate files remain ephemeral, one request at a time.
    with tempfile.TemporaryDirectory(prefix="nav-mcp-candidate-") as directory:
        target = Path(directory) / "candidate.sqlite"
        with zipfile.ZipFile(store["archive"]) as zf:
            if member not in zf.namelist():
                raise ValueError("Native candidate missing from sealed archive")
            _extract_member(zf, member, target, expected_size, expected_sha)
        yield target


def catalog_provenance(root: Path) -> dict:
    store = _ROOTS.get(str(root))
    return ({
        "storage_mode": "sealed_zip_lazy",
        "candidate_count": store["candidate_count"],
        "producer_run_id": store["producer_run_id"],
        "catalog_sha256": store["catalog_sha256"],
    } if store is not None else {"storage_mode": "directory"})
