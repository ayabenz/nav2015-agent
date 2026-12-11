"""Focused provenance identity and coverage regressions."""
from pathlib import Path

from nav_ai.evidence_provenance import evidence_provenance

ROOT = str(Path(__file__).resolve().parents[1] / "reports/datascrip/business_process")


def test_identity_is_independent_and_stable():
    first = evidence_provenance("datascrip:bpr:sales_order", ROOT)
    second = evidence_provenance("datascrip:bpr:sales_order", ROOT)
    assert first["status"] == "success", first
    assert first["retrieval_index_fingerprint"] == second["retrieval_index_fingerprint"]
    assert first["semantic_candidate_fingerprint"] == second["semantic_candidate_fingerprint"]
    assert first["artifact_sha256"] == second["artifact_sha256"]
    assert first["source_sha"]
    assert first["source_zip_sha256"]
    assert first["retrieval_index_fingerprint"] != first["semantic_candidate_fingerprint"]
    assert first["coverage"]["report_sections"] > 0
    assert first["coverage"]["verified_source_lines"] == 0
    assert first["source_lines_verified"] is False


def test_missing_artifact_has_no_fabricated_coverage(tmp_path):
    result = evidence_provenance("datascrip:bpr:sales_order", str(tmp_path))
    assert result["status"] != "success"
    assert result["source_lines_verified"] is False
    assert "retrieval_index_fingerprint" not in result


def test_unknown_artifact_rejected():
    result = evidence_provenance("datascrip:bpr:nonexistent", ROOT)
    assert result["status"] == "invalid_artifact_id"


def test_source_citation_line_span_checks_are_bounded():
    from nav_ai.evidence_provenance import verify_source_citations
    result = verify_source_citations("datascrip:bpr:sales_order", ROOT, max_citations=5)
    assert result["status"] in ("success", "partial"), result
    assert 0 < result["checked"] <= 5
    assert result["source_statement_verified"] is False
    assert result["runtime_verified"] is False
    assert all(item["status"] in ("line_span_exists", "line_span_missing", "invalid_reference")
               for item in result["citations"])


def test_source_citation_invalid_budget():
    from nav_ai.evidence_provenance import verify_source_citations
    assert verify_source_citations("datascrip:bpr:sales_order", ROOT, max_citations=0)["status"] == "invalid_limit"


def test_missing_source_citations_fail_closed(monkeypatch):
    from nav_ai import evidence_provenance as module
    monkeypatch.setattr(module, "_SOURCE_CITATION", __import__("re").compile(r"NO_MATCH_EXPECTED_123"))
    monkeypatch.setattr(module, "_SHORTHAND_SOURCE_CITATION", __import__("re").compile(r"NO_MATCH_EXPECTED_123"))
    result = module.verify_source_citations("datascrip:bpr:sales_order", ROOT)
    assert result["status"] == "unresolved"
    assert result["reason"] == "no_source_citations"
    assert result["source_statement_verified"] is False


def test_conservative_coverage_does_not_invent_reachability():
    from nav_ai.evidence_provenance import evidence_coverage
    result = evidence_coverage("datascrip:bpr:sales_order", ROOT)
    assert result["status"] == "success", result
    assert result["observed_entry_point_references"] > 0
    assert result["reachable_procedures"] is None
    assert result["entry_point_coverage_ratio"] is None
    assert result["coverage_class"] == "report_reference_counts_and_registry_presence_only"
    assert isinstance(result["missing_artifacts"], list)
    assert result["missing_artifact_count"] == len(result["missing_artifacts"])


def test_citation_uses_full_verified_artifact_not_preview(monkeypatch):
    from nav_ai import evidence_provenance as module
    original = module.get_reconstruction_artifact
    def truncated(*args, **kwargs):
        result = original(*args, **kwargs)
        if result["status"] == "success":
            result["content"] = ""
        return result
    monkeypatch.setattr(module, "get_reconstruction_artifact", truncated)
    result = module.verify_source_citations("datascrip:bpr:sales_order", ROOT, max_citations=3)
    assert result["status"] in ("success", "partial"), result
    assert result["checked"] == 3


