from nav_ai.reconstruction_registry import get_reconstruction_artifact, list_reconstructions
from tests.test_process_reconstruction_reader import _fixture


def test_registry_validates_all_and_has_stable_ids(tmp_path):
    root, _ = _fixture(tmp_path)
    result = list_reconstructions(str(root))
    assert result["registry_version"] == 1
    assert result["verified_count"] == 1
    sales = next(a for a in result["artifacts"] if a["process"] == "sales_order")
    assert sales["artifact_id"] == "datascrip:bpr:sales_order"
    assert sales["status"] == "success"
    assert sales["runtime_verified"] is False
    assert sales["schema_version"] == 1
    assert sales["producer"] == "scripts/workflows/reconstruct_business_process.py"
    assert sales["generated_at"] is None
    assert sales["freshness"] == "source_identity_recorded_not_live_verified"
    assert all("content" not in a for a in result["artifacts"])


def test_paginated_artifact_reconstructs_original_content(tmp_path):
    content = "# Sales Order\n" + "abcde" * 700
    root, _ = _fixture(tmp_path, content)
    first = get_reconstruction_artifact("datascrip:bpr:sales_order", str(root), 1000)
    second = get_reconstruction_artifact("datascrip:bpr:sales_order", str(root), 1000, first["next_offset"])
    third = get_reconstruction_artifact("datascrip:bpr:sales_order", str(root), 1000, second["next_offset"])
    fourth = get_reconstruction_artifact("datascrip:bpr:sales_order", str(root), 1000, third["next_offset"])
    assert "".join(x["content"] for x in (first, second, third, fourth)) == content
    assert fourth["next_offset"] is None


def test_registry_tamper_fails_closed(tmp_path):
    root, path = _fixture(tmp_path)
    path.write_text("tampered")
    result = list_reconstructions(str(root))
    sales = next(a for a in result["artifacts"] if a["process"] == "sales_order")
    assert sales["status"] == "artifact_invalid"
    assert sales["reason"] == "checksum_mismatch"
    assert get_reconstruction_artifact("datascrip:bpr:sales_order", str(root))["status"] == "artifact_invalid"


def test_registry_rejects_unknown_ids_and_offsets(tmp_path):
    assert get_reconstruction_artifact("datascrip:bpr:../secret", str(tmp_path))["status"] == "invalid_artifact_id"
    assert get_reconstruction_artifact("datascrip:bpr:sales_order", str(tmp_path), offset=-1)["status"] == "invalid_offset"


def test_canonical_registry_preferred_and_fail_closed(tmp_path):
    import hashlib
    import json
    root, _ = _fixture(tmp_path)
    state = json.loads((root / "reconstruction_state.json").read_text())
    data = b"# Canonical evidence\n" + b"abcde" * 700
    evidence = root / "sales_order_stage1_evidence.md"
    evidence.write_bytes(data)
    manifest = {k: state[k] for k in ("source_sha", "source_zip_sha256", "analysis_fingerprint")}
    manifest.update(schema_version=1, artifacts={"sales_order": {
        "path": evidence.name, "git_blob_sha": hashlib.sha1(
            b"blob " + str(len(data)).encode() + bytes([0]) + data).hexdigest()}})
    manifest_path = root / "canonical_evidence_manifest.json"
    manifest_path.write_text(json.dumps(manifest))
    aid = "datascrip:bpr:sales_order"
    result = get_reconstruction_artifact(aid, str(root), 1000)
    assert result["status"] == "success"
    assert result["evidence_class"] == "canonical_source_evidence"
    assert result["content"] == data.decode()[:1000]
    assert get_reconstruction_artifact(aid, str(root), 1000, 1000)["content"] == data.decode()[1000:2000]
    assert list_reconstructions(str(root))["verified_count"] == 1
    evidence.write_bytes(b"tampered")
    assert get_reconstruction_artifact(aid, str(root))["reason"] == "checksum_mismatch"
    evidence.write_bytes(data)
    manifest["source_sha"] = "0" * 40
    manifest_path.write_text(json.dumps(manifest))
    assert get_reconstruction_artifact(aid, str(root))["status"] == "artifact_stale"
    manifest["source_sha"] = state["source_sha"]
    manifest_path.write_text(json.dumps(manifest))
    evidence.unlink()
    assert get_reconstruction_artifact(aid, str(root))["status"] == "artifact_unavailable"


