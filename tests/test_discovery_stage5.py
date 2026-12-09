"""Read-only production acceptance checks for the tracked candidate registry."""
import json

import pytest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "reports/datascrip/business_process/candidate_manifest.json"


def test_candidate_registry_complete_and_fingerprints_consistent():
    if not MANIFEST.is_file():
        pytest.skip("Tracked candidate manifest is validated in focused sparse-checkout acceptance CI.")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    candidates = manifest["candidates"]
    assert manifest["total_candidate_count"] == 785
    assert len(candidates) == 785
    assert len(set(candidates)) == 785
    global_fp = manifest["global_analysis_fingerprint"]
    analysis_fp = manifest["analysis_fingerprint"]
    source_sha = manifest["source_sha"]
    assert len(global_fp) == len(analysis_fp) == 64
    assert len(source_sha) == 40  # source revision is a Git SHA-1, not a SHA-256 digest
    for identity, candidate in candidates.items():
        assert candidate["candidate_id"] == identity
        assert candidate["status"] == "completed"
        assert candidate["global_analysis_fingerprint"] == global_fp
        assert candidate["analysis_fingerprint"] == analysis_fp
