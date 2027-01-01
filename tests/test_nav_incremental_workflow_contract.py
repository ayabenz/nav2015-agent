"""Manual-only feature flag and cache scope integration contract regression.

These tests ensure the legacy validated behavior is unchanged by default.
They do not substitute for authenticated staged producer E2E.
"""
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


class IncrementalProducerWorkflowTests(unittest.TestCase):
    def test_extended_manual_optin_preserves_existing_verification_pipeline(self):
        text = (ROOT / ".github/workflows/nav-extended-entrypoint-validation.yml").read_text()
        parsed = yaml.load(text, Loader=yaml.BaseLoader)
        self.assertEqual(parsed["on"]["workflow_dispatch"]["inputs"]
                         ["unit_cache_mode"]["default"], "legacy")
        self.assertIn("unit_cache_mode:", text)
        self.assertIn("default: legacy", text)
        self.assertIn("NAV_EXTENDED_UNIT_CACHE:", text)
        self.assertIn("inputs.unit_cache_mode == 'verified-unit'", text)
        self.assertIn("Restore extended validation result", text)
        self.assertIn("Validate full Datascrip source with six-worker engine", text)
        self.assertIn("Write immutable Extended Validation attestation", text)
        self.assertIn("nav-extended-unit-experiment-", text)
        self.assertIn("nav-extended-unit-experiment-v1-", text)
        self.assertIn("if: success() && inputs.unit_cache_mode != 'verified-unit'", text)
        self.assertIn("Save isolated experimental unit extraction cache", text)
        self.assertIn("Verify and install fingerprint-matched symbol index and dependency graph", text)
        self.assertNotIn("schedule:", text)

    def test_global_manual_optin_preserves_full_reconciliation_and_evidence(self):
        text = (ROOT / ".github/workflows/datascrip-global-analysis.yml").read_text()
        self.assertIn("unit_cache_mode:", text)
        self.assertIn("default: legacy", text)
        self.assertIn("NAV_GLOBAL_UNIT_CACHE:", text)
        self.assertIn("inputs.unit_cache_mode == 'verified-unit'", text)
        self.assertIn("Restore immutable Global Analysis computation cache", text)
        self.assertIn("Save source-backed global unit cache after valid output", text)
        self.assertIn("Validate cached or freshly built Global Analysis outputs", text)
        self.assertIn("Write immutable artifact manifest and checksums", text)
        self.assertIn("nav-global-unit-experiment-", text)
        self.assertIn("if: inputs.unit_cache_mode != 'verified-unit'", text)
        self.assertIn("if: success() && inputs.unit_cache_mode != 'verified-unit' && inputs.dispatch_candidate_inventory != false", text)
        self.assertIn("Save source-backed global unit cache after valid output", text)
        self.assertNotIn("schedule:", text)


    def test_nav_test_manual_impact_requires_protected_independent_coverage(self):
        text = (ROOT / ".github/workflows/python-tests.yml").read_text()
        parsed = yaml.load(text, Loader=yaml.BaseLoader)
        self.assertIn("nav_impact_config", parsed["on"]["workflow_dispatch"]["inputs"])
        self.assertEqual(
            parsed["on"]["workflow_dispatch"]["inputs"]["nav_static_isolated"]["default"],
            "false",
        )
        self.assertIn("PYTEST_DISABLE_PLUGIN_AUTOLOAD:", text)
        self.assertIn("NAV_TEST_COVERAGE_ISOLATED_RUNNER:", text)
        self.assertEqual(
            parsed["on"]["workflow_dispatch"]["inputs"]["nav_runtime_coverage"]["default"],
            "false",
        )
        self.assertIn("nav_history.pytest_nav_source_coverage", text)
        self.assertIn("nav-test-source-observations", text)
        self.assertIn("NEVER authorizes test skips", text)
        self.assertIn("NAV_TEST_COVERAGE_ATTESTATION_KEY:", text)
        self.assertIn("secrets.NAV_TEST_COVERAGE_ATTESTATION_KEY", text)
        self.assertIn("select_nav_test_batch.py --source-impact-config", text)
        self.assertIn("NAV_SPARSE_TEST_SELECTION=1", text)

    def test_hardened_stages_source_bound_unit_generation_only_with_p11_gate(self):
        text = (ROOT / ".github/workflows/datascrip-candidate-inventory-hardened.yml").read_text()
        parsed = yaml.load(text, Loader=yaml.BaseLoader)
        inputs = parsed["on"]["workflow_dispatch"]["inputs"]
        self.assertIn("incremental_unit_config", inputs)
        self.assertIn("incremental_gate_config", inputs)
        self.assertEqual(inputs["incremental_unit_config"]["default"], "")
        self.assertIn("P9 producer requires complete P11 source/evidence preflight", text)
        self.assertIn("build_nav_incremental_units.py", text)
        self.assertIn("--incremental-unit-receipt", text)
        self.assertIn("--incremental-gate-config", text)
        self.assertIn("Reject local MCP receipt as production promotion evidence", text)
        self.assertIn("Validate immutable staged generation manifest and payload", text)


if __name__ == "__main__":
    unittest.main()
