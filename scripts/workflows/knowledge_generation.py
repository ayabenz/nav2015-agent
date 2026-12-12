"""Immutable, checksummed generations with compare-and-swap promotion.

Storage is the existing filesystem/artifact store. No garbage collection occurs.
Readers resolve a generation once and keep that path for an entire request.
"""
from __future__ import annotations
from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import shutil
import tempfile

from knowledge_lifecycle import digest, identity, safe_file


def atomic_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=path.name + '.')
    try:
        with os.fdopen(fd, 'w') as out:
            json.dump(value, out, sort_keys=True, indent=2)
            out.write('\n'); out.flush(); os.fsync(out.fileno())
        os.replace(name, path)
        directory = os.open(path.parent, os.O_RDONLY)
        try: os.fsync(directory)
        finally: os.close(directory)
    finally:
        if os.path.exists(name): os.unlink(name)


class GenerationStore:
    def __init__(self, root, company='datascrip'):
        if not company or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789_-' for c in company):
            raise ValueError('invalid company')
        self.root = Path(root) / company
        self.root.mkdir(parents=True, exist_ok=True)

    @contextmanager
    def lock(self):
        with (self.root / '.lock').open('a') as handle:
            fcntl.flock(handle, fcntl.LOCK_EX)
            try: yield
            finally: fcntl.flock(handle, fcntl.LOCK_UN)

    def state(self):
        path = self.root / 'active.json'
        return json.loads(path.read_text()) if path.exists() else {'revision':0,'active':None,'previous':None}

    def validate(self, generation):
        if not isinstance(generation, str) or len(generation) != 64 or any(c not in '0123456789abcdef' for c in generation):
            raise ValueError('invalid generation identity')
        folder = self.root / 'generations' / generation
        manifest = json.loads((folder / 'generation.json').read_text())
        if identity(manifest) != generation or manifest.get('schema_version') != 1:
            raise ValueError('generation manifest mismatch')
        if not manifest.get('files'):
            raise ValueError('empty generation')
        for relative, expected in manifest['files'].items():
            if digest(safe_file(folder, relative).read_bytes()) != expected:
                raise ValueError('generation artifact checksum mismatch: ' + relative)
        for artifact, dependencies in manifest['dependencies'].items():
            if artifact not in manifest['files'] or not isinstance(dependencies, dict):
                raise ValueError('invalid artifact dependency record')
            for dep, expected in dependencies.items():
                if manifest['files'].get(dep) != expected:
                    raise ValueError('mixed generation dependency: ' + dep)
        if set(manifest['dependencies']) != set(manifest['files']):
            raise ValueError('missing artifact dependencies')
        return folder, manifest

    def stage(self, source, *, snapshot, files, dependencies):
        """Copy exact bytes into a new immutable directory, verify before publish."""
        source = Path(source)
        if not snapshot or not files or set(files) != set(dependencies):
            raise ValueError('incomplete generation specification')
        if 'generation.json' in files:
            raise ValueError('reserved manifest path')
        manifest = {'schema_version':1,'snapshot':snapshot,'files':files,'dependencies':dependencies}
        generation = identity(manifest)
        with self.lock():
            destination = self.root / 'generations' / generation
            if destination.exists():
                self.validate(generation)
                return generation
            temporary = Path(tempfile.mkdtemp(dir=self.root, prefix='staging-'))
            try:
                for relative, expected in files.items():
                    original = safe_file(source, relative)
                    if digest(original.read_bytes()) != expected:
                        raise ValueError('input changed during staging: ' + relative)
                    target = safe_file(temporary, relative)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(original, target)
                    if digest(target.read_bytes()) != expected:
                        raise ValueError('staged artifact checksum mismatch')
                atomic_json(temporary / 'generation.json', manifest)
                destination.parent.mkdir(exist_ok=True)
                os.rename(temporary, destination)
                try: self.validate(generation)
                except Exception:
                    # Invalid generations remain quarantined; active pointer is untouched.
                    os.rename(destination, self.root / ('rejected-' + generation))
                    raise
            finally:
                if temporary.exists(): shutil.rmtree(temporary)
        return generation

    def promote(self, generation, *, expected_state, verification):
        """A caller supplies an integrity/evidence receipt from the exact snapshot.

        Authentication and actual MCP invocation belong to the deployment verifier;
        this method enforces receipt binding, never fabricates that verification.
        """
        with self.lock():
            _, manifest = self.validate(generation)
            current = self.state()
            if current != expected_state:
                raise ValueError('stale promotion: active generation changed')
            if (verification.get('generation') != generation
                    or verification.get('snapshot') != manifest['snapshot']
                    or verification.get('status') != 'passed'
                    or verification.get('authenticated_mcp') is not True
                    or verification.get('integrity') is not True):
                raise ValueError('missing exact-generation deployment verification')
            if current['active'] == generation: return current
            updated = {'revision':current['revision']+1,'active':generation,'previous':current['active']}
            atomic_json(self.root / 'receipts' / (generation + '.json'), verification)
            atomic_json(self.root / 'active.json', updated)
            return updated

    def rollback(self, *, expected_state):
        with self.lock():
            current = self.state()
            if current != expected_state or not current['previous']:
                raise ValueError('stale rollback or missing previous generation')
            self.validate(current['previous'])
            updated = {'revision':current['revision']+1,'active':current['previous'],'previous':current['active']}
            atomic_json(self.root / 'active.json', updated)
            return updated

    def pin(self):
        """Resolve once. Subsequent pointer changes cannot mix this reader's files."""
        current = self.state()
        if not current['active']: raise ValueError('no active generation')
        return self.validate(current['active'])


class BuildCheckpoint:
    """Durable idempotent stage receipts, bound to exact immutable input snapshot."""
    def __init__(self, path, snapshot):
        self.path = Path(path)
        self.snapshot = snapshot
        self.value = json.loads(self.path.read_text()) if self.path.exists() else {
            'schema_version':1,'snapshot':snapshot,'stages':{}}
        if self.value.get('schema_version') != 1 or self.value.get('snapshot') != snapshot:
            raise ValueError('checkpoint input snapshot mismatch')

    def reusable(self, stage, root):
        record = self.value['stages'].get(stage, {})
        if record.get('status') != 'completed' or not record.get('files'): return False
        try:
            return all(digest(safe_file(root,p).read_bytes()) == h for p,h in record['files'].items())
        except (OSError, ValueError): return False

    def complete(self, stage, files, root):
        if not files or any(digest(safe_file(root,p).read_bytes()) != h for p,h in files.items()):
            raise ValueError('cannot checkpoint unverified stage')
        old = self.value['stages'].get(stage, {})
        self.value['stages'][stage] = {**old,'status':'completed','files':files}
        atomic_json(self.path, self.value)

    def failure(self, stage, failure_class, *, transient=False):
        record = self.value['stages'].setdefault(stage, {})
        attempts = record.setdefault('failure_attempts', {})
        attempts[failure_class] = attempts.get(failure_class,0)+1
        record.update(status='failed', failure_class=failure_class)
        atomic_json(self.path, self.value)
        return transient and attempts[failure_class] < 3