def test_cold_warm_index_equivalence_and_selective_invalidation(tmp_path):
    from nav_ai.reconstruction_index import _CACHE, indexed_sections
    from tests.test_process_reconstruction_reader import _fixture
    root, report = _fixture(tmp_path, "# Sales Order\\n## Posting order\\nCodeunit 80\\n")
    artifact_id = "datascrip:bpr:sales_order"
    _CACHE.clear()
    cold = indexed_sections(artifact_id, str(root))
    warm = indexed_sections(artifact_id, str(root))
    assert cold["status"] == warm["status"] == "success"
    assert cold["cache_hit"] is False
    assert warm["cache_hit"] is True
    assert cold["sections"] == warm["sections"]
    assert cold["artifact_sha256"] == warm["artifact_sha256"]
    # A retrieval-unrelated file does not alter canonical report identity.
    (root / "unrelated_retrieval_note.txt").write_text("index-only change")
    unchanged = indexed_sections(artifact_id, str(root))
    assert unchanged["status"] == "success"
    assert unchanged["cache_hit"] is True
    assert unchanged["artifact_sha256"] == cold["artifact_sha256"]
    # Tampering must fail closed, even with a populated warm cache.
    report.write_text("tampered")
    rejected = indexed_sections(artifact_id, str(root))
    assert rejected["status"] != "success"


def test_citation_excerpts_are_real_and_not_semantic_proof():
    from nav_ai.evidence_provenance import verify_source_citations
    result = verify_source_citations("datascrip:bpr:sales_order", ROOT, max_citations=5)
    assert result["status"] in ("success", "partial"), result
    for item in result["citations"]:
        if item["status"] == "line_span_exists":
            assert isinstance(item["source_excerpt"], str)
            assert len(item["source_excerpt"]) <= 2000
            assert item["source_statement_verified"] is False
            assert isinstance(item["operation_tokens"], list)


def test_archive_digest_mismatch_fails_closed(monkeypatch):
    from nav_ai import evidence_provenance as module
    from nav_ai import reconstruction_registry
    verified = module.evidence_provenance("datascrip:bpr:sales_order", ROOT)
    artifact = module.get_reconstruction_artifact("datascrip:bpr:sales_order", ROOT)
    assert verified["status"] == artifact["status"] == "success"
    monkeypatch.setattr(module, "evidence_provenance", lambda *args: verified)
    monkeypatch.setattr(module, "get_reconstruction_artifact", lambda *args: artifact)
    monkeypatch.setattr(reconstruction_registry, "_archive_digest", lambda *args: "0" * 64)
    result = module.verify_source_citations("datascrip:bpr:sales_order", ROOT)
    assert result["status"] == "artifact_stale"
    assert result["reason"] == "source_archive_checksum_mismatch"
    assert result["source_statement_verified"] is False


def test_source_excerpt_operations_are_not_runtime_proof():
    from nav_ai.evidence_provenance import verify_source_citations
    result = verify_source_citations("datascrip:bpr:sales_order", ROOT, max_citations=40)
    assert result["status"] in ("success", "partial"), result
    assert result["source_statement_verified"] is False
    for citation in result["citations"]:
        if citation["status"] == "line_span_exists":
            assert isinstance(citation["source_excerpt"], str)
            assert isinstance(citation["operation_tokens"], list)
            assert citation["source_statement_verified"] is False


def test_source_claim_rejects_unreferenced_and_invalid_operations():
    from nav_ai.evidence_provenance import verify_source_claim
    assert verify_source_claim("datascrip:bpr:sales_order",
                               "codeunit/Codeunit80.txt", 1, 2, "EXECUTE", ROOT)["status"] == "invalid_claim"
    result = verify_source_claim("datascrip:bpr:sales_order",
                                 "codeunit/Codeunit999999.txt", 1, 2, "INSERT", ROOT)
    assert result["status"] == "unresolved"
    assert result["claim_verified"] is False


def test_source_claim_is_static_only():
    from nav_ai.evidence_provenance import verify_source_claim, verify_source_citations
    citations = verify_source_citations("datascrip:bpr:sales_order", ROOT, max_citations=200)
    assert citations["status"] in ("success", "partial"), citations
    if citations["truncated"]:
        return  # API explicitly fails closed on incomplete citation coverage.
    first = next(c for c in citations["citations"] if c["status"] == "line_span_exists")
    result = verify_source_claim("datascrip:bpr:sales_order", first["path"],
                                 first["start"], first["end"], "COMMIT", ROOT)
    assert result["status"] in ("success", "unresolved"), result
    if result["status"] == "success":
        assert result["claim_verified"] is True
        assert result["verification_scope"] == "cited_source_operation_token_only"
        assert result["table_write_verified"] is False
        assert result["reachable_path_verified"] is False
        assert result["runtime_verified"] is False


