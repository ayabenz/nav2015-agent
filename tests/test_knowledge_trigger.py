import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts/workflows'))
from knowledge_trigger import decide_trigger
from knowledge_lifecycle import identity


def test_documentation_noop_and_migration_gate():
    current=dict.fromkeys(['source','source_object','analyzer','candidate_semantic','search_index','depgraph_index'],'original')
    assert decide_trigger(current,current,policy={})['action']=='noop'
    assert decide_trigger({},current,policy={})['action']=='blocked'
    acceptance=dict(status='passed',baseline_preserved=True,selective_full_equivalence=True,
                    authenticated_remote_generation=True,rollback_verified=True,failure_recovery_verified=True)
    policy=dict(automatic_production_rebuild=True,migration_acceptance_receipt=identity(acceptance))
    assert decide_trigger({},current,policy=policy,acceptance=acceptance)['action']=='dispatch'
    runs=[dict(snapshot=identity(current),status='in_progress')]
    assert decide_trigger({},current,policy=policy,acceptance=acceptance,active_runs=runs)['action']=='deduplicate'
    acceptance['rollback_verified']=False
    assert decide_trigger({},current,policy=policy,acceptance=acceptance)['action']=='blocked'
