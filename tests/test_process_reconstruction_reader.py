from __future__ import annotations

import hashlib
import json

from nav_ai.process_reconstruction_reader import read_reconstruction


def _fixture(tmp_path, content="# Sales Order\nStatic source only.\n"):
    root = tmp_path / "reports" / "datascrip" / "business_process"
    (root / "reconstructed").mkdir(parents=True)
    output = root / "reconstructed" / "sales_order.md"
    output.write_text(content)
    state = {"schema_version": 1, "source_sha": "a" * 40, "source_zip_sha256": "b" * 64,
             "analysis_fingerprint": "c" * 64,
             "processes": {"sales_order": {
                 "fingerprint": "d" * 64, "output": str(output),
                 "output_sha256": hashlib.sha256(content.encode()).hexdigest(),
                 "status": "partial_source_traced"}}}
    (root / "reconstruction_state.json").write_text(json.dumps(state))
    return root, output


def test_verified_reconstruction(tmp_path):
    root, _ = _fixture(tmp_path)
    result = read_reconstruction("sales_order", str(root))
    assert result["status"] == "success"
    assert result["runtime_verified"] is False
    assert result["source_sha"] == "a" * 40
    assert result["content"].startswith("# Sales Order")


def test_missing_artifact_fails_closed(tmp_path):
    assert read_reconstruction("sales_order", str(tmp_path))["status"] == "artifact_unavailable"


def test_tampered_artifact_fails_closed(tmp_path):
    root, output = _fixture(tmp_path)
    output.write_text("tampered")
    result = read_reconstruction("sales_order", str(root))
    assert result["status"] == "artifact_invalid"
    assert result["reason"] == "checksum_mismatch"


def test_path_swap_fails_closed(tmp_path):
    root, _ = _fixture(tmp_path)
    state_path = root / "reconstruction_state.json"
    state = json.loads(state_path.read_text())
    state["processes"]["sales_order"]["output"] = str(tmp_path / "outside.md")
    state_path.write_text(json.dumps(state))
    assert read_reconstruction("sales_order", str(root))["reason"] == "unexpected_output_path"


def test_unknown_process_rejected(tmp_path):
    assert read_reconstruction("../secret", str(tmp_path))["status"] == "invalid_process"


def test_bounded_content(tmp_path):
    root, _ = _fixture(tmp_path, "# Sales Order\n" + "x" * 3000)
    result = read_reconstruction("sales_order", str(root), max_chars=1000)
    assert result["status"] == "success"
    assert result["truncated"] is True
    assert len(result["content"]) == 1000


def test_repo_relative_output_in_standalone_artifact_mount(tmp_path):
    root, _ = _fixture(tmp_path)
    state_path = root / "reconstruction_state.json"
    state = json.loads(state_path.read_text())
    state["processes"]["sales_order"]["output"] = (
        "reports/datascrip/business_process/reconstructed/sales_order.md"
    )
    state_path.write_text(json.dumps(state))
    assert read_reconstruction("sales_order", str(root))["status"] == "success"


def test_repository_published_sales_order_artifact_is_readable():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1] / "reports" / "datascrip" / "business_process"
    result = read_reconstruction("sales_order", str(root), max_chars=2000)
    assert result["status"] == "success", result
    assert result["content"].startswith("# Sales Order")
    assert result["runtime_verified"] is False
    assert result["total_chars"] > 2000
    assert result["truncated"] is True
    assert result["artifact_sha256"]


def test_missing_source_identity_fails_closed(tmp_path):
    root, _ = _fixture(tmp_path)
    state_path = root / "reconstruction_state.json"
    state = json.loads(state_path.read_text())
    del state["source_zip_sha256"]
    state_path.write_text(json.dumps(state))
    assert read_reconstruction("sales_order", str(root))["reason"] == "missing_source_identity"


def test_unsupported_schema_fails_closed(tmp_path):
    root, _ = _fixture(tmp_path)
    state_path = root / "reconstruction_state.json"
    state = json.loads(state_path.read_text())
    state["schema_version"] = 999
    state_path.write_text(json.dumps(state))
    assert read_reconstruction("sales_order", str(root))["reason"] == "unsupported_schema_version"
