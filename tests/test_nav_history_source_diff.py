"""Independent Git-style NAV historical patch and changelog regressions.

Assertions compare the exact original source strings supplied by the test, not
the production diff calculator's claims. All fixtures are synthetic/isolated.
"""
import hashlib
import io
import os
import re
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.source_diff import get_nav_source_diff, get_nav_change_log


def archive(*sources):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w") as z:
        for i, source in enumerate(sources):
            z.writestr(f"unit-{i}.txt", source)
    return out.getvalue()


def codeunit(ident, process, other="MESSAGE('stable');", *, eol="\n"):
    source = (f"OBJECT Codeunit {ident} Demo\n{{\n  CODE\n  {{\n"
              f"    PROCEDURE Process();\n    BEGIN\n      {process}\n    END;\n"
              f"    PROCEDURE Other();\n    BEGIN\n      {other}\n    END;\n"
              "  }\n}\n")
    return source.replace("\n", eol)


class SourceDiffTests(unittest.TestCase):
    def setUp(self):
        scope = tempfile.TemporaryDirectory()
        self.addCleanup(scope.cleanup)
        self.path = Path(scope.name) / "hist.sqlite"
        self.first, self.second, self.third = "a"*40, "b"*40, "c"*40
        self.before = codeunit(731, "IF Qty > 0 THEN Posting.Execute();")
        self.after = codeunit(731, "IF Qty >= 0 THEN Posting.Execute();")
        self.added = codeunit(732, "MESSAGE('added');")
        with sqlite3.connect(self.path) as conn:
            init_db(conn)
            ingest_snapshot(conn, self.first, None, "zip-old",
                            archive(self.before), "2027-01-01", "author", "baseline")
            ingest_snapshot(conn, self.second, self.first, "zip-new",
                            archive(self.after, self.added), "2027-01-02", "author", "changed")
            ingest_snapshot(conn, self.third, self.second, "zip-last",
                            archive(self.added), "2027-01-03", "author", "remove")
        patch = mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(self.path)})
        patch.start()
        self.addCleanup(patch.stop)

    def test_original_source_unified_diff_has_real_headers_and_hunk(self):
        diff = get_nav_source_diff(self.first, self.second, "Codeunit731")
        self.assertEqual(diff["status"], "success", diff)
        self.assertEqual(diff["change_kind"], "modified")
        self.assertIn("--- a/Codeunit731\n", diff["unified_diff"])
        self.assertIn("+++ b/Codeunit731\n", diff["unified_diff"])
        self.assertIn("-      IF Qty > 0 THEN Posting.Execute();", diff["unified_diff"])
        self.assertIn("+      IF Qty >= 0 THEN Posting.Execute();", diff["unified_diff"])
        self.assertRegex(diff["unified_diff"], r"(?m)^@@ -\d+")
        self.assertEqual(diff["before"]["source_sha256"],
                         hashlib.sha256(self.before.encode()).hexdigest())
        self.assertEqual(diff["after"]["source_sha256"],
                         hashlib.sha256(self.after.encode()).hexdigest())
        self.assertFalse(diff["runtime_verified"])
        self.assertFalse(diff["deployment_verified"])

    def test_procedure_filter_preserves_object_absolute_line_numbers(self):
        diff = get_nav_source_diff(self.first, self.second, "Codeunit731",
                                   procedure="process", context_lines=1)
        self.assertEqual(diff["status"], "success", diff)
        self.assertIn("--- a/Codeunit731.process\n", diff["unified_diff"])
        self.assertIn("+      IF Qty >= 0 THEN Posting.Execute();", diff["unified_diff"])
        self.assertNotIn("PROCEDURE Other", diff["unified_diff"])
        old_lineno = self.before.splitlines().index("      IF Qty > 0 THEN Posting.Execute();") + 1
        hunk_line = next(line for line in diff["unified_diff"].splitlines()
                         if line.startswith("@@ "))
        self.assertLessEqual(int(re.search(r"@@ -(\d+)", hunk_line).group(1)), old_lineno)
        self.assertGreater(diff["before_procedure_line"], 1)
        self.assertFalse(diff["truncated"])

    def test_diff_pagination_reassembles_exact_patch_not_guess(self):
        full = get_nav_source_diff(self.first, self.second, "Codeunit731")
        prefix = get_nav_source_diff(self.first, self.second, "Codeunit731",
                                     offset=0, max_chars=200)
        if not prefix["truncated"]:
            self.assertEqual(prefix["unified_diff"], full["unified_diff"])
        else:
            second = get_nav_source_diff(self.first, self.second, "Codeunit731",
                                         offset=prefix["next_offset"], max_chars=12000)
            self.assertEqual(prefix["unified_diff"] + second["unified_diff"],
                             full["unified_diff"])
            self.assertIsNone(second["next_offset"])

    def test_added_and_removed_objects_are_full_source_patches(self):
        added = get_nav_source_diff(self.first, self.second, "Codeunit732")
        removed = get_nav_source_diff(self.second, self.third, "Codeunit731")
        self.assertEqual(added["change_kind"], "added")
        self.assertEqual(removed["change_kind"], "removed")
        self.assertIsNone(added["before"]["source_sha256"])
        self.assertIn("+OBJECT Codeunit 732 Demo", added["unified_diff"])
        self.assertIn("-OBJECT Codeunit 731 Demo", removed["unified_diff"])

    def test_unchanged_object_and_missing_procedure(self):
        same = get_nav_source_diff(self.second, self.second, "Codeunit731")
        self.assertEqual(same["unified_diff"], "")
        self.assertEqual(same["change_kind"], "unchanged")
        missing = get_nav_source_diff(self.first, self.second, "Codeunit731",
                                      procedure="Unknown")
        self.assertEqual(missing["error"]["code"], "NAV_HISTORY_PROCEDURE_NOT_FOUND")

    def test_list_changes_excludes_initial_baseline_and_orders_by_snapshot(self):
        result = get_nav_change_log(limit=10)
        self.assertEqual(result["status"], "success", result)
        self.assertEqual(len(result["entries"]), 3, result)
        self.assertEqual(result["entries"][0]["commit_sha"], self.third)
        self.assertTrue(all(not row["baseline"] for row in result["entries"]))
        self.assertTrue(all(row["parent_commit"] for row in result["entries"]))
        self.assertTrue(all(row["before_source_sha256"] or row["after_source_sha256"]
                            for row in result["entries"]))

    def test_log_object_filter_and_embedded_source_patch(self):
        response = get_nav_change_log(object_key="Codeunit731", include_diff=True,
                                      limit=2, context_lines=1)
        self.assertEqual(response["status"], "success", response)
        self.assertEqual(len(response["entries"]), 2)
        self.assertEqual(response["entries"][0]["diff"]["change_kind"], "removed")
        self.assertIn("IF Qty >= 0", response["entries"][1]["diff"]["unified_diff"])
        self.assertFalse(response["entries"][0]["diff"]["deployment_verified"])

    def test_log_pagination_and_validation_fails_closed(self):
        one = get_nav_change_log(limit=1)
        self.assertEqual(one["returned"], 1)
        self.assertTrue(one["truncated"])
        nxt = get_nav_change_log(limit=1, offset=one["next_offset"])
        self.assertNotEqual(one["entries"][0]["object_key"] + one["entries"][0]["commit_sha"],
                            nxt["entries"][0]["object_key"] + nxt["entries"][0]["commit_sha"])
        self.assertEqual(get_nav_change_log(include_diff=True)["error"]["code"],
                         "NAV_HISTORY_ARGUMENT")
        self.assertEqual(get_nav_change_log(object_key="Codeunit731", include_diff=True,
                                            limit=6)["error"]["code"], "NAV_HISTORY_ARGUMENT")

    def test_missing_snapshot_and_invalid_object_do_not_guess(self):
        unknown = get_nav_source_diff("f"*40, self.second, "Codeunit731")
        self.assertEqual(unknown["error"]["code"], "NAV_HISTORY_SNAPSHOT_NOT_FOUND")
        bad = get_nav_source_diff(self.first, self.second,
                                  "Codeunit731; DROP TABLE changes")
        self.assertEqual(bad["error"]["code"], "NAV_HISTORY_ARGUMENT")
        missing = get_nav_source_diff(self.first, self.second, "Codeunit999")
        self.assertEqual(missing["error"]["code"], "NAV_HISTORY_OBJECT_NOT_FOUND")

    def test_hash_tampering_detected_without_trusting_index(self):
        with sqlite3.connect(self.path) as conn:
            conn.execute("UPDATE object_versions SET source_data=? "
                         "WHERE source_sha256=?", (b"altered bytes",
                            hashlib.sha256(self.after.encode()).hexdigest()))
        result = get_nav_source_diff(self.first, self.second, "Codeunit731")
        self.assertEqual(result["error"]["code"], "NAV_HISTORY_INTEGRITY_ERROR")

    def test_byte_only_line_ending_change_has_explicit_warning(self):
        extra = "d"*40
        crlf = codeunit(731, "IF Qty >= 0 THEN Posting.Execute();", eol="\r\n")
        with sqlite3.connect(self.path) as db:
            ingest_snapshot(db, extra, self.third, "zip-crlf",
                            archive(crlf, self.added), "2027-01-04", "author", "eol")
        result = get_nav_source_diff(self.second, extra, "Codeunit731")
        self.assertEqual(result["status"], "success", result)
        self.assertTrue(result["byte_change_without_visible_hunk"])
        self.assertEqual(result["unified_diff"], "")
        self.assertEqual(result["change_kind"], "modified")

if __name__ == "__main__":
    unittest.main()
