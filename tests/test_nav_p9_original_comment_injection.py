"""Cross-platform C/AL line-ending regression for non-mutating source simulation."""
import tempfile
import unittest
import zipfile
from pathlib import Path

from scripts.workflows.verify_nav_p9_original_symbol_parity import inject_one_comment


class OriginalNavCommentInjectionTests(unittest.TestCase):
    def test_windows_crlf_preserves_source_line_offsets(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            original = root / "old.zip"
            new = root / "new.zip"
            body = (
                "OBJECT Codeunit 60111 Fixture\r\n"
                "{\r\n  CODE\r\n  {\r\n"
                "    PROCEDURE DoWork()\r\n    BEGIN\r\n"
                "      MESSAGE('ok');\r\n    END;\r\n  }\r\n}\r\n"
            ).encode("utf-8")
            with zipfile.ZipFile(original, "w") as archive:
                archive.writestr("one.cal", body)
            inject_one_comment(original, new)
            with zipfile.ZipFile(new) as archive:
                changed = archive.read("one.cal")
            self.assertNotEqual(changed, body)
            self.assertEqual(changed.count(b"\r\n"), body.count(b"\r\n"))
            self.assertIn(b"BEGIN // synthetic read-only cache proof\r\n", changed)


if __name__ == "__main__":
    unittest.main()
