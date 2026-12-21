"""Question-agnostic source retrieval regression and held-out NAV fixtures."""
from __future__ import annotations

from zipfile import ZipFile

from nav_ai.universal_retrieval import build_source_index, plan_query, retrieve_universal_evidence


def _archive(root, files):
    path = root / "input/datascrip/datascrip.zip"
    path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(path, "w") as source:
        for name, content in files.items():
            source.writestr(name, content)
    return path


def test_unseen_objects_and_source_citation(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {
        "codeunit/Codeunit812.txt": (
            "OBJECT Codeunit 812 Warehouse\n"
            "PROCEDURE ValidateLocation()\n"
            "IF Location.Code = 'ALPHA' THEN\n"
            "  Stock.TESTFIELD(Quantity);\n"
            "Location.SETFILTER(Code,'<>ALPHA&<>BETA');\n"
        ),
        "table/Table36.txt": (
            "OBJECT Table 36 Sales\n"
            "PROCEDURE VerifyOrder()\n"
            "IF SalesHeader.Status = SalesHeader.Status::Open THEN\n"
            "  SalesHeader.TESTFIELD(\"Sell-to Customer No.\");\n"
        ),
        "page/Page935.txt": (
            "OBJECT Page 935 Inventory\n"
            "PROCEDURE InspectAvailability()\n"
            "IF Item.Quantity = 0 THEN\n"
            "  ERROR('Insufficient inventory');\n"
        )
    })
    answer = retrieve_universal_evidence("warehouse location filter", str(tmp_path), limit=6)
    assert answer["status"] == "success"
    assert answer["quality"]["source_statements_rejected"] == 0
    assert any("ALPHA" in item["statement"] for item in answer["evidence"])
    assert all(item["verified"] and item["source_citation"].startswith("datascrip.zip!/")
               for item in answer["evidence"])
    assert answer["complete_answer_ready"] is False
    assert answer["bounded_source_answer_allowed"] is True
    assert answer["answer_ready"] is False
    second = retrieve_universal_evidence("why inventory availability failed", str(tmp_path))
    assert second["status"] == "success"
    assert any(item["path"] == "page/Page935.txt" for item in second["evidence"])
    assert second["index_reused"] is True


def test_new_source_archive_invalidates_index(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {"codeunit/Codeunit10.txt": "PROCEDURE Test()\nAmount := 10;\n"})
    previous = build_source_index(str(tmp_path))
    assert previous["status"] == "ready"
    assert previous["reused"] is False
    assert build_source_index(str(tmp_path))["reused"] is True
    _archive(tmp_path, {"codeunit/Codeunit10.txt": "PROCEDURE Test()\nAmount := 20;\n"})
    current = build_source_index(str(tmp_path))
    assert current["source_sha256"] != previous["source_sha256"]
    assert current["index_path"] != previous["index_path"]


def test_fallback_expands_business_vocabulary_without_object_hint(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {"codeunit/Codeunit30.txt":
                        "PROCEDURE CheckAvailability()\nInventory.SETFILTER(\"Location Code\",'<>X1');\n"})
    result = retrieve_universal_evidence("persediaan gudang", str(tmp_path), max_hops=2)
    assert result["status"] == "success"
    assert result["hops_executed"] == 2
    assert result["quality"]["runtime_verified"] is False


def test_invalid_and_adversarial_inputs_do_not_execute_fts_syntax(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {"table/Table1.txt": "PROCEDURE Foo()\nQuantity := 1;\n"})
    assert retrieve_universal_evidence(" ", str(tmp_path))["status"] == "invalid_query"
    assert retrieve_universal_evidence("quantity", str(tmp_path), limit=0)["status"] == "invalid_limit"
    result = retrieve_universal_evidence('" OR * NEAR(foo)', str(tmp_path))
    assert result["status"] in ("success", "no_evidence")


def test_no_archive_fails_closed(tmp_path):
    result = retrieve_universal_evidence("inventory", str(tmp_path))
    assert result["status"] == "unavailable"
    assert result["answer_ready"] is False


def test_planner_is_structural_not_hardcoded_business_answer():
    plan = plan_query("Daftar gudang yang memakai WMS")
    assert plan["requires_enumeration"] is True
    assert "location" in plan["expanded_terms"]
    assert "wms" in plan["original_terms"]
    assert plan["runtime_claims_allowed"] is False