def test_source_claim_does_not_borrow_operation_from_other_cited_line(monkeypatch):
    from nav_ai import evidence_provenance as module
    original = module.verify_source_citations
    def citations(*args, **kwargs):
        return {"status": "success", "truncated": False,
                "citations": [{"path": "codeunit/Codeunit80.txt", "start": 5, "end": 7,
                               "status": "line_span_exists",
                               "source_excerpt": "BEGIN\n  Entry.INSERT;\nEND;",
                               "source_excerpt_truncated": False,
                               "operation_tokens": ["INSERT"]}]}
    monkeypatch.setattr(module, "verify_source_citations", citations)
    denied = module.verify_source_claim("datascrip:bpr:sales_order",
                                         "codeunit/Codeunit80.txt", 5, 5, "INSERT", ROOT)
    assert denied["status"] == "unresolved"
    assert denied["claim_verified"] is False
    accepted = module.verify_source_claim("datascrip:bpr:sales_order",
                                           "codeunit/Codeunit80.txt", 6, 6, "INSERT", ROOT)
    assert accepted["status"] == "success"
    assert accepted["source_excerpt"].strip() == "Entry.INSERT;"
    assert accepted["runtime_verified"] is False


def test_read_only_graph_reachability_is_bounded_and_source_unverified(tmp_path):
    import sqlite3
    from nav_ai.evidence_provenance import graph_reachability_coverage
    db_path = tmp_path / "depgraph.db"
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE objects(node TEXT)")
        db.execute("CREATE TABLE procedures(node TEXT)")
        db.execute("CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT)")
        db.executemany("INSERT INTO objects VALUES(?)", [("Codeunit 80",), ("Codeunit 81",)])
        db.executemany("INSERT INTO procedures VALUES(?)", [
            ("Codeunit 80.Run",), ("Codeunit 81.Post",)])
        db.executemany("INSERT INTO edges VALUES(?,?,?)", [
            ("Codeunit 80", "Codeunit 80.Run", "CALL"),
            ("Codeunit 80.Run", "Codeunit 81.Post", "CALL"),
            ("Codeunit 81.Post", "Codeunit 80.Run", "CALL"),
            ("Codeunit 80", "Codeunit 81", "REF")])
    result = graph_reachability_coverage(["Codeunit 80"], str(db_path))
    assert result["status"] == "success", result
    assert result["reachable_nodes"] == 3
    assert result["reachable_procedures"] == 2
    assert result["graph_source_verified"] is False
    assert result["runtime_verified"] is False
    assert graph_reachability_coverage(["Codeunit 999"], str(db_path))["status"] == "unresolved"
    assert graph_reachability_coverage(["Codeunit 80"], str(db_path), max_nodes=1)["status"] == "partial"
    assert graph_reachability_coverage(["Codeunit 80"], str(tmp_path / "missing.db"))["status"] == "graph_unavailable"


def test_graph_manifest_binds_snapshot_to_explicit_source_digest(tmp_path):
    import hashlib
    import json
    import sqlite3
    from nav_ai.evidence_provenance import graph_reachability_coverage
    db_path = tmp_path / "graph.db"
    with sqlite3.connect(db_path) as db:
        db.execute("CREATE TABLE objects(node TEXT)")
        db.execute("CREATE TABLE procedures(node TEXT)")
        db.execute("CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT)")
        db.execute("INSERT INTO objects VALUES('Codeunit 80')")
    source = tmp_path / "source.zip"
    source.write_bytes(b"source fixture")
    source_digest = hashlib.sha256(source.read_bytes()).hexdigest()
    manifest_path = tmp_path / "graph_manifest.json"
    manifest = {"schema_version": 1, "source_zip_sha256": source_digest,
                "graph_sha256": hashlib.sha256(db_path.read_bytes()).hexdigest()}
    manifest_path.write_text(json.dumps(manifest))
    verified = graph_reachability_coverage(["Codeunit 80"], str(db_path),
                                            source_zip_sha256=source_digest,
                                            graph_manifest_path=str(manifest_path),
                                            source_zip_path=str(source))
    assert verified["status"] == "success", verified
    assert verified["graph_source_verified"] is True
    assert verified["coverage_class"] == "source_digest_bound_dependency_graph"
    assert graph_reachability_coverage(["Codeunit 80"], str(db_path),
                                       source_zip_sha256="b" * 64,
                                       graph_manifest_path=str(manifest_path),
                                            source_zip_path=str(source))["status"] == "graph_stale"
    with sqlite3.connect(db_path) as db:
        db.execute("INSERT INTO objects VALUES('Codeunit 81')")
    assert graph_reachability_coverage(["Codeunit 80"], str(db_path),
                                       source_zip_sha256=source_digest,
                                       graph_manifest_path=str(manifest_path),
                                            source_zip_path=str(source))["status"] == "graph_stale"
    assert graph_reachability_coverage(["Codeunit 80"], str(db_path),
                                       source_zip_sha256=source_digest)["status"] == "invalid_identity"


