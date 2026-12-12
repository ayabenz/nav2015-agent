import hashlib
import importlib.util
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'scripts' / f'{name}.py')
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def test_direct_zip_snapshot_records_actual_source_digest(tmp_path):
    source = tmp_path / 'source.zip'
    with zipfile.ZipFile(source, 'w') as z:
        z.writestr('codeunit/Codeunit1.txt', 'OBJECT Codeunit 1 Test\n{\n  CODE\n  {\n  }\n}\n')
    validator = module('validate_extended_entrypoints')
    *_, metadata = validator._snapshot(source)
    assert metadata['source_sha256'] == hashlib.sha256(source.read_bytes()).hexdigest()
    assert metadata['source_cache_used'] is False


def test_dynamic_gap_review_keeps_data_dependent_targets_unresolved():
    classify = module('audit_static_coverage').classify_target
    assert classify('ReportSelection."Report ID"') == 'record_configuration_value_required'
    assert classify('GetPageID(PAGE::"Sales Invoice")') == 'function_or_expression_context_required'
    assert classify('PageID') == 'variable_value_required'
