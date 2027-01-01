"""Run actual pytest subprocess to prove original-source observation integration."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile


class PytestNavSourceRuntimeCoverageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "original-source.zip"
        self.source.write_bytes(b"synthetic C/AL original source only")

    def run_pytest(self, content):
        test = self.root / "test_probe.py"
        test.write_text(content)
        out = self.root / "observations"
        env = dict(os.environ)
        repository = Path(__file__).resolve().parents[1]
        env["PYTHONPATH"] = str(repository / "src")
        env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
        env["NAV_TEST_RUNTIME_SOURCE_FILES"] = json.dumps([str(self.source)])
        env["NAV_TEST_ORIGINAL_SOURCE_SHA256"] = hashlib.sha256(
            self.source.read_bytes()).hexdigest()
        env["NAV_TEST_RUNTIME_COVERAGE_DIR"] = str(out)
        result = subprocess.run([
            sys.executable, "-m", "pytest",
            "-p", "nav_history.pytest_nav_source_coverage",
            "-q", str(test),
        ], env=env, cwd=self.root, text=True, capture_output=True,
            timeout=40)
        self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
        files = sorted(out.glob("*.json"))
        self.assertEqual(len(files), 1, files)
        return json.loads(files[0].read_text())

    def test_pytest_actual_original_source_read_is_recorded(self):
        receipt = self.run_pytest(
            "from pathlib import Path\n"
            "def test_reads_original():\n"
            f"    assert Path({str(self.source)!r}).read_bytes()\n")
        self.assertEqual(len(receipt["observed_source_accesses"]), 1)
        self.assertFalse(receipt["safe_to_skip"])
        self.assertFalse(receipt["trace_completeness_proved"])
        self.assertNotIn(str(self.source), str(receipt))

    def test_pytest_observes_original_archive_member_read(self):
        with zipfile.ZipFile(self.source, "w") as archive:
            archive.writestr("nested/source.txt", "OBJECT Codeunit 12")
        receipt = self.run_pytest(
            "from zipfile import ZipFile\\n"
            "def test_zip_member():\\n"
            f"    with ZipFile({str(self.source)!r}) as archive:\\n"
            "        assert archive.read('nested/source.txt')\\n")
        self.assertEqual(len(receipt["observed_archive_member_accesses"]), 1)
        self.assertFalse(receipt["safe_to_skip"])
        self.assertNotIn("nested/source.txt", str(receipt))

    def test_pytest_no_observed_source_does_not_justify_skip(self):
        receipt = self.run_pytest(
            "def test_math():\n    assert 3 * 5 == 15\n")
        self.assertEqual(receipt["observed_source_accesses"], [])
        self.assertFalse(receipt["safe_to_skip"])
        self.assertFalse(receipt["trace_completeness_proved"])


if __name__ == "__main__":
    unittest.main()
