"""Lifecycle planning must prove reuse and retain producer provenance."""
import copy
import hashlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts/workflows'))
from knowledge_lifecycle import audit_baseline, candidate_plan, safe_file, verify_plan


def fixture(tmp_path):
    (tmp_path / 'report.md').write_text('verified report')
    record = {'status':'completed','files':{'report.md':hashlib.sha256(b'verified report').hexdigest()},
              'semantic_fingerprint':'semantic-v1', 'source_sha':'original-source',
              'analysis_fingerprint':'original-analysis',
              'run_policy':{'requested_max_depth':5,'max_nodes':100},'trace_truncated':False,
              'dependency_snapshot':{'schema_version':2,'candidate_id':'Codeunit 1',
                'objects':['Codeunit 1'],'source_labels':{'Codeunit 1':['codeunit/Codeunit1.txt']},
                'coverage':{'schema_version':3,'frontier_count':0,'source_resolution_complete':True,
                            'static_call_graph_complete':True}}}
    return dict(previous={'Codeunit 1':record},current_ids=['Codeunit 1'],
                old_members={'codeunit/Codeunit1.txt':'old','codeunit/Codeunit2.txt':'old'},
                new_members={'codeunit/Codeunit1.txt':'old','codeunit/Codeunit2.txt':'new'},
                semantic_fingerprint='semantic-v1',artifact_root=tmp_path,
                run_policy={'requested_max_depth':5,'max_nodes':100},
                impact={'requires_full_analysis':False,'affected_current_objects':['Codeunit 2']})


def test_verified_unrelated_change_reuses_without_relabelling(tmp_path):
    args=fixture(tmp_path); before=copy.deepcopy(args)
    plan=candidate_plan(**args)
    assert plan['counts']=={'reuse':1,'rebuild':0,'retire':0}
    assert plan['decisions'][0]['original_provenance']==before['previous']['Codeunit 1']
    assert args == before
    assert candidate_plan(**args)==plan


@pytest.mark.parametrize('failure', ['analyzer','digest','missing','dynamic','frontier','table','schema',
    'added','deleted','root','policy','policy_missing','graph','identity','source','nonterminal'])
def test_fail_closed(tmp_path,failure):
    args=fixture(tmp_path); rec=args['previous']['Codeunit 1']; snap=rec['dependency_snapshot']
    if failure=='analyzer': args['semantic_fingerprint']='semantic-v2'
    elif failure=='digest': (tmp_path/'report.md').write_text('tampered')
    elif failure=='missing': (tmp_path/'report.md').unlink()
    elif failure=='dynamic': snap['coverage']['static_call_graph_complete']=False
    elif failure=='frontier': snap['coverage']['frontier_count']=1
    elif failure=='table': snap['coverage']['source_resolution_complete']=False
    elif failure=='schema': snap['schema_version']=99
    elif failure=='added': args['new_members']['codeunit/Codeunit3.txt']='added'
    elif failure=='deleted': del args['new_members']['codeunit/Codeunit2.txt']
    elif failure=='root': args['impact']['affected_current_objects']=['Codeunit 1']
    elif failure=='policy': args['run_policy']['requested_max_depth']=10
    elif failure=='policy_missing': del rec['run_policy']
    elif failure=='graph': args['impact']=None
    elif failure=='identity': snap['candidate_id']='Codeunit 2'
    elif failure=='source': args['new_members']['codeunit/Codeunit1.txt']='new'
    elif failure=='nonterminal': rec['status']='pending'
    plan=candidate_plan(**args)
    assert plan['counts']['rebuild']==1
    assert plan['counts']['reuse']==0


@pytest.mark.parametrize('invalid', [None, [], 'broken', {'candidate_id':'Codeunit 1'},
    {'candidate_id':'Codeunit 1','source_labels':None}])
def test_malformed_dependency_proof_never_grants_reuse(tmp_path, invalid):
    args = fixture(tmp_path)
    args['previous']['Codeunit 1']['dependency_snapshot'] = invalid
    result = candidate_plan(**args)
    assert result['counts'] == {'reuse':0,'rebuild':1,'retire':0}


def test_discovery_reconciles_new_and_retired(tmp_path):
    args=fixture(tmp_path); args['current_ids']=['Codeunit 2']
    plan=candidate_plan(**args)
    assert plan['counts']=={'reuse':0,'rebuild':1,'retire':1}


def test_reject_duplicate_catalog_and_escaping_path(tmp_path):
    args=fixture(tmp_path); args['current_ids']*=2
    with pytest.raises(ValueError): candidate_plan(**args)
    with pytest.raises(ValueError): safe_file(tmp_path,'../outside')


