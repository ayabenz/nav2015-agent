import io
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts/workflows'))
from knowledge_generation import GenerationStore
from knowledge_lifecycle import digest
from verify_remote_generation import verify


def staged(tmp_path):
    source = tmp_path / 'source'
    source.mkdir()
    (source / 'report.md').write_text('verified')
    store = GenerationStore(tmp_path / 'store')
    generation = store.stage(source, snapshot={'source': 'exact'}, files={'report.md': digest(b'verified')},
                             dependencies={'report.md': {}})
    return store, generation


class Response:
    status = 200

    def __init__(self, data):
        self.data = json.dumps(data).encode()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return self.data


@pytest.mark.parametrize('change', ['none', 'generation', 'snapshot', 'status', 'initialize', 'http', 'tool_error', 'tool_mismatch', 'initialize_id', 'tool_id'])
def test_remote_attestation_exact_identity_and_fail_closed(tmp_path, change):
    store, generation = staged(tmp_path)
    health = {'status': 'ok', 'knowledge_generation': generation,
              'knowledge_snapshot': {'source': 'exact'}}
    if change == 'generation':
        health['knowledge_generation'] = '0' * 64
    if change == 'snapshot':
        health['knowledge_snapshot'] = {'source': 'wrong'}
    if change == 'status':
        health['status'] = 'unavailable'
    calls = []

    def opener(request, timeout):
        calls.append(request)
        if change == 'http':
            class BadResponse(Response):
                status = 503
            return BadResponse(health)
        if len(calls) == 1:
            return Response(health)
        if len(calls) == 2:
            return Response({'jsonrpc': '2.0', 'id': 999 if change == 'initialize_id' else 1,
                             'error': {'code': -1}} if change == 'initialize' else
                            {'jsonrpc': '2.0', 'id': 1, 'result': {'protocolVersion': '2025-03-26'}})
        return Response({'jsonrpc': '2.0', 'id': 999 if change == 'tool_id' else 2, 'result': {
            'isError': change == 'tool_error',
            'structuredContent': {'knowledge_generation': 'wrong' if change == 'tool_mismatch'
                                  else generation}}})

    if change == 'none':
        receipt = verify(store, generation, endpoint='https://example.test/mcp',
                         token='test-token', opener=opener)
        assert receipt['scope'] == 'authenticated_remote_deployment'
        assert receipt['generation'] == generation
        assert receipt['snapshot'] == {'source': 'exact'}
        assert len(calls) == 3
        assert calls[0].get_header('Authorization') == 'Bearer test-token'
    else:
        with pytest.raises(ValueError):
            verify(store, generation, endpoint='https://example.test/mcp',
                   token='test-token', opener=opener)


def test_remote_attestation_requires_https_token_and_valid_staged_bytes(tmp_path):
    store, generation = staged(tmp_path)
    for endpoint, token in [('http://example.test/mcp', 'token'),
                            ('https://example.test/mcp', '')]:
        with pytest.raises(ValueError):
            verify(store, generation, endpoint=endpoint, token=token,
                   opener=lambda *_args, **_kwargs: None)
    (store.root / 'generations' / generation / 'report.md').write_text('tampered')
    with pytest.raises(ValueError, match='checksum'):
        verify(store, generation, endpoint='https://example.test/mcp', token='token',
               opener=lambda *_args, **_kwargs: None)
