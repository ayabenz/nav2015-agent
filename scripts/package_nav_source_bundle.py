"""Package the original NAV source archive with verified per-object files and indexes."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_and_verify_manifest(cache_dir: Path, expected_source_sha256: str | None = None) -> dict[str, Any]:
    manifest_path = cache_dir / "manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(f"Source-object manifest not found: {manifest_path}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema_version") != 2 or manifest.get("cache_kind") != "nav-source-object-snapshot":
        raise ValueError("Unsupported source-object cache manifest")
    if manifest.get("complete") is not True:
        raise ValueError("Source-object manifest is not marked complete")
    if expected_source_sha256 and manifest.get("source_sha256") != expected_source_sha256:
        raise ValueError("Source archive SHA-256 does not match the object-cache manifest")

    objects = manifest.get("objects")
    if not isinstance(objects, list) or not objects or len(objects) != manifest.get("object_count"):
        raise ValueError("Object list is empty or does not match manifest object_count")

    identities: set[tuple[str, int]] = set()
    for record in objects:
        identity = (str(record.get("type", "")).casefold(), int(record.get("id", -1)))
        if identity in identities:
            raise ValueError(f"Duplicate NAV object identity: {identity}")
        identities.add(identity)

        relative = PurePosixPath(str(record.get("path", "")))
        if relative.is_absolute() or ".." in relative.parts or not relative.parts or relative.parts[0] != "objects":
            raise ValueError(f"Unsafe object path in manifest: {relative}")
        source_file = cache_dir.joinpath(*relative.parts)
        if not source_file.is_file():
            raise FileNotFoundError(f"Object source is missing: {relative}")
        payload = source_file.read_bytes()
        if len(payload) != record.get("size_bytes") or sha256_bytes(payload) != record.get("sha256"):
            raise ValueError(f"Object integrity check failed: {relative}")

    return manifest


def build_bundle(source_zip: Path, cache_dir: Path, output_zip: Path, source_commit_sha: str = "") -> dict[str, Any]:
    if not source_zip.is_file() or source_zip.stat().st_size == 0:
        raise FileNotFoundError(f"Source ZIP is missing or empty: {source_zip}")

    source_sha256 = sha256_file(source_zip)
    manifest = load_and_verify_manifest(cache_dir, source_sha256)
    output_zip.parent.mkdir(parents=True, exist_ok=True)

    reserved = {"indexes/manifest.json", "metadata/source_info.json"}
    temp_name: str | None = None
    try:
        with tempfile.NamedTemporaryFile(prefix=f".{output_zip.name}.", suffix=".tmp", dir=output_zip.parent, delete=False) as temp:
            temp_name = temp.name

        original_members: set[str] = set()
        with zipfile.ZipFile(source_zip, "r") as source, zipfile.ZipFile(temp_name, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as bundle:
            bad_member = source.testzip()
            if bad_member:
                raise ValueError(f"Original source ZIP has a corrupt member: {bad_member}")

            for info in source.infolist():
                if info.is_dir():
                    continue
                if info.filename in reserved or info.filename.startswith("objects/"):
                    raise ValueError(f"Original source contains a reserved bundle path: {info.filename}")
                original_members.add(info.filename)
                bundle.writestr(info, source.read(info.filename))

            source_txt_members = {
                name for name in original_members
                if PurePosixPath(name).suffix.casefold() == ".txt"
            }
            if not source_txt_members:
                raise ValueError("Original source ZIP contains no TXT source-object files")

            missing_source_members = {
                str(record.get("source_member", ""))
                for record in manifest["objects"]
                if record.get("source_member")
                and str(record["source_member"]) not in source_txt_members
            }
            if missing_source_members:
                raise ValueError(
                    "Object manifest references source members missing from the archive: "
                    + ", ".join(sorted(missing_source_members))
                )

            for record in manifest["objects"]:
                relative = PurePosixPath(record["path"])
                payload = cache_dir.joinpath(*relative.parts).read_bytes()
                bundle.writestr(relative.as_posix(), payload, compress_type=zipfile.ZIP_DEFLATED)

            bundled_manifest = dict(manifest)
            bundled_manifest["bundle"] = {
                "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "source_commit_sha": source_commit_sha or manifest.get("source_commit_sha", ""),
                "source_archive_sha256": source_sha256,
                "original_source_members": len(original_members),
                "object_files": len(manifest["objects"]),
            }
            bundle.writestr(
                "indexes/manifest.json",
                json.dumps(bundled_manifest, ensure_ascii=False, indent=2) + "\n",
            )
            source_info = {
                "format_version": 1,
                "source": "NAV2015",
                "source_archive_sha256": source_sha256,
                "source_commit_sha": source_commit_sha or manifest.get("source_commit_sha", ""),
                "object_count": manifest["object_count"],
                "object_counts_by_type": manifest.get("object_counts_by_type", {}),
                "original_members_preserved": True,
            }
            bundle.writestr(
                "metadata/source_info.json",
                json.dumps(source_info, ensure_ascii=False, indent=2) + "\n",
            )

        with zipfile.ZipFile(temp_name, "r") as check:
            names = set(check.namelist())
            if not reserved.issubset(names):
                raise ValueError("Bundle metadata files are missing")
            for record in manifest["objects"]:
                relative = PurePosixPath(record["path"]).as_posix()
                payload = check.read(relative)
                if sha256_bytes(payload) != record["sha256"]:
                    raise ValueError(f"Packaged object checksum mismatch: {relative}")
            missing_original_members = original_members - names
            if missing_original_members:
                raise ValueError(
                    "Original source members were not preserved in the bundle: "
                    + ", ".join(sorted(missing_original_members))
                )
            bundled_txt_members = {
                name for name in names
                if PurePosixPath(name).suffix.casefold() == ".txt"
                and not name.startswith("objects/")
            }
            if not bundled_txt_members:
                raise ValueError("Generated bundle contains no original TXT source-object files")
            if check.testzip():
                raise ValueError("Generated source bundle failed ZIP integrity validation")

        os.replace(temp_name, output_zip)
        temp_name = None
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)

    result = {
        "output": str(output_zip),
        "output_size_bytes": output_zip.stat().st_size,
        "output_sha256": sha256_file(output_zip),
        "source_sha256": source_sha256,
        "object_count": manifest["object_count"],
        "object_counts_by_type": manifest.get("object_counts_by_type", {}),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-zip", type=Path, required=True)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--output-zip", type=Path, required=True)
    parser.add_argument("--source-commit-sha", default="")
    args = parser.parse_args()
    build_bundle(args.source_zip, args.cache_dir, args.output_zip, args.source_commit_sha)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
