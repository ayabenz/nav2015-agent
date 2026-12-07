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
