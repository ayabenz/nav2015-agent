import json
import sys
from pathlib import Path
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts/workflows'))
from knowledge_generation import GenerationStore, BuildCheckpoint
from knowledge_lifecycle import digest


def stage(tmp_path, store, content='one'):
    source=tmp_path/'input';source.mkdir(exist_ok=True)
    (source/'report.md').write_text(content)
    (source/'source.txt').write_text('source '+content)
    files={p.name:digest(p.read_bytes()) for p in source.iterdir()}
    dependencies={'report.md':{'source.txt':files['source.txt']},'source.txt':{}}
    generation=store.stage(source,snapshot=content,files=files,dependencies=dependencies)
    return generation,dict(generation=generation,snapshot=content,status='passed',authenticated_mcp=True,integrity=True,
                           scope='authenticated_remote_deployment')


def test_atomic_promotion_pin_rollback_and_stale_writer(tmp_path):
    store=GenerationStore(tmp_path/'store')
    first,receipt=stage(tmp_path,store)
    initial=store.state(); active=store.promote(first,expected_state=initial,verification=receipt)
    pinned,manifest=store.pin()
    second,receipt2=stage(tmp_path,store,'two')
    next_state=store.promote(second,expected_state=active,verification=receipt2)
    assert (pinned/'report.md').read_text()=='one'
    assert (store.pin()[0]/'report.md').read_text()=='two'
    with pytest.raises(ValueError,match='stale'):store.promote(first,expected_state=active,verification=receipt)
    rollback=store.rollback(expected_state=next_state)
    assert rollback['active']==first
    with pytest.raises(ValueError,match='stale'):store.promote(second,expected_state=active,verification=receipt2)


def test_dedup_and_tamper_rejection_preserve_active(tmp_path):
    store=GenerationStore(tmp_path/'store')
    first,receipt=stage(tmp_path,store)
    assert stage(tmp_path,store)[0]==first
    state=store.promote(first,expected_state=store.state(),verification=receipt)
    second,receipt2=stage(tmp_path,store,'two')
    (store.root/'generations'/second/'report.md').write_text('corrupt')
    with pytest.raises(ValueError,match='checksum'):store.promote(second,expected_state=state,verification=receipt2)
    assert store.state()==state
    assert store.pin()[1]['snapshot']=='one'


def test_mixed_dependencies_and_unverified_deployment_rejected(tmp_path):
    store=GenerationStore(tmp_path/'store')
    first,receipt=stage(tmp_path,store)
    receipt['authenticated_mcp']=False
    with pytest.raises(ValueError,match='verification'):store.promote(first,expected_state=store.state(),verification=receipt)
    source=tmp_path/'input';files={'report.md':digest((source/'report.md').read_bytes())}
    with pytest.raises(ValueError,match='mixed'):store.stage(source,snapshot='bad',files=files,dependencies={'report.md':{'missing.txt':'x'}})
    assert store.state()['active'] is None


def test_checkpoint_resume_integrity_and_retry_bounds(tmp_path):
    (tmp_path/'output').write_text('done'); files={'output':digest(b'done')}
    path=tmp_path/'checkpoint.json'; cp=BuildCheckpoint(path,'snapshot')
    cp.complete('global',files,tmp_path)
    assert BuildCheckpoint(path,'snapshot').reusable('global',tmp_path)
    (tmp_path/'output').write_text('corrupt')
    assert not cp.reusable('global',tmp_path)
    with pytest.raises(ValueError,match='snapshot'):BuildCheckpoint(path,'other')
    assert cp.failure('global','network',transient=True)
    assert cp.failure('global','network',transient=True)
    assert not cp.failure('global','network',transient=True)
    assert not cp.failure('global','semantic')

def test_local_authenticated_mcp_evidence_cannot_promote(tmp_path):
    store = GenerationStore(tmp_path/'store')
    generation, receipt = stage(tmp_path, store)
    receipt['scope'] = 'local_authenticated_http_not_remote_deployment'
    with pytest.raises(ValueError, match='verification'):
        store.promote(generation, expected_state=store.state(), verification=receipt)
    assert store.state()['active'] is None


