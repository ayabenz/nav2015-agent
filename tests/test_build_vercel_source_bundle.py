from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

from scripts.build_vercel_source_bundle import LegacyNavSourceZipFile, build_bundle

_SOURCE = """OBJECT Table 17 G/L Entry
{
  OBJECT-PROPERTIES
  {
  }
  FIELDS
  {
    { 1 ; ;Entry No. ;Integer }
  }
}
OBJECT Codeunit 80 Sales-Post
{
  OBJECT-PROPERTIES
  {
  }
  CODE
  {
    PROCEDURE Post()
    BEGIN
      MESSAGE('posted é');
      EXIT(TRUE);
    END;
  }
}
"""


def test_builds_indexed_bundle_without_intermediate_object_cache(tmp_path):
    source_zip = tmp_path / "source.zip"
    output_zip = tmp_path / "nav2015-source-bundle.zip"
    with zipfile.ZipFile(source_zip, "w", zipfile.ZIP_DEFLATED) as source:
        source.writestr("AllObjects.txt", ("// NAV export\n" + _SOURCE).encode("cp1252"))

    result = build_bundle(source_zip, output_zip, "commit-123")
    assert result["object_count"] == 2
    assert result["object_counts_by_type"] == {"Codeunit": 1, "Table": 1}

    with zipfile.ZipFile(output_zip) as bundle:
        manifest = json.loads(bundle.read("indexes/manifest.json"))
        assert manifest["complete"] is True
        assert manifest["source_sha256"] == hashlib.sha256(source_zip.read_bytes()).hexdigest()
        assert manifest["bundle"]["source_commit_sha"] == "commit-123"
        assert bundle.read("AllObjects.txt").startswith(b"// NAV export")
        records = {(item["type"], item["id"]): item for item in manifest["objects"]}
        table = records[("Table", 17)]
        codeunit = records[("Codeunit", 80)]
        assert table["source_line"] == 2
        assert codeunit["source_line"] > table["source_line"]
        assert codeunit["source_encoding"] == "cp1252"
        assert codeunit["source_line_count"] > codeunit["source_line"]
        assert hashlib.sha256(bundle.read(table["path"])).hexdigest() == table["sha256"]
        assert "MESSAGE('posted é')" in bundle.read(codeunit["path"]).decode("utf-8")
        assert bundle.testzip() is None


def test_rejects_duplicate_object_identity_in_source_zip(tmp_path):
    source_zip = tmp_path / "duplicate.zip"
    output_zip = tmp_path / "bundle.zip"
    duplicate = "OBJECT Table 17 G/L Entry\n{}\nOBJECT Table 17 G/L Entry\n{}\n"
    with zipfile.ZipFile(source_zip, "w") as source:
        source.writestr("AllObjects.txt", duplicate)

    try:
        build_bundle(source_zip, output_zip)
    except ValueError as error:
        assert "Duplicate NAV object" in str(error)
    else:
        raise AssertionError("Duplicate object identity should be rejected")
    assert not output_zip.exists()



def test_legacy_zip_reader_checks_crc_without_python312_overlap_guard(tmp_path):
    source_zip = tmp_path / "source.zip"
    payload = b"OBJECT Table 17 G/L Entry\n{}\n"
    with zipfile.ZipFile(source_zip, "w", zipfile.ZIP_DEFLATED) as source:
        source.writestr("AllObjects.txt", payload)

    with LegacyNavSourceZipFile(source_zip) as source:
        info = source.getinfo("AllObjects.txt")
        info._end_offset = info.header_offset
        assert source.read(info) == payload
        assert source.testzip() is None
