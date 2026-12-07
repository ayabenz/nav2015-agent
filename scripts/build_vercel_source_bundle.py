"""Build the indexed NAV source bundle directly for Vercel deployment."""
from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

from nav_ai.analysis.parser import OBJECT_RE, split_objects

ROOT = Path(__file__).resolve().parents[1]
TYPE_RE = re.compile(r"[^A-Za-z0-9_-]+")


class LegacyNavSourceZipFile(zipfile.ZipFile):
    """Read the repository's legacy NAV ZIP while retaining CRC validation.

    The existing export has central-directory offsets that Python 3.12+
    classifies as overlapping. The source archive is trusted and versioned;
    disable only that offset guard, while ZipExtFile still validates the
    decompressed size and CRC for every member.
    """

    def open(self, name, mode="r", pwd=None, *, force_zip64=False):
        if mode != "r":
            return super().open(name, mode, pwd, force_zip64=force_zip64)
        info = name if isinstance(name, zipfile.ZipInfo) else self.getinfo(name)
        original_end_offset = getattr(info, "_end_offset", None)
        try:
            if original_end_offset is not None:
                info._end_offset = None
            return super().open(info, mode, pwd, force_zip64=force_zip64)
        finally:
            if original_end_offset is not None:
                info._end_offset = original_end_offset


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def build_bundle(source_zip: Path, output_zip: Path, source_commit_sha: str = "") -> dict:
    source_zip = source_zip.resolve()
    output_zip.parent.mkdir(parents=True, exist_ok=True)
    if not source_zip.is_file() or source_zip.stat().st_size == 0:
        raise FileNotFoundError(f"NAV source ZIP is missing or empty: {source_zip}")

    source_sha = sha256_file(source_zip)
    records = []
    counts: Counter[str] = Counter()
    identities = set()
    txt_member_count = 0
    decoded_source_bytes = 0
    temp_name = None
    reserved = {"indexes/manifest.json", "metadata/source_info.json"}

    try:
        with tempfile.NamedTemporaryFile(
            prefix=f".{output_zip.name}.", suffix=".tmp",
            dir=output_zip.parent, delete=False,
        ) as temporary:
            temp_name = temporary.name

        with LegacyNavSourceZipFile(source_zip, "r") as source:
            bad_member = source.testzip()
            if bad_member:
                raise ValueError(f"Original source ZIP has a corrupt member: {bad_member}")

            original_members = [
                info for info in source.infolist()
                if not info.is_dir()
            ]
            member_names = {info.filename for info in original_members}
            if not any(PurePosixPath(name).name.casefold() == "allobjects.txt" for name in member_names):
                raise ValueError("Original source ZIP does not contain AllObjects.txt")
            for name in member_names:
                if name in reserved or name.startswith("objects/"):
                    raise ValueError(f"Original source contains a reserved bundle path: {name}")

            with zipfile.ZipFile(
                temp_name, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6
            ) as bundle:
                for info in original_members:
                    bundle.writestr(info, source.read(info.filename))

                txt_members = [
                    info for info in original_members
                    if info.filename.casefold().endswith(".txt")
                ]
                txt_member_count = len(txt_members)
                if not txt_members:
                    raise ValueError("Original source ZIP contains no TXT members")

                for member_index, info in enumerate(txt_members, start=1):
                    raw = source.read(info.filename)
                    try:
                        text = raw.decode("utf-8-sig")
                        source_encoding = "utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8"
                    except UnicodeDecodeError:
                        text = raw.decode("cp1252", errors="replace")
                        source_encoding = "cp1252"
                    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
                    decoded_source_bytes += len(raw)

                    for match, block in split_objects(normalized):
                        header = OBJECT_RE.match(match.group(0).strip())
                        if not header:
                            continue
                        object_type = header.group(1).title().replace("Xmlport", "XMLport")
                        object_id = int(header.group(2))
                        identity = (object_type.casefold(), object_id)
                        if identity in identities:
                            raise ValueError(
                                f"Duplicate NAV object {object_type} {object_id}; "
                                f"duplicate encountered in {info.filename}"
                            )
                        identities.add(identity)

                        safe_type = TYPE_RE.sub("_", object_type).strip("_") or "Unknown"
                        member_basename = PurePosixPath(info.filename).name or f"member-{member_index}.txt"
                        relative = PurePosixPath("objects", safe_type, str(object_id), member_basename)
                        payload = block.encode("utf-8")
                        bundle.writestr(relative.as_posix(), payload, compress_type=zipfile.ZIP_DEFLATED)
                        records.append({
                            "type": object_type,
                            "id": object_id,
                            "name": header.group(3).strip(),
                            "path": relative.as_posix(),
                            "source_member": info.filename,
                            "source_line": normalized.count("\n", 0, match.start()) + 1,
                            "source_line_count": normalized.count("\n") + 1,
                            "source_encoding": source_encoding,
                            "size_bytes": len(payload),
                            "sha256": sha256_bytes(payload),
                        })
                        counts[object_type] += 1

                    print(json.dumps({
                        "event": "VERCEL_BUNDLE_MEMBER_PROCESSED",
                        "member": info.filename,
                        "member_index": member_index,
                        "member_count": txt_member_count,
                        "objects_so_far": len(records),
                    }), flush=True)

                if not records:
                    raise ValueError("No NAV objects were extracted from TXT members")

                records.sort(key=lambda row: (row["type"].casefold(), row["id"], row["path"]))
                created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
                manifest = {
                    "schema_version": 2,
                    "cache_kind": "nav-source-object-snapshot",
                    "source_sha256": source_sha,
                    "source_commit_sha": source_commit_sha,
                    "source_archive": str(source_zip),
                    "source_archive_size_bytes": source_zip.stat().st_size,
                    "created_at": created_at,
                    "txt_member_count": txt_member_count,
                    "object_count": len(records),
                    "object_counts_by_type": dict(sorted(counts.items(), key=lambda item: item[0].casefold())),
                    "decoded_source_bytes": decoded_source_bytes,
                    "objects": records,
                    "complete": True,
                    "bundle": {
                        "created_at": created_at,
                        "source_commit_sha": source_commit_sha,
                        "source_archive_sha256": source_sha,
                        "original_source_members": len(original_members),
                        "object_files": len(records),
                    },
                }
                bundle.writestr(
                    "indexes/manifest.json",
                    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                )
                source_info = {
                    "format_version": 1,
                    "source": "NAV2015",
                    "source_archive_sha256": source_sha,
                    "source_commit_sha": source_commit_sha,
                    "object_count": len(records),
                    "object_counts_by_type": manifest["object_counts_by_type"],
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
            if check.testzip():
                raise ValueError("Generated source bundle failed ZIP integrity validation")
            for record in records:
                payload = check.read(record["path"])
                if sha256_bytes(payload) != record["sha256"]:
                    raise ValueError(f"Packaged object checksum mismatch: {record['path']}")
            if not any(PurePosixPath(name).name.casefold() == "allobjects.txt" for name in names):
                raise ValueError("AllObjects.txt was not preserved in the bundle")

        os.replace(temp_name, output_zip)
        temp_name = None
    finally:
        if temp_name and os.path.exists(temp_name):
            os.unlink(temp_name)

    result = {
        "output": str(output_zip),
        "output_size_bytes": output_zip.stat().st_size,
        "output_sha256": sha256_file(output_zip),
        "source_sha256": source_sha,
        "object_count": len(records),
        "object_counts_by_type": dict(sorted(counts.items(), key=lambda item: item[0].casefold())),
    }
    print(json.dumps({"event": "VERCEL_SOURCE_BUNDLE_READY", **result}, ensure_ascii=False, indent=2), flush=True)
    return result


def main() -> int:
    source = ROOT / "data" / "input" / "datascrip" / "datascrip.zip"
    output = ROOT / "data" / "input" / "datascrip" / "nav2015-source-bundle.zip"
    commit = os.environ.get("VERCEL_GIT_COMMIT_SHA", "")
    build_bundle(source, output, commit)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
