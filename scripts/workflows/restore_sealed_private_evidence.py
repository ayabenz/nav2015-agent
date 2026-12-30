"""Restore provenance-checked private NAV evidence into a PRIVATE Docker build context.

This is a deterministic artifact transport adapter, never a NAV analyzer.
The source ZIP and new semantic SQLite have already been verified separately.
Do not publish this output in public GHCR.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import sqlite3
import tempfile
import zipfile


ALLOWED_PREFIXES = ("data/", "knowledge/", "reports/")
SOURCE = "data/input/datascrip/datascrip.zip"
GRAPH = "data/depgraph/datascrip/depgraph.db"
GRAPH_MANIFEST = "data/depgraph/datascrip/depgraph_manifest.json"
NATIVE_PREFIX = "knowledge/native-candidates/candidates/"


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def restore(archive: Path, metadata: Path, repository: Path) -> dict:
    archive, metadata, repository = archive.resolve(), metadata.resolve(), repository.resolve()
    receipt = json.loads(metadata.read_text(encoding="utf-8"))
    if archive.stat().st_size != receipt["bytes"] or sha256(archive) != receipt["sha256"]:
        raise ValueError("Stored private NAV archive differs from its sealed SHA-256 receipt")
    if not (repository / SOURCE).is_file():
        raise ValueError("Trusted repository original NAV source is missing")
    counts = {"native_sqlite": 0, "restored": 0, "already_present": 0}
    seen: set[str] = set()
    with zipfile.ZipFile(archive) as bundle:
        if bundle.testzip() is not None:
            raise ValueError("Sealed archive has invalid member CRC")
        members = [item for item in bundle.infolist() if not item.is_dir()]
        for info in members:
            name = info.filename
            path = PurePosixPath(name)
            if (name in seen or path.is_absolute() or ".." in path.parts
                    or name.startswith("/") or not name.startswith(ALLOWED_PREFIXES)
                    or info.external_attr >> 16 & 0o170000 == 0o120000):
                raise ValueError("Unexpected/unsafe entry in sealed NAV archive: " + name)
            seen.add(name)
            destination = repository.joinpath(*path.parts)
            if not destination.resolve().is_relative_to(repository):
                raise ValueError("Archive path would escape private build context")
            if name.startswith(NATIVE_PREFIX) and name.endswith(".sqlite"):
                counts["native_sqlite"] += 1
            if destination.exists():
                if not destination.is_file() or destination.is_symlink():
                    raise ValueError("Conflicting private archive path: " + name)
                with bundle.open(info) as member, destination.open("rb") as current:
                    if hashlib.file_digest(member, "sha256").digest() != hashlib.file_digest(current, "sha256").digest():
                        # A separately verified, newer semantic index may differ; never overwrite it.
                        if name.startswith("data/search/datascrip/") and name in (
                                "data/search/datascrip/source_body.db",
                                "data/search/datascrip/source_semantic.db",
                                "data/search/datascrip/source_semantic_manifest.json"):
                            counts["already_present"] += 1
                            continue
                        raise ValueError("Existing artifact differs from sealed private archive: " + name)
                counts["already_present"] += 1
                continue
            destination.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as temporary:
                temp = Path(temporary.name)
                try:
                    with bundle.open(info) as member:
                        shutil.copyfileobj(member, temporary)
                except BaseException:
                    temp.unlink(missing_ok=True)
                    raise
            try:
                with bundle.open(info) as member:
                    expected = hashlib.file_digest(member, "sha256").hexdigest()
                if sha256(temp) != expected:
                    raise ValueError("Restored private evidence hash mismatch: " + name)
                temp.replace(destination)
            finally:
                temp.unlink(missing_ok=True)
            counts["restored"] += 1
    if counts["native_sqlite"] == 0:
        raise ValueError("Private NAV bundle has no native candidate SQLite")
    if not (repository / GRAPH).is_file() or not (repository / GRAPH_MANIFEST).is_file():
        raise ValueError("Private dependency graph and provenance are missing")
    graph_info = json.loads((repository / GRAPH_MANIFEST).read_text())
    if (graph_info.get("source_zip_sha256") != sha256(repository / SOURCE)
            or graph_info.get("graph_sha256") != sha256(repository / GRAPH)):
        raise ValueError("Private dependency graph is not bound to the selected NAV source")
    for db in sorted((repository / NATIVE_PREFIX).glob("*.sqlite")):
        with sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True) as con:
            if con.execute("PRAGMA quick_check").fetchone()[0] != "ok":
                raise ValueError("Native SQLite integrity failed: " + db.name)
    output = {**counts, "archive_sha256": receipt["sha256"],
              "source_sha256": sha256(repository / SOURCE),
              "graph_sha256": sha256(repository / GRAPH),
              "archive_entries": len(seen)}
    print("PRIVATE_NAV_EVIDENCE_RESTORED", json.dumps(output, sort_keys=True))
    return output


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path, required=True)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--repository", type=Path, default=Path("."))
    args = parser.parse_args()
    restore(args.archive, args.metadata, args.repository)


if __name__ == "__main__":
    main()