def test_rollback_refuses_corrupt_previous_generation_without_pointer_change(tmp_path):
    store = GenerationStore(tmp_path / 'store')
    first, first_receipt = stage(tmp_path, store, 'first')
    first_state = store.promote(first, expected_state=store.state(), verification=first_receipt)
    second, second_receipt = stage(tmp_path, store, 'second')
    active = store.promote(second, expected_state=first_state, verification=second_receipt)
    (store.root / 'generations' / first / 'report.md').write_text('tampered')
    with pytest.raises(ValueError, match='checksum'):
        store.rollback(expected_state=active)
    assert store.state() == active
    assert store.pin()[1]['snapshot'] == 'second'


def test_staging_rejects_corrupt_input_without_changing_active_pointer(tmp_path):
    store = GenerationStore(tmp_path / 'store')
    first, first_receipt = stage(tmp_path, store, 'first')
    active = store.promote(first, expected_state=store.state(), verification=first_receipt)
    source = tmp_path / 'input'
    files = {p.name: digest(p.read_bytes()) for p in source.iterdir()}
    dependencies = {'report.md': {'source.txt': files['source.txt']}, 'source.txt': {}}
    (source / 'report.md').write_text('changed after manifest')
    with pytest.raises(ValueError, match='input changed during staging'):
        store.stage(source, snapshot='new', files=files, dependencies=dependencies)
    assert store.state() == active
    assert store.pin()[1]['snapshot'] == 'first'


@pytest.mark.parametrize('field,value', [
    ('generation', '0' * 64),
    ('snapshot', 'wrong-snapshot'),
    ('status', 'failed'),
    ('authenticated_mcp', False),
    ('integrity', False),
    ('scope', 'local_authenticated_http_not_remote_deployment'),
])
def test_promotion_rejects_receipt_mismatch_without_active_mutation(tmp_path, field, value):
    store = GenerationStore(tmp_path / 'store')
    generation, receipt = stage(tmp_path, store)
    before = store.state()
    receipt[field] = value
    with pytest.raises(ValueError, match='verification'):
        store.promote(generation, expected_state=before, verification=receipt)
    assert store.state() == before
    assert not (store.root / 'receipts' / (generation + '.json')).exists()


def test_generation_reader_pin_survives_rollback_and_repromotion(tmp_path):
    store = GenerationStore(tmp_path / 'store')
    first, receipt1 = stage(tmp_path, store, 'one')
    state1 = store.promote(first, expected_state=store.state(), verification=receipt1)
    pinned_first, _ = store.pin()
    second, receipt2 = stage(tmp_path, store, 'two')
    state2 = store.promote(second, expected_state=state1, verification=receipt2)
    pinned_second, _ = store.pin()
    state3 = store.rollback(expected_state=state2)
    assert state3['active'] == first
    assert (pinned_first / 'report.md').read_text() == 'one'
    assert (pinned_second / 'report.md').read_text() == 'two'
    assert (store.pin()[0] / 'report.md').read_text() == 'one'


