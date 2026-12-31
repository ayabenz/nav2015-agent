"""P11 independent reviewed semantic/causal explanation evaluation.

Scores only independent reviewer judgments against pre-existing, source-backed
gold obligations. The candidate model cannot generate or grade its own gold.
This is a scoring boundary, not an AI answer evaluator or question router.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from collections.abc import Mapping

_REQUIRED_KINDS = frozenset({
    "variable_origin", "parameter_lineage", "call_explanation",
    "conditional_effect", "abstention",
})
_ALLOWED_VERDICTS = frozenset({"correct", "incorrect", "missing", "unsupported",
                               "appropriate_abstention", "inappropriate_abstention"})


def _digest(rows: list[dict]) -> str:
    return hashlib.sha256(json.dumps(rows, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def evaluate_independent_explanations(
    gold: list[dict], reviews: list[dict], *,
    gold_digest: str, candidate_commit: str,
    cohort: str, min_questions: int = 40,
) -> dict:
    """Evaluate *reviewer-observed* claims; don't infer truth from citations.

    Each gold question has source-backed obligations independently authored
    before exposure to candidate output. Each review is made externally using
    those obligations, not computed by the candidate's response itself.
    A successful technical contract is not an acceptance verdict.
    """
    if cohort not in {"development", "regression", "untouched_holdout"}:
        raise ValueError("Unknown evaluation cohort")
    if not isinstance(gold, list) or not gold or _digest(gold) != gold_digest:
        raise ValueError("Gold inventory absent or digest mismatch")
    if not candidate_commit or len(candidate_commit) != 40 or any(
        ch not in "0123456789abcdef" for ch in candidate_commit):
        raise ValueError("Exact candidate code commit SHA required")
    if not isinstance(reviews, list):
        raise ValueError("Reviewer judgments must be a list")
    question_ids = []
    expected = {}
    for question in gold:
        if not isinstance(question, Mapping):
            raise ValueError("Invalid independent gold question")
        qid = question.get("question_id")
        if (not isinstance(qid, str) or not qid or qid in question_ids
                or not question.get("expected_answer_independent")
                or question.get("gold_generated_from_candidate") is not False
                or question.get("source_reviewed_independently") is not True
                or not isinstance(question.get("obligations"), list)
                or not question["obligations"]):
            raise ValueError("Gold must be independently reviewed and unique")
        question_ids.append(qid)
        ids = set()
        for entry in question["obligations"]:
            key = entry.get("id")
            if (not isinstance(key, str) or not key or key in ids
                    or entry.get("kind") not in _REQUIRED_KINDS):
                raise ValueError("Invalid or duplicate expected explanation obligation")
            ids.add(key)
            expected[(qid, key)] = entry["kind"]
    review_map = {}
    for item in reviews:
        if not isinstance(item, Mapping):
            raise ValueError("Invalid independent judgment")
        key = (item.get("question_id"), item.get("obligation_id"))
        if (key not in expected or key in review_map
                or item.get("verdict") not in _ALLOWED_VERDICTS
                or (item.get("verdict") == "appropriate_abstention"
                    and expected.get(key) != "abstention")
                or (item.get("verdict") == "correct"
                    and expected.get(key) == "abstention")
                or item.get("independent_reviewer") is not True
                or item.get("candidate_created_review") is not False):
            raise ValueError("Incomplete provenance or invalid independent review")
        review_map[key] = item["verdict"]
    if set(review_map) != set(expected):
        raise ValueError("Every gold obligation must receive an independent judgment")

    per_kind = {}
    for kind in sorted(_REQUIRED_KINDS):
        keys = [k for k, entry_kind in expected.items() if entry_kind == kind]
        if not keys:
            continue
        verdicts = Counter(review_map[k] for k in keys)
        correct = verdicts["correct"] + verdicts["appropriate_abstention"]
        per_kind[kind] = {
            "total": len(keys), "correct": correct,
            "accuracy": correct / len(keys),
            "unsupported": verdicts["unsupported"],
            "missing": verdicts["missing"],
        }
    totals = Counter(review_map.values())
    accurate = totals["correct"] + totals["appropriate_abstention"]
    questions = len(question_ids)
    # A caller cannot lower the acceptance gate below forty by changing a
    # runtime argument. Cohort identity and reviewer provenance remain external.
    eligible = (cohort == "untouched_holdout"
                and questions >= max(40, min_questions))
    unsupported = totals["unsupported"]
    # A question is correctly explained only when *all* its independent
    # obligations pass. Obligation accuracy alone can conceal a fatally
    # incomplete multi-hop explanation.
    per_question = {}
    for qid in question_ids:
        judgments = [review_map[key] for key in expected if key[0] == qid]
        per_question[qid] = {
            "obligations": len(judgments),
            "fully_correct": all(v in {"correct", "appropriate_abstention"}
                                 for v in judgments),
            "has_unsupported": "unsupported" in judgments,
            "has_missing": "missing" in judgments,
        }
    fully_correct_questions = sum(
        row["fully_correct"] for row in per_question.values())
    abstention_keys = [key for key, kind in expected.items()
                       if kind == "abstention"]
    abstention_correct = sum(
        review_map[key] == "appropriate_abstention"
        for key in abstention_keys)
    # This is obligation accuracy, not automatically end-to-end business
    # semantic correctness. Full AQ acceptance needs more evidence.
    return {
        "evaluation": "independent_source_reviewed_explanation_obligations_v1",
        "candidate_commit": candidate_commit,
        "cohort": cohort, "question_count": questions,
        "gold_digest": gold_digest,
        "gold_provenance_validated": True,
        "reviewer_judgments_independent": True,
        "obligation_count": len(expected),
        "obligation_accuracy": accurate / len(expected),
        "fully_correct_question_count": fully_correct_questions,
        "fully_correct_question_rate": fully_correct_questions / questions,
        "question_level_accuracy_source": "independent_judgments_all_obligations",
        "abstention_obligation_count": len(abstention_keys),
        "abstention_accuracy": (
            abstention_correct / len(abstention_keys)
            if abstention_keys else None),
        "unsupported_claim_rate": unsupported / len(expected),
        "unsupported_claim_count": unsupported,
        "missing_obligation_count": totals["missing"],
        "per_kind": per_kind,
        "untouched_acceptance_eligible": eligible,
        "answer_quality_accepted": False,
        "reason": ("independent semantic answer acceptance requires additional "
                   "end-to-end question-level and original-source verification"),
    }


def gold_fingerprint(gold: list[dict]) -> str:
    """Fingerprint independently sealed gold for separate reviewer workflows."""
    return _digest(gold)
