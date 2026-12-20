"""Deterministic, checksum-verified registry of persisted Datascrip BPR artifacts."""
from __future__ import annotations

from pathlib import Path
import hashlib
import json
from functools import lru_cache


@lru_cache(maxsize=4)
def _archive_digest(path, identity):
    with path.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    if _archive_identity(path) != identity:
        raise OSError('source archive changed during validation')
    return digest


def _archive_identity(path):
    st = path.stat()
    return (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)


def _repository_root(root):
    resolved = root.resolve()
    if len(resolved.parents) >= 3:
        repo = resolved.parents[2]
        if resolved == repo / 'reports/datascrip/business_process' and (repo / 'pyproject.toml').is_file():
            return repo
    return None


def _read_registered(process, results_dir):
    root = Path(results_dir)
    from .verified_aggregate_bpr import read as read_aggregate
    overlay = read_aggregate(root, process)
    # A present but corrupt overlay must fail closed, not silently serve older
    # canonical evidence as though the latest generation had been accepted.
    if overlay is not None:
        return overlay
    if _repository_root(root) is not None or (root / 'canonical_evidence_manifest.json').exists():
        return _canonical(process, root)
    return read_reconstruction(process, results_dir, 1000)


def _canonical(process, root, narrative=False):
    manifest = root / 'canonical_evidence_manifest.json'
    try:
        m = json.loads(manifest.read_text(encoding='utf-8'))
        state = json.loads((root / 'reconstruction_state.json').read_text(encoding='utf-8'))
        if m.get('schema_version') != 1:
            return {'status': 'artifact_invalid', 'reason': 'unsupported_schema_version'}
        for key in ('source_sha', 'source_zip_sha256', 'analysis_fingerprint'):
            if not m.get(key) or m[key] != state.get(key):
                return {'status': 'artifact_stale', 'reason': key + '_mismatch'}
        # Repository deployments must verify the actual source archive, not just metadata.
        repo = _repository_root(root)
        if repo is not None:
            archive = repo / 'data/input/datascrip/datascrip.zip'
            actual = _archive_digest(archive, _archive_identity(archive))
            if actual != m['source_zip_sha256']:
                return {'status': 'artifact_stale', 'reason': 'source_archive_checksum_mismatch'}
        item = m['artifacts'].get(process)
        if item is None:
            return {'status': 'artifact_unavailable', 'reason': 'canonical_process_missing'}
        if narrative:
            item = item.get('narrative')
            if item is None:
                return {'status': 'artifact_unavailable', 'reason': 'canonical_narrative_missing'}
        path = root / item['path']
        expected_parent = root / 'reconstructed' if narrative else root
        if path.resolve().parent != expected_parent.resolve() or (narrative and path.name != process + '_process_narrative.md') or path.name == 'sales_order_posting_reconstruction.md':
            return {'status': 'artifact_invalid', 'reason': 'unexpected_output_path'}
        data = path.read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + bytes([0]) + data).hexdigest()
        if blob != item['git_blob_sha']:
            return {'status': 'artifact_invalid', 'reason': 'checksum_mismatch'}
        content = data.decode('utf-8')
        return {'status': 'success', 'process': process, 'content': content, 'uri': item['path'],
                'artifact_sha256': hashlib.sha256(data).hexdigest(), 'git_blob_sha': blob,
                'source_sha': m['source_sha'], 'source_zip_sha256': m['source_zip_sha256'],
                'analysis_fingerprint': m['analysis_fingerprint'], 'process_fingerprint': None,
                'schema_version': 1, 'producer': 'canonical_evidence_manifest.json', 'generated_at': None,
                'freshness': 'manifest_state_identity_matched', 'coverage_status': item.get('coverage_status', 'static_evidence'),
                'runtime_verified': False, 'total_chars': len(content), 'evidence_class': 'canonical_integrated_narrative' if narrative else ('generated_source_reconstruction' if item.get('evidence_class') == 'generated_source_reconstruction' else 'canonical_source_evidence')}
    except FileNotFoundError:
        return {'status': 'artifact_unavailable', 'reason': 'canonical_file_missing'}
    except (ValueError, TypeError, KeyError, OSError, AttributeError):
        return {'status': 'artifact_invalid', 'reason': 'canonical_manifest_invalid'}


