"""Fail-closed reader for generated Datascrip business process reconstructions."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

KNOWN_PROCESSES = frozenset({
    "sales_order", "purchase_order", "warehouse", "sales_return",
    "p2b", "purchase_return", "general_journal", "cross_cutting",
})


def read_reconstruction(process: str, results_dir: str = "reports/datascrip/business_process",
                        max_chars: int = 24000) -> dict:
    if process not in KNOWN_PROCESSES:
        return {"status": "invalid_process", "available_processes": sorted(KNOWN_PROCESSES)}
    if type(max_chars) is not int or not 1000 <= max_chars <= 100000:
        return {"status": "invalid_limit"}
    root = Path(results_dir)
    state_path = root / "reconstruction_state.json"
    if not state_path.is_file():
        return {"status": "artifact_unavailable", "process": process,
                "reason": "reconstruction_state_missing", "next_action": "publish BPR workflow artifacts to the MCP deployment"}
    try:
        state = json.loads(state_path.read_text(encoding="utf-8"))
        if state.get("schema_version") != 1:
            return {"status": "artifact_invalid", "process": process, "reason": "unsupported_schema_version"}
        if not isinstance(state.get("source_sha"), str) or len(state["source_sha"]) != 40:
            return {"status": "artifact_invalid", "process": process, "reason": "missing_source_identity"}
        if not isinstance(state.get("source_zip_sha256"), str) or len(state["source_zip_sha256"]) != 64:
            return {"status": "artifact_invalid", "process": process, "reason": "missing_source_identity"}
        if not isinstance(state.get("analysis_fingerprint"), str) or len(state["analysis_fingerprint"]) != 64:
            return {"status": "artifact_invalid", "process": process, "reason": "missing_analysis_fingerprint"}
        item = state.get("processes", {}).get(process)
        if not isinstance(item, dict):
            return {"status": "artifact_unavailable", "process": process, "reason": "process_not_in_state"}
        expected = (root / "reconstructed" / (process + ".md")).resolve()
        declared = Path(item.get("output", ""))
        if not declared.is_absolute():
            # The producer writes repo-relative paths, while deployment may
            # mount just the BPR artifact directory at an arbitrary location.
            prefix = ("reports", "datascrip", "business_process")
            if declared.parts[:len(prefix)] == prefix:
                declared = root / Path(*declared.parts[len(prefix):])
            else:
                declared = root / declared
        # Accept only the exact expected report; never trust arbitrary paths.
        if declared.resolve() != expected:
            return {"status": "artifact_invalid", "process": process, "reason": "unexpected_output_path"}
        if not isinstance(item.get("fingerprint"), str) or len(item["fingerprint"]) != 64:
            return {"status": "artifact_invalid", "process": process, "reason": "missing_process_fingerprint"}
        data = expected.read_bytes()
        if hashlib.sha256(data).hexdigest() != item.get("output_sha256"):
            return {"status": "artifact_invalid", "process": process, "reason": "checksum_mismatch"}
        if item.get("status") not in ("partial_source_traced", "partial_source_traced_with_gaps"):
            return {"status": "artifact_invalid", "process": process, "reason": "unsupported_reconstruction_status"}
        content = data.decode("utf-8")
        return {"status": "success", "process": process, "evidence_class": "static_source_reconstruction",
                "runtime_verified": False, "coverage_status": item["status"],
                "source_sha": state.get("source_sha"), "source_zip_sha256": state.get("source_zip_sha256"),
                "analysis_fingerprint": state.get("analysis_fingerprint"),
                "process_fingerprint": item["fingerprint"], "schema_version": state["schema_version"],
                "producer": "scripts/workflows/reconstruct_business_process.py",
                "generated_at": None, "freshness": "source_identity_recorded_not_live_verified",
                "artifact_sha256": item["output_sha256"], "total_chars": len(content),
                "truncated": len(content) > max_chars, "content": content[:max_chars]}
    except (OSError, ValueError, UnicodeError, TypeError, KeyError) as exc:
        return {"status": "artifact_invalid", "process": process,
                "reason": type(exc).__name__}
