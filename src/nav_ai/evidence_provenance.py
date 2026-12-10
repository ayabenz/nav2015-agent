"""Independent identities and conservative coverage for canonical business evidence."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .reconstruction_registry import get_reconstruction_artifact
from .reconstruction_index import indexed_sections


def evidence_provenance(artifact_id: str, results_dir: str = "reports/datascrip/business_process") -> dict:
    """Validate the published artifact before computing retrieval-only identity."""
    artifact = get_reconstruction_artifact(artifact_id, results_dir)
    if artifact["status"] != "success":
        return {"status": artifact["status"], "reason": artifact.get("reason"),
                "artifact_id": artifact_id, "source_lines_verified": False}
    indexed = indexed_sections(artifact_id, results_dir)
    if indexed["status"] != "success" or indexed["artifact_sha256"] != artifact["artifact_sha256"]:
        return {"status": "artifact_invalid", "reason": "section_digest_mismatch",
                "artifact_id": artifact_id, "source_lines_verified": False}
    pointers = sorted({p for section in indexed["sections"]
                       for p in section.get("source_object_paths", [])})
    # Retrieval-index identity is deliberately separate from the source and
    # candidate analysis fingerprints; changes here cannot invalidate tracing.
    identity = {"artifact_id": artifact_id,
                "artifact_sha256": artifact["artifact_sha256"],
                "section_count": len(indexed["sections"]),
                "source_object_paths": pointers}
    retrieval_digest = hashlib.sha256(json.dumps(identity, sort_keys=True,
                                                 separators=(",", ":")).encode()).hexdigest()
    return {"status": "success", "artifact_id": artifact_id,
            "source_sha": artifact.get("source_sha"),
            "source_zip_sha256": artifact.get("source_zip_sha256"),
            "semantic_candidate_fingerprint": artifact.get("analysis_fingerprint"),
            "artifact_sha256": artifact["artifact_sha256"],
            "retrieval_index_fingerprint": retrieval_digest,
            "source_lines_verified": False,
            "coverage": {"report_sections": len(indexed["sections"]),
                         "source_object_paths": len(pointers),
                         "verified_source_lines": 0,
                         "reachable_procedures": None,
                         "unresolved_dynamic_calls": None,
                         "entry_point_coverage": "unverified"},
            "identity_policy": "retrieval_index_independent_of_candidate_fingerprint"}
