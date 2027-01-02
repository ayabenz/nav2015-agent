"""Evidence sufficiency and no false semantic relevance from lexical matches."""
import pytest
from src.nav_history.evidence_sufficiency import assess_historical_evidence


def hit(coverage=1.0, verified=True):
    return {
        "source_sha256": "a"*64,
        "source_sha256_verified": verified,
        "snapshot_commits": ["b"*40],
        "query_term_coverage": coverage,
    }


def result(hits, **kwargs):
    return {
        "status": "success",
        "source_hits": hits, "results": [],
        "truncated": False,
        "source_hits_truncated": False,
        "source_discovery": {"candidate_scope": "ranked_original_source_fts"},
        **kwargs,
    }


def compare(sha1="a"*64, sha2="c"*64, change="modified", partial=False):
    return {
        "status": "success",
        "before": {"source_sha256": sha1, "present": True},
        "after": {"source_sha256": sha2, "present": True},
        "change_kind": change,
        "evidence_class": "source_verified_static_comparison",
        "semantic_change_evidence": {
            "verified_scope": "original_source_static_evidence",
            "partial": partial,
        },
        "historical_cfg_paths": {"partial": False},
        "historical_dataflow": {"partial": False},
    }


@pytest.mark.parametrize("domain", [
    "Sales", "Purchase", "Inventory", "Warehouse",
    "Transfer", "Finance", "Manufacturing", "Custom",
])
def test_verified_byte_source_is_not_proof_of_business_relevance(domain):
    e = assess_historical_evidence(result([hit()]))
    assert e["status"] == "POSSIBLE_RELEVANCE", domain
    assert e["sufficient_for_source_discovery"]
    assert not e["sufficient_for_static_change"]
    assert not e["sufficient_for_business_outcome"]
    assert "lexical_relevance_is_not_semantic_answer_proof" in e["reasons"]


def test_partial_or_fts_does_not_claim_all_question_terms_matched():
    e = assess_historical_evidence(result([hit(0.25)]))
    assert e["status"] == "POSSIBLE_RELEVANCE"
    assert "partial_lexical_term_coverage" in e["reasons"]


def test_static_comparison_with_provenance_allows_only_source_delta():
    e = assess_historical_evidence(result([hit()]), compare())
    assert e["status"] == "VERIFIED_STATIC_SOURCE_ONLY"
    assert e["sufficient_for_static_change"]
    assert not e["sufficient_for_business_outcome"]


def test_same_sha_contradictory_change_is_rejected():
    e = assess_historical_evidence(result([hit()]), compare(
        sha1="a"*64, sha2="a"*64, change="modified"))
    assert e["status"] == "CONTRADICTED"
    assert not e["sufficient_for_static_change"]


def test_partial_cfg_must_not_promote_static_sufficiency():
    e = assess_historical_evidence(result([hit()]), compare(partial=True))
    assert not e["sufficient_for_static_change"]
    assert e["recovery_needed"]


def test_missing_source_and_pagination_requires_more_investigation():
    e = assess_historical_evidence(result([], truncated=True))
    assert e["status"] == "UNKNOWN"
    assert e["recovery_needed"]
    assert not e["sufficient_for_source_discovery"]


def test_missing_provenance_and_error_fail_closed():
    bad = assess_historical_evidence(result([hit(verified=False)]))
    assert bad["status"] == "UNKNOWN"
    assert assess_historical_evidence({"status": "error"})["status"] == "UNKNOWN"


def test_unsearchable_terms_report_retrieval_limits():
    item = result([])
    item["source_discovery"] = {"candidate_scope": "no_searchable_terms"}
    e = assess_historical_evidence(item)
    assert "question_has_no_lexically_discoverable_terms" in e["reasons"]
