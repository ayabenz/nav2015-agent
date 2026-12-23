"""Private original-source audit for independently reviewed NAV answer gold.

Do not add proprietary NAV exports or expected business answer mappings here.
The caller supplies immutable source bytes from a trusted private staging
mount and reviewer-authored exact span/quote attestations.
"""
from __future__ import annotations

import hashlib
from collections.abc import Mapping


def audit_original_source_proofs(reviews: list[Mapping],
                                 source_bytes: Mapping[str, bytes]) -> dict:
    """Confirm source SHA and exact numbered lines of independently cited claims.

    This checks source provenance and literal statement identity, not semantic
    inference. The independent reviewer is still responsible for the meaning
    and completeness of each expected answer.
    """
    audited, errors = [], []
    for review in reviews:
        case_id = review.get("case_id")
        proofs = review.get("source_proofs", [])
        if not isinstance(proofs, list) or not proofs:
            errors.append({"case_id": case_id, "reason": "missing_source_proofs"})
            continue
        for proof in proofs:
            source_file = proof.get("source_file")
            raw = source_bytes.get(source_file)
            if type(raw) is not bytes:
                errors.append({"case_id": case_id, "reason": "source_not_mounted",
                               "source_file": source_file})
                continue
            computed = hashlib.sha256(raw).hexdigest()
            if computed != proof.get("source_sha256"):
                errors.append({"case_id": case_id, "reason": "source_hash_mismatch",
                               "source_file": source_file})
                continue
            try:
                text = raw.decode(proof.get("encoding", "utf-8"))
            except (UnicodeError, LookupError, TypeError):
                errors.append({"case_id": case_id, "reason": "source_encoding_invalid"})
                continue
            first, last = proof.get("line_start"), proof.get("line_end")
            lines = text.splitlines()
            if (type(first) is not int or type(last) is not int
                    or not 1 <= first <= last <= len(lines)):
                errors.append({"case_id": case_id, "reason": "invalid_source_line_span"})
                continue
            excerpt = "\n".join(lines[first - 1:last])
            expected = proof.get("expected_statement")
            if not isinstance(expected, str) or not expected.strip() or expected not in excerpt:
                errors.append({"case_id": case_id, "reason": "review_statement_not_found"})
                continue
            audited.append({
                "case_id": case_id, "source_file": source_file,
                "source_sha256": computed, "line_start": first, "line_end": last,
                "statement_digest_sha256": hashlib.sha256(
                    expected.encode("utf-8")).hexdigest(),
                "source_span_present": True,
                "semantic_alignment_independently_verified": False,
            })
    return {
        "status": "source_spans_verified" if audited and not errors else "incomplete",
        "audited_source_spans": audited,
        "errors": errors,
        "all_source_proofs_verified": bool(audited) and not errors,
        "semantic_answer_verified": False,
        "runtime_verified": False,
    }
