"""Bounded original-source recovery when FTS/primary retrieval becomes unavailable."""
import sqlite3
from zipfile import ZipFile

from nav_ai.universal_retrieval import retrieve_universal_evidence


def test_fts_index_database_error_falls_back_to_original_source(tmp_path, monkeypatch):
    root = tmp_path / "data" / "input" / "datascrip"
    root.mkdir(parents=True)
    with ZipFile(root / "datascrip.zip", "w") as archive:
        archive.writestr("table/Table325.txt",
                         "PROCEDURE ValidateCustomerStatus()\n"
                         "IF Customer.Blocked = Customer.Blocked::All THEN\n"
                         "  Customer.TESTFIELD(Status);\n")
    def broken_index(data_dir):
        raise sqlite3.OperationalError("injected")
    monkeypatch.setattr("nav_ai.universal_retrieval.build_source_index", broken_index)
    result = retrieve_universal_evidence("customer blocked status", str(tmp_path / "data"))
    assert result["status"] == "degraded_source_evidence"
    assert result["primary_failure_class"] == "OperationalError"
    assert len(result["evidence"]) > 0
    assert all(row["verified"] for row in result["evidence"])
    assert result["recovery"]["used"] is True
    assert result["answer_ready"] is False
    assert result["complete_answer_ready"] is False


def test_recovery_absent_original_source_does_not_fabricate(tmp_path, monkeypatch):
    def broken_index(data_dir):
        raise sqlite3.DatabaseError("injected")
    monkeypatch.setattr("nav_ai.universal_retrieval.build_source_index", broken_index)
    answer = retrieve_universal_evidence("production inventory", str(tmp_path))
    assert answer["status"] == "unavailable"
    assert answer["answer_ready"] is False
    assert answer.get("evidence", []) == []


def test_fallback_missing_match_is_not_exhaustive_negative_proof(tmp_path, monkeypatch):
    import nav_ai.universal_retrieval as retrieval
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    with ZipFile(root / "datascrip.zip", "w") as archive:
        archive.writestr("codeunit/Codeunit777.txt",
                         "PROCEDURE ProcessSomething()\n"
                         "Amount := 10;\n")
    monkeypatch.setattr(retrieval, "build_source_index",
                        lambda data_dir: (_ for _ in ()).throw(sqlite3.DatabaseError()))
    answer = retrieval.retrieve_universal_evidence("what is whale music", str(tmp_path))
    assert answer["status"] == "degraded_no_evidence"
    assert answer["recovery"]["recall_or_completeness_guaranteed"] is False
    assert answer["complete_answer_ready"] is False
