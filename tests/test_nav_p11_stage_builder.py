"""Focused P11 tests against real builder control flow, not only a helper gate."""
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/workflows"))
import build_knowledge_generation as build
from stage_nav_complete_generation import require_isolated_current_store


class StageWithIncrementalEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.candidate = {
            "schema": "nav-current-generation-candidate-v1",
            "candidate_sha256": "a" * 64,
            "source_snapshot": "b" * 40,
            "source_zip_sha256": "c" * 64,
            "stages": {},
            "evidence": {"native": "d" * 64, "semantic": "e" * 64},
            "activation_authorized": False,
            "semantic_answer_accuracy_verified": False,
        }

    def run_builder(self, include_semantic=True):
        manifest = {
            "snapshot": {"incremental_current_evidence_candidate": {
                "candidate_sha256": self.candidate["candidate_sha256"],
                "activation_authorized": False,
            }},
            "files": {
                "data/native.db": "d" * 64,
                **({"data/semantic.db": "e" * 64} if include_semantic else {}),
            },
        }

        class Store:
            def __init__(_, root):
                pass

            def validate(_, generation):
                return self.root / generation, manifest

        argv = [
            "build_knowledge_generation.py",
            "--store", str(self.root / "store"),
            "--receipt", str(self.root / "receipt.json"),
            "--incremental-gate-config", str(self.root / "input.json"),
        ]
        # Mock only expensive external infrastructure. Exercise genuine builder
        # ordering, manifest and required-role checks.
        import verify_nav_incremental_generation as verifier
        with mock.patch.object(sys, "argv", argv), mock.patch.object(
                verifier, "verify_staging_config", return_value=self.candidate
            ), mock.patch.object(build, "GenerationStore", Store), mock.patch.object(
                build, "stage_repository", return_value="f" * 64
            ) as stage, mock.patch.object(
                build, "refresh_search", return_value={"action": "reuse"}
            ), mock.patch.object(
                build, "verify_local_generation", return_value={"status": "passed"}
            ) as mcp:
            try:
                build.main()
                error = None
            except ValueError as exc:
                error = str(exc)
            return error, stage, mcp

    def test_complete_staged_evidence_is_bound_to_generation(self):
        error, stage, mcp = self.run_builder(include_semantic=True)
        self.assertIsNone(error)
        self.assertIs(stage.call_args.kwargs["incremental_attestation"], self.candidate)
        mcp.assert_called_once()
        receipt = json.loads((self.root / "receipt.json").read_text())
        self.assertEqual(receipt["incremental_staged_generation_sha256"], "a" * 64)

    def test_missing_semantic_evidence_fails_before_mcp_call(self):
        error, stage, mcp = self.run_builder(include_semantic=False)
        self.assertIn("not materialized", error)
        self.assertIn("semantic", error)
        mcp.assert_not_called()
        receipt = json.loads((self.root / "receipt.json").read_text())
        self.assertNotIn("incremental_staged_generation_sha256", receipt)


class StageRootIsolationTests(unittest.TestCase):
    def test_rejects_nested_or_ancestor_stores_without_external_access(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            evidence = root / "evidence"
            evidence.mkdir()
            for store in (root, evidence, evidence / "generation",
                          evidence / "generated" / "immutable"):
                with self.subTest(store=store), self.assertRaises(ValueError):
                    require_isolated_current_store(store, evidence, root)

    def test_allows_sibling_store_without_touching_active_data(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            evidence = root / "evidence"
            evidence.mkdir()
            store = root / "isolated-store"
            require_isolated_current_store(store, evidence, root)
            self.assertFalse(store.exists())


if __name__ == "__main__":
    unittest.main()
