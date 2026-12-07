from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from nav_ai.source_audit import get_object_source


OBJECT_TEXT = """OBJECT Codeunit 90 Cache Test
  OBJECT-PROPERTIES
    Date=01/01/26;
  CODE
    PROCEDURE CheckCache()
    BEGIN
    END;
}
"""


def _write_cache(data_dir: Path, *, corrupt: bool = False) -> Path:
    cache_dir = data_dir / "input" / "datascrip" / "source-cache"
    relative = Path("objects/Codeunit/90/AllObjects.txt")
    object_path = cache_dir / relative
    object_path.parent.mkdir(parents=True)
    payload = OBJECT_TEXT.encode("utf-8")
    object_path.write_bytes(payload + (b"corrupt" if corrupt else b""))
    manifest = {
        "schema_version": 2,
        "cache_kind": "nav-source-object-snapshot",
        "source_sha256": "a" * 64,
        "object_count": 1,
        "complete": True,
        "objects": [{
            "type": "Codeunit",
            "id": 90,
            "name": "Cache Test",
            "path": relative.as_posix(),
            "source_member": "AllObjects.txt",
            "source_line": 120,
            "source_line_count": 500,
            "source_encoding": "utf-8",
            "size_bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        }],
    }
    cache_dir.mkdir(parents=True, exist_ok=True)
    (cache_dir / "manifest.json").write_text(
        json.dumps(manifest), encoding="utf-8"
    )
    return cache_dir


def test_get_object_source_reads_manifest_backed_local_cache(tmp_path: Path):
    _write_cache(tmp_path)

    result = get_object_source(
        company="datascrip",
        target="Codeunit 90",
        data_dir=tmp_path,
    )

    assert result["object"]["id"] == 90
    assert result["object"]["name"] == "Cache Test"
    assert result["source_file"].endswith("objects/Codeunit/90/AllObjects.txt")
    assert result["object_line_start"] == 120
    assert result["source_line_count"] == 500
    assert "PROCEDURE CheckCache()" in result["source"]


def test_local_cache_checksum_mismatch_is_rejected(tmp_path: Path):
    _write_cache(tmp_path, corrupt=True)

    with pytest.raises(ValueError, match="Cached source size mismatch"):
        get_object_source(
            company="datascrip",
            target="Codeunit 90",
            data_dir=tmp_path,
        )


def test_real_datascrip_archive_cache_matches_raw_source(tmp_path: Path):
    import subprocess
    import sys

    repository_root = Path(__file__).resolve().parents[1]
    source_archive = repository_root / "data" / "input" / "datascrip" / "datascrip.zip"
    if not source_archive.is_file():
        pytest.skip("Datascrip source archive is not included in this checkout")

    company_dir = tmp_path / "input" / "datascrip"
    company_dir.mkdir(parents=True)
    copied_archive = company_dir / "datascrip.zip"
    copied_archive.write_bytes(source_archive.read_bytes())
    cache_dir = company_dir / "source-cache"
    source_sha = hashlib.sha256(copied_archive.read_bytes()).hexdigest()

    subprocess.run(
        [
            sys.executable,
            str(repository_root / "scripts" / "tests" / "nav_source_object_cache.py"),
            "build",
            "--source", str(copied_archive),
            "--cache-dir", str(cache_dir),
            "--expected-source-sha256", source_sha,
            "--source-commit-sha", "integration-test",
        ],
        check=True,
        cwd=repository_root,
        capture_output=True,
        text=True,
    )
    subprocess.run(
        [
            sys.executable,
            str(repository_root / "scripts" / "tests" / "nav_source_object_cache.py"),
            "verify",
            "--cache-dir", str(cache_dir),
            "--expected-source-sha256", source_sha,
        ],
        check=True,
        cwd=repository_root,
        capture_output=True,
        text=True,
    )

    manifest = json.loads((cache_dir / "manifest.json").read_text(encoding="utf-8"))
    selected = next(
        row for row in manifest["objects"]
        if row["type"].casefold() == "codeunit"
    )
    target = f'Codeunit {selected["id"]}'
    cached_result = get_object_source(
        company="datascrip", target=target, data_dir=tmp_path,
    )

    raw_dir = tmp_path / "raw-only"
    raw_company_dir = raw_dir / "input" / "datascrip"
    raw_company_dir.mkdir(parents=True)
    (raw_company_dir / "datascrip.zip").write_bytes(copied_archive.read_bytes())
    raw_result = get_object_source(
        company="datascrip", target=target, data_dir=raw_dir,
    )

    assert cached_result["source"] == raw_result["source"]
    assert cached_result["object"] == raw_result["object"]
    assert cached_result["object_line_start"] == raw_result["object_line_start"]
    assert cached_result["object_line_end"] == raw_result["object_line_end"]
    # The cache records the whole ZIP archive hash; raw scanning hashes the TXT member.
    assert cached_result["source_sha256"] == source_sha
    assert cached_result["source_line_count"] == raw_result["source_line_count"]
