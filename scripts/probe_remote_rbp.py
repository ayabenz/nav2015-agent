"""Read-only authenticated deployed MCP evidence; credentials never enter reports."""
import hashlib
import json
import os
from pathlib import Path
import time
import urllib.error
import urllib.request


def parse(body):
    try: return json.loads(body)
    except ValueError:
        for line in body.splitlines():
            if line.startswith('data:'):
                try: return json.loads(line[5:].strip())
                except ValueError: pass
        raise ValueError('No JSON-RPC response')


def evaluate(payload):
    tool = payload.get('result', {})
    if tool.get('isError') or 'error' in payload: raise ValueError('MCP tool error')
    result = tool.get('structuredContent')
    if not result:
        result = json.loads(next(c['text'] for c in tool.get('content',[]) if c.get('type')=='text'))
    if result.get('status') != 'success' or result.get('runtime_verified') is not False:
        raise ValueError('Missing successful static-only orchestration envelope')
    evidence = result['evidence_consumption']
    if not evidence['canonical_catalog']['artifact_ids'] or not evidence['rbp']['sections']:
        raise ValueError('Canonical evidence not consumed')
    if evidence['dependency_graph'].get('status') != 'consumed' or not evidence['source_objects'].get('citations'):
        raise ValueError('Graph/source evidence not consumed')
    return {'status':result['status'], 'runtime_verified':False,
            'evidence_consumption':evidence, 'trace_executed':result.get('trace_executed'),
            'response_index':result.get('response_index'), 'coverage':result.get('coverage'),
            'server_evidence_policy':result.get('server_evidence_policy')}


def await_deployment(fetch, expected, attempts):
    for attempt in range(attempts):
        try:
            health = fetch(health=True)
        except urllib.error.HTTPError as exc:
            if exc.code not in (502, 503, 504) or attempt == attempts - 1:
                raise
        else:
            if not expected or health.get('commit_sha') == expected or attempt == attempts - 1:
                return health
        time.sleep(15)


def main():
    output=Path(os.environ.get('REMOTE_RBP_REPORT','remote-rbp-probe.json'))
    token=os.environ.get('NAV_MCP_BEARER_TOKEN','')
    url=os.environ.get('MCP_URL','https://nav2015-agent-production.up.railway.app/')
    report={'status':'pending','runtime_verified':False,'calls':[]}
    if not token:
        report.update(status='blocked',reason='missing_configured_GitHub_secret')
        output.write_text(json.dumps(report,indent=2)+'\n');print('Remote probe blocked: configured credential unavailable');return
    headers={'Authorization':f'Bearer {token}','Content-Type':'application/json','Accept':'application/json, text/event-stream'}
    def call(payload=None, health=False):
        req=urllib.request.Request(url,data=json.dumps(payload).encode() if payload else None,
            headers={**headers,**({'x-nav-mcp-health-check':'1'} if health else {})},method='POST' if payload else 'GET')
        start=time.monotonic()
        with urllib.request.urlopen(req,timeout=90) as response:
            raw=response.read();status=response.status
        result=parse(raw.decode())
        report['calls'].append({'method':payload['method'] if payload else 'health','http_status':status,
            'elapsed_seconds':round(time.monotonic()-start,4),'response_sha256':hashlib.sha256(raw).hexdigest()})
        return result
    try:
        expected=os.environ.get('TARGET_DEPLOYMENT_COMMIT_SHA') or os.environ.get('GITHUB_SHA')
        report['expected_commit_sha']=expected
        attempts=max(1,min(20,int(os.environ.get('DEPLOYMENT_HEALTH_ATTEMPTS','1'))))
        health=await_deployment(call, expected, attempts)
        report['observed_deployment']={k:health.get(k) for k in ('status','commit_sha','version')}
        report['deployment_matches_tested_commit']=bool(expected and health.get('commit_sha')==expected)
        if attempts > 1 and not report['deployment_matches_tested_commit']:
            raise ValueError('Deployment did not reach tested commit')
        initialized=call({'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2024-11-05','capabilities':{},'clientInfo':{'name':'nav-rbp-probe','version':'1'}}})
        report['server_info']=initialized.get('result',{}).get('serverInfo')
        listed=call({'jsonrpc':'2.0','id':2,'method':'tools/list','params':{}})
        assert any(t.get('name')=='orchestrate_business_process' for t in listed.get('result',{}).get('tools',[]))
        report['orchestrations']=[]
        for n in (3,4):
            payload=call({'jsonrpc':'2.0','id':n,'method':'tools/call','params':{'name':'orchestrate_business_process','arguments':{'query':'jelaskan alur posting order di datascrip','company':'datascrip','inspect_source':True,'max_steps':12,'max_source_reads':8}}})
            report['orchestrations'].append(evaluate(payload))
        report['status']='passed'
    except Exception as exc:
        # Report only exception type/status, never a credential or request headers.
        report.update(status='failed',error_type=type(exc).__name__,http_status=getattr(exc,'code',None))
    output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print('REMOTE_RBP_EVIDENCE=' + json.dumps({k:report.get(k) for k in ('status','observed_deployment','expected_commit_sha','deployment_matches_tested_commit','calls','error_type','http_status')},sort_keys=True))
    if report['status']=='failed':raise SystemExit(1)


if __name__=='__main__': main()
