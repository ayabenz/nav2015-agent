"""Stage and locally verify a complete generation; never deploy or promote remotely."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import time

from knowledge_generation import GenerationStore, stage_repository, atomic_json, verify_incremental_unit_link
from knowledge_lifecycle import digest, identity
from knowledge_reconciliation import reconcile


def refresh_search(repository):
    from nav_ai.analysis.search import build_index
    root=Path(repository).resolve()
    source=root/'data/input/datascrip/datascrip.zip'
    index=root/'data/search/datascrip/search.db'
    manifest=index.with_name('knowledge_index_manifest.json')
    code={str(p.relative_to(root)):digest(p.read_bytes()) for p in sorted((root/'src/nav_ai/analysis').glob('*.py'))}
    key={'source_zip_sha256':digest(source.read_bytes()),'producer_code':code,'schema_version':1}
    old=json.loads(manifest.read_text()) if manifest.exists() else {}
    if index.exists() and all(old.get(k)==v for k,v in key.items()) and old.get('index_sha256')==digest(index.read_bytes()):
        return {'action':'reuse','reason':'exact_source_producer_and_digest'}
    # Update a private staging copy, never the last verified source index.
    # The existing indexed source must match the manifest byte-for-byte and
    # the symbol parser/indexer code must be unchanged.
    import shutil
    import sqlite3
    from nav_ai.analysis.search import update_index_incremental
    temporary=index.with_name('search.staging.db')
    safe_incremental = (
        index.is_file()
        and old.get('schema_version') == key['schema_version']
        and old.get('producer_code') == key['producer_code']
        and old.get('index_sha256') == digest(index.read_bytes())
        and old.get('source_zip_sha256') != key['source_zip_sha256']
    )
    if temporary.exists():
        temporary.unlink()
    if safe_incremental:
        shutil.copyfile(index, temporary)
        changed, removed, skipped = update_index_incremental([source], temporary)
        if skipped:
            temporary.unlink(missing_ok=True)
            raise ValueError('incomplete incremental symbol index: '+str(skipped))
        with sqlite3.connect(temporary) as staged:
            if staged.execute('PRAGMA integrity_check').fetchone()[0] != 'ok':
                raise ValueError('incremental symbol SQLite integrity check failed')
            count = staged.execute('SELECT COUNT(*) FROM discovery_source_state').fetchone()[0]
            symbol_objects = staged.execute(
                'SELECT COUNT(*) FROM (SELECT DISTINCT object_type,object_id FROM symbols)'
            ).fetchone()[0]
            if not count or count != symbol_objects:
                raise ValueError('incremental symbol source/object coverage mismatch')
            counts = dict(staged.execute('SELECT kind,COUNT(*) FROM symbols GROUP BY kind'))
        action = 'incremental'
        reason = 'verified_prior_index_and_unchanged_producer'
    else:
        # One parsing pass produces symbols and per-object provenance.
        count, counts, skipped = build_index([source], temporary,
                                             seed_source_state=True)
        if skipped or not count:
            raise ValueError('incomplete symbol index: '+str(skipped))
        with sqlite3.connect(temporary) as seeded_db:
            receipts = seeded_db.execute(
                'SELECT COUNT(*) FROM discovery_source_state'
            ).fetchone()[0]
            if receipts != count:
                raise ValueError('initial source/index receipt coverage incomplete')
        action = 'rebuild'
        reason = 'prior_index_or_producer_unverified'
    temporary.replace(index)
    atomic_json(manifest,{**key,'index_sha256':digest(index.read_bytes()),'objects':count,'counts':counts})
    return {'action':action,'reason':reason,'objects':count,
            'changed':changed if safe_incremental else count,
            'removed':removed if safe_incremental else 0}


def verify_local_generation(folder):
    """Consume actual MCP responses over authenticated ASGI HTTP, not fabricated flags."""
    from starlette.testclient import TestClient
    from nav_ai.mcp_http import create_http_app
    import secrets
    token=secrets.token_urlsafe(32)
    old={k:os.environ.get(k) for k in ('NAV_KB_GENERATION_DIR','NAV_MCP_BEARER_TOKEN')}
    os.environ['NAV_KB_GENERATION_DIR']=str(folder)
    os.environ['NAV_MCP_BEARER_TOKEN']=token
    try:
        with TestClient(create_http_app()) as client:
            headers={'Authorization':'Bearer '+token,'Accept':'application/json'}
            health=client.get('/',headers={**headers,'x-nav-mcp-health-check':'1'})
            health.raise_for_status();observed=health.json()
            if observed['knowledge_generation'] != folder.name:raise ValueError('MCP generation mismatch')
            response=client.post('/',headers=headers,json={'jsonrpc':'2.0','id':1,'method':'initialize','params':{
                'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'knowledge-verifier','version':'1'}}})
            response.raise_for_status()
            if 'error' in response.json():raise ValueError('MCP initialization failed')
            # Verify *public* source/index contracts only. Hidden BPR readers
            # and the private composite retain separate backend regressions;
            # requiring them through tools/call would violate tools/list policy.
            evidence=[]
            public_calls = [
                ('describe_datascrip_source_inventory', {}),
                ('search_nav_source_symbols', {'company': 'datascrip', 'query': 'Sales Header'}),
                ('discover_nav_entrypoint_candidates', {
                    'company': 'datascrip', 'query': 'sales order posting'}),
                ('analyze_nav_entrypoint_call_graph', {
                    'company': 'datascrip', 'query': 'sales order posting',
                    'max_depth': 1, 'max_nodes': 15, 'limit': 2}),
            ]
            for number,(name,args) in enumerate(public_calls,2):
                r=client.post('/',headers=headers,json={'jsonrpc':'2.0','id':number,'method':'tools/call','params':{'name':name,'arguments':args}})
                r.raise_for_status();value=r.json().get('result',{})
                if value.get('isError') or not value:raise ValueError('MCP evidence call failed: '+name)
                item=value.get('structuredContent') or json.loads(value['content'][0]['text'])
                if item.get('knowledge_generation')!=folder.name:
                    # Never dump private source or tool payload to CI logs.
                    raise ValueError('mixed MCP response generation tool=' + name
                        + ' status=' + str(item.get('status'))
                        + ' isError=' + str(value.get('isError'))
                        + ' keys=' + repr(sorted(item.keys())))
                if name == 'describe_datascrip_source_inventory' and not item['readiness']['discovery']:
                    raise ValueError('MCP index not available')
                if name in ('discover_nav_entrypoint_candidates', 'analyze_nav_entrypoint_call_graph'):
                    # Public static search/graph tools may legitimately report
                    # partial or insufficient source evidence; error envelopes
                    # are a contract failure, not proof of process absence.
                    if item.get('status') == 'error':
                        raise ValueError('MCP source investigation failed: ' + name)
                evidence.append({'tool':name,'response_sha256':digest(r.content)})
            return {'status':'passed','authenticated_mcp':True,'integrity':True,
                    'generation':folder.name,'snapshot':observed['knowledge_snapshot'],
                    'scope':'local_authenticated_http_not_remote_deployment','evidence':evidence}
    finally:
        for key,value in old.items():
            if value is None:os.environ.pop(key,None)
            else:os.environ[key]=value


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repository',type=Path,default=Path('.'))
    p.add_argument('--store',type=Path,required=True)
    p.add_argument('--receipt',type=Path,required=True)
    p.add_argument('--reconcile',action='store_true')
    p.add_argument('--incremental-gate-config',type=Path,
                   help='Opt-in complete source/graph/stage evidence receipt; staging only')
    p.add_argument('--incremental-unit-receipt',type=Path,
                   help='Opt-in verified P9 unit generation, must match P11 current candidate')
    a=p.parse_args();start=time.monotonic()
    receipt={'status':'failed','runtime_verified':False}
    candidate=None
    generation=None
    try:
        if a.incremental_gate_config is not None:
            from verify_nav_incremental_generation import verify_staging_config
            candidate = verify_staging_config(a.incremental_gate_config)
            if candidate.get("activation_authorized") is not False:
                raise ValueError("Unverified incremental generation must remain inactive")
            receipt["incremental_preflight"] = {
                "candidate_sha256": candidate["candidate_sha256"],
                "activation_authorized": False,
                "source_snapshot": candidate["source_snapshot"],
            }
        unit_link=None
        if a.incremental_unit_receipt is not None:
            if candidate is None:
                raise ValueError('P9 unit generation cannot stage without P11 current evidence')
            unit_receipt=json.loads(a.incremental_unit_receipt.read_text())
            # The P9 producer chooses an isolated and verifiable staging store.
            # The store path is constrained to the original receipt directory
            # and verified generation files are never treated as authentication.
            from pathlib import Path as _Path
            root=a.incremental_unit_receipt.resolve().parent
            expected_folder=_Path(unit_receipt.get('staged_directory','')).resolve()
            if not expected_folder.is_relative_to(root):
                raise ValueError('P9 unit generation escapes staged artifact root')
            unit_store=GenerationStore(expected_folder.parents[2])
            unit_link=verify_incremental_unit_link(candidate,unit_receipt,unit_store)
            # Do not publish absolute ephemeral runner paths or thousands of
            # per-object file digests in the human-facing stage receipt.
            receipt['incremental_unit_link']={
                k: v for k, v in unit_link.items()
                if k not in ('unit_directory', 'unit_files')
            }
        if a.reconcile:receipt['reconciliation']=reconcile(a.repository)
        receipt['search_index']=refresh_search(a.repository)
        store=GenerationStore(a.store)
        generation=stage_repository(store,a.repository,
                                    incremental_attestation=candidate,
                                    verified_unit_link=unit_link)
        folder,manifest=store.validate(generation)
        if candidate is not None:
            provenance = manifest["snapshot"].get("incremental_current_evidence_candidate")
            if (not isinstance(provenance, dict)
                    or provenance.get("candidate_sha256") != candidate["candidate_sha256"]
                    or provenance.get("activation_authorized") is not False):
                raise ValueError("Staged generation dropped the verified incremental provenance")
            # A verified file outside the staged generation is not evidence
            # that MCP can actually read it. Every required role must match
            # the immutable generation payload, not merely a sibling on disk.
            staged_digests = set(manifest["files"].values())
            missing_roles = sorted(
                role for role, sha in candidate["evidence"].items()
                if sha not in staged_digests
            )
            if missing_roles:
                raise ValueError(
                    "P11 complete evidence not materialized in staged generation: "
                    + ", ".join(missing_roles)
                )
            receipt["incremental_staged_generation_sha256"] = candidate["candidate_sha256"]
        receipt.update(verify_local_generation(folder))
        receipt['generation_path']=str(folder.resolve())
    finally:
        receipt['elapsed_seconds']=round(time.monotonic()-start,3)
        atomic_json(a.receipt,receipt)
    print(json.dumps({'status':receipt['status'],'generation':generation,'receipt':str(a.receipt)}))


if __name__=='__main__':main()
