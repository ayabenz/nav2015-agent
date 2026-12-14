"""Read-only authenticated remote MCP generation attestation.

This verifier never deploys or promotes. A receipt is only emitted after the
remote service itself reports the exact staged generation and snapshot.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import urllib.request

from knowledge_generation import GenerationStore, atomic_json
from knowledge_lifecycle import digest


def verify(store, generation, *, endpoint, token, opener=urllib.request.urlopen):
    if not endpoint.startswith('https://'):
        raise ValueError('remote MCP endpoint must use HTTPS')
    if not token:
        raise ValueError('remote MCP bearer token required')
    _, manifest = store.validate(generation)
    headers = {'Authorization': 'Bearer ' + token, 'Accept': 'application/json',
               'x-nav-mcp-health-check': '1'}
    request = urllib.request.Request(endpoint, headers=headers, method='GET')
    with opener(request, timeout=30) as response:
        if response.status != 200:
            raise ValueError('remote health HTTP status mismatch')
        payload = json.loads(response.read())
    if (payload.get('status') != 'ok'
            or payload.get('knowledge_generation') != generation
            or payload.get('knowledge_snapshot') != manifest['snapshot']):
        raise ValueError('remote generation or snapshot mismatch')
    initialize = {'jsonrpc': '2.0', 'id': 1, 'method': 'initialize',
                  'params': {'protocolVersion': '2025-03-26', 'capabilities': {},
                             'clientInfo': {'name': 'stage15-remote-verifier', 'version': '1'}}}
    req = urllib.request.Request(endpoint, data=json.dumps(initialize).encode(),
                                 headers={**headers, 'Content-Type': 'application/json',
                                          'Accept': 'application/json, text/event-stream'},
                                 method='POST')
    with opener(req, timeout=30) as response:
        if response.status != 200:
            raise ValueError('remote MCP initialize HTTP status mismatch')
        raw = response.read()
    parsed = None
    try:
        parsed = json.loads(raw)
    except (ValueError, UnicodeDecodeError):
        for line in raw.decode('utf-8').splitlines():
            if line.startswith('data:'):
                try:
                    candidate = json.loads(line[5:].strip())
                    if isinstance(candidate, dict) and candidate.get('id') == 1:
                        parsed = candidate
                        break
                except ValueError:
                    continue
    if not isinstance(parsed, dict) or not isinstance(parsed.get('result'), dict):
        raise ValueError('remote MCP initialize failed')
    return {'generation': generation, 'snapshot': manifest['snapshot'], 'status': 'passed',
            'authenticated_mcp': True, 'integrity': True,
            'scope': 'authenticated_remote_deployment',
            'evidence': {'remote_health_sha256': digest(json.dumps(payload, sort_keys=True).encode()),
                         'remote_initialize_sha256': digest(raw)}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--store', type=Path, required=True)
    parser.add_argument('--company', default='datascrip')
    parser.add_argument('--generation', required=True)
    parser.add_argument('--endpoint', default=os.getenv('MCP_URL', ''))
    parser.add_argument('--receipt', type=Path, required=True)
    args = parser.parse_args()
    receipt = verify(GenerationStore(args.store, args.company), args.generation,
                     endpoint=args.endpoint, token=os.getenv('NAV_MCP_BEARER_TOKEN', ''))
    atomic_json(args.receipt, receipt)
    print(json.dumps({'status': receipt['status'], 'generation': receipt['generation']}))


if __name__ == '__main__':
    main()
