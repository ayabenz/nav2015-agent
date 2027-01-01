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

from knowledge_lifecycle import digest, identity, safe_file, current_identities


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
                    or verification.get('integrity') is not True
                    or verification.get('scope') != 'authenticated_remote_deployment') :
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


def add_verified_semantic_evidence(repository, paths, dependencies, source, source_body_index):
    """Bind complete multilingual retrieval into one immutable NAV generation.

    The artifact verifier proves source/FTS/semantic identity before any paths
    become snapshot dependencies. Never accept a partial pair or mixed source.
    """
    # The multilingual semantic index is used by the same source-body retrieval
    # tool that the immutable snapshot binds. Include the exact model/index
    # generation, or explicitly reject a partial source/semantic pair.
    semantic_index = 'data/search/datascrip/source_semantic.db'
    semantic_manifest = 'data/search/datascrip/source_semantic_manifest.json'
    if (repository / semantic_index).exists() or (repository / semantic_manifest).exists():
        if source_body_index not in paths:
            raise ValueError('semantic index requires complete original source-body index')
        if not (repository / semantic_index).is_file() or not (repository / semantic_manifest).is_file():
            raise ValueError('incomplete multilingual semantic evidence generation')
        from verify_prebuilt_semantic import verify as verify_semantic
        semantic_receipt = verify_semantic(repository)
        if semantic_receipt['status'] != 'VERIFIED_PREBUILT_DATASCRIP_SOURCE_INDEX':
            raise ValueError('unverified multilingual semantic evidence generation')
        paths.update((semantic_index, semantic_manifest))
        dependencies[semantic_manifest] = [source, source_body_index]
        dependencies[semantic_index] = [source, source_body_index, semantic_manifest]

    return paths, dependencies


def verify_incremental_unit_link(candidate, unit_receipt, unit_store):
    """Bind P9 immutable unit producer to P11 exact current-source candidate.

    A relative payload path cannot authorize a generation unless its original
    bytes and all immutable dependencies have already passed store.validate().
    """
    if not isinstance(candidate, dict) or not isinstance(unit_receipt, dict):
        raise ValueError('Missing P9/P11 staged source receipts')
    if (candidate.get('schema') != 'nav-current-generation-candidate-v1'
            or unit_receipt.get('schema') != 'nav-immutable-unit-generation-receipt-v1'
            or unit_receipt.get('stage') != 'hardened_stage_knowledge'
            or unit_receipt.get('source_zip_sha256') != candidate.get('source_zip_sha256')
            or unit_receipt.get('source_snapshot') != candidate.get('source_snapshot')
            or unit_receipt.get('source_impact_sha256') != candidate.get('change_impact_sha256')
            or unit_receipt.get('unit_manifest_sha256')
                != candidate.get('stages', {}).get('hardened_stage_knowledge')
            or unit_receipt.get('activation_authorized') is not False
            or unit_receipt.get('semantic_answer_accuracy_verified') is not False):
        raise ValueError('P9 unit producer is not an exact subset of P11 current source')
    folder, manifest = unit_store.validate(unit_receipt['generation'])
    snapshot = manifest['snapshot']
    if (snapshot.get('source_zip_sha256') != candidate['source_zip_sha256']
            or snapshot.get('source_snapshot') != candidate['source_snapshot']
            or snapshot.get('impact_sha256') != candidate['change_impact_sha256']
            or snapshot.get('unit_receipt_manifest_sha256') !=
                unit_receipt['unit_manifest_sha256']
            or snapshot.get('unit_count') != unit_receipt.get('unit_count')
            or snapshot.get('stage') != 'hardened_stage_knowledge'
            or snapshot.get('activation_authorized') is not False):
        raise ValueError('P9 immutable generation bytes do not match current evidence')
    if unit_store.state()['active'] is not None:
        raise ValueError('P9 unit producer may not change an active MCP pointer')
    return {
        'generation': unit_receipt['generation'],
        'unit_directory': str(folder),
        'unit_files': dict(manifest['files']),
        'unit_manifest_sha256': unit_receipt['unit_manifest_sha256'],
        'unit_count': unit_receipt['unit_count'],
        'reused_unit_count': len(unit_receipt.get('reused', ())),
        'replaced_unit_count': len(unit_receipt.get('replaced', ())),
        'activation_authorized': False,
    }


