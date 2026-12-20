"""Fail-closed overlay for independently verified Hardened-backed BPR reports.

Never rewrite historical canonical reports. The overlay is enabled only when a
complete, digest-bound generation is present under verified_aggregate_bpr/.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

PROCESSES = frozenset(("sales_order", "purchase_order", "warehouse",
                       "sales_return", "p2b", "purchase_return",
                       "general_journal", "cross_cutting"))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(root, process):
    root = Path(root) / "verified_aggregate_bpr"
    if not root.exists():
        return None
    if process not in PROCESSES:
        return {"status": "invalid_artifact_id"}
    try:
        receipt = json.loads((root / "verified-bpr-receipt.json").read_text())
        state = json.loads((root / "reconstruction_state.json").read_text())
        registry = json.loads((root / "candidate_manifest.json").read_text())
        if (receipt.get("status") != "verified_static_reconstruction_not_runtime_acceptance"
            or receipt.get("candidate_tracing") is not False
            or receipt.get("schema_version") != 1
            or set(receipt.get("reports", {})) != PROCESSES
            or len(registry["candidates"]) != registry["total_candidate_count"] != 0):
            raise ValueError("invalid overlay receipt")
        if registry["total_candidate_count"] != 785:
            raise ValueError("incomplete candidate catalog")
        for key in ("source_sha", "analysis_fingerprint", "global_analysis_fingerprint"):
            if state[key] != registry[key] or receipt[key] != state[key]:
                raise ValueError("mixed overlay lineage")
        if state["source_zip_sha256"] != receipt["source_zip_sha256"]:
            raise ValueError("mixed source archive")
        for candidate, record in registry["candidates"].items():
            if (record["candidate_id"] != candidate
                or record["status"] != "completed"
                or any(record[key] != registry[key] for key in ("source_sha", "analysis_fingerprint", "global_analysis_fingerprint"))):
                raise ValueError("candidate lineage mismatch")
        for key, expected in receipt["reports"].items():
            row = state["processes"][key]
            relative = Path("reconstructed") / (key + ".md")
            if row["output_sha256"] != expected or digest(root / relative) != expected:
                raise ValueError("BPR report checksum mismatch")
        data = (root / "reconstructed" / (process + ".md")).read_bytes()
        item = state["processes"][process]
        return {"status": "success", "process": process, "content": data.decode("utf-8"),
                "uri": "verified_aggregate_bpr/reconstructed/" + process + ".md",
                "artifact_sha256": hashlib.sha256(data).hexdigest(),
                "source_sha": state["source_sha"],
                "source_zip_sha256": state["source_zip_sha256"],
                "analysis_fingerprint": state["analysis_fingerprint"],
                "global_analysis_fingerprint": state["global_analysis_fingerprint"],
                "process_fingerprint": item["fingerprint"], "schema_version": 1,
                "producer": "hardened_aggregate_bpr", "generated_at": None,
                "freshness": "exact_aggregate_receipt_verified",
                "coverage_status": item["status"], "runtime_verified": False,
                "total_chars": len(data), "evidence_class": "generated_source_reconstruction",
                "producer_run_id": receipt["producer_run_id"],
                "producer_artifact_id": receipt["producer_artifact_id"]}
    except (OSError, ValueError, KeyError, TypeError, UnicodeError):
        return {"status": "artifact_invalid", "process": process,
                "reason": "verified_aggregate_overlay_invalid"}
