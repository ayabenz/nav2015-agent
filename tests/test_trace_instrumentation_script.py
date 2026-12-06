from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


class TraceInstrumentationScriptTests(unittest.TestCase):
    def test_instruments_analysis_implementation_not_compatibility_wrapper(self) -> None:
        script = REPOSITORY_ROOT / "scripts" / "apply_trace_instrumentation.py"
        implementation = (
            REPOSITORY_ROOT
            / "src"
            / "nav_ai"
            / "analysis"
            / "source_discovery.py"
        )
        wrapper = REPOSITORY_ROOT / "src" / "nav_ai" / "source_discovery.py"

        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            target = root / "src" / "nav_ai" / "analysis" / "source_discovery.py"
            target.parent.mkdir(parents=True)
            shutil.copy2(implementation, target)

            wrapper_target = root / "src" / "nav_ai" / "source_discovery.py"
            wrapper_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(wrapper, wrapper_target)
            original_wrapper = wrapper_target.read_text(encoding="utf-8")

            copied_script = root / "scripts" / "apply_trace_instrumentation.py"
            copied_script.parent.mkdir(parents=True)
            shutil.copy2(script, copied_script)

            result = subprocess.run(
                [sys.executable, str(copied_script)],
                cwd=root,
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            instrumented = target.read_text(encoding="utf-8")
            self.assertIn("CALL GRAPH NODE START:", instrumented)
            self.assertIn("CALL GRAPH BFS COMPLETE:", instrumented)
            self.assertIn("PHASE START: source catalog", instrumented)
            self.assertEqual(
                wrapper_target.read_text(encoding="utf-8"),
                original_wrapper,
            )

    def test_reports_missing_or_changed_anchors_without_partial_write(self) -> None:
        script = REPOSITORY_ROOT / "scripts" / "apply_trace_instrumentation.py"

        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            target = root / "src" / "nav_ai" / "analysis" / "source_discovery.py"
            target.parent.mkdir(parents=True)
            target.write_text("# deliberately incompatible source\\n", encoding="utf-8")
            copied_script = root / "scripts" / "apply_trace_instrumentation.py"
            copied_script.parent.mkdir(parents=True)
            shutil.copy2(script, copied_script)

            result = subprocess.run(
                [sys.executable, str(copied_script)],
                cwd=root,
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Instrumentation anchor mismatch (0)", result.stderr)
            self.assertEqual(
                target.read_text(encoding="utf-8"),
                "# deliberately incompatible source\\n",
            )


if __name__ == "__main__":
    unittest.main()