def test_real_baseline_preserves_all_785_report_digests():
    result=audit_baseline()
    assert result['candidate_count']==785
    assert len(result['candidates'])==785
    import json
    root = Path(__file__).resolve().parents[1]
    current_manifest = json.loads((root / 'reports/datascrip/business_process/candidate_manifest.json').read_text())
    baseline = json.loads((root / 'reports/datascrip/runtime_validation/stage15/baseline.json').read_text())
    assert result['historical_analysis'] == current_manifest['analysis_fingerprint']
    assert baseline['historical_analysis'] == 'dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f'
    assert result['historical_analysis'] != baseline['historical_analysis']
    assert result['historical_global'] == current_manifest['global_analysis_fingerprint']
    assert result['historical_global'] != baseline['historical_global']


@pytest.mark.parametrize('change',['source','analyzer','corrupt','addition','deletion'])
def test_real_source_selective_plan_equals_fresh_full(tmp_path,change):
    import json
    import shutil
    import zipfile
    from nav_ai.analysis.depgraph import analyze,write_db
    from nav_ai.analysis.ingest import ingest_directory
    from nav_ai.analysis.incremental import build_incremental_impact_plan
    from nav_ai.analysis.semantic_diff import load_objects
    from nav_ai.analysis.source_discovery import trace_call_graph
    from inventory_utils import build_candidate_dependency_snapshot
    import sqlite3
    source=tmp_path/'source';source.mkdir()
    root=Path(__file__).resolve().parents[1]
    with zipfile.ZipFile(root/'data/input/datascrip/datascrip.zip') as z:
        for n in (8613,9654): (source/f'Codeunit{n}.txt').write_bytes(z.read(f'codeunit/Codeunit{n}.txt'))
    def hashes():return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in source.glob('*.txt')}
    def graph(path):write_db(path,analyze({},load_objects(source),set(),set(),set()))
    def trace(db,key):
        with sqlite3.connect(db) as conn:
            conn.row_factory=sqlite3.Row
            return trace_call_graph(conn,key,[str(source)],max_depth=8,max_nodes=100,analyze_conditions=True,checkpoint_identity='real-source-fixture')
    def comparable(result):return {k:result.get(k) for k in ('procedures','call_edges','business_flow','process_summary','table_dependencies','unresolved_call_targets','truncated')}
    parsed=tmp_path/'parsed'; snaps=tmp_path/'snaps'
    ingest_directory(source,parsed,snaps)
    previous_manifest=tmp_path/'previous.json';shutil.copyfile(parsed/'run_manifest.json',previous_manifest)
    old_db=tmp_path/'old.db';graph(old_db)
    old_hashes=hashes();old_outputs={f'Codeunit {n}':trace(old_db,f'Codeunit {n}') for n in (8613,9654)}
    records={}
    for key,value in old_outputs.items():
        relative=key.replace(' ','_')+'.json';data=json.dumps(value,sort_keys=True).encode();(tmp_path/relative).write_bytes(data)
        records[key]={'status':'completed','files':{relative:hashlib.sha256(data).hexdigest()},
            'semantic_fingerprint':'original','run_policy':{'requested_max_depth':8,'max_nodes':100},
            'trace_truncated':False,'dependency_snapshot':build_candidate_dependency_snapshot(value,key)}
    keys=list(records)
    if change=='source':
        p=source/'Codeunit8613.txt';p.write_text(p.read_text().replace('Value := SourceValue;','Value := 42;'))
    elif change=='corrupt':(tmp_path/'Codeunit_9654.json').write_text('corrupt')
    elif change=='addition':
        with zipfile.ZipFile(root/'data/input/datascrip/datascrip.zip') as z:(source/'Codeunit5603.txt').write_bytes(z.read('codeunit/Codeunit5603.txt'))
        keys.append('Codeunit 5603')
    elif change=='deletion':(source/'Codeunit8613.txt').unlink();keys.remove('Codeunit 8613')
    ingest_directory(source,parsed,snaps)
    new_db=tmp_path/'new.db';graph(new_db)
    impact=build_incremental_impact_plan(parsed/'run_manifest.json',previous_manifest,new_db,old_db)
    plan=candidate_plan(records,keys,old_hashes,hashes(),semantic_fingerprint='changed' if change=='analyzer' else 'original',
        artifact_root=tmp_path,run_policy={'requested_max_depth':8,'max_nodes':100},impact=impact)
    selective={r['candidate_id']:old_outputs[r['candidate_id']] if r['action']=='reuse' else trace(new_db,r['candidate_id'])
               for r in plan['decisions'] if r['action']!='retire'}
    full={key:trace(new_db,key) for key in keys}
    assert {k:comparable(v) for k,v in selective.items()}=={k:comparable(v) for k,v in full.items()}
    assert full['Codeunit 9654']['procedures']
    if change=='source':
        assert plan['counts']['reuse']==1
        assert comparable(old_outputs['Codeunit 8613'])!=comparable(full['Codeunit 8613'])
    if change=='analyzer':
        assert plan['counts']=={'reuse':0,'rebuild':2,'retire':0}
        assert {r['reason'] for r in plan['decisions']}=={'unproved_analyzer_compatibility'}
        assert all(r['original_provenance'] is None for r in plan['decisions'])
    if change=='corrupt':
        assert plan['counts']['rebuild'] >= 1
        assert any(r['reason']=='corrupt_payload' for r in plan['decisions'])
    if change=='addition':
        assert any(r['candidate_id']=='Codeunit 5603' and r['action']=='rebuild'
                   for r in plan['decisions'])
    if change=='deletion':
        assert any(r['candidate_id']=='Codeunit 8613' and r['action']=='retire'
                   for r in plan['decisions'])


