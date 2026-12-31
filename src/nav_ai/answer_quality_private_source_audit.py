"""Private original-source audit for independently reviewed NAV answer gold.

Every expected claim must map to at least one reviewer-selected source span.
Negative/abstention cases require an explicit source-scope rationale and must
not fabricate a positive source citation. This verifies bytes and claim links,
not the semantic inference made by the reviewer.
"""
from __future__ import annotations

import hashlib
from collections.abc import Mapping


def audit_original_source_proofs(
    reviews: list[Mapping],
    source_bytes: Mapping[str, bytes],
    *,
    expected_claim_ids_by_case: Mapping[str, set[str]] | None = None,
    expected_cases: set[str] | None = None,
) -> dict:
    """Verify exact source bytes and one-or-more evidence spans per gold claim."""
    expected_claim_ids_by_case = expected_claim_ids_by_case or {}
    expected_cases = expected_cases or set(expected_claim_ids_by_case)
    by_case = {}
    errors, audited = [], []
    for review in reviews:
        case_id = review.get("case_id")
        if not isinstance(case_id, str) or not case_id or case_id in by_case:
            errors.append({"case_id": case_id, "reason": "invalid_or_duplicate_review"})
            continue
        by_case[case_id] = review
    for missing in sorted(expected_cases - set(by_case)):
        errors.append({"case_id": missing, "reason": "independent_review_missing"})
    for case_id in sorted(expected_cases & set(by_case)):
        review = by_case[case_id]
        expected_claims = set(expected_claim_ids_by_case.get(case_id, set()))
        proofs = review.get("source_proofs")
        if not isinstance(proofs, list):
            errors.append({"case_id": case_id, "reason": "source_proofs_not_list"})
            continue
        if not expected_claims:
            if proofs:
                errors.append({"case_id": case_id, "reason": "unexpected_positive_proofs_for_abstention"})
                continue
            basis = review.get("abstention_basis")
            if not isinstance(basis, str) or not basis.strip():
                errors.append({"case_id": case_id, "reason": "abstention_basis_missing"})
                continue
            audited.append({"case_id": case_id, "proof_kind": "source_scope_abstention",
                            "source_span_present": False})
            continue
        covered = set()
        case_errors = False
        for proof in proofs:
            if not isinstance(proof, Mapping):
                errors.append({"case_id": case_id, "reason": "invalid_source_proof"})
                case_errors = True
                continue
            claim_id = proof.get("claim_id")
            if not isinstance(claim_id, str) or claim_id not in expected_claims:
                errors.append({"case_id": case_id, "reason": "source_proof_claim_id_unbound",
                               "claim_id": claim_id})
                case_errors = True
                continue
            source_file = proof.get("source_file")
            raw = source_bytes.get(source_file)
            if type(raw) is not bytes:
                errors.append({"case_id": case_id, "reason": "source_not_mounted",
                               "source_file": source_file, "claim_id": claim_id})
                case_errors = True
                continue
            computed = hashlib.sha256(raw).hexdigest()
            if computed != proof.get("source_sha256"):
                errors.append({"case_id": case_id, "reason": "source_hash_mismatch",
                               "source_file": source_file, "claim_id": claim_id})
                case_errors = True
                continue
            try:
                source_text = raw.decode(proof.get("encoding", "utf-8"))
            except (UnicodeError, LookupError, TypeError):
                errors.append({"case_id": case_id, "reason": "source_encoding_invalid",
                               "claim_id": claim_id})
                case_errors = True
                continue
            first, last = proof.get("line_start"), proof.get("line_end")
            lines = source_text.splitlines()
            if (type(first) is not int or type(last) is not int
                    or not 1 <= first <= last <= len(lines)):
                errors.append({"case_id": case_id, "reason": "invalid_source_line_span",
                               "claim_id": claim_id})
                case_errors = True
                continue
            excerpt = "\n".join(lines[first - 1:last])
            expected = proof.get("expected_statement")
            citation = proof.get("source_citation")
            if (not isinstance(expected, str) or not expected.strip()
                    or expected not in excerpt
                    or not isinstance(citation, str)
                    or not citation.endswith(f":{first}-{last}")
                    or str(source_file) not in citation
                    or proof.get("status") != "independently_reviewed"):
                errors.append({"case_id": case_id, "reason": "review_statement_or_citation_not_found",
                               "source_file": source_file, "claim_id": claim_id})
                case_errors = True
                continue
            covered.add(claim_id)
            audited.append({
                "case_id": case_id, "claim_id": claim_id,
                "source_file": source_file, "source_sha256": computed,
                "line_start": first, "line_end": last,
                "statement_digest_sha256": hashlib.sha256(
                    expected.encode("utf-8")).hexdigest(),
                "source_span_present": True,
                "semantic_alignment_independently_verified": False,
            })
        missing_claims = expected_claims - covered
        if missing_claims:
            errors.append({"case_id": case_id, "reason": "expected_claims_without_source_proof",
                           "claim_ids": sorted(missing_claims)})
            case_errors = True
    return {
        "status": "source_spans_verified" if audited and not errors else "incomplete",
        "audited_source_spans": audited,
        "errors": errors,
        "all_source_proofs_verified": bool(expected_cases) and bool(audited) and not errors,
        "claim_level_coverage_verified": bool(expected_cases) and bool(audited) and not errors,
        "semantic_answer_verified": False,
        "runtime_verified": False,
    }