def bind_incremental_source_snapshot(snapshot, source_digest, incremental_attestation,
                                     verified_unit_link=None):
    """Attach immutable P9/P11 proofs without inventing semantic acceptance."""
    snapshot = dict(snapshot)
    if incremental_attestation is not None:
        # Staging proof only: retain historical producer lineage and never
        # interpret SHA receipt as authenticated deployment confirmation.
        from src.nav_history.current_generation_gate import _digest
        candidate = incremental_attestation
        if (not isinstance(candidate, dict)
                or candidate.get('schema') != 'nav-current-generation-candidate-v1'
                or candidate.get('source_zip_sha256') != source_digest
                or candidate.get('candidate_sha256') != _digest({
                    k: v for k, v in candidate.items() if k != 'candidate_sha256'
                })
                or candidate.get('activation_authorized') is not False
                or candidate.get('semantic_answer_accuracy_verified') is not False):
            raise ValueError('Incremental staging candidate does not match repository source')
        if verified_unit_link is not None:
            physical = candidate.get('runtime_evidence_integrity')
            required = ('native_sqlite', 'semantic_index',
                        'dependency_graph', 'symbol_index')
            if (not isinstance(physical, dict)
                    or physical.get('original_source_zip_sha256') != source_digest
                    or physical.get('activation_authorized') is not False
                    or any(physical.get('roles', {}).get(role, {}).get('sha256')
                           != candidate.get('evidence', {}).get(role)
                           for role in required)
                    or not physical.get('roles', {}).get('semantic_manifest_sha256')):
                raise ValueError('P9 Stage Knowledge requires physically verified P11 SQLite and semantic provenance')
        snapshot['incremental_current_evidence_candidate'] = {
            'source_zip_sha256': source_digest,
            'candidate_sha256': candidate['candidate_sha256'],
            'stage_generations': dict(candidate['stages']),
            'required_evidence_sha256': dict(candidate['evidence']),
            'runtime_integrity_attestation': (
                candidate.get('runtime_evidence_integrity') if verified_unit_link is not None
                else None
            ),
            'activation_authorized': False,
            'semantic_answer_accuracy_verified': False,
        }
    if verified_unit_link is not None:
        if incremental_attestation is None or not isinstance(verified_unit_link, dict):
            raise ValueError('P9 unit producer requires complete P11 evidence')
        if verified_unit_link.get('activation_authorized') is not False:
            raise ValueError('P9 unit evidence may not authorize deployment')
        snapshot['incremental_verified_unit_generation'] = {
            key: value for key, value in verified_unit_link.items()
            if key not in ('unit_directory', 'unit_files')
        }
    return snapshot


@contextmanager
def _staged_verified_unit_files(repository, link, paths, dependencies, source):
    """Copy exact P9 unit artifact bytes into the canonical immutable snapshot.

    This overlay is never left in the checked-out repository. A generation
    contains all content it references; external P9 store paths are not used at
    MCP request time. No symlink/hardlink to mutable input evidence is created.
    """
    if link is None:
        yield
        return
    folder = Path(link['unit_directory']).resolve(strict=True)
    verified = link['unit_files']
    if not isinstance(verified, dict) or not verified:
        raise ValueError('P9 unit generation has no immutable artifact files')
    overlay = Path(repository) / '.nav-incremental-unit-overlay'
    if overlay.exists() or overlay.is_symlink():
        raise ValueError('Refusing pre-existing P9 overlay path')
    overlay.mkdir(mode=0o700)
    try:
        for relative, expected in sorted(verified.items()):
            original = safe_file(folder, relative)
            if not original.is_file() or digest(original.read_bytes()) != expected:
                raise ValueError('P9 unit source file changed after verification')
            destination = safe_file(overlay, relative)
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(original, destination)
            if digest(destination.read_bytes()) != expected:
                raise ValueError('P9 unit overlay verification mismatch')
            new_path = str(destination.relative_to(repository))
            paths.add(new_path)
            dependencies[new_path] = [source]
        yield
    finally:
        shutil.rmtree(overlay)


