"""Deterministic, checksum-verified registry of persisted Datascrip BPR artifacts."""
from __future__ import annotations

from pathlib import Path

from .process_reconstruction_reader import KNOWN_PROCESSES, read_reconstruction


def list_reconstructions(results_dir: str = "reports/datascrip/business_process") -> dict:
    """List registered artifacts without returning large report bodies."""
    artifacts = []
    for process in sorted(KNOWN_PROCESSES):
        result = read_reconstruction(process, results_dir, 1000)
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
                "uri": f"reconstructed/{process}.md",
            })
        else:
            artifact["reason"] = result.get("reason")
        artifacts.append(artifact)
    return {"status": "success", "registry_version": 1,
            "artifacts": artifacts, "verified_count": sum(a["status"] == "success" for a in artifacts)}


def get_reconstruction_artifact(artifact_id: str, results_dir: str = "reports/datascrip/business_process",
                                max_chars: int = 24000, offset: int = 0) -> dict:
    """Fetch a bounded, digest-validated artifact slice with explicit pagination."""
    if not isinstance(artifact_id, str) or not artifact_id.startswith("datascrip:bpr:"):
        return {"status": "invalid_artifact_id"}
    process = artifact_id[len("datascrip:bpr:"):]
    if process not in KNOWN_PROCESSES:
        return {"status": "invalid_artifact_id"}
    if type(offset) is not int or offset < 0:
        return {"status": "invalid_offset"}
    if type(max_chars) is not int or not 1000 <= max_chars <= 100000:
        return {"status": "invalid_limit"}
    # The existing reader verifies the complete file digest before returning
    # bounded content. For offsets, verify via the reader then slice from the
    # same artifact after the reader's validation; recheck digest to avoid TOCTOU.
    result = read_reconstruction(process, results_dir, 1000)
    if result["status"] != "success":
        return result
    import hashlib
    path = Path(results_dir) / "reconstructed" / (process + ".md")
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
