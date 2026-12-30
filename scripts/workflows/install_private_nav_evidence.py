"""Activate SHA-verified Datascrip evidence on a private mounted volume.

The public container never receives source bytes at image build time.
This installer is run against files already delivered through an authenticated,
private channel. It cannot download arbitrary URLs or write outside its volume.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile

from verify_prebuilt_semantic import verify

PRIVATE_SOURCE_PATHS = (
    "data/input/datascrip/datascrip.zip",
    "data/search/datascrip/source_body.db",
    "data/search/datascrip/source_semantic.db",
    "data/search/datascrip/source_semantic_manifest.json",
)
OPTIONAL_PRIVATE_PATHS = (
    "data/search/datascrip/search.db",
    "data/depgraph/datascrip/depgraph.db",
    "data/depgraph/datascrip/depgraph_manifest.json",
    "reports/datascrip/business_process/verified_aggregate_bpr/verified-bpr-receipt.json",
)
MAX_FILE_BYTES = 800 * 1024 * 1024


def _sha(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def install(incoming: Path, volume_dir: Path, *, producer_commit: str) -> dict:
    incoming = Path(incoming).resolve(strict=True)
    volume_dir = Path(volume_dir).resolve(strict=True)
    if not incoming.is_dir() or not volume_dir.is_dir() or incoming == volume_dir:
        raise ValueError("Private evidence source and volume must be separate directories")
    if incoming.is_relative_to(volume_dir) or volume_dir.is_relative_to(incoming):
        raise ValueError("Private evidence volume and staging source overlap")
    receipt = verify(incoming, expected_producer_commit=producer_commit)
    files = []
    for relative in PRIVATE_SOURCE_PATHS + OPTIONAL_PRIVATE_PATHS:
        source = incoming / relative
        if not source.exists() and relative in OPTIONAL_PRIVATE_PATHS:
            continue
        if (not source.is_file() or source.is_symlink() or
                not source.resolve().is_relative_to(incoming)):
            raise ValueError("Missing or unsafe private evidence file: " + relative)
        size = source.stat().st_size
        if not 0 < size <= MAX_FILE_BYTES:
            raise ValueError("Private evidence file is empty or too large: " + relative)
        files.append((relative, source, size, _sha(source)))
    total = sum(size for _, _, size, _ in files)
    if shutil.disk_usage(volume_dir).free < total + 16 * 1024 * 1024:
        raise OSError("Insufficient PRIVATE volume free space for verified source indexes")
    generation = hashlib.sha256(
        (receipt["source_sha256"] + receipt["semantic_sha256"] +
         receipt["model_revision"]).encode("ascii")).hexdigest()
    generations = volume_dir / "generations"
    generations.mkdir(exist_ok=True)
    final = generations / generation
    if final.exists():
        if final.is_symlink():
            raise ValueError("Existing private generation is a symlink")
        verify(final, expected_producer_commit=producer_commit)
    else:
        with tempfile.TemporaryDirectory(prefix=".nav-verified-", dir=generations) as folder:
            temporary = Path(folder)
            for relative, source, _, expected in files:
                destination = temporary / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, destination)
                if _sha(destination) != expected:
                    raise ValueError("Private evidence changed during installation: " + relative)
                destination.chmod(0o400)
            verify(temporary, expected_producer_commit=producer_commit)
            manifest = {
                "generation": generation, "source_sha256": receipt["source_sha256"],
                "semantic_sha256": receipt["semantic_sha256"],
                "producer_commit": producer_commit,
                "files": {relative: digest for relative, _, _, digest in files},
            }
            (temporary / "private-evidence-files.json").write_text(
                json.dumps(manifest, indent=2, sort_keys=True) + "\n")
            temporary.rename(final)
            # TemporaryDirectory cleanup is no-op after rename.
    # Activate only after independently verifying exact original source bytes.
    verify(final, expected_producer_commit=producer_commit)
    selected = volume_dir / "active"
    temporary_link = volume_dir / (".active." + generation[:16])
    if temporary_link.exists() or temporary_link.is_symlink():
        temporary_link.unlink()
    temporary_link.symlink_to(final.relative_to(volume_dir), target_is_directory=True)
    temporary_link.replace(selected)
    return {
        "status": "PRIVATE_NAV_EVIDENCE_ACTIVE", "generation": generation,
        "units": receipt["unit_count"], "vectors": receipt["vector_count"],
        "source_sha256": receipt["source_sha256"],
        "semantic_sha256": receipt["semantic_sha256"], "files": len(files),
        "bytes": total, "registry_public_data": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--incoming", type=Path, required=True)
    parser.add_argument("--volume", type=Path, required=True)
    parser.add_argument("--producer-commit", required=True)
    args = parser.parse_args()
    print(json.dumps(install(args.incoming, args.volume,
                             producer_commit=args.producer_commit), sort_keys=True))


if __name__ == "__main__":
    main()