def test_acronym_and_camelcase_indexing_generalizes(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {
        "codeunit/Codeunit321.txt": (
            "PROCEDURE CheckInventoryWMS()\n"
            "SomeLine.SETFILTER(\"Location Code\",'<>R1&<>R2');\n"
        ),
        "table/Table700.txt": (
            "PROCEDURE ValidateApprovalStatus()\n"
            "Status.TESTFIELD(Approved);\n"
        ),
    })
    warehouse = retrieve_universal_evidence("WMS", str(tmp_path), limit=4)
    assert warehouse["status"] == "success"
    assert any(item["procedure"] == "CheckInventoryWMS" for item in warehouse["evidence"])
    exact = retrieve_universal_evidence("CheckInventoryWMS", str(tmp_path), limit=4)
    assert exact["status"] == "success"
    assert any(item["procedure"] == "CheckInventoryWMS" for item in exact["evidence"])
    approval = retrieve_universal_evidence("approval", str(tmp_path), limit=4)
    assert approval["status"] == "success"
    assert any(item["procedure"] == "ValidateApprovalStatus" for item in approval["evidence"])


def test_unseen_natural_language_uses_bounded_semantic_paraphrase(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {
        "codeunit/Codeunit909.txt": (
            "PROCEDURE ValidateApprovalStatus()\n"
            "IF Document.Status = Status::Approved THEN\n"
            "  Document.TESTFIELD(Quantity);\n"
        ),
    })
    response = retrieve_universal_evidence(
        "Siapa yang mengesahkan dokumen tertentu?", str(tmp_path),
        search_variants=["approval status"],
    )
    assert response["status"] == "success"
    assert response["query_plan"]["semantic_search_variants"] == ["approval status"]
    assert any(e["path"] == "codeunit/Codeunit909.txt" for e in response["evidence"])
    assert response["complete_answer_ready"] is False
    invalid = retrieve_universal_evidence(
        "Apakah dokumen disetujui?", str(tmp_path), search_variants=["x" * 201]
    )
    assert invalid["status"] == "invalid_query"