def test_depgraph_producer_manifest_roundtrip_and_tamper(tmp_path):
    import sqlite3
    import zipfile
    from nav_ai.analysis.depgraph import write_graph_manifest
    from nav_ai.evidence_provenance import graph_reachability_coverage
    graph = tmp_path / "depgraph.db"
    source = tmp_path / "datascrip.zip"
    with zipfile.ZipFile(source, "w") as z:
        z.writestr("codeunit/Codeunit80.txt", "OBJECT Codeunit 80 Test")
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE objects(node TEXT)")
        db.execute("CREATE TABLE procedures(node TEXT)")
        db.execute("CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT)")
        db.execute("INSERT INTO objects VALUES('Codeunit 80')")
    manifest = write_graph_manifest(graph, source)
    result = graph_reachability_coverage(
        ["Codeunit 80"], str(graph),
        source_zip_sha256=manifest["source_zip_sha256"],
        graph_manifest_path=str(tmp_path / "depgraph_manifest.json"),
        source_zip_path=str(source))
    assert result["status"] == "success", result
    assert result["graph_source_verified"] is True
    with sqlite3.connect(graph) as db:
        db.execute("INSERT INTO objects VALUES('Codeunit 81')")
    assert graph_reachability_coverage(
        ["Codeunit 80"], str(graph),
        source_zip_sha256=manifest["source_zip_sha256"],
        graph_manifest_path=str(tmp_path / "depgraph_manifest.json"),
        source_zip_path=str(source))["status"] == "graph_stale"


def test_graph_identity_fails_when_actual_source_changes(tmp_path):
    import sqlite3
    import zipfile
    from nav_ai.analysis.depgraph import write_graph_manifest
    from nav_ai.evidence_provenance import graph_reachability_coverage
    graph = tmp_path / "graph.db"
    source = tmp_path / "source.zip"
    with zipfile.ZipFile(source, "w") as z:
        z.writestr("codeunit/Codeunit80.txt", "original")
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE objects(node TEXT)")
        db.execute("CREATE TABLE procedures(node TEXT)")
        db.execute("CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT)")
        db.execute("INSERT INTO objects VALUES('Codeunit 80')")
    manifest = write_graph_manifest(graph, source)
    manifest_path = tmp_path / "depgraph_manifest.json"
    original = graph_reachability_coverage(
        ["Codeunit 80"], str(graph), source_zip_sha256=manifest["source_zip_sha256"],
        graph_manifest_path=str(manifest_path), source_zip_path=str(source))
    assert original["status"] == "success" and original["graph_source_verified"]
    with zipfile.ZipFile(source, "w") as z:
        z.writestr("codeunit/Codeunit80.txt", "modified")
    stale = graph_reachability_coverage(
        ["Codeunit 80"], str(graph), source_zip_sha256=manifest["source_zip_sha256"],
        graph_manifest_path=str(manifest_path), source_zip_path=str(source))
    assert stale["status"] == "graph_stale"
    assert stale["graph_source_verified"] is False
    assert graph_reachability_coverage(
        ["Codeunit 80"], str(graph), source_zip_sha256=manifest["source_zip_sha256"],
        graph_manifest_path=str(manifest_path))["status"] == "invalid_identity"


def test_graph_producer_rejects_invalid_zip(tmp_path):
    import sqlite3
    import pytest
    from nav_ai.analysis.depgraph import write_graph_manifest
    graph = tmp_path / "graph.db"
    source = tmp_path / "source.zip"
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE objects(node TEXT)")
    source.write_bytes(b"not a zip archive")
    with pytest.raises(ValueError, match="source ZIP"):
        write_graph_manifest(graph, source)
    assert not (tmp_path / "depgraph_manifest.json").exists()


