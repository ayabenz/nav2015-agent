import sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts/workflows'))
from knowledge_generation import GenerationStore
from knowledge_lifecycle import digest
from nav_ai.knowledge_snapshot import KnowledgeSnapshot


def make_snapshot(tmp_path):
    source=tmp_path/'input'; source.mkdir()
    (source/'report').write_text('one')
    store=GenerationStore(tmp_path/'store')
    generation=store.stage(source,snapshot='source-v1',files={'report':digest(b'one')},dependencies={'report':{}})
    return store.root/'generations'/generation


def test_snapshot_binds_all_paths_and_retains_signature(tmp_path):
    import inspect
    snapshot=KnowledgeSnapshot(make_snapshot(tmp_path))
    def tool(company, data_dir='data', results_dir='reports/datascrip/business_process'):
        return {'data':data_dir,'reports':results_dir}
    bound=snapshot.tool(tool)
    assert inspect.signature(bound)==inspect.signature(tool)
    result=bound('datascrip')
    assert result['data']==str(snapshot.root/'data')
    assert result['reports']==str(snapshot.root/'reports/datascrip/business_process')
    assert result['knowledge_generation']==snapshot.generation
    with pytest.raises(ValueError,match='override'):bound('datascrip',data_dir='/other/data')
    with pytest.raises(ValueError,match='bound'):bound('original')


def test_configured_snapshot_fails_closed_on_corruption(tmp_path,monkeypatch):
    folder=make_snapshot(tmp_path)
    monkeypatch.setenv('NAV_KB_GENERATION_DIR',str(folder))
    assert KnowledgeSnapshot.configured().snapshot=='source-v1'
    (folder/'report').write_text('corrupt')
    with pytest.raises(ValueError,match='checksum'):KnowledgeSnapshot.configured()


def test_real_datascrip_generation_authenticated_http_consumes_evidence(tmp_path,monkeypatch):
    from knowledge_generation import stage_repository
    from nav_ai.mcp_http import create_http_app
    from starlette.testclient import TestClient
    root=Path(__file__).resolve().parents[1]
    store=GenerationStore(tmp_path/'store')
    # Historical reconstruction and current Hardened candidate manifests are
    # different producer generations. Stage the pinned historical repository,
    # rather than weakening the lineage gate or rewriting current artifacts.
    import subprocess
    historical_ref='6a4e3960729190abb627941efc1aaec1da67df60'
    historical_root=tmp_path/'historical-repository'
    subprocess.run(['git','worktree','add','--detach',str(historical_root),'HEAD'],
                   cwd=root,check=True,capture_output=True,text=True)
    try:
        # Preserve current reconstruction/canonical artifacts; restore the
        # complete original candidate catalog and reports into the isolated
        # worktree. Git history retains the original report bytes.
        subprocess.run(['git','restore','--source',historical_ref,'--',
                        'reports/datascrip/business_process/candidate_manifest.json',
                        'reports/datascrip/business_process/candidate_inventory_summary.json',
                        'reports/datascrip/business_process/candidates'],
                       cwd=historical_root,check=True,capture_output=True,text=True)
        generation=stage_repository(store,historical_root)
    finally:
        subprocess.run(['git','worktree','remove','--force',str(historical_root)],
                       cwd=root,check=True,capture_output=True,text=True)
    folder,manifest=store.validate(generation)
    monkeypatch.setenv('NAV_KB_GENERATION_DIR',str(folder))
    monkeypatch.setenv('NAV_MCP_BEARER_TOKEN','generation-test-secret')
    headers={'Authorization':'Bearer generation-test-secret','Accept':'application/json'}
    with TestClient(create_http_app()) as client:
        health=client.get('/',headers={**headers,'x-nav-mcp-health-check':'1'})
        assert health.status_code==200
        assert health.json()['knowledge_generation']==generation
        initialized=client.post('/',headers=headers,json={'jsonrpc':'2.0','id':1,'method':'initialize','params':{
            'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'stage15','version':'1'}}})
        assert initialized.status_code==200
        result=client.post('/',headers=headers,json={'jsonrpc':'2.0','id':2,'method':'tools/call','params':{
            'name':'get_reconstruction_artifact','arguments':{'artifact_id':'datascrip:bpr:sales_order','max_chars':3000}}})
        assert result.status_code==200
        payload=result.json()['result']
        assert not payload.get('isError'),payload
        import json
        evidence=payload.get('structuredContent') or json.loads(payload['content'][0]['text'])
        assert evidence['knowledge_generation']==generation
        assert evidence['status']=='success'
        assert 'Sales' in evidence['content']
        assert evidence['artifact_sha256']
        assert evidence['runtime_verified'] is False
        invalid=client.post('/',headers=headers,json={'jsonrpc':'2.0','id':3,'method':'tools/call','params':{
            'name':'get_reconstruction_artifact','arguments':{'artifact_id':'datascrip:bpr:sales_order','results_dir':str(root/'reports/datascrip/business_process')}}})
        assert invalid.json()['result']['isError'] is True
    verification={'generation':generation,'snapshot':manifest['snapshot'],'status':'passed',
                  'authenticated_mcp':True,'integrity':True,'scope':'local_real_artifact_http'}
    with pytest.raises(ValueError, match='verification'):
        store.promote(generation,expected_state=store.state(),verification=verification)
    assert store.state()['active'] is None
    assert store.validate(generation)[0] == folder


def test_optional_company_defaults_to_pinned_datascrip_generation(tmp_path):
    snapshot = KnowledgeSnapshot(make_snapshot(tmp_path))
    def tool(query, company=None, data_dir='data'):
        return {'query': query, 'company': company, 'data_dir': data_dir}
    bound = snapshot.tool(tool)
    result = bound('posting Sales Order')
    assert result['company'] is None
    assert result['knowledge_generation'] == snapshot.generation
    assert result['data_dir'] == str(snapshot.root / 'data')
    assert bound('posting Sales Order', company='datascrip')['knowledge_generation'] == snapshot.generation
    with pytest.raises(ValueError, match='generation is bound'):
        bound('posting Sales Order', company='other')