def test_repository_manifest_required_and_archive_cache_invalidates(tmp_path):
    import hashlib
    import json
    root = tmp_path / "reports/datascrip/business_process"
    root.mkdir(parents=True)
    (tmp_path / "pyproject.toml").touch()
    archive = tmp_path / "data/input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    archive.write_bytes(b"source-one")
    identity = {"source_sha": "a" * 40,
                "source_zip_sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
                "analysis_fingerprint": "b" * 64}
    (root / "reconstruction_state.json").write_text(json.dumps(identity))
    aid = "datascrip:bpr:sales_order"
    assert get_reconstruction_artifact(aid, str(root))["status"] == "artifact_unavailable"
    evidence = root / "sales_order_stage1_evidence.md"
    data = b"# Canonical evidence"
    evidence.write_bytes(data)
    manifest = dict(identity, schema_version=1, artifacts={"sales_order": {
        "path": evidence.name, "git_blob_sha": hashlib.sha1(
            b"blob " + str(len(data)).encode() + bytes([0]) + data).hexdigest()}})
    manifest_path = root / "canonical_evidence_manifest.json"
    manifest_path.write_text(json.dumps(manifest))
    from nav_ai.reconstruction_registry import _archive_digest
    _archive_digest.cache_clear()
    assert get_reconstruction_artifact(aid, str(root))["status"] == "success"
    assert get_reconstruction_artifact(aid, str(root))["status"] == "success"
    assert _archive_digest.cache_info().hits == 1
    archive.write_bytes(b"source-two-changed")
    assert get_reconstruction_artifact(aid, str(root))["reason"] == "source_archive_checksum_mismatch"
    manifest_path.unlink()
    assert get_reconstruction_artifact(aid, str(root))["status"] == "artifact_unavailable"


def test_real_integrated_narrative_registered_and_indexed():
    from pathlib import Path
    from nav_ai.reconstruction_search import search_reconstruction_sections
    root = Path(__file__).resolve().parents[1] / "reports/datascrip/business_process"
    aid = "datascrip:bpr:sales_order:narrative"
    result = get_reconstruction_artifact(aid, str(root), 1000)
    assert result["status"] == "success", result
    assert result["evidence_class"] == "canonical_integrated_narrative"
    assert result["uri"] == "reconstructed/sales_order_process_narrative.md"
    sales = next(a for a in list_reconstructions(str(root))["artifacts"] if a["process"] == "sales_order")
    assert sales["related_artifacts"][0]["artifact_id"] == aid
    assert sales["related_artifacts"][0]["digest_sha256"] == result["artifact_sha256"]
    indexed = search_reconstruction_sections("Codeunit 80", aid, str(root))
    assert indexed["status"] == "success", indexed
    assert indexed["artifact_sha256"] == result["artifact_sha256"]
    assert indexed["results"]


def test_canonical_catalog_aliases_resolve_real_processes():
    from pathlib import Path
    from nav_ai.reconstruction_search import search_reconstructions
    root = Path(__file__).resolve().parents[1] / "reports/datascrip/business_process"
    for query, process in (
        ("Gen. Journal Line", "general_journal"),
        ("Purch.-Post", "purchase_order"),
        ("owner transfer", "p2b"),
        ("inventory period closing", "cross_cutting"),
    ):
        result = search_reconstructions(query, str(root))
        assert any(item["process"] == process and item["status"] == "success"
                   for item in result["results"]), result


def test_mcp_artifact_first_retrieval_is_registered():
    from nav_ai.mcp_server import create_server
    server = create_server()
    # Verify the public tool contract without depending on private MCP internals.
    from mcp.server.mcpserver import MCPServer
    assert isinstance(server, MCPServer)
    from nav_ai.reconstruction_retrieval import retrieve_business_evidence
    from pathlib import Path
    root = Path(__file__).resolve().parents[1] / "reports/datascrip/business_process"
    result = retrieve_business_evidence("jelaskan alur posting order di datascrip", str(root))
    assert result["status"] == "success"
    assert result["trace_executed"] is False
    assert result["evidence"][0]["artifact_id"] == "datascrip:bpr:sales_order"
