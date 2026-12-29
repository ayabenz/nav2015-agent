"""Opt-in immutable KB binding for all MCP tools; legacy deployments are unchanged."""
from __future__ import annotations

from functools import wraps
import hashlib
import inspect
import json
import os
from pathlib import Path
from time import monotonic
from uuid import uuid4

from .investigation_trace import make_trace_event
from .evidence_metadata import build_evidence_metadata
from .mcp_outcome import normalize_outcome, exception_diagnostic


class KnowledgeSnapshot:
    def __init__(self, folder):
        self.root = Path(folder).resolve()
        manifest = json.loads((self.root / 'generation.json').read_text())
        payload = json.dumps(manifest, sort_keys=True, separators=(',', ':')).encode()
        self.generation = hashlib.sha256(payload).hexdigest()
        if self.root.name != self.generation or manifest.get('schema_version') != 1:
            raise ValueError('invalid knowledge generation identity')
        self.snapshot = manifest['snapshot']
        files = manifest['files']
        dependencies = manifest['dependencies']
        if not files or set(files) != set(dependencies):
            raise ValueError('incomplete knowledge dependency registry')
        for relative, expected in files.items():
            path = self.path(relative)
            with path.open('rb') as stream:
                actual = hashlib.file_digest(stream, 'sha256').hexdigest()
            if actual != expected:
                raise ValueError('knowledge artifact checksum mismatch: ' + relative)
            for dep, dep_digest in dependencies[relative].items():
                if files.get(dep) != dep_digest:
                    raise ValueError('mixed knowledge generation dependency')
        self.manifest = manifest

    @classmethod
    def configured(cls):
        folder = os.environ.get('NAV_KB_GENERATION_DIR')
        receipt_path = os.environ.get('NAV_KB_GENERATION_RECEIPT')
        if not folder and receipt_path:
            receipt = json.loads(Path(receipt_path).read_text())
            if (receipt.get('status') != 'passed' or receipt.get('authenticated_mcp') is not True
                    or receipt.get('integrity') is not True
                    or receipt.get('scope') != 'local_authenticated_http_not_remote_deployment'):
                raise ValueError('unverified knowledge build receipt')
            snapshot = cls(receipt['generation_path'])
            if snapshot.generation != receipt['generation'] or snapshot.snapshot != receipt['snapshot']:
                raise ValueError('knowledge build receipt identity mismatch')
            return snapshot
        return cls(folder) if folder else None

    def path(self, relative):
        path = Path(relative)
        if path.is_absolute() or '..' in path.parts:
            raise ValueError('invalid knowledge path')
        resolved = (self.root / path).resolve()
        if not resolved.is_relative_to(self.root):
            raise ValueError('knowledge path escapes generation')
        return resolved

    def tool(self, function):
        signature = inspect.signature(function)
        path_parameters = {'data_dir':'data', 'results_dir':'reports/datascrip/business_process',
                           'candidate_results_dir':'reports/datascrip/business_process'}

        @wraps(function)
        def wrapped(*args, **kwargs):
            event_id = uuid4().hex
            started = monotonic()
            try:
                arguments = signature.bind(*args, **kwargs)
                arguments.apply_defaults()
                if arguments.arguments.get('company', 'datascrip') != 'datascrip':
                    raise ValueError('generation is bound to datascrip')
                for key, relative in path_parameters.items():
                    if key not in signature.parameters: continue
                    requested = arguments.arguments.get(key)
                    expected = str(self.path(relative))
                    if requested not in (None, relative, expected):
                        raise ValueError('path override would mix knowledge generations')
                    arguments.arguments[key] = expected
                result = function(*arguments.args, **arguments.kwargs)
            except Exception as exc:
                diagnostic = exception_diagnostic(exc)
                diagnostic["trace_id"] = event_id
                # Keep MCP isError, but make the reason and remediation
                # machine-readable instead of losing context in an exception.
                raise ValueError(json.dumps(diagnostic, ensure_ascii=False)) from exc
            if isinstance(result, dict):
                result = normalize_outcome(result)
                if 'evidence_metadata' not in result:
                    result = {**result, 'evidence_metadata': build_evidence_metadata(result)}
                result = {**result, 'knowledge_generation': self.generation,
                          'knowledge_snapshot': self.snapshot}
                # Instrument within the established knowledge-bound callback,
                # not by nesting an extra MCP SDK return-schema wrapper.
                result['investigation_trace'] = make_trace_event(
                    function.__name__, signature, args, kwargs,
                    result, started, event_id)
            return result
        return wrapped
