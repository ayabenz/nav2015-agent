"""Independent typed historical CALL graph regression.

All expected cross-object links are hand-authored from C/AL VAR declarations.
The engine may not treat source text or a graph edge as runtime execution.
"""
import io
import os
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.historical_call_impact import trace_historical_call_impact


def _archive(*sources: str):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        for index, item in enumerate(sources):
            z.writestr(f"object-{index}.txt", item)
    return data.getvalue()


def _unit(number: int, name: str, method: str, source: str,
          variables: str = "") -> str:
    return (f"OBJECT Codeunit {number} {name}\n{{\n"
            "  OBJECT-PROPERTIES\n  {\n   Date=01/01/26;\n  }\n"
            "  CODE\n  {\n" + variables +
            f" PROCEDURE {method}();\n BEGIN\n  {source}\n END;\n"
            "}\n}\n")


class HistoricalImpactIndependentTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.database = Path(self.tmp.name) / "history.sqlite"
        self.before = "a" * 40
        self.after = "b" * 40
        self.target = _unit(734, "OrderCore", "Execute", "MESSAGE('target');")
        self.caller = _unit(735, "OrderCaller", "Run", "Handler.Execute();",
                            " VAR\n  Handler@1000 : Codeunit 734;\n")
        self.upstream = _unit(736, "BatchLauncher", "Start", "Caller.Run();",
                              " VAR\n  Caller@2000 : Codeunit 735;\n")
        self.decoy = _unit(737, "Unrelated", "Audit",
                           "MESSAGE('Handler.Execute();'); // Handler.Execute();")
        self.wrong_type = _unit(738, "WrongReference", "Audit", "Handler.Execute();",
                                " VAR\n  Handler@2000 : Codeunit 999;\n")
        self.after_caller = _unit(735, "OrderCaller", "Run", "MESSAGE('no longer calls core');",
                                  " VAR\n  Handler@1000 : Codeunit 734;\n")
        with sqlite3.connect(self.database) as db:
            init_db(db)
            ingest_snapshot(db, self.before, None, "old-blob",
                            _archive(self.target, self.caller, self.upstream,
                                     self.decoy, self.wrong_type),
                            "2026-01-01", "test", "old source")
            ingest_snapshot(db, self.after, self.before, "new-blob",
                            _archive(self.target, self.after_caller, self.upstream,
                                     self.decoy, self.wrong_type),
                            "2026-02-01", "test", "caller removed")
        patch = mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(self.database)})
        patch.start()
        self.addCleanup(patch.stop)

    def _trace(self, **overrides):
        params = dict(before_commit=self.before, after_commit=self.after,
                      object_key="Codeunit734", procedure_name="Execute",
                      max_depth=2, max_candidates=40)
        params.update(overrides)
        return trace_historical_call_impact(**params)

    def test_underlying_call_binding_parser_diagnostics(self):
        from src.nav_ai.analysis.interprocedural import analyze_direct_call_bindings
        try:
            result = analyze_direct_call_bindings(
                self.caller, self.target, "Execute",
                caller_file="Codeunit735", callee_file="Codeunit734")
        except ValueError as exc:
            self.fail("Generic C/AL binding failure: " + str(exc)[:240])
        self.assertTrue(result["call_sites"], result)

    def test_two_hop_reverse_impact_from_removed_direct_caller(self):
        result = self._trace()
        self.assertEqual(result["status"], "success", result)
        found = {(e["caller_object"], e["callee_object"], e["depth"])
                 for e in result["before"]["edges"]}
        self.assertIn(("Codeunit735", "Codeunit734", 1), found, result)
        self.assertIn(("Codeunit736", "Codeunit735", 2), found)
        self.assertEqual(result["after"]["edges"], [])
        self.assertEqual(len(result["removed_call_paths"]), 2)
        self.assertFalse(result["runtime_executed"])
        self.assertFalse(result["deployment_verified"])
        self.assertFalse(result["dependency_effect_verified"])

    def test_known_callers_are_bound_to_original_source_provenance(self):
        result = self._trace(max_depth=1)
        self.assertEqual(result["status"], "success")
        self.assertEqual(len(result["before"]["edges"]), 1, result)
        edge = result["before"]["edges"][0]
        self.assertEqual(edge["caller_object"], "Codeunit735")
        self.assertEqual(edge["caller_procedure"], "Run")
        self.assertIn("Handler.Execute", edge["statement_excerpt"])
        self.assertEqual(len(edge["caller_source_sha256"]), 64)
        self.assertFalse(edge["business_impact_verified"])

    def test_comments_strings_and_wrong_typed_receiver_do_not_create_edges(self):
        result = self._trace(max_depth=1)
        self.assertEqual({e["caller_object"] for e in result["before"]["edges"]},
                         {"Codeunit735"}, result)
        self.assertEqual(result["after"]["edges"], [])

    def test_limited_candidate_search_must_flag_incomplete(self):
        limited = self._trace(max_candidates=1, max_depth=1)
        self.assertEqual(limited["status"], "success")
        self.assertTrue(limited["partial"])
        self.assertLessEqual(limited["before"]["scanned_candidates"], 1)

    def test_unindexed_snapshot_and_invalid_target_fail_closed(self):
        missing = self._trace(after_commit="c" * 40)
        self.assertEqual(missing["error"]["code"], "NAV_HISTORY_SNAPSHOT_NOT_FOUND")
        invalid = self._trace(object_key="Codeunit734; DROP TABLE changes")
        self.assertEqual(invalid["error"]["code"], "NAV_HISTORY_ARGUMENT")

    def test_tampered_caller_source_fails_verification(self):
        with sqlite3.connect(self.database) as db:
            sha = db.execute(
                "SELECT source_sha256 FROM snapshot_objects WHERE commit_sha=? AND object_key=?",
                (self.before, "Codeunit735"),
            ).fetchone()[0]
            db.execute("UPDATE object_versions SET source_data=? WHERE source_sha256=?",
                       (b"corrupted", sha))
        response = self._trace(max_depth=1)
        self.assertEqual(response["status"], "error")
        self.assertEqual(response["error"]["code"], "NAV_HISTORY_INTEGRITY_ERROR")


if __name__ == "__main__":
    unittest.main()
