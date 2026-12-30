"""Fetch verified proprietary NAV data from an authenticated Railway S3 bucket.

The PUBLIC image contains this generic adapter, never original NAV source/SQLite.
A sealed native ZIP is retained for per-candidate lazy loading; do NOT extract
its candidate SQLite members into Railway Free's 1 GB ephemeral filesystem.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import tempfile
import zipfile

SCHEMA = "nav-private-evidence-bucket-v1"
PREFIX = "nav2015/"
MAX_ARCHIVE_BYTES = 700_000_000
MAX_EXTRACTED_BYTES = 300_000_000
# The complete sealed ZIP remains private in the bucket and is available for
# lazy Native Candidate reads; only immediately-consumed runtime indexes are
# extracted to fit Railway Free's ephemeral storage budget.
RUNTIME_FILES = (
    "data/input/datascrip/datascrip.zip",
    "data/search/datascrip/search.db",
    "data/search/datascrip/knowledge_index_manifest.json",
    "data/depgraph/datascrip/depgraph.db",
    "data/depgraph/datascrip/depgraph_manifest.json",
    "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json",
    "reports/datascrip/business_process/reconstruction_state.json",
    "reports/datascrip/business_process/candidate_manifest.json",
    "reports/datascrip/business_process/canonical_evidence_manifest.json",
)
REQUIRED = (
    "data/input/datascrip/datascrip.zip",
    "data/search/datascrip/search.db",
    "data/depgraph/datascrip/depgraph.db",
    "data/depgraph/datascrip/depgraph_manifest.json",
    "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json",
)


def digest(path: Path) -> str:
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def _client():
    import boto3
    from botocore.config import Config
    needed = ("NAV_EVIDENCE_BUCKET_ENDPOINT", "NAV_EVIDENCE_BUCKET_NAME",
              "NAV_EVIDENCE_BUCKET_ACCESS_KEY_ID", "NAV_EVIDENCE_BUCKET_SECRET_ACCESS_KEY")
    missing = [name for name in needed if not os.environ.get(name)]
    if missing:
        raise RuntimeError("Private bucket connection incomplete: " + ", ".join(missing))
    endpoint = os.environ["NAV_EVIDENCE_BUCKET_ENDPOINT"]
    if not endpoint.startswith("https://"):
        raise ValueError("Private bucket must use HTTPS")
    return boto3.client(
        "s3", endpoint_url=endpoint, region_name=os.environ.get("NAV_EVIDENCE_BUCKET_REGION", "auto"),
        aws_access_key_id=os.environ["NAV_EVIDENCE_BUCKET_ACCESS_KEY_ID"],
        aws_secret_access_key=os.environ["NAV_EVIDENCE_BUCKET_SECRET_ACCESS_KEY"],
        config=Config(s3={"addressing_style": "virtual"}, retries={"max_attempts": 3}),
    )


def _download(client, bucket: str, key: str, target: Path,
              expected_sha: str, expected_bytes: int, *, max_size=MAX_ARCHIVE_BYTES):
    if not (key.startswith(PREFIX + "generations/") and ".." not in PurePosixPath(key).parts):
        raise ValueError("Unsafe or mutable private bucket object key")
    if not (0 < expected_bytes <= max_size):
        raise ValueError("Private evidence size exceeds bounded resource budget")
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(target.name + ".partial")
    temporary.unlink(missing_ok=True)
    value = hashlib.sha256()
    total = 0
    try:
        response = client.get_object(Bucket=bucket, Key=key)
        with temporary.open("wb") as out:
            for chunk in response["Body"].iter_chunks(chunk_size=1024 * 1024):
                if not chunk:
                    continue
                total += len(chunk)
                if total > expected_bytes or total > max_size:
                    raise ValueError("Private bucket object exceeds verified size")
                value.update(chunk)
                out.write(chunk)
        if total != expected_bytes or value.hexdigest() != expected_sha:
            raise ValueError("Private bucket evidence SHA-256 / byte size mismatch")
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)


def _extract_sealed(archive: Path, root: Path):
    total = 0
    seen: set[str] = set()
    with zipfile.ZipFile(archive) as zf:
        for member in zf.infolist():
            if member.is_dir():
                continue
            name = member.filename
            path = PurePosixPath(name)
            mode = member.external_attr >> 16 & 0o170000
            if (name in seen or path.is_absolute() or ".." in path.parts
                    or not name.startswith(("data/", "reports/", "knowledge/"))
                    or mode == 0o120000):
                raise ValueError("Unsafe or duplicate private archive member")
            seen.add(name)
            if name not in RUNTIME_FILES:
                continue
            total += member.file_size
            if total > MAX_EXTRACTED_BYTES:
                raise ValueError("Private NAV materialization exceeds Railway ephemeral disk budget")
            target = root.joinpath(*path.parts)
            if not target.resolve().is_relative_to(root.resolve()):
                raise ValueError("Unsafe private archive extraction path")
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(member) as reader, target.open("xb") as writer:
                shutil.copyfileobj(reader, writer, length=1024 * 1024)
        if not any(x.endswith("native-candidates/catalog.sqlite") for x in seen):
            raise ValueError("Sealed private archive lacks global Native SQLite catalog")
        if not any("native-candidates/candidates/" in x and x.endswith(".sqlite") for x in seen):
            raise ValueError("Sealed private archive lacks Native Candidate SQLite")
    for relative in REQUIRED:
        if not (root / relative).is_file():
            raise ValueError("Private NAV archive missing required evidence: " + relative)
    return {"unpacked_bytes": total, "private_archive_members": len(seen)}


def install(root: Path | None = None) -> dict:
    from verify_prebuilt_semantic import verify
    client = _client()
    bucket = os.environ["NAV_EVIDENCE_BUCKET_NAME"]
    body = client.get_object(Bucket=bucket, Key="nav2015/active.json")["Body"].read(32769)
    if len(body) > 32768:
        raise ValueError("Private evidence manifest exceeds bounded size")
    manifest = json.loads(body)
    if manifest.get("schema") != SCHEMA or manifest.get("status") != "VERIFIED":
        raise ValueError("Private evidence manifest not verified")
    expected = manifest.get("objects")
    if not isinstance(expected, dict) or set(expected) != {
        "sealed-active.zip", "source_body.db", "source_semantic.db",
        "source_semantic_manifest.json"}:
        raise ValueError("Private evidence manifest has incomplete payloads")
    root = Path(root or os.environ.get("NAV_PRIVATE_EVIDENCE_ROOT", "/tmp/nav2015-private")).absolute()
    if root.exists() and any(root.iterdir()):
        raise ValueError("Private evidence destination must be fresh and empty")
    root.mkdir(parents=True, exist_ok=True)
    archive = root / "sealed-active.zip"
    target_by_name = {
        "sealed-active.zip": archive,
        "source_body.db": root / "data/search/datascrip/source_body.db",
        "source_semantic.db": root / "data/search/datascrip/source_semantic.db",
        "source_semantic_manifest.json": root / "data/search/datascrip/source_semantic_manifest.json",
    }
    try:
        for name, dest in target_by_name.items():
            item = expected[name]
            _download(client, bucket, item["key"], dest,
                      item["sha256"], item["bytes"])
        extraction = _extract_sealed(archive, root)
        if digest(root / "data/input/datascrip/datascrip.zip") != manifest["source_sha256"]:
            raise ValueError("Sealed original NAV source mismatches semantic producer")
        verified = verify(root, expected_producer_commit=manifest["semantic_producer_commit"])
        if verified["status"] != "VERIFIED_PREBUILT_DATASCRIP_SOURCE_INDEX":
            raise ValueError("Private source and semantic generation not verified")
        import sqlite3
        graph = root / "data/depgraph/datascrip/depgraph.db"
        receipt = json.loads((graph.with_name("depgraph_manifest.json")).read_text())
        if (receipt.get("graph_sha256") != digest(graph)
                or receipt.get("source_zip_sha256") != verified["source_sha256"]):
            raise ValueError("Dependency graph does not match immutable original NAV source")
        with sqlite3.connect(f"file:{graph.as_posix()}?mode=ro", uri=True) as db:
            if db.execute("PRAGMA quick_check").fetchone() != ("ok",):
                raise ValueError("Dependency graph SQLite integrity failure")
        # The native candidate archive adapter verifies catalog SHA, producer,
        # fingerprints and candidate ZIP sha again at actual MCP tools/call.
        os.environ["NAV_CANDIDATE_ARCHIVE_PATH"] = str(archive)
        os.environ["NAV_PRIVATE_EVIDENCE_ROOT"] = str(root)
        return {"status": "VERIFIED", "root": str(root),
                "source_sha256": verified["source_sha256"],
                "units": verified["unit_count"], "vectors": verified["vector_count"],
                "archive_sha256": expected["sealed-active.zip"]["sha256"], **extraction}
    except BaseException:
        # Reject partially downloaded generations; never promote partial evidence.
        shutil.rmtree(root, ignore_errors=True)
        raise


if __name__ == "__main__":
    print(json.dumps(install(), sort_keys=True))
