from nav_ai.reconstruction_search import search_reconstructions
from tests.test_process_reconstruction_reader import _fixture


def test_section_classification_keeps_witnesses_and_unknowns_visible():
    from nav_ai.reconstruction_index import indexed_sections
    from nav_ai.reconstruction_index import classify_report_section as classify
    assert not classify("# Posting", "# Posting\nStatic export metadata.")["counts_as_process_phase"]
    assert not classify("## Warehouse", "## Warehouse\n\n")["counts_as_process_phase"]
    assert not classify("## Interpretation and non-claims", "## Interpretation and non-claims\nNo runtime posting proof.")["counts_as_process_phase"]
    assert not classify("## Historical checkpoint", "## Historical checkpoint\nPrior posting status.")["counts_as_process_phase"]
    evidence = classify("## Acceptance evidence", "## Acceptance evidence\ncodeunit/Codeunit80.txt:101-105 validates dates.")
    assert evidence["section_kind"] == "source_evidence"
    assert evidence["counts_as_process_phase"] is True
    assert classify("## Unknown posting path", "## Unknown posting path\nPosting has missing source evidence.")["counts_as_process_phase"] is True


def test_real_report_context_has_original_line_citations():
    from pathlib import Path
    from nav_ai.reconstruction_index import indexed_sections
    root = Path("reports/datascrip/business_process")
    result = indexed_sections("datascrip:bpr:sales_order", str(root))
    lines = (root / "sales_order_stage1_evidence.md").read_text().splitlines()
    contexts = [s for s in result["sections"] if not s["counts_as_process_phase"]]
    assert contexts
    for section in contexts:
        assert lines[section["line_start"] - 1] == section["heading"]
    assert any(s["counts_as_process_phase"] and "Page 42: shipping action" in s["heading"] for s in result["sections"])


def test_current_canonical_evidence_does_not_serve_superseded_gaps():
    """Read through the production registry so stale digest or old prose fails."""
    from nav_ai.reconstruction_registry import get_reconstruction_artifact
    root = "reports/datascrip/business_process"
    sales = get_reconstruction_artifact("datascrip:bpr:sales_order", root, 100000)
    assert sales["status"] == "success"
    assert "handling are **unverified**" not in sales["content"]
    assert "Accordingly Stage1.4 remains open" not in sales["content"]
    assert "Stage 1 remains open until" not in sales["content"]
    assert "codeunit/Codeunit22.txt:1982" in sales["content"]
    assert "page/Page42.txt:331" in sales["content"]
    narrative = get_reconstruction_artifact("datascrip:bpr:sales_order:narrative", root, 100000)
    assert narrative["status"] == "success"
    assert "were individually reproduced and classified" in narrative["content"]
    assert "does not prove semantic consistency" in narrative["content"]
    feedback = get_reconstruction_artifact("datascrip:bpr:cross_cutting", root, 100000)
    assert feedback["status"] == "success"
    assert "object exists, full path unresolved" not in feedback["content"]
    assert "repeated-operation/runtime behavior remains unresolved" in feedback["content"]
    assert all(r["runtime_verified"] is False for r in (sales, narrative, feedback))


def test_indonesian_posting_order_resolves_verified_sales_order(tmp_path):
    root, _ = _fixture(tmp_path)
    result = search_reconstructions("jelaskan alur posting order di datascrip", str(root))
    assert result["status"] == "success"
    assert result["results"][0]["artifact_id"] == "datascrip:bpr:sales_order"
    assert result["results"][0]["status"] == "success"
    assert result["trace_required"] is False


def test_warehouse_and_sales_are_distinct_candidates(tmp_path):
    root, _ = _fixture(tmp_path)
    result = search_reconstructions("posting order lewat gudang WMS", str(root))
    assert {r["process"] for r in result["results"]} == {"sales_order", "warehouse"}
    assert result["ambiguous"] is True


def test_unknown_question_does_not_invent_process(tmp_path):
    result = search_reconstructions("jelaskan fitur rahasia", str(tmp_path))
    assert result["results"] == []
    assert result["trace_required"] is True


def test_unavailable_artifact_not_misrepresented_as_verified(tmp_path):
    result = search_reconstructions("posting order", str(tmp_path))
    assert result["results"][0]["status"] == "artifact_unavailable"
    assert result["trace_required"] is True


def test_bad_inputs(tmp_path):
    assert search_reconstructions("", str(tmp_path))["status"] == "invalid_query"
    assert search_reconstructions("posting order", str(tmp_path), limit=0)["status"] == "invalid_limit"


