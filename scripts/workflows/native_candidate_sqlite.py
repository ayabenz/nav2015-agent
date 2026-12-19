"""Experimental native candidate detail store. No intermediate full JSON document."""
import json
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE fields(pos INTEGER PRIMARY KEY,name TEXT UNIQUE NOT NULL,kind TEXT NOT NULL);
CREATE TABLE members(field_pos INTEGER NOT NULL REFERENCES fields(pos),pos INTEGER NOT NULL,
 name TEXT,payload TEXT NOT NULL CHECK(json_valid(payload)),PRIMARY KEY(field_pos,pos)) WITHOUT ROWID;
CREATE INDEX member_names ON members(field_pos,name);
"""

def encode(value):
    return json.dumps(value,ensure_ascii=False,separators=(",",":"),default=str)

def write_detail(path, data):
    path=Path(path)
    tmp=path.with_suffix(".sqlite.tmp")
    tmp.unlink(missing_ok=True)
    with sqlite3.connect(tmp) as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA cache_size=-16384")
        db.executescript(SCHEMA)
        for i,(name,value) in enumerate(data.items()):
            kind="array" if isinstance(value,list) else "object" if isinstance(value,dict) else "scalar"
            db.execute("INSERT INTO fields VALUES(?,?,?)",(i,name,kind))
            if kind=="array":
                rows=((i,j,None,encode(v)) for j,v in enumerate(value))
            elif kind=="object":
                rows=((i,j,str(k),encode(v)) for j,(k,v) in enumerate(value.items()))
            else:
                rows=((i,0,None,encode(value)),)
            db.executemany("INSERT INTO members VALUES(?,?,?,?)",rows)
        db.execute("PRAGMA user_version=1")
        db.commit()
        if db.execute("PRAGMA quick_check").fetchone()!=("ok",):
            raise ValueError("Native SQLite integrity failure")
    tmp.replace(path)
    return path


# Version 2 is a lossless, per-member compressed projection for MCP deployment.
# Original worker artifacts remain schema v1 and are never modified.
import zlib

COMPRESSED_SCHEMA = """
CREATE TABLE fields(pos INTEGER PRIMARY KEY,name TEXT UNIQUE NOT NULL,kind TEXT NOT NULL);
CREATE TABLE members(field_pos INTEGER NOT NULL REFERENCES fields(pos),pos INTEGER NOT NULL,
 name TEXT,payload BLOB NOT NULL,PRIMARY KEY(field_pos,pos)) WITHOUT ROWID;
CREATE INDEX member_names ON members(field_pos,name);
"""

def decode_payload(db, payload):
    """Restore the exact original JSON text from schema v1 or v2."""
    version = db.execute("PRAGMA user_version").fetchone()[0]
    if version == 1:
        return payload.decode("utf-8") if isinstance(payload, bytes) else payload
    if version != 2 or not isinstance(payload, bytes) or not payload:
        raise ValueError("Unsupported candidate payload encoding")
    if payload[0] == 0:
        return payload[1:].decode("utf-8")
    if payload[0] == 1:
        return zlib.decompress(payload[1:]).decode("utf-8")
    raise ValueError("Unknown native payload codec")

def compress_native_detail(path, *, min_bytes=512, level=6):
    """Convert v1 member JSON into losslessly compressed v2, bounded per row.

    Produces the same field/member names and decoded JSON; source worker v1
    must remain available as an immutable ZIP for restart and provenance.
    """
    path = Path(path)
    if not 0 <= level <= 9:
        raise ValueError("Invalid compression level")
    output = path.with_suffix(".compressed.tmp")
    if output.exists():
        raise ValueError("Refusing pre-existing compression staging file")
    try:
        with sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True) as src, sqlite3.connect(output) as dst:
            if src.execute("PRAGMA user_version").fetchone()!=(1,) or src.execute("PRAGMA quick_check").fetchone()!=("ok",):
                raise ValueError("Only verified native v1 can be compressed")
            dst.execute("PRAGMA foreign_keys=ON")
            dst.executescript(COMPRESSED_SCHEMA)
            dst.executemany("INSERT INTO fields VALUES(?,?,?)",
                            src.execute("SELECT pos,name,kind FROM fields ORDER BY pos"))
            stored = 0
            original = 0
            compressed_count = 0
            cursor=src.execute("SELECT field_pos,pos,name,payload FROM members ORDER BY field_pos,pos")
            for field_pos,pos,name,payload in cursor:
                raw=payload.encode("utf-8") if isinstance(payload,str) else payload
                original+=len(raw)
                zipped=zlib.compress(raw,level) if len(raw)>=min_bytes else b""
                if zipped and len(zipped)+1 < len(raw)+1:
                    encoded=bytes((1,))+zipped
                    compressed_count+=1
                else:
                    encoded=bytes((0,))+raw
                # Verify byte-for-byte parity with bounded decompression memory.
                # A CU80 checkpoint JSON member can exceed 360 MB; never materialize
                # a second 360 MB decoded copy solely for comparison.
                if encoded[0]==1:
                    import hashlib
                    decoder=zlib.decompressobj()
                    restored_sha=hashlib.sha256()
                    for offset in range(1,len(encoded),8192):
                        restored_sha.update(decoder.decompress(encoded[offset:offset+8192]))
                    restored_sha.update(decoder.flush())
                    exact=restored_sha.digest()==hashlib.sha256(raw).digest()
                else:
                    exact=encoded[1:]==raw
                if not exact:
                    raise ValueError("Lossless native compression parity mismatch")
                stored+=len(encoded)
                dst.execute("INSERT INTO members VALUES(?,?,?,?)",(field_pos,pos,name,encoded))
            dst.execute("PRAGMA user_version=2")
            dst.commit()
            if dst.execute("PRAGMA quick_check").fetchone()!=("ok",) or dst.execute("PRAGMA foreign_key_check").fetchone():
                raise ValueError("Compressed native SQLite integrity failure")
            if src.execute("SELECT COUNT(*) FROM members").fetchone()!=dst.execute("SELECT COUNT(*) FROM members").fetchone():
                raise ValueError("Compressed native SQLite member count mismatch")
        output.replace(path)
        return {"original_payload_bytes": original, "stored_payload_bytes": stored,
                "compressed_members":compressed_count, "file_bytes":path.stat().st_size}
    finally:
        output.unlink(missing_ok=True)

def iter_members(db, field):
    for name,payload in db.execute("SELECT m.name,m.payload FROM members m JOIN fields f ON f.pos=m.field_pos WHERE f.name=? ORDER BY m.pos",(field,)):
        yield name,json.loads(decode_payload(db,payload))

def field_value(db, name):
    row=db.execute("SELECT kind FROM fields WHERE name=?",(name,)).fetchone()
    if row is None:
        return None
    values=iter_members(db,name)
    if row[0]=="array":
        return [v for _,v in values]
    if row[0]=="object":
        return dict(values)
    return next(values)[1]

def read_detail(path):
    with sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro",uri=True) as db:
        if db.execute("PRAGMA user_version").fetchone()[0] not in (1,2):
            raise ValueError("Unsupported native SQLite schema")
        return {name:field_value(db,name) for (name,) in db.execute("SELECT name FROM fields ORDER BY pos")}
