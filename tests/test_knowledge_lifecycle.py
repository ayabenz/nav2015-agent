"""Lifecycle planning must prove reuse and retain producer provenance."""
import copy
import hashlib
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts/workflows'))
from knowledge_lifecycle import audit_baseline, candidate_plan, safe_file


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
    assert result['historical_analysis']=='dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f'
    assert result['current_identities']['global'] != result['historical_global']
