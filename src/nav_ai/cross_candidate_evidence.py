"""Fail-closed cross-candidate evidence merging for static NAV analysis.

Only structured, digest-verified candidate evidence is eligible. Markdown
summaries and runtime execution assumptions are never treated as graph proof.
"""
from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from hashlib import sha256
import json
from typing import Any


class EvidenceMergeError(ValueError):
    """Candidate evidence cannot be safely combined."""


def _digest(payload: Any) -> str:
    return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=False).encode("utf-8")).hexdigest()


def merge_candidate_evidence(
    candidates: list[dict[str, Any]],
    *,
    expected_source_sha: str,
    expected_analysis_fingerprint: str,
    expected_global_fingerprint: str,
    required_candidate_ids: list[str],
) -> dict[str, Any]:
    """Merge fully covered, compatible structured candidate evidence.

    Input candidates contain an 'evidence' list and 'evidence_sha256' digest
    computed from that list. Every edge retains its own candidate provenance.
    """
    if not all(isinstance(x, str) and x for x in (
        expected_source_sha, expected_analysis_fingerprint, expected_global_fingerprint
    )):
        raise EvidenceMergeError("Expected provenance identities must be nonempty")
    if not isinstance(required_candidate_ids, list) or not required_candidate_ids or (
        len(set(required_candidate_ids)) != len(required_candidate_ids)
    ) or any(not isinstance(x, str) or not x for x in required_candidate_ids):
        raise EvidenceMergeError("Invalid required candidate coverage")
    if not isinstance(candidates, list):
        raise EvidenceMergeError("Candidates must be a list")

    by_id = {}
    for candidate in candidates:
        if not isinstance(candidate, dict):
            raise EvidenceMergeError("Invalid candidate payload")
        cid = candidate.get("candidate_id")
        if not isinstance(cid, str) or not cid or cid in by_id:
            raise EvidenceMergeError("Missing or duplicate candidate identity")
        by_id[cid] = candidate
    if set(by_id) != set(required_candidate_ids):
        raise EvidenceMergeError("Incomplete or unexpected candidate coverage")

    merged = defaultdict(list)
    for cid in sorted(by_id):
        candidate = by_id[cid]
        if candidate.get("status") not in ("completed", "completed_with_gaps"):
            raise EvidenceMergeError(f"Candidate not completed: {cid}")
        for key, expected in (
            ("source_sha", expected_source_sha),
            ("analysis_fingerprint", expected_analysis_fingerprint),
            ("global_analysis_fingerprint", expected_global_fingerprint),
        ):
            if candidate.get(key) != expected:
                raise EvidenceMergeError(f"Candidate {cid} has incompatible {key}")
        evidence = candidate.get("evidence")
        if not isinstance(evidence, list) or candidate.get("evidence_sha256") != _digest(evidence):
            raise EvidenceMergeError(f"Missing or mismatched evidence digest: {cid}")
        for item in evidence:
            if not isinstance(item, dict):
                raise EvidenceMergeError(f"Invalid evidence item: {cid}")
            kind = item.get("kind")
            if kind not in ("CALL", "dispatch", "condition", "assignment",
                            "var_effect", "table_usage"):
                raise EvidenceMergeError(f"Unsupported evidence kind: {cid}")
            if not isinstance(item.get("source_file"), str) or not item["source_file"]:
                raise EvidenceMergeError(f"Missing source provenance: {cid}")
            if not isinstance(item.get("source_sha256"), str) or len(item["source_sha256"]) != 64:
                raise EvidenceMergeError(f"Missing source digest: {cid}")
            start, end = item.get("line_start"), item.get("line_end")
            if (type(start) is not int or type(end) is not int or
                    start < 1 or end < start):
                raise EvidenceMergeError(f"Invalid source span: {cid}")
            if item.get("runtime_executed") is not False:
                raise EvidenceMergeError(f"Runtime proof cannot be inferred: {cid}")
            if kind in ("CALL", "dispatch") and not all(
                isinstance(item.get(field), str) and item[field]
                for field in ("src", "dst")
            ):
                raise EvidenceMergeError(f"Missing edge endpoints: {cid}")
            record = deepcopy(item)
            record["candidate_id"] = cid
            record["analysis_fingerprint"] = expected_analysis_fingerprint
            record["runtime_executed"] = False
            merged[kind].append(record)

    return {
        "schema_version": 1,
        "source_sha": expected_source_sha,
        "analysis_fingerprint": expected_analysis_fingerprint,
        "global_analysis_fingerprint": expected_global_fingerprint,
        "candidate_count": len(by_id),
        "coverage_complete": True,
        "runtime_executed": False,
        "evidence": {kind: sorted(records, key=lambda x: (
            x["candidate_id"], x["source_file"], x["line_start"],
            x.get("src", ""), x.get("dst", "")
        )) for kind, records in sorted(merged.items())},
    }
