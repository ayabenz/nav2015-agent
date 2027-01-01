"""Independent source-to-test negative proof cannot be forged via signed metadata."""
import hashlib
import hmac
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from src.nav_history.test_coverage_producer import (
    is_source_independent_by_closed_ast, produce_conservative_coverage,
    read_pinned_test_bytes,
)
from src.nav_history.test_impact import plan_nav_test_impact


class P10CoverageProofTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "tests").mkdir()
        self.pure = "tests/test_math.py"
        self.source = "tests/test_nav.py"
        (self.root / self.pure).write_text(
            "def test_arithmetic():\n    left = 2 + 3\n    assert left == 5\n"
        )
        (self.root / self.source).write_text(
            "from pathlib import Path\n"
            "def test_source_access():\n"
            "    assert Path('source.zip').read_bytes()\n"
        )
        self.tests = [self.pure, self.source]
        self.key = "trusted-independent-coverage-" + "z" * 44
        isolated = mock.patch.dict(os.environ, {
            "NAV_TEST_COVERAGE_ISOLATED_RUNNER": "1",
            "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
        })
        isolated.start()
        self.addCleanup(isolated.stop)
        self.impact = {
            "plan_sha256": "b" * 64,
            "impact": {"changed_objects": ["codeunit1"],
                       "affected_objects": [{"object": "codeunit1"}]},
            "current_object_sha256": {"codeunit1": "a" * 64},
            "requires_full_analysis": False,
        }

    def signed(self, receipt):
        return hashlib.sha256(json.dumps(
            receipt, sort_keys=True, separators=(",", ":")
        ).encode()).hexdigest()

    def test_producer_signs_only_independently_reproducible_static_nonaccess(self):
        report = produce_conservative_coverage(
            self.impact, self.tests, self.root, self.key
        )
        self.assertTrue(report["tests"][self.pure]["static_source_independence_proved"])
        self.assertFalse(report["tests"][self.source]["static_source_independence_proved"])
        self.assertTrue(report["tests"][self.source]["mandatory"])
        with mock.patch.dict("os.environ", {"NAV_TEST_COVERAGE_ATTESTATION_KEY": self.key}):
            selection = plan_nav_test_impact(
                self.impact, report, self.tests, self.root, self.signed(report)
            )
        self.assertEqual(selection["skipped"], [self.pure])
        self.assertEqual(selection["selected"], [self.source])

    def test_arbitrary_signed_empty_dependency_does_not_authorize_skip(self):
        report = produce_conservative_coverage(
            self.impact, self.tests, self.root, self.key
        )
        report["tests"][self.source]["static_source_independence_proved"] = True
        report["tests"][self.source]["dynamic_dependencies_resolved"] = True
        report["tests"][self.source]["mandatory"] = False
        body = {k: v for k, v in report.items() if k != "independent_attestation_sha256"}
        report["independent_attestation_sha256"] = hmac.new(
            self.key.encode(),
            json.dumps(body, sort_keys=True, separators=(",", ":")).encode(),
            hashlib.sha256,
        ).hexdigest()
        with mock.patch.dict("os.environ", {"NAV_TEST_COVERAGE_ATTESTATION_KEY": self.key}):
            selection = plan_nav_test_impact(
                self.impact, report, self.tests, self.root, self.signed(report)
            )
        self.assertEqual(selection["selected"], [self.source])
        self.assertEqual(selection["skipped"], [self.pure])

    def test_dynamic_call_import_or_fixture_blocks_skip(self):
        for source in (
            b"import nav_ai\n\ndef test_source():\n    assert 1\n",
            b"def test_call():\n    assert get_source()\n",
            b"def test_attribute():\n    assert thing.source == 3\n",
            b"def test_fixture(source):\n    assert source\n",
        ):
            self.assertFalse(is_source_independent_by_closed_ast(source))
        (self.root / "tests/conftest.py").write_text("def pytest_configure():\n    pass\n")
        report = produce_conservative_coverage(
            self.impact, self.tests, self.root, self.key
        )
        self.assertFalse(report["tests"][self.pure]["static_source_independence_proved"])

    def test_sparse_checkout_reads_immutable_test_blob_from_git(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(["git", "config", "user.name", "NAV test"], cwd=self.root, check=True)
        subprocess.run(["git", "config", "user.email", "nav-test@example.invalid"],
                       cwd=self.root, check=True)
        subprocess.run(["git", "add", "tests"], cwd=self.root, check=True)
        subprocess.run(["git", "commit", "-qm", "Pin independent test source"],
                       cwd=self.root, check=True)
        original = (self.root / self.pure).read_bytes()
        (self.root / self.pure).unlink()
        with mock.patch.dict(os.environ, {"NAV_SPARSE_TEST_SELECTION": "1"}):
            recovered = read_pinned_test_bytes(self.root, self.pure)
            self.assertEqual(recovered, original)
            report = produce_conservative_coverage(
                self.impact, self.tests, self.root, self.key
            )
            self.assertTrue(report["tests"][self.pure]["static_source_independence_proved"])
            with mock.patch.dict(os.environ, {
                "NAV_TEST_COVERAGE_ATTESTATION_KEY": self.key
            }):
                decision = plan_nav_test_impact(
                    self.impact, report, self.tests, self.root, self.signed(report)
                )
            self.assertEqual(decision["skipped"], [self.pure])

    def test_real_nav_test_inventory_conservatively_audited_without_question_maps(self):
        from scripts.select_nav_test_batch import GROUPS
        repository = Path(__file__).resolve().parents[1]
        paths = sorted({"tests/" + name
                        for group in GROUPS.values() for name in group})
        impact = {"plan_sha256": "e" * 64}
        report = produce_conservative_coverage(
            impact, paths, repository, self.key
        )
        self.assertEqual(set(report["tests"]), set(paths))
        safe = [name for name, proof in report["tests"].items()
                if proof["static_source_independence_proved"]]
        unknown = [name for name, proof in report["tests"].items()
                   if proof["mandatory"]]
        self.assertEqual(len(safe) + len(unknown), len(paths))
        print("P10_REAL_NAV_TEST_STATIC_PROOF_AUDIT",
              "total", len(paths), "source_independent", len(safe),
              "mandatory_unknown", len(unknown))

    def test_analyzer_change_requires_all_tests_in_explicit_scope(self):
        report = produce_conservative_coverage(
            self.impact, self.tests, self.root, self.key
        )
        changed = {**self.impact, "requires_full_analysis": True}
        with mock.patch.dict("os.environ", {"NAV_TEST_COVERAGE_ATTESTATION_KEY": self.key}):
            result = plan_nav_test_impact(
                changed, report, self.tests, self.root, self.signed(report)
            )
        self.assertEqual(set(result["selected"]), set(self.tests))
        self.assertEqual(result["skipped"], [])


if __name__ == "__main__":
    unittest.main()
