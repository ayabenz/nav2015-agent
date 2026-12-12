import importlib.util
from pathlib import Path
import pytest

spec = importlib.util.spec_from_file_location('probe_remote_rbp', Path(__file__).resolve().parents[1] / 'scripts/probe_remote_rbp.py')
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


def test_probe_requires_consumed_catalog_graph_and_source():
    evidence = {'canonical_catalog':{'artifact_ids':['sales']},'rbp':{'sections':[{'line_start':1}]},
                'dependency_graph':{'status':'consumed'},'source_objects':{'citations':[{'line_start':20}]}}
    result = {'status':'success','runtime_verified':False,'evidence_consumption':evidence}
    assert probe.evaluate({'result':{'structuredContent':result}})['runtime_verified'] is False
    evidence['source_objects']['citations'] = []
    with pytest.raises(ValueError,match='Graph/source'):probe.evaluate({'result':{'structuredContent':result}})


def test_probe_does_not_turn_missing_credentials_into_success(tmp_path,monkeypatch):
    monkeypatch.delenv('NAV_MCP_BEARER_TOKEN',raising=False)
    monkeypatch.setenv('REMOTE_RBP_REPORT',str(tmp_path/'result.json'))
    probe.main()
    import json
    assert json.loads((tmp_path/'result.json').read_text())['status']=='blocked'


def test_deployment_wait_retries_transition_gateway_error(monkeypatch):
    sequence = iter([{'commit_sha':'old'}, probe.urllib.error.HTTPError('https://example.invalid',502,'transition',{},None), {'commit_sha':'expected'}])
    sleeps=[]
    monkeypatch.setattr(probe.time,'sleep',sleeps.append)
    def fetch(**kwargs):
        item=next(sequence)
        if isinstance(item,Exception):raise item
        return item
    assert probe.await_deployment(fetch,'expected',3)['commit_sha']=='expected'
    assert sleeps==[15,15]


def test_deployment_wait_never_retries_auth_failure(monkeypatch):
    monkeypatch.setattr(probe.time,'sleep',lambda _:pytest.fail('must not retry credentials'))
    def fetch(**kwargs):raise probe.urllib.error.HTTPError('https://example.invalid',401,'auth',{},None)
    with pytest.raises(probe.urllib.error.HTTPError):probe.await_deployment(fetch,'expected',3)
