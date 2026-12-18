#!/usr/bin/env python3
"""Dependency graph engine for NAV C/AL exports.

Inputs : original (standard baseline) TXT, company ZIP, Semantic Source Diff report (.xlsx).
Outputs: SQLite dependency database + Excel dependency report.

Nodes are "Codeunit 80" (object) and "Codeunit 80.PostItemJnlLine" (procedure).
Edge kinds: VAR (typed variable), REF (CODEUNIT::"Name"), TABLE_REF (DATABASE::"Name"), SOURCE (SourceTable/TableNo/RunObject...),
RELATION (TableRelation), CALL (existing procedure, or Var.RUN on a codeunit).

Classification criteria (no dependency on Modified=Yes or object ID):
- Object in baseline and unchanged        -> STANDARD_UNCHANGED
- Object in baseline and detected changed -> MODIFIED_STANDARD
- Object not in baseline (company only)   -> CUSTOM
- Procedure new on standard object        -> ADDED
- Procedure changed on standard object    -> CHANGED
"""
from __future__ import annotations
import argparse, hashlib, json, os, re, sqlite3, zipfile, time
import multiprocessing
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from collections import Counter, defaultdict, deque
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.cell import WriteOnlyCell
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter
from . import semantic_diff as n

TYPES = "Record|Codeunit|Page|Report|XMLport|Query"
VAR_RE = re.compile(r'("[^"]+"|\w+)@\d+\s*:\s*(' + TYPES + r')\s+(\d+)', re.I)
REF_RE = re.compile(r'\b(CODEUNIT|PAGE|REPORT|XMLPORT|QUERY|DATABASE)::("[^"]+"|\w+)', re.I)
SRC_RE = re.compile(r'\b(?:SourceTable|DataItemTable)\s*=\s*Table(\d+)|\bTableNo\s*=\s*(\d+)'
                    r'|\bRunObject\s*=\s*(Page|Report|Codeunit|XMLport|Query)\s*(\d+)', re.I)
OWN_TABLE_RE = re.compile(r'\b(?:SourceTable\s*=\s*Table|TableNo\s*=\s*)(\d+)', re.I)
REL_RE = re.compile(r'TableRelation\s*=([^;]*);')
IDENT_RE = re.compile(r'"([^"]+)"|([A-Za-z_]\w*)')
CALL_RE = re.compile(r'(?<![\w."])("[^"]+"|\w+)\.(\w+)')
KIND = {"record": "Table", "codeunit": "Codeunit", "page": "Page", "report": "Report",
        "xmlport": "XMLport", "query": "Query", "database": "Table"}
WRITES = {"INSERT", "MODIFY", "DELETE", "MODIFYALL", "DELETEALL", "RENAME", "VALIDATE"}
READS = {"GET", "FIND", "FINDFIRST", "FINDLAST", "FINDSET", "NEXT", "SETRANGE", "SETFILTER",
         "CALCFIELDS", "CALCSUMS", "COUNT", "ISEMPTY", "SETCURRENTKEY", "SETRECFILTER"}

@lru_cache(maxsize=131072)
def obj_of(node):
    # "Table 18 TRIGGERS" is the trigger scope of "Table 18"
    return node.split(".", 1)[0].removesuffix(" TRIGGERS")

def uncomment(s, braces=False):
    # Mask single-quoted C/AL string literals so that // and {} inside them are not
    # mistakenly treated as comments / brace blocks.
    original = s
    _strings: list[str] = []

    def _mask(m: re.Match[str]) -> str:
        _strings.append(m.group(0))
        return f"\x00STR{len(_strings) - 1}\x00"

    s = re.sub(r"'(?:[^']|'')*'", _mask, s)
    s = re.sub(r'//[^\n]*', ' ', s)
    if braces:
        s = re.sub(r'\{[^{}]*\}', ' ', s)
    # Restore placeholders in a single pass in the normal case. Preserve the
    # original sequential replacement for unusual literals containing markers.
    if any("\x00STR" in st for st in _strings) or "\x00STR" in original:
        for i, st in enumerate(_strings):
            s = s.replace(f"\x00STR{i}\x00", st)
    else:
        s = re.sub(r"\x00STR(\d+)\x00", lambda m: _strings[int(m.group(1))], s)
    return s

def split_procs(block):
    code = n.code_section(block)
    ms = list(n.PROC.finditer(code))
    result = {}
    previous_offset, line_number = 0, 1
    for i, m in enumerate(ms):
        line_number += code.count("\n", previous_offset, m.start())
        previous_offset = m.start()
        result[m.group(2).strip('"')] = {
            "raw": code[m.start():(ms[i+1].start() if i+1 < len(ms) else len(code))],
            "line": line_number, "local": bool(m.group(1)),
        }
    return result

