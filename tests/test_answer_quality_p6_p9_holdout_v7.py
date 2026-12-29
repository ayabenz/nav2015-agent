"""One-shot untouched P6-P9 static reasoning and private-proof contract holdout.

All entities and sources are synthetic. First execution counts ONLY as
contract generalization; after execution this dataset is regression.
Never report its score as NAV answer semantic accuracy.
"""
import hashlib
import json
import pytest

from nav_ai.answer_quality_claim_verifier import verify_static_claims
from nav_ai.answer_quality_contract import evaluate_completeness, build_answer_contract
from nav_ai.answer_quality_evaluation import evaluate, validate_cases


@pytest.mark.parametrize("operation,conditional,scope,expected", [
    ("ERROR", True, "branch_effect", "Conditional"),
    ("TESTFIELD", True, "runtime_effect", "Possible"),
    ("MODIFY", False, "source_statement", "Verified"),
    ("DELETE", True, "branch_effect", "Conditional"),
    ("INSERT", False, "runtime_effect", "Possible"),
    ("VALIDATE", False, "source_statement", "Verified"),
    ("COMMIT", True, "runtime_effect", "Possible"),
    ("EXIT", True, "branch_effect", "Conditional"),
    ("FIELDERROR", False, "source_statement", "Verified"),
    ("DELETEALL", True, "runtime_effect", "Possible"),
])
def test_unseen_source_operations_do_not_promote_runtime(
        operation, conditional, scope, expected):
    guard = ([{"condition": "Doc.Status = Doc.Status::Open",
               "required_branch": True}] if conditional else [])
    event = {"kind": "effect", "operation": operation, "line": 72,
             "source_file": "codeunit/Codeunit93127.txt",
             "source_sha256": "d" * 64,
             "source_line_verified": True, "path_predicates": guard}
    candidate = {"claim_id": operation, "scope": scope, **event}
    cfg = [{"status": "static_observations", "target": "Codeunit93127.DoWork",
            "events": [event]}]
    result = verify_static_claims([candidate], cfg)
    assert result["claims"][0]["status"] == expected
    assert not result["semantic_answer_verified"]