def test_graph_duplicate_call_edges_do_not_inflate_truncation(tmp_path):
    import sqlite3
    from nav_ai.evidence_provenance import graph_reachability_coverage
    graph = tmp_path / "graph.db"
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE objects(node TEXT)")
        db.execute("CREATE TABLE procedures(node TEXT)")
        db.execute("CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT)")
        db.executemany("INSERT INTO objects VALUES(?)", [("Codeunit 80",), ("Codeunit 81",)])
        db.executemany("INSERT INTO edges VALUES(?,?,?)", [
            ("Codeunit 80", "Codeunit 81", "CALL"),
            ("Codeunit 80", "Codeunit 81", "CALL"),
            ("Codeunit 81", "Codeunit 80", "CALL"),
            ("Codeunit 80", "Missing.Dynamic", "CALL")])
    result = graph_reachability_coverage(["Codeunit 80"], str(graph), max_nodes=2)
    assert result["status"] == "success", result
    assert result["truncated"] is False
    assert result["reachable_nodes"] == 2
    assert result["entry_point_coverage_ratio"] == 1.0
    assert result["unresolved_graph_target_count"] == 1
    assert result["unresolved_dynamic_calls"] is None


def test_truncated_citation_check_never_reports_full_success():
    from nav_ai.evidence_provenance import verify_source_citations
    result = verify_source_citations("datascrip:bpr:sales_order", ROOT, max_citations=1)
    assert result["checked"] == 1
    assert result["total_citations"] >= result["checked"]
    if result["truncated"]:
        assert result["status"] == "partial"
        assert result["source_statement_verified"] is False


def test_cal_operation_mask_rejects_comments_and_strings():
    from nav_ai.evidence_provenance import _cal_executable_code
    source = (
        "// Entry.INSERT;\n"
        "Message('INSERT');\n"
        "{ Entry.INSERT; }\n"
        "/* Entry.INSERT; */\n"
        "Entry.MODIFY;\n"
        "Message('escaped ''INSERT'' literal');\n"
    )
    masked = _cal_executable_code(source)
    assert "INSERT" not in masked
    assert "Entry.MODIFY" in masked
    assert masked.count("\n") == source.count("\n")
    assert len(masked) == len(source)


def test_cal_operation_mask_preserves_actual_insert_after_comments():
    from nav_ai.evidence_provenance import _cal_executable_code
    source = "/* INSERT */\nEntry.INSERT(TRUE); // MODIFY\n"
    masked = _cal_executable_code(source)
    assert "Entry.INSERT(TRUE)" in masked
    assert "MODIFY" not in masked


def test_cal_receiver_static_record_table_id():
    from nav_ai.evidence_provenance import inspect_cal_record_operation
    source = "VAR\n  SalesHeader : Record 36;\nBEGIN\n  SalesHeader.INSERT(TRUE);\nEND;\n"
    result = inspect_cal_record_operation(source, "INSERT", "SalesHeader")
    assert result["status"] == "success", result
    assert result["table_id"] == 36
    assert result["receiver"] == "SalesHeader"
    assert result["table_write_verified"] is False
    assert result["runtime_verified"] is False


def test_cal_receiver_refuses_undeclared_or_ambiguous_records():
    from nav_ai.evidence_provenance import inspect_cal_record_operation
    assert inspect_cal_record_operation("BEGIN\n  Rec.INSERT;\nEND;", "INSERT")["status"] == "unresolved"
    ambiguous = "VAR\n  Rec : Record 36;\n  Rec : Record 37;\nBEGIN\n  Rec.INSERT;\nEND;"
    assert inspect_cal_record_operation(ambiguous, "INSERT", "Rec")["status"] == "unresolved"
    multi = "VAR\n  A : Record 36;\n  B : Record 37;\nBEGIN\n  A.INSERT; B.INSERT;\nEND;"
    assert inspect_cal_record_operation(multi, "INSERT")["status"] == "unresolved"


def test_cal_receiver_ignores_comment_and_literal_calls():
    from nav_ai.evidence_provenance import inspect_cal_record_operation
    source = ("VAR\n  Rec : Record 36;\nBEGIN\n"
              "  // Rec.INSERT;\n"
              "  MESSAGE('Rec.INSERT');\n"
              "  Rec.MODIFY;\nEND;")
    assert inspect_cal_record_operation(source, "INSERT")["status"] == "unresolved"
    result = inspect_cal_record_operation(source, "MODIFY", "Rec")
    assert result["status"] == "success"
    assert result["table_id"] == 36



