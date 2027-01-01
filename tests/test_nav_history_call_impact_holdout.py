"""Untouched P3 cross-domain original-source static CALL impact evaluation.

Independent expected caller identities are authored before model retrieval and
cannot be derived from the graph algorithm. Distinct object IDs/names are test
data only; production code never recognizes them specially.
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

DOMAINS = (
    "Sales", "Purchase", "Inventory", "Warehouse", "Transfer",
    "Finance", "Manufacturing", "Custom",
)


def _obj(number, name, procedure, body, var=""):
    return (f"OBJECT Codeunit {number} {name}\n{{\n"
            "  OBJECT-PROPERTIES\n  {\n   Date=01/01/26;\n  }\n"
            "  CODE\n  {\n" + var +
            f" PROCEDURE {procedure}();\n BEGIN\n  {body}\n END;\n"
            "}\n}\n")


def _zip(sources):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w") as z:
        for i, source in enumerate(sources):
            z.writestr(f"source-{i}.txt", source)
    return stream.getvalue()


class IndependentHistoricalCallHoldout(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dbpath = Path(tmp.name) / "history.sqlite"
        self.before, self.after = "1" * 40, "2" * 40
        initial, current = [], []
        self.expected = {}
        for i, domain in enumerate(DOMAINS):
            # Non-overlapping procedural identities and typed receivers across
            # eight domains, preserving original C/AL source bytes.
            core, middle, launcher, negative = (1200 + i*10 + k for k in (1, 2, 3, 4))
            target_method = f"Commit{domain}"
            middle_method = f"Apply{domain}"
            top_method = f"Start{domain}"
            core_body = _obj(core, domain+"Core", target_method, "MESSAGE('core');")
            mid_before = _obj(middle, domain+"Gateway", middle_method,
                              f"Target.{target_method}();",
                              f" VAR\n  Target@1000 : Codeunit {core};\n")
            mid_after = _obj(middle, domain+"Gateway", middle_method, "MESSAGE('disabled');",
                             f" VAR\n  Target@1000 : Codeunit {core};\n")
            upstream = _obj(launcher, domain+"Launcher", top_method,
                            f"Gateway.{middle_method}();",
                            f" VAR\n  Gateway@2000 : Codeunit {middle};\n")
            bad = _obj(negative, domain+"Decoy", "Audit",
                        f"MESSAGE('Target.{target_method}()'); // Target.{target_method}();",
                        f" VAR\n  Target@3000 : Codeunit 99999;\n")
            initial.extend((core_body, mid_before, upstream, bad))
            current.extend((core_body, mid_after, upstream, bad))
            self.expected[domain] = {
                "core": f"Codeunit{core}", "mid": f"Codeunit{middle}",
                "top": f"Codeunit{launcher}", "decoy": f"Codeunit{negative}",
                "procedure": target_method,
            }
        with sqlite3.connect(self.dbpath) as db:
            init_db(db)
            ingest_snapshot(db, self.before, None, "original", _zip(initial),
                            "2026-01-01", "independent", "baseline")
            ingest_snapshot(db, self.after, self.before, "changed", _zip(current),
                            "2026-02-01", "independent", "revision")
        env = mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(self.dbpath)})
        env.start()
        self.addCleanup(env.stop)

    def test_all_eight_domains_two_hop_independent_expected_paths(self):
        exact = 0
        for domain, expected in self.expected.items():
            result = trace_historical_call_impact(
                self.before, self.after, expected["core"], expected["procedure"],
                max_depth=2, max_candidates=40,
            )
            self.assertEqual(result["status"], "success", (domain, result))
            self.assertFalse(result["partial"], (domain, result))
            paths = {(x["caller_object"], x["callee_object"], x["depth"])
                     for x in result["before"]["edges"]}
            required = {(expected["mid"], expected["core"], 1),
                        (expected["top"], expected["mid"], 2)}
            self.assertEqual(paths, required, (domain, result))
            self.assertEqual(result["after"]["edges"], [], (domain, result))
            self.assertEqual(len(result["removed_call_paths"]), 2)
            self.assertFalse(result["runtime_executed"])
            self.assertFalse(result["dependency_effect_verified"])
            exact += 1
        self.assertEqual(exact, len(DOMAINS))

    def test_no_false_edges_from_decoys_or_wrong_typed_receiver(self):
        for domain, expected in self.expected.items():
            result = trace_historical_call_impact(
                self.before, self.after, expected["core"], expected["procedure"],
                max_depth=1,
            )
            self.assertEqual({x["caller_object"] for x in result["before"]["edges"]},
                             {expected["mid"]}, (domain, result))
            self.assertFalse(result["deployment_verified"])

    def test_bounded_candidates_report_partial_not_false_exhaustiveness(self):
        for domain, expected in self.expected.items():
            result = trace_historical_call_impact(
                self.before, self.after, expected["core"], expected["procedure"],
                max_depth=1, max_candidates=1,
            )
            self.assertEqual(result["status"], "success")
            self.assertTrue(result["partial"], domain)
            self.assertLessEqual(result["before"]["scanned_candidates"], 1)

if __name__ == "__main__":
    unittest.main()
