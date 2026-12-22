"""Generic NAV original C/AL body retrieval, no question/object-specific mapping.

Independent synthetic Sales, Inventory and Service evidence tests. Index terms
select a bounded object pool; only original procedure statements are returned
with digest/citations. These tests are development, not untouched holdout.
"""
from __future__ import annotations

import hashlib
import sqlite3

import pytest

from nav_ai.source_body_retrieval import retrieve_nav_source_body_evidence


def _fixture(root, domain: str, conditional: str, effect: str, fields: list[str]):
    data = root / "input" / "demo"
    data.mkdir(parents=True, exist_ok=True)
    body = (
        f"OBJECT Codeunit 61000 {domain} Controller\n"
        "{\n"
        "  OBJECT-PROPERTIES\n  {\n  }\n"
        "  PROPERTIES\n  {\n    OnRun=BEGIN\n    END;\n  }\n"
        "  CODE\n  {\n"
        "    PROCEDURE ProcessSourceBody()\n"
        "    BEGIN\n"
        f"      {conditional}\n"
        f"        {effect}\n"
        "    END;\n"
        "  }\n}\n"
    )
    source = data / "AllObjects.txt"
    source.write_text(body)
    path = root / "search" / "demo" / "search.db"
    path.parent.mkdir(parents=True)
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
                   "object_id INT,object_name TEXT,detail TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?)", [
            ("field", name, "Codeunit", 61000, f"{domain} Controller", "",
             "AllObjects.txt", 12 + i)
            for i, name in enumerate(fields)
        ])
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?)", (
            "procedure", "ProcessSourceBody", "Codeunit", 61000,
            f"{domain} Controller", "PROCEDURE ProcessSourceBody()",
            "AllObjects.txt", 12,
        ))
    return hashlib.sha256(body.encode()).hexdigest()


@pytest.mark.parametrize("query,domain,condition,effect,fields", [
    (
        "When reversing settled invoice balance?",
        "Accounting",
        "IF Ledger.\"Settled Invoice\" <> '' THEN",
        "Ledger.\"Invoice Balance\" := 0;",
        ["Settled Invoice", "Invoice Balance"],
    ),
    (
        "How is transferred receipt quantity updated?",
        "Shipment",
        "IF Line.\"Transfer Receipt\" <> '' THEN",
        "Line.\"Receipt Quantity\" := 10;",
        ["Transfer Receipt", "Receipt Quantity"],
    ),
    (
        "When does expired service date cause error?",
        "Aftercare",
        "IF Header.\"Service Date\" < WORKDATE THEN",
        "ERROR('Expired service date');",
        ["Service Date", "Expired"],
    ),
])
def test_original_source_body_retrieval_with_independent_condition_effect(
        tmp_path, query, domain, condition, effect, fields):
    sha = _fixture(tmp_path, domain, condition, effect, fields)
    result = retrieve_nav_source_body_evidence(
        "demo", query, data_dir=str(tmp_path), max_objects=2, limit=3)
    assert result["status"] == "found"
    assert result["question_answer_verified"] is False
    assert result["runtime_verified"] is False
    assert result["matches"]
    row = result["matches"][0]
    assert row["identity"] == "Codeunit 61000.ProcessSourceBody"
    assert row["source_sha256"] == sha
    assert row["source_line_independently_attested"] is True
    assert row["causal_answer_verified"] is False
    assert row["cfg_path_verified"] is False
    assert row["body_evidence"]
    assert any(e["kind"] == "condition" for e in row["body_evidence"])
    assert any(e["kind"] == "effect" for e in row["body_evidence"])
    assert all(e["source_citation"].startswith("AllObjects.txt:")
               for e in row["body_evidence"])


def test_only_indexed_and_originally_existing_objects_are_read(tmp_path):
    _fixture(
        tmp_path, "Balances",
        "IF Ledger.\"Invoice Status\" = 'Open' THEN",
        "Ledger.\"Invoice Balance\" := 0;",
        ["Invoice Status", "Invoice Balance"])
    with sqlite3.connect(tmp_path / "search" / "demo" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?)", (
            "field", "Invoice Status", "Codeunit", 61001,
            "Balance Controller", "Invoice Balance", "missing.txt", 12))
    result = retrieve_nav_source_body_evidence(
        "demo", "invoice status balance", str(tmp_path), max_objects=5)
    assert result["status"] == "partial"
    assert result["source_scan"]["failed_objects"]
    assert all(x["source_sha256"] and x["causal_answer_verified"] is False
               for x in result["matches"])


def test_no_source_does_not_fabricate_business_answer(tmp_path):
    assert retrieve_nav_source_body_evidence(
        "demo", "validating unreconciled entries", str(tmp_path))[
            "status"] == "index_missing"


def test_budgets_reject_bad_arguments(tmp_path):
    with pytest.raises(ValueError):
        retrieve_nav_source_body_evidence("demo", "valid invoice", str(tmp_path),
                                          max_objects=100)
    with pytest.raises(ValueError):
        retrieve_nav_source_body_evidence("..", "valid invoice", str(tmp_path))
    with pytest.raises(ValueError):
        retrieve_nav_source_body_evidence("demo", "", str(tmp_path))



def test_original_onrun_trigger_is_candidate_evidence_without_runtime_proof(tmp_path):
    root = tmp_path / "input" / "demo"
    root.mkdir(parents=True)
    code = (
        "OBJECT Codeunit 60042 Transfer Controller\n"
        "{\n"
        "  OBJECT-PROPERTIES\n  {\n  }\n"
        "  PROPERTIES\n  {\n"
        "    OnRun=BEGIN\n"
        "      IF TransferLine.\"Shipment Status\" <> 'Released' THEN\n"
        "        ERROR('Shipment not released');\n"
        "    END;\n"
        "  }\n"
        "  CODE\n  {\n  }\n"
        "}\n"
    )
    (root / "AllObjects.txt").write_text(code)
    index = tmp_path / "search" / "demo" / "search.db"
    index.parent.mkdir(parents=True)
    with sqlite3.connect(index) as db:
        db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
                   "object_id INT,object_name TEXT,detail TEXT,source_file TEXT,line INT)")
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?)", [
            ("field", "Shipment Status", "Codeunit", 60042,
             "Transfer Controller", "", "AllObjects.txt", 8),
            ("trigger", "OnRun", "Codeunit", 60042,
             "Transfer Controller", "", "AllObjects.txt", 8),
        ])
    result = retrieve_nav_source_body_evidence(
        "demo", "when is transfer shipment status rejected", str(tmp_path),
        max_objects=3)
    assert result["matches"]
    first = result["matches"][0]
    assert first["source_unit_kind"] == "trigger"
    assert first["identity"] == "Codeunit 60042.OnRun"
    assert first["source_sha256"] == hashlib.sha256(code.encode()).hexdigest()
    assert any("Shipment Status" in row["statement"]
               for row in first["body_evidence"])
    assert first["cfg_path_verified"] is False
    assert first["causal_answer_verified"] is False
    assert result["source_scan"]["trigger_scan_incomplete"] is False


def test_unclosed_trigger_is_never_reported_as_attested_source_body():
    from nav_ai.source_body_retrieval import _trigger_bodies

    object_source = (
        "OBJECT Codeunit 99 Other\n"
        "  PROPERTIES\n  {\n"
        "    OnRun=BEGIN\n"
        "      IF A THEN BEGIN\n"
        "        B := TRUE;\n"
        "  }\n"
    )
    parsed = {"triggers": [{"name": "OnRun", "line": 4}]}
    bodies, incomplete = _trigger_bodies(parsed, object_source)
    assert bodies == []
    assert incomplete is True
