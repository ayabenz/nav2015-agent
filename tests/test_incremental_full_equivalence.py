"""Controlled real parser/graph/planner/tracer differential oracle.

This is bounded static equivalence, not proof for all Datascrip branches.
"""
import json
import shutil
import sqlite3
import sys
from pathlib import Path

import pytest

from nav_ai.analysis.depgraph import analyze, write_db
from nav_ai.analysis.ingest import ingest_directory
from nav_ai.analysis.incremental import build_incremental_impact_plan
from nav_ai.analysis.semantic_diff import load_objects
from nav_ai.analysis.source_discovery import trace_call_graph

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts/workflows'))
from inventory_utils import build_candidate_dependency_snapshot, assess_candidate_source_impact


def export(number, target=None, body="MESSAGE('old');"):
    var = f'      Next@1 : Codeunit {target};\n' if target else ''
    call = '      Next.Execute;\n' if target else ''
    return (f'OBJECT Codeunit {number} Example{number}\n{{\n  PROPERTIES\n  {{\n  }}\n'
            f'  CODE\n  {{\n    VAR\n{var}'
            f'    PROCEDURE Execute@1();\n    BEGIN\n{call}      {body}\n'
            '    END;\n  }\n}\n')


def graph(source, path):
    write_db(path, analyze({}, load_objects(source), set(), set(), set()))


def trace(db, source, node):
    with sqlite3.connect(db) as conn:
        conn.row_factory = sqlite3.Row
        return trace_call_graph(conn, node, [str(source)], max_depth=8, max_nodes=100,
                                analyze_conditions=True, checkpoint_identity='controlled-v1')


def comparable(result):
    # Exclude scheduling/cache statistics; compare semantic output and diagnostics.
    return {k: result.get(k) for k in (
        'procedures', 'call_edges', 'business_flow', 'process_summary',
        'table_dependencies', 'table_dependency_coverage_complete',
        'unresolved_call_targets', 'object_dispatch_targets', 'truncated')}


@pytest.mark.parametrize('change', ['leaf', 'unrelated', 'edge_retarget', 'addition', 'deletion', 'cycle', 'root_retarget', 'procedure_rename'])
def test_controlled_incremental_outputs_equal_fresh_full(tmp_path, change):
    source = tmp_path / 'source'; source.mkdir()
    initial = {1: export(1, 2), 2: export(2, 3), 3: export(3), 4: export(4)}
    for number, content in initial.items():
        (source / f'Codeunit{number}.txt').write_text(content)
    parsed = tmp_path / 'parsed'; snapshots = tmp_path / 'snapshots'
    ingest_directory(source, parsed, snapshots)
    previous_manifest = tmp_path / 'previous.json'
    shutil.copyfile(parsed / 'run_manifest.json', previous_manifest)
    old_db = tmp_path / 'old.db'; graph(source, old_db)
    previous = {f'Codeunit {n}': trace(old_db, source, f'Codeunit {n}') for n in initial}

    current = dict(initial)
    if change == 'leaf': current[3] = export(3, body="IF TRUE THEN ERROR('changed leaf');")
    elif change == 'unrelated': current[4] = export(4, body="ERROR('changed isolated');")
    elif change == 'edge_retarget': current[2] = export(2, 4)
    elif change == 'addition': current.update({2: export(2, 5), 5: export(5)})
    elif change == 'cycle': current[3] = export(3, 1)
    elif change == 'root_retarget': current[1] = export(1, 4)
    elif change == 'procedure_rename': current[3] = export(3).replace('PROCEDURE Execute@1', 'PROCEDURE Renamed@1')
    else:
        del current[3]
        (source / 'Codeunit3.txt').unlink()
        current[2] = export(2)
    for number, content in current.items():
        (source / f'Codeunit{number}.txt').write_text(content)
    incremental = ingest_directory(source, parsed, snapshots)
    fresh_inventory = ingest_directory(source, tmp_path / 'full', snapshots, mode='full')
    assert incremental['objects'] == fresh_inventory['objects']
    assert incremental['incremental']['reused_files'], 'exercise actual reuse, not a full reparse'

    new_db = tmp_path / 'new.db'; graph(source, new_db)
    plan = build_incremental_impact_plan(parsed / 'run_manifest.json', previous_manifest, new_db, old_db)
    assert plan['requires_full_analysis'] is False
    affected = set(plan['affected_current_objects'])
    expected = {'leaf': {1, 2, 3}, 'unrelated': {4}, 'edge_retarget': {1, 2},
                'addition': {1, 2, 5}, 'deletion': {1, 2}, 'cycle': {1, 2, 3},
                'root_retarget': {1}, 'procedure_rename': {1, 2, 3}}[change]
    assert affected == {f'Codeunit {n}' for n in expected}
    changed_labels = {f'Codeunit{n}.txt' for n in set(initial) | set(current)
                      if initial.get(n) != current.get(n)}
    selected = {}
    reused = []
    for n in current:
        node = f'Codeunit {n}'
        if node in affected:
            selected[node] = trace(new_db, source, node)
        else:
            snapshot = build_candidate_dependency_snapshot(previous[node], node)
            assert assess_candidate_source_impact(snapshot, changed_labels)['reusable']
            selected[node] = previous[node]
            reused.append(node)
    assert reused
    full = {f'Codeunit {n}': trace(new_db, source, f'Codeunit {n}') for n in current}
    assert {k: comparable(v) for k, v in selected.items()} == {k: comparable(v) for k, v in full.items()}
    # Ensure mutations changed observable output; equality alone must not pass on empty results.
    assert any(comparable(full[n]) != comparable(previous[n]) for n in affected if n in previous)
    assert all(v['procedures'] for v in full.values())