def test_cited_record_receiver_requires_canonical_citation(monkeypatch):
    from nav_ai import evidence_provenance as module
    denied = module.verify_cited_record_receiver(
        "datascrip:bpr:sales_order", "codeunit/Codeunit80.txt",
        1, 1, "INSERT", "SalesHeader", ROOT)
    assert denied["status"] in ("unresolved", "source_unavailable")
    assert denied["receiver_verified"] is False


def test_cited_record_receiver_validates_receiver_on_exact_line(monkeypatch):
    from nav_ai import evidence_provenance as module
    monkeypatch.setattr(module, "verify_source_claim",
                        lambda *args, **kwargs: {"status": "success", "claim_verified": True})
    class Archive:
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def read(self, path):
            assert path == "codeunit/Codeunit80.txt"
            return b"VAR\n  SalesHeader : Record 36;\nBEGIN\n  SalesHeader.INSERT(TRUE);\nEND;\n"
    monkeypatch.setattr(module.zipfile, "ZipFile", lambda *args: Archive())
    result = module.verify_cited_record_receiver(
        "datascrip:bpr:sales_order", "codeunit/Codeunit80.txt",
        4, 4, "INSERT", "SalesHeader", ROOT)
    assert result["status"] == "success", result
    assert result["receiver_verified"] is True
    assert result["table_id"] == 36
    assert result["table_write_verified"] is False
    denied = module.verify_cited_record_receiver(
        "datascrip:bpr:sales_order", "codeunit/Codeunit80.txt",
        4, 4, "INSERT", "OtherReceiver", ROOT)
    assert denied["status"] == "unresolved"
    assert denied["receiver_verified"] is False


def test_cited_record_receiver_rejects_conflicting_record_declarations(monkeypatch):
    from nav_ai import evidence_provenance as module
    monkeypatch.setattr(module, "verify_source_claim",
                        lambda *args, **kwargs: {"status": "success", "claim_verified": True})
    class Archive:
        def __enter__(self): return self
        def __exit__(self, *args): return False
        def read(self, path):
            return b"VAR\n  Rec : Record 36;\n  Rec : Record 37;\nBEGIN\n  Rec.MODIFY;\nEND;\n"
    monkeypatch.setattr(module.zipfile, "ZipFile", lambda *args: Archive())
    result = module.verify_cited_record_receiver(
        "datascrip:bpr:sales_order", "codeunit/Codeunit80.txt",
        5, 5, "MODIFY", "Rec", ROOT)
    assert result["status"] == "unresolved"
    assert result["receiver_verified"] is False



def test_cal_dynamic_calls_classify_numeric_and_expression():
    from nav_ai.evidence_provenance import classify_cal_dynamic_calls
    source = ("BEGIN\n"
              "  CODEUNIT.RUN(80,SalesHeader);\n"
              "  REPORT.RUNMODAL(ReportId);\n"
              "  // CODEUNIT.RUN(Unused);\n"
              "  MESSAGE('PAGE.RUN(Other)');\n"
              "  Rec.RUN(Variable);\n"
              "END;\n")
    result = classify_cal_dynamic_calls(source)
    assert result["status"] == "success", result
    assert result["total_sites"] == 2, result
    assert result["literal_numeric_calls"] == 1
    assert result["unresolved_dynamic_calls"] == 1
    assert [x["line"] for x in result["sites"]] == [2, 3] if "sites" in result else True


def test_cal_dynamic_call_budget_fails_closed():
    from nav_ai.evidence_provenance import classify_cal_dynamic_calls
    source = "CODEUNIT.RUN(A);\nCODEUNIT.RUN(B);\n"
    result = classify_cal_dynamic_calls(source, max_sites=1)
    assert result["status"] == "partial"
    assert result["total_sites"] == 2
    assert result["unresolved_dynamic_calls"] is None
    assert classify_cal_dynamic_calls(source, max_sites=0)["status"] == "invalid_limit"


def test_explicit_nav_shorthand_source_citations_are_normalized():
    from nav_ai.evidence_provenance import _extract_source_citation_refs
    refs = _extract_source_citation_refs(
        "Page50:26 and Codeunit415:224-228 and "
        "codeunit/Codeunit82.txt:81; bare :37 is not evidence; "
        "XMLport50000:17-18; Page50:26")
    assert refs == [
        ("page/Page50.txt", 26, 26),
        ("codeunit/Codeunit415.txt", 224, 228),
        ("codeunit/Codeunit82.txt", 81, 81),
        ("xmlport/XMLport50000.txt", 17, 18),
    ]
