"""Verify resolver against the checked-in Datascrip NAV source ZIP, not synthetic names."""
import re
import sqlite3
import zipfile
from pathlib import Path

from nav_ai.object_resolver import discover, normalize, resolve_unique

SOURCE = Path("data/input/datascrip/datascrip.zip")
HEADER = re.compile(r"^OBJECT\s+(Table|Page|Report|Codeunit|Query|XMLport|MenuSuite)\s+(\d+)\s+([^\r\n]+)", re.M)


def test_datascrip_source_evidence(tmp_path):
    assert SOURCE.is_file(), "Real Datascrip ZIP is required for this integration gate"
    with zipfile.ZipFile(SOURCE) as archive:
        names = [name for name in archive.namelist() if name.lower().endswith(".txt")]
        assert names, "Datascrip source ZIP contains no TXT objects"
        records = []
        for name in names:
            text = archive.read(name).decode("utf-8-sig", errors="replace")
            for match in HEADER.finditer(text):
                typ, number, obj_name = match.groups()
                records.append((typ, int(number), obj_name.strip(), name))
            if len(records) >= 30:
                break
    assert len(records) >= 2, "Expected multiple real source objects"
    directory = tmp_path / "search" / "datascrip"
    directory.mkdir(parents=True)
    with sqlite3.connect(directory / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.executemany(
            "INSERT INTO symbols VALUES ('object',?,?,?,?,?,1)",
            [(name, typ, number, name, file) for typ, number, name, file in records],
        )
    for typ, number, name, file in records[:10]:
        result = discover("datascrip", f"{typ} {number}", str(tmp_path))
        assert result["candidates"][0]["object_identity"] == f"{typ} {number}"
        assert result["candidates"][0]["source_file"] == file
        assert normalize(name)
        assert resolve_unique("datascrip", f"{typ} {number}", str(tmp_path)) == f"{typ} {number}"


def test_discovery_real_source_provenance(tmp_path):
    test_datascrip_source_evidence(tmp_path)
    from nav_ai.business_discovery import discover_nav_entrypoint_candidates
    with sqlite3.connect(tmp_path / "search" / "datascrip" / "search.db") as db:
        typ, number, name, file = db.execute("SELECT object_type,object_id,name,source_file FROM symbols LIMIT 1").fetchone()
    result = discover_nav_entrypoint_candidates("datascrip", f"{typ} {number}", str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["source_evidence"]["file"] == file
    assert result["graph_status"] == "missing"


def test_real_datascrip_custom_object_discovery(tmp_path):
    """Find a custom object from real ZIP headers, without hardcoding its name."""
    from nav_ai.business_discovery import discover_nav_entrypoint_candidates
    assert SOURCE.is_file()
    custom = None
    with zipfile.ZipFile(SOURCE) as archive:
        for filename in archive.namelist():
            if not filename.lower().endswith(".txt"):
                continue
            # Object headers are at the start; no need to scan full source bodies.
            with archive.open(filename) as stream:
                header = stream.read(1024).decode("utf-8-sig", errors="replace")
            match = HEADER.search(header)
            if match and int(match.group(2)) >= 50000:
                custom = (*match.groups(), filename)
                break
    assert custom is not None, "Expected at least one custom NAV object in real Datascrip ZIP"
    typ, oid, name, filename = custom
    index = tmp_path / "search" / "datascrip"
    index.mkdir(parents=True)
    with sqlite3.connect(index / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('object',?,?,?,?,?,1)",
                   (name.strip(), typ, int(oid), name.strip(), filename))
    result = discover_nav_entrypoint_candidates("datascrip", name.strip(), str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["object_identity"] == f"{typ} {int(oid)}"
    assert result["candidates"][0]["source_evidence"]["file"] == filename
    assert result["candidates"][0]["graph_status"] == "missing"


def test_real_datascrip_source_name_lookup_and_missing_name(tmp_path):
    """Source-backed real object names resolve without hardcoded IDs or full ZIP rescans."""
    assert SOURCE.is_file()
    selected = None
    with zipfile.ZipFile(SOURCE) as archive:
        for filename in archive.namelist():
            if not filename.lower().endswith(".txt"):
                continue
            with archive.open(filename) as stream:
                header = stream.read(1024).decode("utf-8-sig", errors="replace")
            match = HEADER.search(header)
            if match and normalize(match.group(3)) and len(normalize(match.group(3)).split()) > 1:
                selected = (match.group(1), int(match.group(2)), match.group(3).strip(), filename)
                break
    assert selected is not None, "Expected a multi-token real Datascrip NAV object name"
    typ, oid, name, filename = selected
    folder = tmp_path / "search" / "datascrip"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
        db.execute("INSERT INTO symbols VALUES ('object',?,?,?,?,?,1)",
                   (name, typ, oid, name, filename))
    result = discover("datascrip", name.upper(), str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == f"{typ} {oid}"
    assert result["candidates"][0]["name"] == name
    assert result["candidates"][0]["source_file"] == filename
    assert resolve_unique("datascrip", name, str(tmp_path)) == f"{typ} {oid}"
    assert discover("datascrip", "ZzMissingDatascripObject999", str(tmp_path))["status"] == "not_found"
