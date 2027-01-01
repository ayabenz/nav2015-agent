"""P5 original Datascrip acceptance: independently verify all real NAV source BLOBs.

Does not need a new Datascrip ZIP or publish anything to private storage.
The source archive is the pinned preexisting authentic baseline. Original object
membership is independently enumerated from ZIP text headers before indexing.
"""
import hashlib
import io
import re
import sqlite3
import tempfile
import zipfile
from pathlib import Path

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.history_integrity import verify_history_database
from src.nav_history.private_store import verify_source_database

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/input/datascrip/datascrip.zip"
EXPECTED_ZIP_SHA256 = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
EXPECTED_OBJECT_COUNT = 4696
COMMIT = "9eadb760223298fd619a389d4ef7b165328026da"
HEADER = re.compile(
    rb"(?m)^OBJECT[ \t]+(Table|Page|Codeunit|Report|Query|XMLport|Form|Dataport|MenuSuite)[ \t]+([0-9]+)\b",
    re.I,
)


def _file_sha(path: Path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        while block := stream.read(1024 * 1024):
            value.update(block)
    return value.hexdigest()


def test_p5_all_real_datascrip_source_blobs_and_immutable_replay():
    original = SOURCE.read_bytes()
    assert hashlib.sha256(original).hexdigest() == EXPECTED_ZIP_SHA256
    expected_objects = set()
    with zipfile.ZipFile(io.BytesIO(original)) as archive:
        for member in archive.infolist():
            if not member.filename.lower().endswith((".txt", ".cal")):
                continue
            for kind, ident in HEADER.findall(archive.read(member)):
                key = (kind.decode("ascii").casefold(), int(ident))
                assert key not in expected_objects, ("duplicate original source identity", key)
                expected_objects.add(key)
    assert len(expected_objects) == EXPECTED_OBJECT_COUNT

    with tempfile.TemporaryDirectory() as folder:
        dbpath = Path(folder) / "full_original.sqlite"
        with sqlite3.connect(dbpath) as db:
            init_db(db)
            indexed = ingest_snapshot(
                db, COMMIT, None, "pinned-git-blob",
                original, "2026-12-31T00:00:00Z", "verified", "real baseline",
            )
        assert indexed["objects"] == EXPECTED_OBJECT_COUNT
        inspected = verify_history_database(dbpath, expected_commit=COMMIT)
        assert inspected["status"] == "verified"
        assert inspected["source_zip_sha256"] == EXPECTED_ZIP_SHA256
        assert inspected["snapshot_count"] == 1
        assert inspected["latest_object_count"] == EXPECTED_OBJECT_COUNT
        assert inspected["unique_original_source_versions"] == EXPECTED_OBJECT_COUNT
        assert inspected["source_mapping_count"] == EXPECTED_OBJECT_COUNT
        assert inspected["change_count"] == EXPECTED_OBJECT_COUNT
        assert inspected["fts_version_count"] == EXPECTED_OBJECT_COUNT
        manifest = verify_source_database(dbpath, COMMIT)
        assert manifest["logical_integrity"]["history_sha256_semantically_verified"]
        before_sha = _file_sha(dbpath)
        with sqlite3.connect(dbpath) as db:
            no_change = ingest_snapshot(
                db, COMMIT, None, "pinned-git-blob",
                original, "2026-12-31T00:00:00Z", "verified", "real baseline",
            )
        assert no_change["status"] == "already_indexed"
        assert _file_sha(dbpath) == before_sha, "Identical source changed SQLite bytes"
        print("P5_ORIGINAL_SOURCE_VERIFIED", {
            "objects": len(expected_objects),
            "unique_original_source_versions": inspected["unique_original_source_versions"],
            "source_mapping_count": inspected["source_mapping_count"],
            "snapshot_count": inspected["snapshot_count"],
            "zip_sha256": inspected["source_zip_sha256"],
            "sqlite_sha_stable_on_noop": True,
        })