from .process_reconstruction_reader import KNOWN_PROCESSES, read_reconstruction


def list_reconstructions(results_dir: str = "reports/datascrip/business_process") -> dict:
    """List registered artifacts without returning large report bodies."""
    artifacts = []
    for process in sorted(KNOWN_PROCESSES):
        result = _read_registered(process, results_dir)
        artifact = {"artifact_id": f"datascrip:bpr:{process}",
                    "type": "business_process_reconstruction", "process": process,
                    "status": result["status"]}
        if result["status"] == "success":
            artifact.update({
                "digest_sha256": result["artifact_sha256"],
                "analysis_fingerprint": result["analysis_fingerprint"],
                "process_fingerprint": result["process_fingerprint"],
                "schema_version": result["schema_version"],
                "producer": result["producer"],
                "generated_at": result["generated_at"],
                "freshness": result["freshness"],
                "source_sha": result["source_sha"],
                "source_zip_sha256": result["source_zip_sha256"],
                "coverage_status": result["coverage_status"],
                "total_chars": result["total_chars"],
                "runtime_verified": False,
                "uri": result.get("uri", f"reconstructed/{process}.md"),
            })
        else:
            artifact["reason"] = result.get("reason")
        # Never advertise historical canonical narratives alongside a newer
        # Hardened-backed reconstruction: that would mix producer generations.
        # Historical narratives remain accessible only when no overlay exists.
        if not (Path(results_dir) / "verified_aggregate_bpr").exists():
            narrative = _canonical(process, Path(results_dir), narrative=True)
            if narrative["status"] == "success":
                artifact["related_artifacts"] = [{"artifact_id": f"datascrip:bpr:{process}:narrative", "uri": narrative["uri"], "digest_sha256": narrative["artifact_sha256"], "type": "canonical_integrated_narrative"}]
        artifacts.append(artifact)
    return {"status": "success", "registry_version": 1,
            "artifacts": artifacts, "verified_count": sum(a["status"] == "success" for a in artifacts)}


def get_reconstruction_artifact(artifact_id: str, results_dir: str = "reports/datascrip/business_process",
                                max_chars: int = 24000, offset: int = 0) -> dict:
    """Fetch a bounded, digest-validated artifact slice with explicit pagination."""
    if not isinstance(artifact_id, str) or not artifact_id.startswith("datascrip:bpr:"):
        return {"status": "invalid_artifact_id"}
    process = artifact_id[len("datascrip:bpr:"):]
    narrative = process.endswith(":narrative")
    if narrative:
        process = process.removesuffix(":narrative")
    if process not in KNOWN_PROCESSES:
        return {"status": "invalid_artifact_id"}
    if type(offset) is not int or offset < 0:
        return {"status": "invalid_offset"}
    if type(max_chars) is not int or not 1000 <= max_chars <= 100000:
        return {"status": "invalid_limit"}
    # The existing reader verifies the complete file digest before returning
    # bounded content. For offsets, verify via the reader then slice from the
    # same artifact after the reader's validation; recheck digest to avoid TOCTOU.
    if narrative and (Path(results_dir) / "verified_aggregate_bpr").exists():
        # Historical narrative is from a different producer generation; do not
        # expose it through the current BPR API alongside the Hardened overlay.
        return {"status": "artifact_unavailable", "reason": "no_current_generation_narrative"}
    result = _canonical(process, Path(results_dir), narrative=True) if narrative else _read_registered(process, results_dir)
    if result["status"] != "success":
        return result
    import hashlib
    path = Path(results_dir) / result.get("uri", f"reconstructed/{process}.md")
    try:
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != result["artifact_sha256"]:
            return {"status": "artifact_invalid", "reason": "checksum_mismatch", "process": process}
        content = data.decode("utf-8")
    except (OSError, UnicodeError):
        return {"status": "artifact_invalid", "reason": "read_failed", "process": process}
    result.update({"artifact_id": artifact_id, "offset": offset,
                   "content": content[offset:offset + max_chars],
                   "next_offset": offset + max_chars if offset + max_chars < len(content) else None,
                   "truncated": offset + max_chars < len(content)})
    return result
