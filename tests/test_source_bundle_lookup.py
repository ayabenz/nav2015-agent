from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

from nav_ai.source_audit import read_nav_object_cal_source, read_nav_procedure_cal_source

_SOURCE = """OBJECT Codeunit 80 Sales-Post
{
  OBJECT-PROPERTIES
  {
    Date=01/01/25;
  }
  PROPERTIES
  {
    OnRun=BEGIN
      MESSAGE('run');
    END;
  }
  CODE
  {
    PROCEDURE PostItemJnlLine(DocumentNo : Code[20]) : Boolean
    BEGIN
      MESSAGE('posting');
      EXIT(TRUE);
    END;
  }
}
"""


def test_source_reader_uses_indexed_object_bundle_and_keeps_original_line_citations(tmp_path):
    root = tmp_path / "input" / "demo"
    root.mkdir(parents=True)
    original = "// export header\n// metadata\n" + _SOURCE
    original_bytes = original.encode("utf-8")
    source_member = "codeunit/Codeunit80.txt"
    object_path = "objects/Codeunit/80/Codeunit80.txt"
    object_bytes = _SOURCE.encode("utf-8")

    bundle_path = root / "nav2015-source-bundle.zip"
    with zipfile.ZipFile(bundle_path, "w", zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr(source_member, original_bytes)
        bundle.writestr(object_path, object_bytes)
        bundle.writestr("indexes/manifest.json", json.dumps({
            "schema_version": 2,
            "cache_kind": "nav-source-object-snapshot",
            "complete": True,
            "source_sha256": hashlib.sha256(original_bytes).hexdigest(),
            "object_count": 1,
            "objects": [{
                "type": "Codeunit",
                "id": 80,
                "name": "Sales-Post",
                "path": object_path,
                "source_member": source_member,
                "source_line": 3,
                "size_bytes": len(object_bytes),
                "sha256": hashlib.sha256(object_bytes).hexdigest(),
            }],
        }))

    result = read_nav_object_cal_source("demo", "Codeunit 80", tmp_path)
    assert result["object"]["name"] == "Sales-Post"
    assert result["line_start"] == 3
    assert result["source_file"] == "nav2015-source-bundle.zip!/codeunit/Codeunit80.txt"
    assert result["source_sha256"] == hashlib.sha256(original_bytes).hexdigest()
    assert "3: OBJECT Codeunit 80 Sales-Post" in result["source"]


def test_procedure_reader_uses_indexed_object_bundle(tmp_path):
    root = tmp_path / "input" / "demo"
    root.mkdir(parents=True)
    object_bytes = _SOURCE.encode("utf-8")
    object_path = "objects/Codeunit/80/Codeunit80.txt"
    with zipfile.ZipFile(root / "nav2015-source-bundle.zip", "w", zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr("codeunit/Codeunit80.txt", object_bytes)
        bundle.writestr(object_path, object_bytes)
        bundle.writestr("indexes/manifest.json", json.dumps({
            "schema_version": 2,
            "cache_kind": "nav-source-object-snapshot",
            "complete": True,
            "source_sha256": hashlib.sha256(object_bytes).hexdigest(),
            "object_count": 1,
            "objects": [{
                "type": "Codeunit", "id": 80, "name": "Sales-Post",
                "path": object_path, "source_member": "codeunit/Codeunit80.txt",
                "source_line": 1, "size_bytes": len(object_bytes),
                "sha256": hashlib.sha256(object_bytes).hexdigest(),
            }],
        }))

    result = read_nav_procedure_cal_source("demo", "Codeunit 80.PostItemJnlLine", tmp_path)
    assert result["procedure"]["name"] == "PostItemJnlLine"
    assert "MESSAGE('posting')" in result["source"]
    assert result["source_citation"].startswith("nav2015-source-bundle.zip!/codeunit/Codeunit80.txt:")
