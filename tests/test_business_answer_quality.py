"""Focused P1-P4 tests: source-backed answers, citation audit and continuation."""
from __future__ import annotations
import zipfile
from pathlib import Path

from nav_ai import business_answer_quality as quality


def _source(tmp_path):
    path = tmp_path / "input/datascrip/datascrip.zip"
    path.parent.mkdir(parents=True)
    with zipfile.ZipFile(path, "w") as f:
        f.writestr("codeunit/Codeunit80.txt",
                   "HEADER\nIF Posted THEN BEGIN\nSalesLine.VALIDATE(\"Quantity\");\nEND;\n")
    return path


def _claim(statement='IF Posted THEN BEGIN', line=2, kind="branch"):
    return dict(source_path="codeunit/Codeunit80.txt", source_line=line,
                source_statement=statement, kind=kind, artifact_sha256="a" * 64)


def test_verifier_checks_original_source_not_claimed_citation(tmp_path):
    _source(tmp_path)
    result = quality.verify_source_claims([_claim()], str(tmp_path))
    assert result["status"] == "pass"
    assert result["verified"] == 1
    assert result["verification_scope"] == "exact_source_statement_not_runtime_or_control_flow"
    for forged in [_claim("IF FALSE THEN BEGIN"), _claim(line=999),
                   _claim(kind="transaction_token"), _claim(statement="HEADER", line=1),
                   dict(_claim(), source_path="../../etc/passwd")]:
        audit = quality.verify_source_claims([forged], str(tmp_path))
        assert audit["status"] == "fail"
        assert audit["verified"] == 0


def test_generator_automatically_continues_and_emits_only_source_attested_lines(monkeypatch, tmp_path):
    _source(tmp_path)
    invoked = []
    def fake_orchestrator(query, results_dir, company, data_dir, inspect_source,
                          max_steps, max_source_reads, cursor):
        invoked.append(cursor)
        n = len(invoked)
        assert n <= 3
        return {
            "status": "success", "answer_gate": {"ready": True, "mandatory_unmet": []},
            "evidence_consumption": {"dependency_graph": {"status": "consumed",
                "provenance": {"graph_source_verified": True},
                "correlations": [{"root": "Codeunit 80"}]}},
            "continuation_has_more": n < 3,
            "continuation_cursor": "cursor" + str(n) if n < 3 else None,
            "trace_executed": False,
            "retrieval_performance": {"source_timings_ms":
                                      {"indexed_graph_checkpoint_reused": n > 1}},
            "steps": [{
                "artifact_id": "datascrip:bpr:sales_order",
                "artifact_sha256": "a" * 64,
                "report_line_start": n * 10,
                "report_line_end": n * 10 + 9,
                "phase": "Posting part " + str(n),
                "source_inspection": [{
                    "source_line_verified": True,
                    "source_excerpt_truncated": False,
                    "source_path": "codeunit/Codeunit80.txt",
                    "start": 2,
                    "source_excerpt": "IF Posted THEN BEGIN",
                }],
            }],
        }
    monkeypatch.setattr(quality, "orchestrate_business_process", fake_orchestrator)
    result = quality.generate_business_answer(
        "Sales Order posting", data_dir=str(tmp_path), max_pages=3)
    assert result["status"] == "success"
    assert result["quality"]["pages_read"] == 3
    assert result["quality"]["sections_read"] == 3
    assert result["quality"]["source_claims_verified"] == 1
    assert result["quality"]["citation_integrity_score_100"] == 100
    assert result["quality"]["unsupported_claims_emitted"] == 0
    assert result["quality"]["graph_verified_pages"] == 3
    assert result["quality"]["graph_correlations_observed"] == 3
    assert result["quality"]["semantic_business_accuracy"] == "not_measured"
    assert "IF Posted THEN BEGIN" in result["answer"]
    assert invoked == [None, "cursor1", "cursor2"]