def test_original_datascrip_exports_incremental_parse_matches_full(tmp_path):
    """Real per-object source shape; mutate only a disposable copied export."""
    import zipfile
    root = Path(__file__).resolve().parents[1]
    source = tmp_path / 'source'; source.mkdir()
    members = ['codeunit/Codeunit50000.txt', 'codeunit/Codeunit50002.txt', 'page/Page130.txt']
    with zipfile.ZipFile(root / 'data/input/datascrip/datascrip.zip') as z:
        for member in members:
            path = source / member; path.parent.mkdir(exist_ok=True)
            path.write_bytes(z.read(member))
    parsed = tmp_path / 'parsed'; snapshots = tmp_path / 'snapshots'
    before = ingest_directory(source, parsed, snapshots)
    changed = source / members[1]
    original = changed.read_text(encoding='utf-8-sig')
    assert 'SalesShptHeader.Feedback := FALSE;' in original
    changed.write_text(original.replace('SalesShptHeader.Feedback := FALSE;', 'SalesShptHeader.Feedback := TRUE;'), encoding='utf-8')
    incremental = ingest_directory(source, parsed, snapshots)
    full = ingest_directory(source, tmp_path / 'full', snapshots, mode='full')
    assert incremental['objects'] == full['objects']
    assert incremental['incremental']['changed_objects'] == ['Codeunit:50002']
    assert incremental['incremental']['parsed_files'] == [members[1]]
    assert set(incremental['incremental']['reused_files']) == {members[0], members[2]}
    assert before['objects'] != full['objects']



def test_real_datascrip_source_mutation_selective_trace_matches_fresh_full(tmp_path):
    """Differential oracle using unchanged NAV exports plus one disposable mutation.

    A selective trace may reuse only when the dependency proof permits it.
    Unknown impact is a conservative rebuild, never assumed equivalence.
    """
    import zipfile
    root = Path(__file__).resolve().parents[1]
    source = tmp_path / 'real-source'
    members = ['codeunit/Codeunit50000.txt', 'codeunit/Codeunit50002.txt',
               'page/Page130.txt']
    with zipfile.ZipFile(root / 'data/input/datascrip/datascrip.zip') as archive:
        for member in members:
            target = source / member
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(archive.read(member))
    old_db = tmp_path / 'real-before.db'
    graph(source, old_db)
    nodes = ['Codeunit 50000', 'Codeunit 50002', 'Page 130']
    previous = {node: trace(old_db, source, node) for node in nodes}
    target = source / members[1]
    original = target.read_text(encoding='utf-8-sig')
    anchor = 'SalesShptHeader.Feedback := FALSE;'
    assert original.count(anchor) >= 1
    target.write_text(original.replace(anchor, 'SalesShptHeader.Feedback := TRUE;', 1),
                      encoding='utf-8')
    new_db = tmp_path / 'real-after.db'
    graph(source, new_db)
    changed_labels = {members[1]}
    selective, reused = {}, []
    for node in nodes:
        proof = build_candidate_dependency_snapshot(previous[node], node)
        assessment = assess_candidate_source_impact(proof, changed_labels)
        if assessment['reusable']:
            selective[node] = previous[node]
            reused.append(node)
        else:
            selective[node] = trace(new_db, source, node)
    full = {node: trace(new_db, source, node) for node in nodes}
    assert {node: comparable(result) for node, result in selective.items()} == {
        node: comparable(result) for node, result in full.items()}
    assert 'Codeunit 50002' not in reused, 'changed source cannot reuse its own trace'
    assert all(full[node]['procedures'] for node in nodes)
