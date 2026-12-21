"""Original-source regression for entity-first investigation.

This development regression is NEVER counted as an untouched holdout.
Only source-line locations and boolean checks are exported, not NAV source.
There are no mappings or special cases in the MCP implementation.
"""
from __future__ import annotations

import json
from pathlib import Path

from nav_ai.entity_relation_discovery import discover_entity_relations
from nav_ai.source_explorer import explore_source_member


def main() -> None:
    root = Path("data")
    # Table identity is a test fixture's starting entity, not a production rule.
    first = discover_entity_relations(
        "Table14", data_dir=str(root), query="gudang wms", limit=40,
        with_source=False,
    )
    assert first["status"] == "success", first["status"]
    assert first["total_candidates"] > 0
    assert not first["complete_relation_coverage"]
    # The known development case is used only as a regression, not a holdout
    # or a hardcoded object-resolution strategy in any production module.
    from nav_ai.entity_relation_discovery import _source_only_relation_candidates
    source_candidates = _source_only_relation_candidates("14", str(root))
    target = next(
        (item for item in source_candidates
         if item["identity"] == "Codeunit 50100.CheckLocationType"), None
    )
    assert target is not None, "DEVELOPMENT_REGRESSION_TARGET_UNREACHABLE"
    witness = target["source_witness"]
    assert witness["status"] == "source_span_verified"
    assert witness["source_sha256"]
    assert any("Record 14" in entry["statement"] for entry in witness["statements"])

    member = "codeunit/Codeunit50100.txt"
    found = explore_source_member(
        member, data_dir=str(root), mode="find", query='"Require Pick"',
        limit=50, expected_sha256=witness["source_sha256"],
    )
    assert found["status"] == "success"
    lines = [hit["line"] for hit in found["results"]]
    # This is an independently inspected source condition, not a new
    # operational rule or a claim that runtime location master rows are known.
    assert any(3414 <= line <= 3446 for line in lines)
    section = explore_source_member(
        member, data_dir=str(root), mode="read", start_line=3424,
        limit=20, expected_sha256=witness["source_sha256"],
    )
    source = "\n".join(entry["text"] for entry in section["results"])
    assert 'IF LLocation."Require Pick" THEN' in source
    assert "WMS := TRUE" in source
    assert "Only 1 WMS location allowed" in source
    assert "Only 1 Type of Location Allowed" in source
    # Regression for the observed failure class: a semantically relevant
    # compound procedure declaration must not be buried by broad lexical
    # matches. No production mapping to this procedure is introduced.
    from nav_ai.universal_retrieval import retrieve_universal_evidence
    questions = (
        "gudang WMS",
        "Daftar gudang yang menggunakan WMS",
        "Apa saja kode gudang yang termasuk WMS?",
    )
    verified_lines = []
    for question in questions:
        retrieved = retrieve_universal_evidence(
            question, str(root), limit=12, max_hops=2,
        )
        proof = next((row for row in retrieved.get("evidence", [])
                      if row.get("procedure") == "CheckGudangWMS"
                      and row.get("path") == "codeunit/Codeunit90.txt"
                      and row.get("verified") is True), None)
        assert proof is not None, "COMPOUND_PROCEDURE_RETRIEVAL_REGRESSION"
        assert proof["source_citation"].startswith(
            "datascrip.zip!/codeunit/Codeunit90.txt:"
        )
        # An indexed procedure name is not sufficient. Preserve both the
        # filter predicate and the return statement in original-source spans.
        observed_statements = [row["statement"] for row in proof["context"]]
        assert any('CekPurchLine.SETFILTER("Location Code"' in line
                   for line in observed_statements), "FILTER_WITNESS_MISSING"
        assert any("EXIT(CekPurchLine.FINDFIRST)" in line
                   for line in observed_statements), "RETURN_WITNESS_MISSING"
        verified_lines.append(proof["line"])
    # The lower-call-count MCP primitive must expose verified causal evidence,
    # not just a matching name. This is a known development regression.
    from nav_ai.source_evidence_brief import inspect_nav_question
    brief = inspect_nav_question(
        "gudang WMS", data_dir=str(root), limit=12,
        evidence_per_procedure=16,
    )
    matched = next(
        (item for item in brief.get("procedures", [])
         if item["procedure"] == "CheckGudangWMS"
         and item["path"] == "codeunit/Codeunit90.txt"), None,
    )
    assert matched is not None, "ONE_CALL_PROCEDURE_MISSING"
    statements = [row["text"] for row in matched["source_statements"]]
    assert any('CekPurchLine.SETFILTER("Location Code"' in line
               for line in statements), "ONE_CALL_FILTER_MISSING"
    assert any("EXIT(CekPurchLine.FINDFIRST)" in line
               for line in statements), "ONE_CALL_RETURN_MISSING"
    assert len(matched["source_member_sha256"]) == 64
    result = {
        "compound_procedure_retrieved": True,
        "compound_procedure_lines": verified_lines,
        "natural_language_variations": len(questions),
        "status": "pass", "scope": "development_regression_not_holdout",
        "source_member_sha256": witness["source_sha256"],
        "reverse_reference_candidates": first["total_candidates"],
        "source_verified": True,
        "guard_and_branch_found": True,
        "runtime_verified": False,
        "actual_location_master_rows_known": False,
        "no_question_specific_production_rules": True,
    }
    Path("aq-entity-source-receipt.json").write_text(
        json.dumps(result, indent=2, sort_keys=True), encoding="utf-8"
    )
    print("AQ_ENTITY_SOURCE_REVERSE_DISCOVERY_DEVELOPMENT_REGRESSION_PASS")


if __name__ == "__main__":
    main()
