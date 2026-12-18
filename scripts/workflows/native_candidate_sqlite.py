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

def iter_members(db, field):
    for name,payload in db.execute("SELECT m.name,m.payload FROM members m JOIN fields f ON f.pos=m.field_pos WHERE f.name=? ORDER BY m.pos",(field,)):
        yield name,json.loads(payload)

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
        if db.execute("PRAGMA user_version").fetchone()[0]!=1:
            raise ValueError("Unsupported native SQLite schema")
        return {name:field_value(db,name) for (name,) in db.execute("SELECT name FROM fields ORDER BY pos")}
