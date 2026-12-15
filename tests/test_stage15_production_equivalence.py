"""Explicit expensive acceptance gate; excluded from normal runs."""
import os
import hashlib
import json
import shutil
import sqlite3
import zipfile
import time
from pathlib import Path
import pytest

@pytest.mark.skipif(os.getenv('NAV_STAGE15_PRODUCTION_EQUIVALENCE') != '1', reason='explicit acceptance only')
def test_full_catalog_source_change(tmp_path):
    from nav_ai.analysis.depgraph import analyze, write_db
    from nav_ai.analysis.ingest import ingest_directory
    from nav_ai.analysis.incremental import build_incremental_impact_plan
    from nav_ai.analysis.semantic_diff import load_objects
    from nav_ai.analysis.source_discovery import trace_call_graph
    import sys
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root/'scripts/workflows'))
    from knowledge_lifecycle import candidate_plan
    from inventory_utils import build_candidate_dependency_snapshot
    source = tmp_path/'source'
    source.mkdir()
    with zipfile.ZipFile(root/'data/input/datascrip/datascrip.zip') as z:
        for name in z.namelist():
            if name.lower().endswith('.txt'):
                target = source/name
                assert target.resolve().is_relative_to(source.resolve())
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(z.read(name))
    catalog = json.loads((root/'reports/datascrip/business_process/candidate_manifest.json').read_text())['candidates']
    keys = sorted(catalog)
    assert len(keys) == 785
    def hashes():
        return {p.relative_to(source).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in source.rglob('*.txt')}
    def graph(path):
        write_db(path, analyze({},load_objects(source),set(),set(),set()))
    from nav_ai.analysis.business_inventory import _write_object_structure_report
    from nav_ai.analysis.source_discovery import build_source_catalog
    catalogs = {}
    indexes = {}
    started = time.monotonic()
    def trace(db,key):
        with __import__('contextlib').closing(sqlite3.connect(db)) as conn:
            conn.row_factory=sqlite3.Row
            if db not in catalogs:
                catalogs[db] = build_source_catalog([str(source)])
                adjacency = {}
                for src, dst in conn.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
                    adjacency.setdefault(src, []).append(dst)
                indexes[db] = (adjacency, {row[0] for row in conn.execute('SELECT node FROM procedures')})
            try:
                return trace_call_graph(conn,key,[str(source)],max_depth=2,max_nodes=500,analyze_conditions=True,source_catalog=catalogs[db],call_graph_index=indexes[db],checkpoint_identity='stage15-production-equivalence')
            except ValueError as exc:
                if str(exc) != f'Object has no indexed procedures or object-scope calls: {key}':
                    raise
                output = tmp_path/'structural'
                output.mkdir(exist_ok=True)
                report = _write_object_structure_report({'object': key}, catalogs[db], output)
                assert report is not None, f'Missing structural evidence for {key}'
                return {'terminal_structure': report, 'truncated': True}

    def comparable(value):
        return {k:value.get(k) for k in ('procedures','call_edges','business_flow','process_summary','table_dependencies','unresolved_call_targets','truncated','terminal_structure')}
    parsed=tmp_path/'parsed'; snaps=tmp_path/'snaps'
    ingest_directory(source,parsed,snaps)
    previous=tmp_path/'previous.json'
    shutil.copyfile(parsed/'run_manifest.json',previous)
    old_db=tmp_path/'old.db'; graph(old_db)
    old_hashes=hashes()
    records={}; old={}
    for i,key in enumerate(keys):
        value=trace(old_db,key); old[key]=comparable(value)
        if (i+1)%25 == 0:
            print(f'Baseline {i+1}/{len(keys)} elapsed={time.monotonic()-started:.1f}s', flush=True)
        relative=f'candidate-{i}.json'
        data=json.dumps(value,sort_keys=True).encode()
        (tmp_path/relative).write_bytes(data)
        records[key]={'status':'completed','files':{relative:hashlib.sha256(data).hexdigest()},
            'semantic_fingerprint':'same-analyzer','run_policy':{'requested_max_depth':2,'max_nodes':500},
            'trace_truncated':bool(value.get('truncated')),'dependency_snapshot':build_candidate_dependency_snapshot(value,key)}
    target=source/'codeunit/Codeunit8613.txt'
    data=target.read_bytes()
    assert b'Value := SourceValue;' in data
    target.write_bytes(data.replace(b'Value := SourceValue;',b'Value := 42;',1))
    ingest_directory(source,parsed,snaps)
    new_db=tmp_path/'new.db'; graph(new_db)
    impact=build_incremental_impact_plan(parsed/'run_manifest.json',previous,new_db,old_db)
    plan=candidate_plan(records,keys,old_hashes,hashes(),semantic_fingerprint='same-analyzer',
        artifact_root=tmp_path,run_policy={'requested_max_depth':2,'max_nodes':500},impact=impact)
    mismatches=[]; changed=0
    for i,row in enumerate(plan['decisions'],1):
        key=row['candidate_id']
        fresh=comparable(trace(new_db,key))
        selective=old[key] if row['action']=='reuse' else comparable(trace(new_db,key))
        changed+=fresh!=old[key]
        if selective!=fresh: mismatches.append(key)
        if i%25 == 0:
            print(f'Differential {i}/{len(keys)} elapsed={time.monotonic()-started:.1f}s', flush=True)
    receipt={'candidate_count':len(keys),'source_object_count':len(old_hashes),'counts':plan['counts'],
        'elapsed_seconds':round(time.monotonic()-started,2),'changed_outputs':changed,'mismatches':mismatches,'plan_snapshot':plan['input_snapshot_sha256']}
    Path('stage15-production-equivalence.json').write_text(json.dumps(receipt,indent=2))
    assert not mismatches
    assert changed > 0
    assert plan['counts']['reuse'] > 0