class Index:
    """Name -> id(s) and procedure-name lookup over every known object (company wins over original).

    ``names`` maps (type.lower(), name.lower()) -> list of object ids because distinct objects
    may share the same name (e.g. two tables named "Customer" with IDs 18 and 50000).
    """
    def __init__(self, objects):
        self.names: dict[tuple[str, str], list[int]] = {}
        self.pn, self.nodes, self.obj_name = {}, set(), {}
        self.procedure_blocks = {}
        self.source_blocks = objects
        for key, block in objects.items():
            h = n.HEADER.match(block)
            name = h.group(3).strip() if h else ""
            lk = (key[0].lower(), name.lower())
            self.names.setdefault(lk, []).append(key[1])
            self.obj_name[f"{key[0]} {key[1]}"] = name
            self.nodes.add(f"{key[0]} {key[1]}")
            parsed = split_procs(block)
            self.procedure_blocks[key] = parsed
            self.pn[key] = {p.lower(): (p, v["line"], v["local"]) for p, v in parsed.items()}
            for p in self.pn[key].values(): self.nodes.add(f"{key[0]} {key[1]}.{p[0]}")

    @lru_cache(maxsize=131072)
    def resolve(self, kind, name):
        """Resolve a type/name only when exactly one object matches.

        Duplicate names are intentionally unresolved: choosing by insertion order
        can create a false dependency between unrelated NAV objects.
        """
        object_type = KIND[kind.lower()]
        key = (object_type.lower(), name.strip('"').lower())
        ids = self.names.get(key, [])
        if len(ids) != 1:
            return None
        return f"{object_type} {ids[0]}"


def scan(key, block, idx):
    t, i = key; me = f"{t} {i}"
    edges, tops = Counter(), Counter()
    def add(src, dst, kind):
        if dst and dst != src and dst in idx.nodes: edges[(src, dst, kind)] += 1
    def use(src, table, op):
        if table in idx.nodes: tops[(src, table, op)] += 1
    def resolve(kind, name):
        return idx.resolve(kind, name)

    # Reuse exact per-object procedure parsing already performed by Index.
    # Baseline objects with changed source must be parsed independently.
    procs = idx.procedure_blocks.get(key) if idx.source_blocks.get(key) == block else None
    if procs is None:
        procs = split_procs(block)
    code_raw = n.section(block, "CODE")
    full = uncomment(block)
    head = uncomment(block.replace(code_raw, "", 1)) if code_raw else full
    # Trigger code: CODE section before first procedure (trigger bodies like OnInsert, OnValidate).
    # Only the first match is needed for the trigger boundary; avoid materializing
    # every procedure regex match for large NAV codeunits a second time.
    first_proc = n.PROC.search(code_raw)
    trigger_code = code_raw[:first_proc.start()] if first_proc else code_raw
    varmap = defaultdict(set)
    for m in VAR_RE.finditer(full):
        tt, tid = KIND[m.group(2).lower()], int(m.group(3))
        varmap[m.group(1).strip('"').lower()].add((tt, tid))
        add(me, f"{tt} {tid}", "VAR")
        if tt == "Table": use(me, f"Table {tid}", "VAR")
    own = i if t == "Table" else None
    if t in ("Page", "Codeunit") and (m := OWN_TABLE_RE.search(head)): own = int(m.group(1))
    if own:
        for v in ("rec", "xrec"): varmap[v].add(("Table", own))
    for m in SRC_RE.finditer(head):
        tid = m.group(1) or m.group(2)
        dst = f"Table {tid}" if tid else f"{m.group(3).title().replace('Xmlport', 'XMLport')} {m.group(4)}"
        add(me, dst, "SOURCE")
        if tid: use(me, dst, "SOURCE")
    for m in REL_RE.finditer(head):
        for q, u in IDENT_RE.findall(m.group(1)):
            dst = resolve("record", q or u)
            add(me, dst, "RELATION")
            if dst: use(me, dst, "RELATION")

    own_lc = {p.lower(): p for p in procs}
    # Build self-call regex from own procedure names, normalized (quotes stripped, lowercased).
    # Only match when not preceded by "." (avoid matching inside string-literal-like sequences)
    # and not followed by word chars / quote / @.
    _own_names = sorted({p.strip('"') for p in own_lc.values()}, key=len, reverse=True)
    self_re = (
        re.compile(
            r'(?<![\w."])(' + "|".join(map(re.escape, _own_names)) + r')(?![\w"@])',
            re.I,
        )
        if _own_names
        else None
    )
    # Object header + trigger code (before first proc) + each procedure body as separate scopes.
    scopes = [
        (me, head),
        (me + " TRIGGERS", uncomment(trigger_code, True)),
    ] + [(f"{me}.{p}", uncomment(v["raw"], True)) for p, v in procs.items()]
    for src, body in scopes:
        # Strings are retained by uncomment() for other parsing, but must not
        # contribute executable references or procedure-call matches.
        code_body = n.mask_cal_strings(body)
        for m in REF_RE.finditer(code_body):
            dst = resolve(m.group(1), m.group(2))
            if m.group(1).upper() == "DATABASE":  # data reference, not an execution path
                add(src, dst, "TABLE_REF")
                if dst: use(src, dst, "REF")
            else: add(src, dst, "REF")
        for var, meth in CALL_RE.findall(code_body):
            for tt, tid in varmap.get(var.strip('"').lower(), ()):
                mu = meth.upper()
                if tt == "Table" and mu in WRITES:
                    if mu != "VALIDATE":
                        use(src, f"Table {tid}", "WRITE")
                    # Preserve aggregate WRITE for existing consumers while
                    # indexing the precise C/AL operation for discovery.
                    use(src, f"Table {tid}", mu)
                elif tt == "Table" and mu in READS: use(src, f"Table {tid}", "READ")
                tp = idx.pn.get((tt, tid), {}).get(meth.lower())
                if tp: add(src, f"{tt} {tid}.{tp[0]}", "CALL")
                elif mu == "RUN" and tt != "Table": add(src, f"{tt} {tid}", "CALL")
        for meth in (self_re.findall(code_body) if self_re else ()):
            add(src, f"{me}.{own_lc[meth.lower()]}", "CALL")
    return edges, tops