def test_global_dispatch_reconciles_complete_catalog_and_pins_hardened():
    import yaml
    root=Path(__file__).resolve().parents[1]
    global_workflow=(root/'.github/workflows/datascrip-global-analysis.yml').read_text()
    dispatch=global_workflow.split('name: Dispatch Candidate Inventory after Global Analysis',1)[1]
    assert "workflow_id: 'datascrip-candidate-inventory-hardened.yml'" in dispatch
    assert "candidate_ids: focused ? 'Codeunit 80' : ''" in dispatch
    assert "skip_completed_candidate: (fullRebuild || focused) ? 'false' : 'true'" in dispatch
    standalone=yaml.load((root/'.github/workflows/datascrip-candidate-inventory-testing.yml').read_text(),Loader=yaml.BaseLoader)
    assert standalone['permissions']['contents']=='read'
    assert "github.ref_name == 'datascrip'" in standalone['jobs']['prepare']['if']
    assert "expected_commit_sha:" in dispatch
    hardened=(root/'.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text()
    doc=yaml.load(hardened,Loader=yaml.BaseLoader)
    assert 'expected_commit_sha' in doc['on']['workflow_dispatch']['inputs']
    for job in doc['jobs'].values():
        for step in job.get('steps',[]):
            if step.get('uses','').startswith('actions/checkout@'):
                assert step['with']['ref']=='${{ inputs.expected_commit_sha || github.sha }}'


def test_native_hardened_staging_publishes_verified_immutable_generation():
    """Native opt-in staging must persist the validated generation, not just its receipt."""
    import yaml
    root = Path(__file__).resolve().parents[1]
    workflow = yaml.load(
        (root / '.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text(),
        Loader=yaml.BaseLoader,
    )
    stage = workflow['jobs']['stage-knowledge']
    assert 'inputs.stage_knowledge_generation' in stage['if']
    steps = stage['steps']
    validation = next(s for s in steps if s.get('name') == 'Validate immutable staged generation manifest and payload')
    assert 'GenerationStore' in validation['run']
    assert "store.validate(receipt['generation'])" in validation['run']
    assert "store.state()['active'] is not None" in validation['run']
    rejection = next(s for s in steps if s.get('name') == 'Reject local MCP receipt as production promotion evidence')
    assert 'store.promote(' in rejection['run']
    assert "'verification' not in str(exc)" in rejection['run']
    assert 'store.state() != previous' in rejection['run']
    assert steps.index(rejection) < next(i for i, s in enumerate(steps) if s.get('name') == 'Upload immutable staged generation')
    upload = next(s for s in steps if s.get('name') == 'Upload immutable staged generation')
    assert upload['with']['if-no-files-found'] == 'error'
    assert str(upload['with']['retention-days']) == '90'
    assert '/datascrip/generations/' in upload['with']['path']
    assert 'stage-knowledge' in workflow['jobs']['finalize']['needs']


def test_extended_validation_rejects_incremental_run_from_different_commit():
    """An unrelated successful Incremental run cannot satisfy exact-source attestation."""
    import yaml
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    workflow = yaml.load(
        (root / '.github/workflows/nav-extended-entrypoint-validation.yml').read_text(),
        Loader=yaml.BaseLoader,
    )
    steps = workflow['jobs']['validate']['steps']
    step = next(s for s in steps if s.get('name') == 'Require successful Incremental Analysis for this exact commit')
    script = step['with']['script']
    assert "run.head_sha !== expectedSha" in script
    assert "run.conclusion !== 'success'" in script
    assert "run.path !== '.github/workflows/nav-incremental-analysis.yml'" in script
    assert "run.head_branch !== context.ref.replace" in script
    assert script.index('run.head_sha !== expectedSha') < script.index("core.setOutput('run_id'")


def test_native_staging_never_runs_after_failed_aggregate_even_with_zero_work():
    import yaml
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    workflow = yaml.load(
        (root / '.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text(),
        Loader=yaml.BaseLoader,
    )
    gate = workflow['jobs']['stage-knowledge']['if']
    assert "needs.aggregate.result == 'success'" in gate
    assert "needs.aggregate.result == 'skipped' && needs.prepare.outputs.zero_work_verified == 'true'" in gate
    assert "needs.aggregate.result == 'success' || needs.prepare.outputs.zero_work_verified == 'true'" not in gate
    assert "needs.prepare.result == 'success'" in gate


@pytest.mark.parametrize('impact', [
    None, [], 'invalid', {}, {'requires_full_analysis': False},
    {'requires_full_analysis': False, 'affected_current_objects': None},
    {'requires_full_analysis': False, 'affected_current_objects': 'Codeunit 2'},
    {'requires_full_analysis': False, 'affected_current_objects': [None]},
    {'requires_full_analysis': False, 'affected_current_objects': [42]},
    {'requires_full_analysis': False, 'affected_current_objects': ['']},
    {'requires_full_analysis': 0, 'affected_current_objects': []},
])
def test_malformed_graph_impact_never_authorizes_selective_reuse(tmp_path, impact):
    args = fixture(tmp_path)
    args['impact'] = impact
    plan = candidate_plan(**args)
    assert plan['counts'] == {'reuse': 0, 'rebuild': 1, 'retire': 0}
    assert plan['full_fallback'] is True
    assert plan['decisions'][0]['reason'] == 'unproved_graph_impact'


def test_lifecycle_plan_snapshot_binds_every_reuse_input_without_mutating_provenance(tmp_path):
    args = fixture(tmp_path)
    original = copy.deepcopy(args)
    first = candidate_plan(**args)
    assert len(first['input_snapshot_sha256']) == 64
    assert candidate_plan(**copy.deepcopy(args)) == first
    assert args == original
    changes = [
        ('old_members', 'codeunit/Codeunit2.txt', 'changed-old'),
        ('new_members', 'codeunit/Codeunit2.txt', 'changed-new'),
        ('impact', 'affected_current_objects', ['Codeunit 1']),
        ('run_policy', 'max_nodes', 101),
        ('previous', 'Codeunit 1', {**args['previous']['Codeunit 1'], 'source_sha': 'another'}),
    ]
    for field, key, value in changes:
        modified = copy.deepcopy(args)
        modified[field][key] = value
        assert candidate_plan(**modified)['input_snapshot_sha256'] != first['input_snapshot_sha256']
    modified = copy.deepcopy(args)
    modified['semantic_fingerprint'] = 'different'
    assert candidate_plan(**modified)['input_snapshot_sha256'] != first['input_snapshot_sha256']


@pytest.mark.parametrize('field,value', [
    ('previous', []), ('previous', {'Codeunit 1': None}),
    ('old_members', []), ('old_members', {'a': None}),
    ('new_members', None), ('new_members', {'a': 7}),
    ('run_policy', None), ('run_policy', {'requested_max_depth': -1, 'max_nodes': 100}),
    ('run_policy', {'requested_max_depth': 1, 'max_nodes': 0}),
    ('run_policy', {'requested_max_depth': True, 'max_nodes': 100}),
])
def test_lifecycle_plan_rejects_invalid_snapshot_inputs(tmp_path, field, value):
    args = fixture(tmp_path)
    args[field] = value
    with pytest.raises(ValueError, match='invalid lifecycle planning inputs'):
        candidate_plan(**args)


def test_lifecycle_plan_accepts_zero_depth_policy(tmp_path):
    args = fixture(tmp_path)
    args['run_policy']['requested_max_depth'] = 0
    assert len(candidate_plan(**args)['input_snapshot_sha256']) == 64


def test_persisted_lifecycle_plan_revalidates_exact_inputs_and_payloads(tmp_path):
    args = fixture(tmp_path)
    plan = candidate_plan(**args)
    result = verify_plan(copy.deepcopy(plan), copy.deepcopy(args))
    assert result['status'] == 'verified'
    assert result['counts']['reuse'] == 1
    changed = copy.deepcopy(args)
    changed['new_members']['codeunit/Codeunit2.txt'] = 'another'
    with pytest.raises(ValueError, match='stale'):
        verify_plan(plan, changed)
    altered = copy.deepcopy(plan)
    altered['decisions'][0]['action'] = 'rebuild'
    with pytest.raises(ValueError, match='decisions'):
        verify_plan(altered, args)
    (tmp_path / 'report.md').write_text('tampered')
    with pytest.raises(ValueError, match='decisions'):
        verify_plan(plan, args)


@pytest.mark.parametrize('bad', [None, [], 'bad', {}, {'input_snapshot_sha256': '0' * 64}])
def test_persisted_lifecycle_plan_rejects_invalid_receipts(tmp_path, bad):
    with pytest.raises(ValueError, match='invalid|stale'):
        verify_plan(bad, fixture(tmp_path))
