"""Fresh cross-domain implicit-entity retrieval contracts (v8).

Only generalized candidate discovery is evaluated; synthetic results cannot
measure NAV semantic answer accuracy. Cases become regression after first run.
"""
from nav_ai.answer_quality_source_discovery import (
    query_variants, rank_source_candidates, merge_ranked_sources,
)


def test_unseen_multiclause_query_probes_early_and_late_entities():
    text = ("Mengapa rekonsiliasi pengakuan pendapatan pada proyek "
            "berubah setelah persetujuan jurnal?")
    variants = query_variants(text, max_variants=7)
    assert len(variants) <= 7
    assert any("rekonsiliasi" in q for q in variants)
    assert any("persetujuan" in q for q in variants)
    assert any("pendapatan" in q for q in variants)


def test_unseen_cross_language_compound_symbol_is_not_silently_discarded():
    evidence = {"search_nav_source_symbols": {"result": {"evidence": [
        {"kind": "object", "object_type": "Codeunit", "object_id": 91171,
         "name": "DimensionLedgerVerifier",
         "object_name": "DimensionLedgerVerifier",
         "source_file": "codeunit/Codeunit91171.txt"},
        {"kind": "object", "object_type": "Page", "object_id": 92341,
         "name": "Generic Queue", "object_name": "Generic Queue",
         "source_file": "page/Page92341.txt"},
    ]}}}
    result = rank_source_candidates("Mengapa pemeriksaan dimensi gagal?",
                                    evidence)
    assert result["candidates"][0]["target"] == "Codeunit 91171"
    assert "dimensi" in result["candidates"][0]["partial_token_matches"]
    assert result["candidates"][0]["causal_claim_verified"] is False
    assert result["verified_claims"] == 0


def test_provider_discovery_without_shared_tokens_remains_unverified():
    result = rank_source_candidates("Kenapa pembatalan terlambat?", {
        "search_nav_source_symbols": {"result": {"evidence": [
            {"kind": "object", "object_type": "Report", "object_id": 93170,
             "name": "Unexpected Business Event", "source_file": "report/Report93170.txt"}
        ]}}
    })
    assert result["status"] == "candidates_found"
    item = result["candidates"][0]
    assert item["retrieval_relevance"] == "provider_only_unverified"
    assert item["matched_terms"] == []
    assert not item["source_statement_verified"]
    assert not result["semantic_answer_verified"]


def test_combined_query_variants_preserve_low_confidence_status():
    first = rank_source_candidates("Alur persetujuan dokumen", {
        "search_nav_source_symbols": {"result": {"evidence": [
            {"kind": "object", "object_type": "Codeunit", "object_id": 91172,
             "name": "DocumentWorkflow", "source_file": "codeunit/Codeunit91172.txt"}
        ]}}
    })
    second = rank_source_candidates("Alur persetujuan dokumen", {
        "search_nav_source_symbols": {"result": {"evidence": [
            {"kind": "object", "object_type": "Codeunit", "object_id": 91172,
             "name": "DocumentWorkflow", "source_file": "codeunit/Codeunit91172.txt"}
        ]}}
    })
    merged = merge_ranked_sources(first, [second])
    assert merged["total_ranked"] == 1
    assert not merged["semantic_answer_verified"]
