"""Reconcile generated evidence without relabelling historical canonical reports."""
from __future__ import annotations
import json
from pathlib import Path

from knowledge_lifecycle import digest
from knowledge_generation import atomic_json, hashlib_sha1_blob
from reconstruct_business_process import reconstruct


def reconcile(repository, *, mode='incremental'):
    repository=Path(repository).resolve()
    base=repository/'reports/datascrip/business_process'
    archive=repository/'data/input/datascrip/datascrip.zip'
    manifest_path=base/'canonical_evidence_manifest.json'
    before=json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    previous_digest=digest(manifest_path.read_bytes()) if manifest_path.exists() else None
    # Existing BPR fingerprint/digest gates decide reuse. Its full fallback is
    # conservative: whole-source changes do not imply per-process independence.
    reconstruct(base,archive,mode=mode)
    state=json.loads((base/'reconstruction_state.json').read_text())
    same=all(before.get(k)==state.get(k) for k in ('source_sha','source_zip_sha256','analysis_fingerprint'))
    if same:
        from nav_ai.reconstruction_registry import get_reconstruction_artifact
        for process in state['processes']:
            value=get_reconstruction_artifact('datascrip:bpr:'+process,str(base),1000)
            if value.get('status')!='success':
                raise ValueError('canonical evidence integrity failed: '+process)
        return {'action':'reuse','reason':'exact_provenance_and_report_digests',
                'reused':len(state['processes']),'rebuilt':0,'previous_manifest_sha256':previous_digest}
    artifacts={}
    for process,record in state['processes'].items():
        original=base/'reconstructed'/(process+'.md')
        content=original.read_bytes()
        if digest(content)!=record['output_sha256']:
            raise ValueError('generated report digest mismatch')
        # A new file and explicit evidence class; old reviewed narrative is retained.
        relative='generated_'+process+'_evidence.md'
        target=base/relative
        target.write_bytes(content)
        artifacts[process]={'path':relative,'git_blob_sha':hashlib_sha1_blob(content),
                            'evidence_class':'generated_source_reconstruction',
                            'coverage_status':record['status']}
    updated={k:state[k] for k in ('source_sha','source_zip_sha256','analysis_fingerprint')}
    updated.update(schema_version=1,artifacts=artifacts,
                   lineage={'previous_manifest_sha256':previous_digest,
                            'reason':'unproved_cross_revision_canonical_dependencies_full_fallback',
                            'runtime_verified':False})
    atomic_json(manifest_path,updated)
    receipt={'action':'rebuild','reason':updated['lineage']['reason'],'reused':0,'rebuilt':len(artifacts),
             'previous_manifest_sha256':previous_digest,'current_manifest_sha256':digest(manifest_path.read_bytes())}
    atomic_json(base/'knowledge_reconciliation.json',receipt)
    return receipt