# Forked workers inherit a read-only Index via copy-on-write, rather than
# serializing all 4,696 object bodies into every task. Fork is only supported
# on POSIX; other platforms retain the exact sequential implementation.
_SCAN_INDEX = None
_SCAN_CACHE_SCHEMA = 1


def _scan_worker(item):
    key, block = item
    return scan(key, block, _SCAN_INDEX)


def _scan_index_identity(idx):
    """Include all resolver-visible symbol state, not only the source ZIP hash."""
    descriptor = {
        "names": sorted((typ, name, ids) for (typ, name), ids in idx.names.items()),
        "procedures": sorted((typ, oid, sorted(pns.items()))
                             for (typ, oid), pns in idx.pn.items()),
        "nodes": sorted(idx.nodes),
    }
    encoded = json.dumps(descriptor, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode()
    return hashlib.sha256(encoded).hexdigest()


def _scan_cache_identity(idx):
    engine = hashlib.sha256()
    # Include executable analyzers, so any semantic change fails closed.
    for source in (Path(__file__), Path(n.__file__)):
        engine.update(hashlib.sha256(source.read_bytes()).digest())
    engine.update(_scan_index_identity(idx).encode())
    return engine.hexdigest()


def _scan_cache_filename(root, identity, key, block):
    source_digest = hashlib.sha256(block.encode("utf-8")).hexdigest()
    return root / identity[:2] / identity / key[0].lower() / f"{key[1]}-{source_digest}.json"


def _read_scan_cache(path, identity):
    try:
        blob = json.loads(path.read_text(encoding="utf-8"))
        if blob.get("schema") != _SCAN_CACHE_SCHEMA or blob.get("identity") != identity:
            return None
        body = blob.get("result")
        if not isinstance(body, dict) or not isinstance(body.get("edges"), list) or not isinstance(body.get("usage"), list):
            return None
        digest = hashlib.sha256(json.dumps(body, separators=(",", ":"), ensure_ascii=False, sort_keys=True).encode()).hexdigest()
        if digest != blob.get("result_sha256"):
            return None
        return (Counter({tuple(k): int(v) for *k, v in body["edges"]}),
                Counter({tuple(k): int(v) for *k, v in body["usage"]}))
    except (OSError, ValueError, TypeError, KeyError):
        return None


def _write_scan_cache(path, identity, result):
    edges, usage = result
    body = {
        "edges": [list(k) + [v] for k, v in sorted(edges.items())],
        "usage": [list(k) + [v] for k, v in sorted(usage.items())],
    }
    encoded = json.dumps(body, separators=(",", ":"), ensure_ascii=False, sort_keys=True).encode()
    blob = {"schema": _SCAN_CACHE_SCHEMA, "identity": identity,
            "result_sha256": hashlib.sha256(encoded).hexdigest(), "result": body}
    path.parent.mkdir(parents=True, exist_ok=True)
    # Per-run atomic publication: incomplete cache never becomes a valid hit.
    tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
    try:
        tmp.write_text(json.dumps(blob, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def _scan_many(items, idx, workers=1, cache_dir=None):
    """Preserve ordered Counter accumulation with deterministic per-object reuse.

    Scan cache is optional. In full mode callers explicitly disable cache,
    retaining a genuine full computation; parallelism remains permitted.
    """
    ordered = list(items)
    identity = _scan_cache_identity(idx) if cache_dir is not None else None
    root = Path(cache_dir) if cache_dir is not None else None
    pending, results = [], {}
    hits = 0
    for key, block in ordered:
        path = _scan_cache_filename(root, identity, key, block) if root is not None else None
        cached = _read_scan_cache(path, identity) if path is not None else None
        if cached is not None:
            results[key] = cached
            hits += 1
        else:
            pending.append((key, block, path))
    # A single process stays the reference path. Workers share only read-only
    # inherited index and return per-object Counters; parent merges in order.
    if pending:
        if workers > 1 and os.name == "posix":
            global _SCAN_INDEX
            _SCAN_INDEX = idx
            try:
                ctx = multiprocessing.get_context("fork")
                with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as executor:
                    computed = executor.map(_scan_worker, ((key, block) for key, block, _ in pending), chunksize=8)
                    for (key, _, path), result in zip(pending, computed):
                        results[key] = result
                        if path is not None:
                            _write_scan_cache(path, identity, result)
            finally:
                _SCAN_INDEX = None
        else:
            for key, block, path in pending:
                result = scan(key, block, idx)
                results[key] = result
                if path is not None:
                    _write_scan_cache(path, identity, result)
    print(f"[depgraph] scan batch: {len(ordered)} objects; cache hits {hits}; recomputed {len(pending)}; workers {workers if os.name == 'posix' else 1}", flush=True)
    return (results[key] for key, _ in ordered)

def analyze(orig, comp, changed_objs, added, changed, *, workers=None, cache_dir=None):
    """changed_objs: {(type,id)}; added/changed: {(type,id,proc)} from the Semantic Diff report."""
    if workers is None:
        workers = int(os.environ.get("NAV_DEPGRAPH_SCAN_WORKERS", "1"))
    workers = max(1, min(16, int(workers)))
    if cache_dir is None and os.environ.get("NAV_DEPGRAPH_SCAN_CACHE_DIR") and os.environ.get("NAV_DEPGRAPH_SCAN_MODE", "incremental") != "full":
        cache_dir = os.environ["NAV_DEPGRAPH_SCAN_CACHE_DIR"]
    phase_start = time.perf_counter()
    idx = Index({**orig, **comp})
    print(f"[depgraph] phase index: {time.perf_counter() - phase_start:.3f}s", flush=True)
    phase_start = time.perf_counter()
    edges, tops = Counter(), Counter()
    oedges, otops = set(), set()
    identical = set()
    for (key, block), (e, t) in zip(comp.items(), _scan_many(comp.items(), idx, workers, cache_dir)):
        edges.update(e); tops.update(t)
        # Both passes use the same merged Index. Identical raw objects have
        # exactly the same scan output, so reuse baseline edge/usage membership.
        if key in orig and orig[key] == block:
            identical.add(key)
            oedges.update(e); otops.update(t)
    print(f"[depgraph] phase company scans: {time.perf_counter() - phase_start:.3f}s", flush=True)
    phase_start = time.perf_counter()
    remaining = ((key, block) for key, block in orig.items() if key not in identical)
    # Original versions may differ from merged company metadata; cache identity
    # remains the full resolver index, while each source has its own digest.
    baseline_items = list(remaining)
    for e, t in _scan_many(baseline_items, idx, workers, cache_dir):
        oedges.update(e); otops.update(t)
    print(f"[depgraph] phase baseline scans: {time.perf_counter() - phase_start:.3f}s", flush=True)
    phase_start = time.perf_counter()
    print(f"[depgraph] Identical baseline scans reused: {len(identical)}", flush=True)
    orig_procs = {k: set(idx.pn[k]) if idx.source_blocks.get(k) == b else
                  {p.lower() for p in split_procs(b)} for k, b in orig.items()}

    def obj_origin(key):
        if key in orig:
            if key in changed_objs: return "MODIFIED_STANDARD"
            return "STANDARD_UNCHANGED"
        return "CUSTOM"
    @lru_cache(maxsize=131072)
    def key_of(node):
        t, i = obj_of(node).rsplit(" ", 1); return (t, int(i))
    @lru_cache(maxsize=131072)
    def origin(node):
        key = key_of(node)
        if "." not in node: return obj_origin(key)
        p = node.split(".", 1)[1]
        obj_o = obj_origin(key)
        if obj_o == "CUSTOM": return "CUSTOM"
        if (*key, p) in added: return "ADDED"
        if (*key, p) in changed: return "CHANGED"
        return obj_o
    def is_new(src, dst, kind):
        key = key_of(src)
        if key not in orig: return True
        if "." in src and src.split(".", 1)[1].lower() not in orig_procs[key]: return True
        return (src, dst, kind) not in oedges
    def src_class(src, new):
        o = origin(src)
        if o in ("CUSTOM", "ADDED"): return "CUSTOM_OBJECT" if o == "CUSTOM" else "ADDED_PROC"
        if o == "CHANGED" and new: return "CHANGED_PROC"
        if o == "MODIFIED_STANDARD" and "." not in src and new: return "MODIFIED_OBJECT"
        return None

    print(f"[depgraph] phase baseline procedure identities: {time.perf_counter() - phase_start:.3f}s", flush=True)
    phase_start = time.perf_counter()
    objects, procs, edge_rows, use_rows, c2s = [], [], [], [], []
    deg_out, deg_in, nproc = Counter(), Counter(), Counter()
    for (s, d, k), c in edges.items(): deg_out[s] += 1; deg_in[d] += 1
    for key in sorted(set(comp) | set(orig), key=lambda k: (k[0], k[1])):
        node = f"{key[0]} {key[1]}"
        for lc, (p, line, local) in idx.pn[key].items():
            pn_ = f"{node}.{p}"; nproc[node] += 1
            procs.append((pn_, node, p, line, int(local), origin(pn_)))
        objects.append([node, key[0], key[1], idx.obj_name.get(node, ""), obj_origin(key), int(key in orig),
                        int(key in changed_objs), 0, 0, 0])
    for o in objects:
        o[7], o[8], o[9] = nproc[o[0]], deg_out[o[0]], deg_in[o[0]]
    for (s, d, k), c in sorted(edges.items()):
        new = is_new(s, d, k)
        edge_rows.append((s, d, k, c, int(new), obj_of(s), obj_of(d)))
        sc, do = src_class(s, new), origin(d)
        if sc and do in ("STANDARD_UNCHANGED", "MODIFIED_STANDARD", "CHANGED"):
            c2s.append((s, sc, k, d, "MODIFIED_STANDARD" if do in ("MODIFIED_STANDARD", "CHANGED") else "STANDARD", c))
    for (s, tb, op), c in sorted(tops.items()):
        use_rows.append((s, origin(s), tb, idx.obj_name.get(tb, ""), op, c, int((s, tb, op) not in otops or key_of(s) not in orig), obj_of(s)))
    print(f"[depgraph] phase classify and assemble: {time.perf_counter() - phase_start:.3f}s", flush=True)
    return {"objects": objects, "procs": procs, "edges": edge_rows, "usage": use_rows, "c2s": c2s,
            "origin": origin, "names": idx.obj_name}

def parse_diff(path):
    """Read a Semantic Source Diff report (.xlsx workbook or v3 CSV files).

    Returns (changed_objs, added, changed) sets usable by analyze().
    For .xlsx: reads "Object Semantic Summary" and "Procedure Changes" sheets.
    For .csv: auto-detects sheet type by columns; callers should pass both
    <base>_Object_Semantic_Summary.csv and <base>_Procedure_Changes.csv separately
    and merge results, or pass a directory containing them.
    """
    path = Path(path)
    if path.suffix.lower() == ".xlsx":
        # Only these two sheets affect graph classification. Avoid parsing the
        # Dashboard and Section Changes worksheets, preserving exact rows.
        with pd.ExcelFile(path) as workbook:
            required_sheets = [
                name for name in ("Object Semantic Summary", "Procedure Changes")
                if name in workbook.sheet_names
            ]
            x = {name: workbook.parse(name) for name in required_sheets}
        o = x.get("Object Semantic Summary", pd.DataFrame())
        p = x.get("Procedure Changes", pd.DataFrame())
    elif path.suffix.lower() == ".csv":
        import csv as _csv
        _rows = []
        with open(path, newline="", encoding="utf-8") as _f:
            _rdr = _csv.reader(_f)
            _header = next(_rdr, None)
            for _row in _rdr:
                _rows.append(_row)
        if _header:
            _ncol = len(_header)
            _rows = [list(r[:_ncol]) + [""] * max(0, _ncol - len(r)) for r in _rows]
            df = pd.DataFrame(_rows, columns=_header)
        else:
            df = pd.DataFrame()
        cols = {c.lower() for c in df.columns}
        if "procedure" in cols and "change type" in cols:
            o, p = pd.DataFrame(), df
        elif "semantic change detected" in cols:
            o, p = df, pd.DataFrame()
        else:
            o, p = pd.DataFrame(), pd.DataFrame()
    else:
        raise ValueError(f"Unsupported diff format: {path}")
    changed_objs = {
        (str(r["Object Type"]).strip(), int(str(r["Object ID"]).strip()))
        for _, r in o.iterrows()
        if str(r.get("Semantic Change Detected", "")).strip() == "Yes"
    }
    added = {
        (str(r["Object Type"]).strip(), int(str(r["Object ID"]).strip()), str(r["Procedure"]).strip())
        for _, r in p.iterrows()
        if str(r.get("Change Type", "")).strip() == "ADDED"
    }
    changed = {
        (str(r["Object Type"]).strip(), int(str(r["Object ID"]).strip()), str(r["Procedure"]).strip())
        for _, r in p.iterrows()
        if str(r.get("Change Type", "")).strip() == "CHANGED"
    }
    return changed_objs, added, changed

def write_db(path, res):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists(): path.unlink()
    db = sqlite3.connect(path)
    db.executescript("""
    CREATE TABLE objects(node TEXT PRIMARY KEY, type TEXT, id INT, name TEXT, origin TEXT, in_original INT,
        semantic_change INT, procedures INT, out_edges INT, in_edges INT);
    CREATE TABLE procedures(node TEXT PRIMARY KEY, object_node TEXT, name TEXT, line INT, is_local INT, origin TEXT);
    CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT, count INT, new_vs_original INT, src_object TEXT, dst_object TEXT);
    CREATE TABLE table_usage(src TEXT, src_origin TEXT, table_node TEXT, table_name TEXT, usage TEXT, count INT,
        new_vs_original INT, src_object TEXT);
    CREATE TABLE custom_to_standard(src TEXT, src_class TEXT, kind TEXT, dst TEXT, dst_class TEXT, count INT);
    CREATE INDEX ix_e_src ON edges(src); CREATE INDEX ix_e_dst ON edges(dst);
    CREATE INDEX ix_e_so ON edges(src_object); CREATE INDEX ix_e_do ON edges(dst_object);
    CREATE INDEX ix_u_t ON table_usage(table_node); CREATE INDEX ix_c_d ON custom_to_standard(dst);""")
    ins = lambda t, rows, w: db.executemany(f"INSERT INTO {t} VALUES({','.join('?'*w)})", rows)
    ins("objects", res["objects"], 10); ins("procedures", res["procs"], 6); ins("edges", res["edges"], 7)
    ins("table_usage", res["usage"], 8); ins("custom_to_standard", res["c2s"], 6)
    db.commit(); db.close()

def sheet(wb, title, headers, rows):
    ws = wb.create_sheet(title)
    for i in range(1, len(headers) + 1): ws.column_dimensions[get_column_letter(i)].width = 24
    ws.freeze_panes = "A2"
    hdr = []
    for h in headers:
        c = WriteOnlyCell(ws, value=h); c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="1F4E78"); hdr.append(c)
    ws.append(hdr)
    count = 0
    for r in rows:
        if count >= 1_048_574: break  # Excel row limit
        ws.append(list(r)); count += 1
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{count + 1}"
    return count

def write_excel(path, res):
    origin, names, edges = res["origin"], res["names"], res["edges"]
    wb = Workbook(write_only=True)
    # object-level caller/callee
    agg = defaultdict(lambda: [set(), 0, 0, 0])
    for s, d, k, c, new, so, do in edges:
        if so == do: continue
        a = agg[(so, do)]; a[0].add(k); a[1] += c; a[2] += "." in s and "." in d; a[3] |= new
    caller = [(so, origin(so), do, origin(do), ", ".join(sorted(a[0])), a[1], a[2], "Yes" if a[3] else "No")
              for (so, do), a in sorted(agg.items())]
    calls = [(s, origin(s), d, origin(d), c, "Yes" if new else "No") for s, d, k, c, new, *_ in edges if k == "CALL" and "." in s]
    hot = Counter(); hot_src = defaultdict(set)
    for s, sc, k, d, dc, c in res["c2s"]: hot[d] += c; hot_src[d].add(obj_of(s))
    # summary
    ob = Counter(o[4] for o in res["objects"]); pr = Counter(p[5] for p in res["procs"])
    ek = Counter(e[2] for e in edges); cs = Counter(r[1] for r in res["c2s"])
    ws = wb.create_sheet("Summary")
    ws.column_dimensions["A"].width = 42; ws.column_dimensions["B"].width = 14; ws.column_dimensions["C"].width = 90
    rows = [("NAV Dependency Report", "", ""), ("", "", ""), ("Metric", "Count", "Note"),
            ("Objects", len(res["objects"]), "")] + [(f"  objects: {k}", v, "") for k, v in sorted(ob.items())] + \
           [("Procedures", len(res["procs"]), "")] + [(f"  procedures: {k}", v, "") for k, v in sorted(pr.items())] + \
           [("Dependency edges", len(edges), "")] + [(f"  edges: {k}", v, "") for k, v in sorted(ek.items())] + \
           [("Table usage rows", len(res["usage"]), ""), ("Custom-to-standard rows", len(res["c2s"]), "")] + \
           [(f"  from {k}", v, "") for k, v in sorted(cs.items())] + [("", "", ""),
            ("Caveats", "", ""),
            ("Classification rules", "", "Based on baseline presence + Semantic Diff results (Modified=Yes and object ID are ignored)."),
            ("Object in baseline, unchanged", "", "STANDARD_UNCHANGED"),
            ("Object in baseline, changed", "", "MODIFIED_STANDARD"),
            ("Object not in baseline", "", "CUSTOM"),
            ("Procedure new on standard object", "", "ADDED"),
            ("Procedure changed on standard object", "", "CHANGED"),
            ("Changed procedure / object edges", "", "Only edges that are new versus the original count as custom-to-standard."),
            ("Resolution", "", "Static text analysis: dynamic RUNMODAL/RecordRef calls, field-level dependencies and implicit Rec in reports are not resolved."),
            ("Table usage READ/WRITE", "", "Counted per call site of typed Record variables (and Rec/xRec) by method name.")]
    for r in rows: ws.append(list(r))
    sheet(wb, "Objects", ["Node", "Type", "ID", "Name", "Origin", "In Original", "Semantic Change", "Procedures", "Out Edges", "In Edges"], res["objects"])
    sheet(wb, "Caller-Callee", ["Caller", "Caller Origin", "Callee", "Callee Origin", "Kinds", "References", "Proc-level Pairs", "New vs Original"], caller)
    sheet(wb, "Procedure Calls", ["Caller", "Caller Origin", "Callee", "Callee Origin", "Calls", "New vs Original"], calls)
    sheet(wb, "Table Usage", ["Source", "Source Origin", "Table", "Table Name", "Usage", "Count", "New vs Original", "Source Object"], res["usage"])
    sheet(wb, "Custom to Standard", ["Custom Source", "Source Class", "Kind", "Standard Target", "Target Class", "Count", "Target Name"],
          [(*r, names.get(obj_of(r[3]), "")) for r in res["c2s"]])
    sheet(wb, "Standard Hotspots", ["Standard Target", "Name", "Class", "Custom References", "Distinct Custom Objects"],
          [(d, names.get(obj_of(d), ""), "MODIFIED_STANDARD" if origin(d) in ("MODIFIED_STANDARD", "CHANGED") else "STANDARD", c, len(hot_src[d]))
           for d, c in hot.most_common()])
    wb.save(path)

def reach(edges, start, reverse, kinds=("CALL",)):
    # CALL = real code-level calls. VAR/SOURCE/RELATION/TABLE_REF only say "uses the type"; REF (X::"Name")
    # is a loose navigation link. Following them inflates impact (PostItemJnlLine: 121 -> 851 -> 8225).
    adj = defaultdict(list)
    for s, d, k, *_ in edges:
        if k in kinds: adj[d if reverse else s].append(s if reverse else d)
    seen, q = {start}, deque([start])
    while q:
        for nxt in adj[q.popleft()]:
            if nxt not in seen: seen.add(nxt); q.append(nxt)
    seen.discard(start)
    return sorted(seen)

def write_graph_manifest(graph_db_path, source_zip_path, manifest_path=None):
    """Write provenance only for an explicitly supplied, existing ZIP input.

    This records identity; it does not prove graph completeness or runtime paths.
    """
    graph = Path(graph_db_path)
    source = Path(source_zip_path)
    if (not graph.is_file() or not source.is_file() or source.suffix.lower() != ".zip"
            or not zipfile.is_zipfile(source)):
        raise ValueError("graph database and explicit source ZIP must exist")
    def digest(path):
        result = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                result.update(chunk)
        return result.hexdigest()
    manifest = {"schema_version": 1, "source_zip_sha256": digest(source),
                "graph_sha256": digest(graph),
                "source_zip_path": str(source.resolve()),
                "graph_path": str(graph.resolve()),
                "producer": "nav_ai.analysis.depgraph.write_graph_manifest"}
    output = Path(manifest_path) if manifest_path else graph.with_name("depgraph_manifest.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def main():
    ap = argparse.ArgumentParser()
    #ap.add_argument("--original",help="Original (standard) NAV export TXT",default="data/input/original")
    ap.add_argument("--company", required=True, help="Company export ZIP")
    ap.add_argument("--diff", required=True, help="Semantic Source Diff report (.xlsx)")
    #ap.add_argument("--db", default="data/depgraph/depgraph.db")
    ap.add_argument("--excel", default="NAV_Dependency_Report.xlsx")
    ap.add_argument("--source-zip", default=None, help="Explicit source ZIP for graph provenance manifest; omit to leave graph unbound")
    ap.add_argument("--scan-workers", type=int, default=None, help="Process workers for per-object scan (default NAV_DEPGRAPH_SCAN_WORKERS or 1)")
    ap.add_argument("--scan-cache-dir", default=None, help="Optional verified per-object scan cache; full mode disables it")
    ap.add_argument("--impact", action="append", default=[], help='node, e.g. "Codeunit 80.PostItemJnlLine": transitive dependents')
    ap.add_argument("--kinds", default="CALL", help="edge kinds followed by --impact (default CALL; add REF for loose navigation links)")
    args = ap.parse_args()
    original_dir = "data/input/original"
    company_dir = f"data/input/{args.company}"
    db_path = f"data/depgraph/{args.company}/depgraph.db"
    excel_path = f"reports/{args.company}/{args.excel}"
    diff_path = f"reports/{args.company}/{args.diff}"
    # Support both .xlsx workbook and v3 CSV files. For CSV, read object summary and
    # procedure changes from sibling files when available.
    if diff_path.lower().endswith(".csv"):
        base = diff_path[:-4]
        co, ca, cc = parse_diff(Path(f"{base}_Object_Semantic_Summary.csv"))
        _, pa, pc = parse_diff(Path(f"{base}_Procedure_Changes.csv"))
        changed_objs, added, changed = co, ca | pa, cc | pc
    else:
        changed_objs, added, changed = parse_diff(diff_path)
    if args.source_zip:
        source = Path(args.source_zip).resolve()
        company = Path(company_dir).resolve()
        # A digest must identify the *actual* company input, not an arbitrary ZIP.
        if (not company.is_dir() or source not in set(company.rglob("*.zip"))
                or len(list(company.rglob("*.zip"))) != 1
                or any(company.rglob("*.txt"))):
            ap.error("--source-zip requires the sole company ZIP input with no additional TXT sources")
    started = time.perf_counter()
    original, company = n.load_original(original_dir), n.load_company(company_dir)
    print(f"[depgraph] load sources: {time.perf_counter()-started:.3f}s", flush=True)
    started = time.perf_counter()
    scan_cache = args.scan_cache_dir or os.environ.get("NAV_DEPGRAPH_SCAN_CACHE_DIR")
    if os.environ.get("NAV_DEPGRAPH_SCAN_MODE") == "full":
        scan_cache = None
    res = analyze(original, company, changed_objs, added, changed,
                  workers=args.scan_workers, cache_dir=scan_cache)
    print(f"[depgraph] analyze: {time.perf_counter()-started:.3f}s", flush=True)
    Path(excel_path).parent.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    write_db(db_path, res)
    print(f"[depgraph] SQLite: {time.perf_counter()-started:.3f}s", flush=True)
    started = time.perf_counter()
    write_excel(excel_path, res)
    print(f"[depgraph] Excel: {time.perf_counter()-started:.3f}s", flush=True)
    if args.source_zip:
        write_graph_manifest(db_path, args.source_zip)
    print(f"objects {len(res['objects'])}  procedures {len(res['procs'])}  edges {len(res['edges'])}  "
          f"table-usage {len(res['usage'])}  custom->standard {len(res['c2s'])}")
    print(f"DB: {db_path}\nExcel: {excel_path}")
    for t in args.impact:
        r = reach(res["edges"], t, True, tuple(args.kinds.split(","))); print(f"IMPACT {t}: {len(r)}"); [print("  ", x) for x in r[:40]]

if __name__ == "__main__":
    main()