def test_native_hardened_staging_shell_steps_execute_against_real_generation(tmp_path):
    """Execute the actual native workflow integrity and promotion-denial steps."""
    import os
    import subprocess
    import yaml

    root = Path(__file__).resolve().parents[1]
    workflow = yaml.load(
        (root / '.github/workflows/datascrip-candidate-inventory-hardened.yml').read_text(),
        Loader=yaml.BaseLoader,
    )
    steps = workflow['jobs']['stage-knowledge']['steps']
    store_root = tmp_path / 'knowledge-generations'
    store = GenerationStore(store_root)
    generation, receipt = stage(tmp_path, store)
    receipt['scope'] = 'local_authenticated_http_not_remote_deployment'
    (tmp_path / 'generation-receipt.json').write_text(json.dumps(receipt))
    env = dict(os.environ, STAGED_GENERATION_ROOT=str(store_root))
    env['PYTHONPATH'] = str(root / 'scripts/workflows')
    initial = store.state()
    for name in (
        'Validate immutable staged generation manifest and payload',
        'Reject local MCP receipt as production promotion evidence',
    ):
        step = next(s for s in steps if s.get('name') == name)
        command = step['run'].replace('PYTHONPATH=scripts/workflows', f'PYTHONPATH={root / "scripts/workflows"}')
        result = subprocess.run(['bash', '-e', '-c', command], cwd=tmp_path,
                                env=env, capture_output=True, text=True)
        assert result.returncode == 0, f'{name}: {result.stdout} {result.stderr}'
    assert store.state() == initial
    assert (store.root / 'generations' / generation / 'generation.json').is_file()
    # Validate the native artifact upload path against the actual GenerationStore layout.
    upload = next(s for s in steps if s.get('name') == 'Upload immutable staged generation')
    upload_path = upload['with']['path']
    assert upload_path == '${{ runner.temp }}/knowledge-generations/datascrip/generations/'
    assert (store_root / 'datascrip' / 'generations' / generation / 'generation.json').is_file()
    assert upload['with']['if-no-files-found'] == 'error'

    # A passing status alone must never publish an unauthenticated generation.
    validation = next(s for s in steps if s.get('name') == 'Validate immutable staged generation manifest and payload')
    for tampered in (
        {**receipt, 'authenticated_mcp': False},
        {**receipt, 'integrity': False},
        {**receipt, 'scope': 'authenticated_remote_deployment'},
    ):
        (tmp_path / 'generation-receipt.json').write_text(json.dumps(tampered))
        command = validation['run'].replace('PYTHONPATH=scripts/workflows', f'PYTHONPATH={root / "scripts/workflows"}')
        result = subprocess.run(['bash', '-e', '-c', command], cwd=tmp_path,
                                env=env, capture_output=True, text=True)
        assert result.returncode != 0, f'Invalid receipt accepted: {tampered}'
        assert store.state() == initial


def test_concurrent_pinned_readers_never_mix_generation_during_promote_and_rollback(tmp_path):
    """Readers retain immutable generation paths across concurrent pointer changes."""
    from concurrent.futures import ThreadPoolExecutor
    from threading import Event

    store = GenerationStore(tmp_path / 'store')
    first, receipt_first = stage(tmp_path, store, 'first')
    active_first = store.promote(first, expected_state=store.state(), verification=receipt_first)
    second, receipt_second = stage(tmp_path, store, 'second')
    ready = Event()
    release = Event()

    def pinned_reader():
        folder, manifest = store.pin()
        ready.set()
        assert release.wait(timeout=10)
        return folder.name, manifest['snapshot'], (folder / 'report.md').read_text()

    with ThreadPoolExecutor(max_workers=2) as executor:
        reader = executor.submit(pinned_reader)
        assert ready.wait(timeout=10)
        active_second = store.promote(second, expected_state=active_first, verification=receipt_second)
        assert store.pin()[0].name == second
        rolled_back = store.rollback(expected_state=active_second)
        assert rolled_back['active'] == first
        release.set()
        assert reader.result(timeout=10) == (first, 'first', 'first')
    assert store.pin()[0].name == first
    assert store.validate(second)[0].name == second


def test_corrupt_active_generation_rejected_without_switching_reader(tmp_path):
    store = GenerationStore(tmp_path / 'store')
    first, receipt = stage(tmp_path, store, 'first')
    state = store.promote(first, expected_state=store.state(), verification=receipt)
    second, receipt2 = stage(tmp_path, store, 'second')
    (store.root / 'generations' / second / 'report.md').write_text('tampered')
    with pytest.raises(ValueError, match='checksum'):
        store.promote(second, expected_state=state, verification=receipt2)
    assert store.state() == state
    assert store.pin()[0].name == first
