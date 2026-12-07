#!/usr/bin/env python3
"""Plan and selectively refresh extracted NAV object/caller folders after source changes."""
from __future__ import annotations
import argparse, json, re, sqlite3, subprocess, zipfile
from pathlib import Path

OBJECT_RE = re.compile(r"^OBJECT\s+(Table|Page|Codeunit|Report|XMLport|MenuSuite|Form|Dataport|Query)\s+(\d+)\s+(.+?)\s*$", re.I | re.M)
CALLER_TARGETS = {
    "item_post_callers": 22, "item_batch_post_callers": 23,
    "purchase_post_callers": 90, "stocktake_entrypoints_callers": 50107,
    "transfer_post_callers/5704": 5704, "transfer_post_callers/5705": 5705,
}
def read_objects(path: Path):
    result = {}
    with zipfile.ZipFile(path) as zf:
        for name in sorted(zf.namelist()):
            if not name.lower().endswith(".txt"): continue
            text = zf.read(name).decode("utf-8-sig", errors="replace").replace("\r\n","\n").replace("\r","\n")
            matches = list(OBJECT_RE.finditer(text))
            for i,m in enumerate(matches):
                key=f"{m.group(1).title()} {int(m.group(2))}"
                body=text[m.start():matches[i+1].start() if i+1<len(matches) else len(text)]
                if key in result and result[key] != body: raise RuntimeError(f"Duplicate conflicting source object: {key}")
                result[key]=body
    return result
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--base-zip", required=True, type=Path); ap.add_argument("--head-zip", required=True, type=Path)
    ap.add_argument("--depgraph", required=True, type=Path); ap.add_argument("--base-source-commit", required=True); ap.add_argument("--head-source-commit", required=True); ap.add_argument("--reports", type=Path, default=Path("reports/datascrip"))
    ap.add_argument("--plan", type=Path, default=Path("reports/datascrip/selective_regeneration_plan.json"))
    ap.add_argument("--execute", action="store_true")
    a=ap.parse_args()
    before,after=read_objects(a.base_zip),read_objects(a.head_zip)
    changed=sorted(k for k in before.keys()|after.keys() if before.get(k)!=after.get(k))
    if not changed:
        import hashlib
        plan={"schema":2,"base_source_commit":a.base_source_commit,"head_source_commit":a.head_source_commit,
              "source_archive_sha256":hashlib.sha256(a.head_zip.read_bytes()).hexdigest(),
              "base_source_archive_sha256":hashlib.sha256(a.base_zip.read_bytes()).hexdigest(),
              "dependency_graph":str(a.depgraph),"dependency_graph_sha256":None,
              "changed_objects":[],"affected_objects":[],"regenerated":[],"stale_or_manual":[],
              "source_object_count":len(after)}
        a.plan.parent.mkdir(parents=True,exist_ok=True)
        a.plan.write_text(json.dumps(plan,indent=2)+"\\n",encoding="utf-8")
        print(json.dumps(plan,indent=2))
        return
    if not a.depgraph.is_file(): raise SystemExit(f"Fresh dependency graph missing: {a.depgraph}")
    db=sqlite3.connect(a.depgraph)
    tables={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    required={"edges","table_usage"}
    if not required.issubset(tables): raise SystemExit(f"Dependency graph schema incomplete: {required-tables}")
    reverse={}
    for src,dst in db.execute("SELECT src_object,dst_object FROM edges WHERE src_object IS NOT NULL AND dst_object IS NOT NULL"):
        reverse.setdefault(dst,set()).add(src)
    for src,table in db.execute("SELECT src_object,table_node FROM table_usage WHERE src_object IS NOT NULL AND table_node IS NOT NULL"):
        reverse.setdefault(table,set()).add(src)
    db.close()
    affected=set(changed); frontier=list(changed)
    while frontier:
        node=frontier.pop()
        for caller in reverse.get(node,()):
            if caller not in affected: affected.add(caller); frontier.append(caller)
    dirs=sorted(p for p in a.reports.iterdir() if p.is_dir())
    dirs.extend(a.reports / rel for rel in CALLER_TARGETS if (a.reports / rel).is_dir())
    plan={"schema":2,"base_source_commit":a.base_source_commit,"head_source_commit":a.head_source_commit,
          "source_archive_sha256":__import__("hashlib").sha256(a.head_zip.read_bytes()).hexdigest(),
          "base_source_archive_sha256":__import__("hashlib").sha256(a.base_zip.read_bytes()).hexdigest(),
          "dependency_graph":str(a.depgraph),"dependency_graph_sha256":__import__("hashlib").sha256(a.depgraph.read_bytes()).hexdigest(),
          "changed_objects":changed,"affected_objects":sorted(affected),"regenerated":[],"stale_or_manual":[],"source_object_count":len(after)}
    caller_map={str(k):v for k,v in CALLER_TARGETS.items()}
    for folder in dirs:
        rel=folder.relative_to(a.reports).as_posix()
        if rel=="business_process" or rel=="runtime_validation" or rel.endswith("_flow") or rel in {"sales","sales_next","ownership","ownership_transfer","p2b","stocktake","stocktake_queue","transfer_tables","transfer_variants","transfer_wrappers","warehouse_shipment_deep","warehouse_shipment_wrappers","sales_return_warehouse"}:
            plan["stale_or_manual"].append({"folder":rel,"reason":"Dokumen proses/runtime memerlukan generator khusus; tidak ditimpa oleh extractor objek."})
            continue
        target=CALLER_TARGETS.get(rel)
        if target is not None:
            target_node=f"Codeunit {target}"
            # Only changed source objects containing a recognized target reference can alter this list.
            patterns=[rf'(?i)\b(?:CODEUNIT\s*::\s*|Codeunit\s+)"?{target}"?\b',
                      rf'(?i)\bCODEUNIT\s*\.\s*RUN\s*\(\s*{target}\b']
            known_symbols={22:"Item Jnl.-Post Line",23:"Item Jnl.-Post Batch",90:"Purch.-Post",
                           241:"Item Jnl.-Post",5704:"TransferOrder-Post Shipment",5705:"TransferOrder-Post Receipt"}
            if target in known_symbols: patterns.append(rf'(?i)CODEUNIT\s*::\s*"{re.escape(known_symbols[target])}"')
            if target==50107:
                patterns.extend([r'(?i)\bBlockStocktakeSalesHeader\b',r'(?i)\bBlockStocktakePurchaseHeader\b',
                                 r'(?i)\bBlockStocktakeTransferHeader\b',r'(?i)\bBlockStocktakeWarehouseReceiptHeader\b'])
            impacted=any(key in after and any(re.search(p,after[key]) for p in patterns) for key in changed)
            if impacted and a.execute:
                subprocess.run(["python","scripts/export_nav_callers.py","--input",str(a.head_zip),"--output",str(folder),"--target-codeunit-id",str(target)],check=True)
            if impacted: plan["regenerated"].append({"folder":rel,"strategy":"callers","target_codeunit":target})
            continue
        ids=[]
        for file in folder.glob("*.txt"):
            m=re.fullmatch(r"(Table|Page|Codeunit|Report|XMLport|MenuSuite|Query)_(\d+)\.txt",file.name,re.I)
            if m:
                node=f"{m.group(1).title()} {int(m.group(2))}"
                if node in affected and node in after: ids.append(f"{m.group(1).title()}:{int(m.group(2))}")
                elif node in affected and node not in after and a.execute: file.unlink()
        if ids:
            if a.execute:
                subprocess.run(["python","scripts/export_nav_objects.py","--input",str(a.head_zip),"--output",str(folder),"--objects",*sorted(ids)],check=True)
            plan["regenerated"].append({"folder":rel,"strategy":"objects","objects":sorted(ids)})
    a.plan.parent.mkdir(parents=True,exist_ok=True)
    a.plan.write_text(json.dumps(plan,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(plan,indent=2))
if __name__=="__main__": main()