def test_distant_structural_filter_is_found_without_literal_question_hint(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    body = (
        "PROCEDURE CheckAllocationStatus()\n" +
        "\n".join("Counter := Counter + 1;" for _ in range(40)) + "\n" +
        "StockAllocation.SETFILTER(\"Location Code\",'<>F1&<>F2&<>F3');\n" +
        "IF StockAllocation.FINDFIRST THEN\n  EXIT(TRUE);\n"
    )
    _archive(tmp_path, {"codeunit/Codeunit764.txt": body})
    response = retrieve_universal_evidence(
        "Bagaimana validasi gudang dalam alokasi?",
        str(tmp_path),
        search_variants=["CheckAllocationStatus location filter"]
    )
    assert response["status"] == "success"
    assert any(
        fact["kind"] == "filter" and fact["operator_class"] == "all_exclusions"
        and fact["conjunctions"] == ["<>F1", "<>F2", "<>F3"]
        for fact in response["structural_facts"]
    )
    assert response["complete_answer_ready"] is False


def test_default_index_stays_outside_verified_source_generation(tmp_path, monkeypatch):
    from nav_ai.universal_retrieval import _index_path
    monkeypatch.delenv("NAV_UNIVERSAL_INDEX_DIR", raising=False)
    archive = tmp_path / "sealed" / "data" / "input" / "datascrip" / "datascrip.zip"
    archive.parent.mkdir(parents=True)
    derived = _index_path(archive, "b" * 64)
    assert not derived.is_relative_to(tmp_path / "sealed")
    assert derived.name.startswith("source-v6-")


def test_enumeration_with_comments_and_nonexecutables_does_not_throw(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {
        "table/Table58.txt": (
            "// Purchase Code Status\n"
            "PROCEDURE CheckPurchaseStatus()\n"
            "// Status filter comment\n"
            "IF PurchHeader.Status = PurchHeader.Status::Released THEN\n"
            "  PurchHeader.TESTFIELD(Quantity);\n"
        ),
        "codeunit/Codeunit747.txt": (
            "// Location Warehouse stock\n"
            "PROCEDURE ValidateLocation()\n"
            "LocationCode := 'WH-01';\n"
            "Location.SETFILTER(Code,'<>EXCLUDE');\n"
        )
    })
    for prompt in (
        "Apa saja kondisi yang memblokir dokumen pembelian?",
        "Daftar kode lokasi gudang yang terkait WMS",
    ):
        result = retrieve_universal_evidence(prompt, str(tmp_path))
        assert result["status"] in ("success", "no_evidence")
        assert result["query_plan"]["requires_enumeration"] is True
        assert result["answer_ready"] is False


def test_quoted_unseen_error_phrase_becomes_verified_exact_source_anchor(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {
        "codeunit/Codeunit971.txt": (
            "PROCEDURE VerifyCalibration()\n"
            "IF ExpirationDate < TODAY THEN\n"
            "  ERROR('Calibration request has expired');\n"
        ),
        "codeunit/Codeunit972.txt": (
            "PROCEDURE VerifyAllocation()\n"
            "IF Allocation = 0 THEN\n"
            "  ERROR('Calibration status has expired');\n"
        ),
    })
    query = "Mengapa error 'Calibration request has expired' muncul?"
    result = retrieve_universal_evidence(query, str(tmp_path), limit=4)
    assert result["status"] == "success"
    assert result["query_plan"]["exact_literal_anchors"] == [
        "Calibration request has expired"]
    assert any(
        entry["path"] == "codeunit/Codeunit971.txt"
        and entry["line"] == 3
        for entry in result["evidence"]
    )
    assert all(entry["verified"] for entry in result["evidence"])


def test_generic_quoted_literal_handles_other_business_domain_and_fts_syntax(tmp_path, monkeypatch):
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    _archive(tmp_path, {
        "report/Report976.txt": (
            "PROCEDURE CheckInvoice()\n"
            "IF InvoiceAmount = 0 THEN\n"
            "  ERROR('Invoice currency balance differs');\n"
        )
    })
    query = 'Explain "Invoice currency balance differs" without the procedure name'
    result = retrieve_universal_evidence(query, str(tmp_path), limit=5)
    assert result["status"] == "success"
    assert any(item["path"] == "report/Report976.txt"
               for item in result["evidence"])
    # The literal never becomes raw user-defined FTS SQL syntax.
    malicious = retrieve_universal_evidence(
        'Explain "Invoice currency balance differs OR * NEAR(x)"',
        str(tmp_path), limit=5,
    )
    assert malicious["status"] in ("success", "no_evidence")


def test_compound_procedure_recall_after_many_partial_matches(tmp_path, monkeypatch):
    """Unseen joint-intent procedure must survive a broad FTS/procedure top-k."""
    monkeypatch.setenv("NAV_UNIVERSAL_INDEX_DIR", str(tmp_path / "index"))
    from nav_ai.universal_retrieval import _semantic_procedure_rows
    import sqlite3
    files = {}
    for num in range(300):
        files[f"codeunit/Codeunit{12000 + num}.txt"] = (
            f"OBJECT Codeunit {12000 + num} Generic\n"
            f"PROCEDURE CheckInventoryState{num}()\n"
            "BEGIN\n Inventory.TESTFIELD(Quantity);\nEND;\n"
        )
    files["codeunit/Codeunit87654.txt"] = (
        "OBJECT Codeunit 87654 Arbitrary Custom Function\n"
        "PROCEDURE CheckSpecialInventory()\n"
        "BEGIN\n"
        "  Document.SETFILTER(\"Location Code\",'<>A&<>B');\n"
        "  IF Document.FINDFIRST THEN EXIT(TRUE);\n"
        "END;\n"
    )
    _archive(tmp_path, files)
    indexed = build_source_index(str(tmp_path))
    assert indexed["status"] == "ready"
    with sqlite3.connect(indexed["index_path"]) as db:
        matches = _semantic_procedure_rows(db, "What are the special inventory rules?", limit=12)
    assert any(name == "CheckSpecialInventory" for _, _, name, _ in matches)
    result = retrieve_universal_evidence("What are the special inventory rules?", str(tmp_path), limit=8)
    assert any(row["procedure"] == "CheckSpecialInventory"
               for row in result["evidence"])
    assert any(row["source_citation"].startswith("datascrip.zip!/")
               for row in result["evidence"] if row["procedure"] == "CheckSpecialInventory")