def test_page_budget_does_not_claim_complete_coverage(monkeypatch, tmp_path):
    _source(tmp_path)
    def fake(*args):
        return {
            "status": "success", "answer_gate": {"ready": True, "mandatory_unmet": []},
            "evidence_consumption": {"dependency_graph": {"status": "consumed",
                "provenance": {"graph_source_verified": True},
                "correlations": [{"root": "Codeunit 80"}]}},
            "continuation_has_more": True, "continuation_cursor": "next",
            "steps": [{
                "artifact_id": "datascrip:bpr:sales_order", "artifact_sha256": "a" * 64,
                "report_line_start": 1, "report_line_end": 2, "phase": "Posting",
                "source_inspection": [{
                    "source_line_verified": True, "source_excerpt_truncated": False,
                    "source_path": "codeunit/Codeunit80.txt", "start": 2,
                    "source_excerpt": "IF Posted THEN BEGIN",
                }],
            }],
        }
    monkeypatch.setattr(quality, "orchestrate_business_process", fake)
    result = quality.generate_business_answer("posting", data_dir=str(tmp_path),
                                              max_pages=1)
    assert result["pagination"]["has_more"] is True
    assert result["quality"]["process_coverage_complete"] is False
    assert result["quality"]["report_pagination_exhausted"] is False


def test_bad_inputs_are_bounded():
    assert quality.generate_business_answer(" ", max_pages=2)["status"] == "invalid_query"
    for opts in [{"max_pages": 0}, {"max_pages": 999}, {"max_steps_per_page": 21},
                 {"max_source_reads": 9}, {"max_claims": 25}]:
        assert quality.generate_business_answer("Posting", **opts)["status"] == "invalid_limit"


def test_source_claims_include_parenthesis_free_cal_writes_and_commit(tmp_path):
    source = tmp_path / "input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    with zipfile.ZipFile(source, "w") as archive:
        archive.writestr("codeunit/Codeunit80.txt",
                         "ItemLedgEntry.MODIFY;\nCOMMIT;\nItemLedgEntry.INSERT(TRUE);\n")
    assertions = [
        _claim("ItemLedgEntry.MODIFY;", line=1, kind="data_operation"),
        _claim("COMMIT;", line=2, kind="transaction_token"),
        _claim("ItemLedgEntry.INSERT(TRUE);", line=3, kind="data_operation"),
    ]
    verified = quality.verify_source_claims(assertions, str(tmp_path))
    assert verified["status"] == "pass"
    assert verified["verified"] == 3
    assert verified["verification_scope"] == "exact_source_statement_not_runtime_or_control_flow"


def test_parenthesis_free_statements_reject_wrong_class_and_comment(tmp_path):
    source = tmp_path / "input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    with zipfile.ZipFile(source, "w") as archive:
        archive.writestr("codeunit/Codeunit80.txt",
                         "ItemLedgEntry.MODIFY;\nCOMMIT;\n// COMMIT;\nMESSAGE('COMMIT;');\n")
    for claim in [
        _claim("ItemLedgEntry.MODIFY;", line=1, kind="transaction_token"),
        _claim("COMMIT;", line=2, kind="data_operation"),
        _claim("// COMMIT;", line=3, kind="transaction_token"),
        _claim("MESSAGE('COMMIT;');", line=4, kind="transaction_token"),
    ]:
        result = quality.verify_source_claims([claim], str(tmp_path))
        assert result["status"] == "fail"
        assert result["verified"] == 0


def test_extracted_steps_include_bare_cal_operations():
    steps = [{"artifact_id": "a", "artifact_sha256": "a"*64,
              "phase": "Posting", "source_inspection": [{
                  "source_line_verified": True,
                  "source_excerpt_truncated": False,
                  "source_path": "codeunit/Codeunit80.txt",
                  "start": 100,
                  "source_excerpt": "ItemLedgEntry.MODIFY;\nCOMMIT;",
              }]}]
    claims = quality._claims_from_steps(steps, 10)
    assert [(c["kind"], c["source_line"]) for c in claims] == [
        ("data_operation", 100), ("transaction_token", 101)]
    assert all(c["business_semantics_verified"] is False for c in claims)


def test_claim_selection_preserves_late_ledger_and_commit_evidence():
    claims = [dict(kind="branch", source_line=i) for i in range(1, 20)]
    claims += [dict(kind="data_operation", source_line=20),
               dict(kind="transaction_token", source_line=21),
               dict(kind="validation", source_line=22)]
    selected = quality._diverse_claims(claims, 5)
    assert len(selected) == 5
    assert {c["kind"] for c in selected} == {
        "branch", "data_operation", "transaction_token", "validation"}
    assert selected[0]["source_line"] == 1
    assert all(c["source_line"] <= 22 for c in selected)


def test_claim_selection_does_not_duplicate_or_invent_semantic_coverage():
    claims = [dict(kind="branch", source_line=i) for i in range(3)]
    assert quality._diverse_claims(claims, 5) == claims
    assert [c["source_line"] for c in quality._diverse_claims(claims, 2)] == [0, 1]
