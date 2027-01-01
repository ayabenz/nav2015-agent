"""P4 contract prevents green tool calls and citations from becoming QA acceptance.

No real AI answers or independent reviews are manufactured by this test.
All fixture answers are explicitly synthetic and must NOT be accepted.
"""
import os
import unittest
from unittest import mock

from src.nav_history.independent_history_qa import evaluate_historical_answers
from nav_ai.independent_explanation_evaluation import gold_fingerprint


def _gold(count=40):
    return [{
        "question_id": f"q{i:03d}",
        "question": f"What changed in historical source question {i}?",
        "expected_answer_independent": "Source-backed historical evidence required",
        "gold_generated_from_candidate": False,
        "source_reviewed_independently": True,
        "obligations": [{"id": "call", "kind": "call_explanation"}],
    } for i in range(count)]


def _answers(count=40):
    return [{
        "question_id": f"q{i:03d}",
        "answer": "Possible static change, not a runtime deployment claim",
        "candidate_commit": "b" * 40,
        "generated_by_model": True,
        "gold_used_as_model_input": False,
        "evidence_refs": [{
            "source_sha256": "a" * 64,
            "object_key": "Codeunit1",
        }],
        "original_source_independent_attestation": True,
        "attestation_generated_by_candidate": False,
    } for i in range(count)]


def _reviews(count=40):
    return [{
        "question_id": f"q{i:03d}",
        "obligation_id": "call",
        "verdict": "correct",
        "independent_reviewer": True,
        "candidate_created_review": False,
    } for i in range(count)]


class IndependentHistoricalQAGateTests(unittest.TestCase):
    def test_no_real_history_model_answers_cannot_pass(self):
        gold = _gold()
        result = evaluate_historical_answers(
            gold, [], [], expected_gold_sha256=gold_fingerprint(gold),
            candidate_commit="b"*40,
        )
        self.assertEqual(result["status"], "NOT_ACCEPTED")
        self.assertEqual(result["reason"], "missing_actual_ai_answer_transcripts")

    def test_only_few_questions_cannot_qualify_even_if_green(self):
        gold = _gold(5)
        result = evaluate_historical_answers(
            gold, _answers(5), _reviews(5),
            expected_gold_sha256=gold_fingerprint(gold),
            candidate_commit="b"*40,
        )
        self.assertEqual(result["status"], "NOT_ACCEPTED")

    def test_unattested_perfect_fabricated_results_must_not_pass(self):
        gold = _gold()
        with mock.patch.dict(os.environ, {
            "NAV_HISTORY_QA_REVIEW_ATTESTATION_KEY": "",
        }):
            result = evaluate_historical_answers(
                gold, _answers(), _reviews(),
                expected_gold_sha256=gold_fingerprint(gold),
                candidate_commit="b"*40,
            )
        self.assertEqual(result["status"], "NOT_ACCEPTED")
        self.assertFalse(result["external_review_attestation_verified"])
        self.assertEqual(result["question_level_accuracy"], 1.0)
        self.assertEqual(result["unsupported_claim_count"], 0)

    def test_unknown_gold_digest_and_unpinned_candidate_fail_closed(self):
        gold = _gold()
        with self.assertRaisesRegex(ValueError, "gold inventory mismatch"):
            evaluate_historical_answers(
                gold, [], [], expected_gold_sha256="0"*64,
                candidate_commit="b"*40,
            )
        with self.assertRaisesRegex(ValueError, "source commit"):
            evaluate_historical_answers(
                gold, [], [], expected_gold_sha256=gold_fingerprint(gold),
                candidate_commit="HEAD",
            )

    def test_non_model_generated_synthetic_transcript_rejected(self):
        gold = _gold()
        fake = _answers()
        fake[0]["generated_by_model"] = False
        with self.assertRaisesRegex(ValueError, "No independently produced AI answer"):
            evaluate_historical_answers(
                gold, fake, _reviews(),
                expected_gold_sha256=gold_fingerprint(gold),
                candidate_commit="b"*40,
            )

    def test_history_not_deployed_is_not_evidence_of_two_real_versions(self):
        gold = _gold()
        fake = _answers()
        for item in fake:
            item["evidence_refs"] = []
            item["original_source_independent_attestation"] = False
        with mock.patch.dict(os.environ, {
            "NAV_HISTORY_QA_REVIEW_ATTESTATION_KEY": "",
        }):
            result = evaluate_historical_answers(
                gold, fake, _reviews(),
                expected_gold_sha256=gold_fingerprint(gold),
                candidate_commit="b"*40,
            )
        self.assertFalse(result["original_source_independently_attested"])
        self.assertEqual(result["status"], "NOT_ACCEPTED")


if __name__ == "__main__":
    unittest.main()