def stage_repository(store, repository, *, incremental_attestation=None,
                     verified_unit_link=None):
    """Migrate verified repository artifacts without rewriting their provenance.

    Historical candidate reports remain historical. This validates storage lineage,
    not compatibility with a changed analyzer or undocumented semantic claims.
    """
    from nav_ai.reconstruction_registry import get_reconstruction_artifact
    repository = Path(repository).resolve()
    base = repository / 'reports/datascrip/business_process'
    state = json.loads((base / 'reconstruction_state.json').read_text())
    candidates = json.loads((base / 'candidate_manifest.json').read_text())
    canonical = json.loads((base / 'canonical_evidence_manifest.json').read_text())
    source = 'data/input/datascrip/datascrip.zip'
    source_digest = digest((repository / source).read_bytes())
    if state['source_zip_sha256'] != source_digest or canonical['source_zip_sha256'] != source_digest:
        raise ValueError('stale reconstruction source')
    # Canonical BPR and reconstructed drafts must share their producer lineage.
    # Candidate inventory is a separate historical producer with its own immutable
    # report hashes; it need not share the BPR producer commit/fingerprint.
    for key in ('analysis_fingerprint', 'source_sha'):
        if state[key] != canonical[key]:
            raise ValueError('mixed canonical reconstruction lineage')
        if not isinstance(candidates.get(key), str) or not candidates[key]:
            raise ValueError('missing candidate provenance: ' + key)
    if not isinstance(candidates.get('global_analysis_fingerprint'), str) or not candidates['global_analysis_fingerprint']:
        raise ValueError('missing candidate global provenance')
    paths = {'pyproject.toml',source}
    dependencies = {source:[], 'pyproject.toml':[]}
    prefix = 'reports/datascrip/business_process/'
    for name in ('candidate_manifest.json','candidate_inventory_summary.json',
                 'reconstruction_state.json','canonical_evidence_manifest.json','PROCESS_REGISTRY.md','INDEX.md'):
        paths.add(prefix+name); dependencies[prefix+name]=[source]
    if set(candidates['candidates']) != {row['object'] for row in json.loads((base/'candidate_inventory_summary.json').read_text())['candidates']}:
        raise ValueError('candidate catalog completeness mismatch')
    for key, record in candidates['candidates'].items():
        path = safe_file(base,record['report'])
        if record['status'] not in ('completed','completed_with_gaps') or digest(path.read_bytes()) != record['report_sha256']:
            raise ValueError('invalid candidate report: '+key)
        relative = str(path.relative_to(repository))
        paths.add(relative);dependencies[relative]=[prefix+'candidate_manifest.json']
    for process, record in canonical['artifacts'].items():
        result = get_reconstruction_artifact('datascrip:bpr:'+process,str(base),1000)
        if result.get('status') != 'success':
            raise ValueError('canonical validation failed: '+process+': '+str(result.get('reason')))
        for item in (record, record.get('narrative')):
            if not item: continue
            path = safe_file(base,item['path'])
            content = path.read_bytes()
            if hashlib_sha1_blob(content) != item['git_blob_sha']:
                raise ValueError('canonical blob mismatch')
            relative = str(path.relative_to(repository))
            paths.add(relative);dependencies[relative]=[source,prefix+'canonical_evidence_manifest.json']
    for process, record in state['processes'].items():
        relative = prefix+'reconstructed/'+process+'.md'
        if digest((repository/relative).read_bytes()) != record['output_sha256']:
            raise ValueError('reconstructed draft checksum mismatch')
        paths.add(relative);dependencies[relative]=[source,prefix+'reconstruction_state.json',prefix+'candidate_manifest.json']
    # Optional immutable Hardened-backed BPR overlay. No staging unless the
    # complete local MCP reader verifies every report and its producer lineage.
    overlay = base / 'verified_aggregate_bpr'
    if overlay.exists():
        from nav_ai.verified_aggregate_bpr import read as read_aggregate
        receipts = [read_aggregate(base, key) for key in canonical['artifacts']]
        if (len(receipts) != 8 or any(item is None or item.get('status') != 'success'
                                       or item['source_zip_sha256'] != source_digest
                                       for item in receipts)):
            raise ValueError('unverified aggregate BPR overlay')
        overlay_paths = ['verified-bpr-receipt.json',
                         'candidate_manifest.json', 'reconstruction_state.json']
        overlay_paths += ['reconstructed/' + process + '.md' for process in canonical['artifacts']]
        for name in overlay_paths:
            relative = prefix + 'verified_aggregate_bpr/' + name
            safe_file(repository, relative).read_bytes()
            paths.add(relative)
            dependencies[relative] = [source, prefix + 'verified_aggregate_bpr/verified-bpr-receipt.json'] if name != 'verified-bpr-receipt.json' else [source]
    graph = 'data/depgraph/datascrip/depgraph.db'
    graph_manifest = 'data/depgraph/datascrip/depgraph_manifest.json'
    info = json.loads((repository/graph_manifest).read_text())
    if info['source_zip_sha256'] != source_digest or info['graph_sha256'] != digest((repository/graph).read_bytes()):
        raise ValueError('mixed graph/source generation')
    paths.update((graph,graph_manifest));dependencies[graph]=[source,graph_manifest];dependencies[graph_manifest]=[source]
    search = 'data/search/datascrip/search.db'
    search_manifest = 'data/search/datascrip/knowledge_index_manifest.json'
    if (repository/search).exists():
        index_info = json.loads((repository/search_manifest).read_text())
        if index_info['source_zip_sha256'] != source_digest or index_info['index_sha256'] != digest((repository/search).read_bytes()):
            raise ValueError('mixed search/source generation')
        paths.update((search,search_manifest));dependencies[search]=[source,search_manifest];dependencies[search_manifest]=[source]
    # The complete source-body index belongs to this exact immutable NAV
    # generation, not to a mutable Docker filesystem sibling. Without this
    # dependency a generation-bound MCP tool silently misses the new index.
    source_body_index = 'data/search/datascrip/source_body.db'
    if (repository / source_body_index).is_file():
        import sqlite3
        from nav_ai.source_body_index import _SCHEMA_VERSION
        db_path = (repository / source_body_index).resolve()
        with sqlite3.connect(f'file:{db_path.as_posix()}?mode=ro', uri=True) as body_db:
            metadata = dict(body_db.execute('SELECT key,value FROM metadata'))
            if (metadata.get('schema') != _SCHEMA_VERSION
                    or metadata.get('source_sha256') != source_digest
                    or int(metadata.get('unit_count', '0')) <= 0):
                raise ValueError('source-body index mismatched immutable NAV source')
            if body_db.execute('PRAGMA quick_check').fetchone()[0] != 'ok':
                raise ValueError('corrupted source-body index')
        paths.add(source_body_index)
        dependencies[source_body_index] = [source]
    add_verified_semantic_evidence(repository, paths, dependencies, source, source_body_index)
    with _staged_verified_unit_files(
            repository, verified_unit_link, paths, dependencies, source):
        files = {p:digest((repository/p).read_bytes()) for p in sorted(paths)}
        bound = {p:{dep:files[dep] for dep in dependencies[p]} for p in sorted(paths)}
        snapshot = {'source_zip_sha256':source_digest,'historical_analysis_fingerprint':state['analysis_fingerprint'],
                    'historical_global_fingerprint':state['global_analysis_fingerprint'],
                    'candidate_count':len(candidates['candidates']),
                    'historical_candidate_lineage':{key:candidates[key] for key in
                        ('analysis_fingerprint','source_sha','global_analysis_fingerprint')},
                    'scope':'artifact_migration_original_producer_provenance_retained',
                    'retrieval_implementation':{str(p.relative_to(repository)):digest(p.read_bytes())
                        for p in sorted((repository/'src/nav_ai').glob('*.py'))}}

        # Observed build inputs are not an attestation of historical artifact compatibility.
        # Keep them separate until the selective/full acceptance gate supplies proof.
        if repository == Path(__file__).resolve().parents[2]:
            # Git-backed semantic identities cannot be computed in the minimal Docker
            # context (no .git metadata). Never replace them with working-tree hashes:
            # those would claim a different identity. Record the limitation explicitly.
            if (repository / '.git').exists():
                snapshot['observed_build_identities'] = current_identities()
            else:
                snapshot['observed_build_identities_status'] = 'unavailable_no_git_metadata'
        snapshot['lifecycle_compatibility'] = 'unproved'
        snapshot = bind_incremental_source_snapshot(
            snapshot, source_digest, incremental_attestation, verified_unit_link,
        )
        return store.stage(repository,snapshot=snapshot,files=files,dependencies=bound)


def hashlib_sha1_blob(content):
    import hashlib
    return hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()
