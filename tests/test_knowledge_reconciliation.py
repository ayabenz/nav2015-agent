import json
import sys
from pathlib import Path
from unittest.mock import patch
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts/workflows'))
from knowledge_reconciliation import reconcile
from knowledge_lifecycle import digest
from nav_ai.reconstruction_registry import get_reconstruction_artifact


def test_changed_generation_uses_new_evidence_without_relabelling_old_report(tmp_path):
    base=tmp_path/'reports/datascrip/business_process';(base/'reconstructed').mkdir(parents=True)
    old=b'# Reviewed historical evidence\n';(base/'reviewed.md').write_bytes(old)
    (base/'canonical_evidence_manifest.json').write_text(json.dumps({'source_sha':'a'*40}))
    content=b'# Sales order\nPartial source reconstruction with unresolved branches.\n'
    (base/'reconstructed/sales_order.md').write_bytes(content)
    state={'source_sha':'b'*40,'source_zip_sha256':'c'*64,'analysis_fingerprint':'d'*64,
           'processes':{'sales_order':{'output_sha256':digest(content),'status':'partial_source_traced_with_gaps'}}}
    (base/'reconstruction_state.json').write_text(json.dumps(state))
    with patch('knowledge_reconciliation.reconstruct') as producer:
        result=reconcile(tmp_path)
    producer.assert_called_once()
    assert result['rebuilt']==1
    assert (base/'reviewed.md').read_bytes()==old
    manifest=json.loads((base/'canonical_evidence_manifest.json').read_text())
    assert manifest['artifacts']['sales_order']['path']=='generated_sales_order_evidence.md'
    evidence=get_reconstruction_artifact('datascrip:bpr:sales_order',str(base),1000)
    assert evidence['status']=='success'
    assert evidence['evidence_class']=='generated_source_reconstruction'
    assert evidence['coverage_status']=='partial_source_traced_with_gaps'
    assert evidence['runtime_verified'] is False
    with patch('knowledge_reconciliation.reconstruct'):
        noop=reconcile(tmp_path)
    assert noop['reused']==1 and noop['rebuilt']==0
    (base/'generated_sales_order_evidence.md').write_text('tampered')
    with patch('knowledge_reconciliation.reconstruct'),pytest.raises(ValueError,match='integrity'):
        reconcile(tmp_path)