def test_section_search_returns_ranked_heading_and_line_evidence(tmp_path):
    from nav_ai.reconstruction_search import search_reconstruction_sections
    root, _ = _fixture(tmp_path, "# Sales Order\nintro\n## Posting\nPosting validates dept code.\n## Warehouse\nWarehouse shipping.\n")
    result = search_reconstruction_sections("posting dept", results_dir=str(root))
    assert result["status"] == "success"
    assert result["results"][0]["heading"] == "## Posting"
    assert result["results"][0]["line_start"] == 3
    assert result["runtime_verified"] is False


def test_section_search_rejects_tampering(tmp_path):
    from nav_ai.reconstruction_search import search_reconstruction_sections
    root, output = _fixture(tmp_path, "# Sales Order\n## Posting\nvalid\n")
    output.write_text("# Sales Order\n## Posting\ntampered\n")
    assert search_reconstruction_sections("posting", results_dir=str(root))["status"] == "artifact_invalid"


def test_sales_post_alias_is_normalized(tmp_path):
    root, _ = _fixture(tmp_path)
    result = search_reconstructions("Sales-Post", str(root))
    assert result["results"][0]["process"] == "sales_order"


def test_digest_bound_index_cache_reuses_and_invalidates(tmp_path):
    import hashlib
    import json
    from nav_ai.reconstruction_search import search_reconstruction_sections
    root, output = _fixture(tmp_path, "# Sales Order\n## Posting\nfirst version\n")
    first = search_reconstruction_sections("posting", results_dir=str(root))
    second = search_reconstruction_sections("posting", results_dir=str(root))
    assert first["status"] == "success" and first["cache_hit"] is False
    assert second["cache_hit"] is True
    changed = "# Sales Order\n## Posting\nsecond version\n"
    output.write_text(changed)
    state_path = root / "reconstruction_state.json"
    state = json.loads(state_path.read_text())
    state["processes"]["sales_order"]["output_sha256"] = hashlib.sha256(changed.encode()).hexdigest()
    state_path.write_text(json.dumps(state))
    third = search_reconstruction_sections("posting", results_dir=str(root))
    assert third["cache_hit"] is False
    assert "second version" in third["results"][0]["excerpt"]


def test_section_search_indexes_explicit_nav_object_references(tmp_path):
    from nav_ai.reconstruction_search import search_reconstruction_sections
    root, _ = _fixture(tmp_path, "# Sales Order\n## Posting\nCodeunit 80 calls Codeunit 5763. Table 36 is modified.\n")
    result = search_reconstruction_sections("posting", results_dir=str(root))
    assert result["status"] == "success"
    assert result["results"][0]["object_references"] == ["Codeunit 5763", "Codeunit 80", "Table 36"]


def test_procedure_references_are_extracted_from_explicit_declarations(tmp_path):
    from nav_ai.reconstruction_search import search_reconstruction_sections
    root, _ = _fixture(tmp_path, "# Sales Order\n## Posting\nPROCEDURE CheckDeptMAS()\nCodeunit 80 executes.\n")
    result = search_reconstruction_sections("CheckDeptMAS Codeunit 80", results_dir=str(root))
    assert result["status"] == "success"
    assert result["results"][0]["procedure_references"] == ["CheckDeptMAS"]
    assert result["results"][0]["object_references"] == ["Codeunit 80"]


def test_match_centered_excerpt_preserves_report_line_citation(tmp_path):
    from nav_ai.reconstruction_search import search_reconstruction_sections
    root, _ = _fixture(tmp_path, "# Sales Order\n## Posting\n" + "unrelated detail\n" * 90 + "Codeunit 80 posts shipment.\n")
    result = search_reconstruction_sections("Codeunit 80", results_dir=str(root), max_chars=1000)
    section = result["results"][0]
    assert "Codeunit 80" in section["excerpt"]
    assert section["excerpt_line_start"] > section["line_start"]
    assert section["citation_type"] == "reconstruction_report_line_not_source_line"


def test_related_warehouse_posting_paths_are_not_silently_merged(tmp_path):
    root, _ = _fixture(tmp_path)
    result = search_reconstructions("posting order lewat WMS", str(root))
    assert result["related_paths"] == ["sales_order", "warehouse"]
    assert result["ambiguous"] is True