def test_unseen_private_source_semantic_gate_rejects_attestation_without_bytes():
    raw = b"OBJECT Codeunit 93128 Example\nIF Customer.Blocked THEN\n  ERROR(Text001);\n"
    sha = hashlib.sha256(raw).hexdigest()
    cases = [{"case_id": "unseen", "question": "Unexpected transaction rejection",
              "split": "holdout", "expected_intents": ["reverse_reasoning"],
              "expected_claims": ["checked-line"], "expected_abstain": False,
              "answer_generator_id": "test-generator"}]
    observed = [{"case_id": "unseen", "intents": ["reverse_reasoning"],
                 "verified_claim_ids": ["checked-line"],
                 "asserted_claim_ids": ["checked-line"], "abstained": False}]
    observed_sha = hashlib.sha256(json.dumps(
        observed[0], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    reviews = [{"case_id": "unseen", "observation_sha256": observed_sha,
                "reviewer_id": "test-independent-reviewer",
                "review_method": "independent_original_source_review",
                "verified_claim_ids": ["checked-line"],
                "abstention_correct": True, "semantic_alignment_verified": True,
                "source_proofs": [{
                    "claim_id": "checked-line",
                    "source_file": "private/codeunit/Codeunit93128.txt",
                    "source_sha256": sha,
                    "source_citation": "private/codeunit/Codeunit93128.txt:2-3",
                    "line_start": 2, "line_end": 3,
                    "expected_statement": "ERROR(Text001);",
                    "status": "independently_reviewed"}]}]
    review_sha = hashlib.sha256(json.dumps(
        reviews, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    args = dict(split="holdout", source_sha="pinned-commit",
                gold_sha256=validate_cases(cases),
                independent_reviews=reviews, review_sha256=review_sha)
    attested = evaluate(cases, observed, **args)
    assert attested["independent_semantic_accuracy"] == 1
    assert attested["accepted"] is False
    assert not attested["source_bytes_verified"]
    verified = evaluate(cases, observed, **args,
        original_source_bytes={"private/codeunit/Codeunit93128.txt": raw})
    assert verified["source_bytes_verified"]
    assert verified["accepted"] is False
    assert verified["holdout_portfolio_complete"] is False
    assert "holdout_requires_20_cases_8_domains_2_unanswerable_4_causal" in verified["acceptance_blockers"]
    assert verified["independent_review_status"] == "attested_not_runtime_verified"
    wrong = evaluate(cases, observed, **args,
        original_source_bytes={"private/codeunit/Codeunit93128.txt": b"tampered"})
    assert wrong["accepted"] is False
    assert wrong["independent_source_byte_audit"]["errors"]


def test_source_audit_requires_claim_bound_original_source_spans_and_negative_basis():
    from nav_ai.answer_quality_private_source_audit import audit_original_source_proofs
    raw = b"OBJECT Codeunit 93128 Example\nIF Customer.Blocked THEN\n  ERROR(Text001);\n"
    digest = hashlib.sha256(raw).hexdigest()
    positive = {"case_id": "positive", "source_proofs": [{
        "claim_id": "guarded-error",
        "source_file": "private/codeunit/Codeunit93128.txt",
        "source_sha256": digest,
        "source_citation": "private/codeunit/Codeunit93128.txt:2-3",
        "line_start": 2, "line_end": 3,
        "expected_statement": "ERROR(Text001);",
        "status": "independently_reviewed"}]}
    negative = {"case_id": "negative", "source_proofs": [],
                "abstention_basis": "Live database state is not present in static source."}
    result = audit_original_source_proofs(
        [positive, negative],
        {"private/codeunit/Codeunit93128.txt": raw},
        expected_claim_ids_by_case={"positive": {"guarded-error"}, "negative": set()},
        expected_cases={"positive", "negative"})
    assert result["all_source_proofs_verified"] is True
    unbound = {**positive, "source_proofs": [{
        **positive["source_proofs"][0], "claim_id": "unrelated"}]}
    bad = audit_original_source_proofs(
        [unbound], {"private/codeunit/Codeunit93128.txt": raw},
        expected_claim_ids_by_case={"positive": {"guarded-error"}},
        expected_cases={"positive"})
    assert bad["all_source_proofs_verified"] is False
    assert any(x["reason"] == "source_proof_claim_id_unbound" for x in bad["errors"])


def test_holdout_requires_at_least_twenty_cases_even_with_eight_domains():
    cases = []
    for i in range(10):
        cases.append({
            "case_id": f"c{i}", "question": f"Distinct question {i}",
            "split": "holdout", "expected_intents": (
                ["impact"] if i < 4 else ["entity_discovery"]),
            "expected_claims": ([] if i < 2 else [f"fact-{i}"]),
            "expected_abstain": i < 2, "domain": f"domain-{i % 8}",
            "answer_generator_id": "test-generator"})
    digest = validate_cases(cases)
    observations, reviews = [], []
    for case in cases:
        row = {"case_id": case["case_id"], "asserted_claim_ids": case["expected_claims"],
               "verified_claim_ids": case["expected_claims"],
               "abstained": case["expected_abstain"]}
        observations.append(row)
        reviews.append({
            "case_id": case["case_id"],
            "reviewer_id": "test-independent-reviewer",
            "review_method": "independent_original_source_review",
            "observation_sha256": hashlib.sha256(json.dumps(
                row, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
            "verified_claim_ids": case["expected_claims"],
            "abstention_correct": True, "semantic_alignment_verified": True,
            "answer_completeness_verified": True, "causal_reasoning_verified": True,
            "abstention_basis": "Static source cannot expose live runtime rows." if case["expected_abstain"] else None,
            "source_proofs": ([{"claim_id": case["expected_claims"][0],
                "source_file": "source.txt", "source_sha256": "a" * 64,
                "source_citation": "source.txt:1-1",
                "status": "independently_reviewed"}] if case["expected_claims"] else [])})
    review_sha = hashlib.sha256(json.dumps(
        reviews, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    result = evaluate(cases, observations, split="holdout", source_sha="a" * 40,
        gold_sha256=digest, independent_reviews=reviews, review_sha256=review_sha,
        source_generation_sha256="b" * 64)
    assert result["holdout_portfolio_complete"] is False
    assert "holdout_requires_20_cases_8_domains_2_unanswerable_4_causal" in result["acceptance_blockers"]