def test_report_source_object_pointer_is_not_source_line_proof(tmp_path):
    from nav_ai.reconstruction_search import search_reconstruction_sections
    root, _ = _fixture(tmp_path, "# Sales Order\n## Candidate evidence\n### Codeunit 80\nCandidate: candidates/Codeunit_80.md\nSource object: codeunit/Codeunit80.txt\nTrace excerpts (not yet source-line verified):\n")
    result = search_reconstruction_sections("Codeunit 80", results_dir=str(root))
    section = next(item for item in result["results"] if item["heading"] == "### Codeunit 80")
    assert section["source_object_paths"] == ["codeunit/Codeunit80.txt"]
    assert section["candidate_paths"] == ["candidates/Codeunit_80.md"]
    assert section["source_line_verified"] is False


def test_checked_in_sales_order_artifact_end_to_end():
    """Real persisted artifact, not synthetic fixture: discovery -> verified excerpts."""
    from pathlib import Path
    from nav_ai.reconstruction_search import search_reconstruction_sections
    from nav_ai.reconstruction_registry import get_reconstruction_artifact

    repo = Path(__file__).resolve().parents[1]
    root = repo / "reports/datascrip/business_process"
    query = "jelaskan alur posting order di datascrip"
    discovery = search_reconstructions(query, str(root))
    assert discovery["status"] == "success"
    assert discovery["trace_required"] is False
    assert discovery["results"][0]["artifact_id"] == "datascrip:bpr:sales_order"
    assert discovery["results"][0]["status"] == "success"

    artifact = get_reconstruction_artifact("datascrip:bpr:sales_order", str(root), 1000)
    assert artifact["status"] == "success"
    assert artifact["runtime_verified"] is False
    assert artifact["artifact_sha256"]

    evidence = search_reconstruction_sections("Codeunit 80", results_dir=str(root), limit=20)
    assert evidence["status"] == "success"
    assert evidence["artifact_sha256"] == artifact["artifact_sha256"]
    assert evidence["results"]
    assert any("Codeunit 80" in row["heading"] or "Codeunit 80" in row["excerpt"]
               for row in evidence["results"])
    assert all(row["source_line_verified"] is False for row in evidence["results"])
    assert all(row["citation_type"] == "reconstruction_report_line_not_source_line"
               for row in evidence["results"])


def test_feedback_routes_to_existing_cross_cutting_artifact_and_preserves_wms_ambiguity():
    from pathlib import Path
    repo = Path(__file__).resolve().parents[1]
    root = repo / "reports/datascrip/business_process"

    result = search_reconstructions("Feedback Sales Delivery batch", str(root))
    assert result["status"] == "success"
    assert result["results"][0]["process"] == "cross_cutting"
    assert result["results"][0]["artifact_id"] == "datascrip:bpr:cross_cutting"
    assert result["results"][0]["status"] == "success"
    assert result["trace_required"] is False
    assert len([x for x in result["results"] if x["process"] == "cross_cutting"]) == 1

    ambiguous = search_reconstructions("Feedback Sales Delivery WMS", str(root))
    assert {x["process"] for x in ambiguous["results"]} == {"cross_cutting", "warehouse"}
    assert ambiguous["ambiguous"] is True
    assert ambiguous["trace_required"] is False


def test_feedback_graph_citation_is_report_line_evidence_not_source_line_proof():
    from pathlib import Path
    from nav_ai.reconstruction_search import search_reconstruction_sections

    repo = Path(__file__).resolve().parents[1]
    root = repo / "reports/datascrip/business_process"
    result = search_reconstruction_sections(
        "Feedback Cancel FBCancel Codeunit 50000",
        artifact_id="datascrip:bpr:cross_cutting",
        results_dir=str(root),
        limit=20,
        max_chars=10000,
    )
    assert result["status"] == "success"
    assert result["artifact_id"] == "datascrip:bpr:cross_cutting"
    assert result["results"]
    rows = [row for row in result["results"] if "FBCancel" in row["excerpt"]]
    assert rows
    assert any("codeunit/Codeunit50000.txt" in row["excerpt"] for row in rows)
    assert all(row["source_line_verified"] is False for row in result["results"])
    assert all(row["citation_type"] == "reconstruction_report_line_not_source_line"
               for row in result["results"])


def test_purchase_canonical_status_does_not_reopen_closed_static_gaps():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1] / "reports/datascrip/business_process"
    purchase = (root / "purchase_order_stage2_evidence.md").read_text()
    for obsolete in ("**Open Stage2.", "(active)", "It remains an explicit trace gap", "requires additional targeted tracing"):
        assert obsolete not in purchase
    assert "WITH-scoped INSERT" in purchase
    assert "Runtime ledger balances remain unverified" in purchase
