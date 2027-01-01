"""Independent old-vs-opt-in producer parity on real NAV fixture objects."""
import os
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from nav_ai.analysis.global_analysis_parallel import build_parallel_entrypoint_evidence
from scripts import validate_extended_entrypoints as validation


def fixture_source(object_id, expression=""):
    return (f"OBJECT Codeunit {object_id} Demo{object_id}\n"
            "  CODE\n"
            "    OnRun()\n"
            "    BEGIN\n"
            f"      {expression}\n"
            "    END;\n")


def make_graph(path, ids):
    with sqlite3.connect(path) as db:
        db.executescript("""
            CREATE TABLE objects (id INTEGER, node TEXT, type TEXT, name TEXT);
            CREATE TABLE procedures (node TEXT, object_node TEXT, name TEXT);
            CREATE TABLE edges (src TEXT, dst TEXT, kind TEXT);
        """)
        db.executemany("INSERT INTO objects VALUES (?, ?, ?, ?)", [
            (oid, f"Codeunit {oid}", "Codeunit", f"Demo{oid}")
            for oid in ids
        ])


class OriginalProducerParityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.ids = list(range(50000, 50006))
        self.archive = self.root / "datascrip-fixture.zip"
        self.graph = self.root / "depgraph.sqlite"
        make_graph(self.graph, self.ids)
        self._write_zip(None)

    def _write_zip(self, changed):
        with zipfile.ZipFile(self.archive, "w") as archive:
            archive.writestr("objects.txt", "\n".join(
                fixture_source(oid, "ERROR('changed');" if oid == changed else "")
                for oid in self.ids
            ))

    def test_global_full_cold_vs_unit_cold_warm_and_one_object_changed(self):
        def run(cache):
            environment = ({"NAV_GLOBAL_UNIT_CACHE": "1",
                            "NAV_GLOBAL_UNIT_CACHE_DIR": str(self.root / "global-unit")}
                           if cache else {})
            with mock.patch.dict(os.environ, environment, clear=False):
                if not cache:
                    os.environ.pop("NAV_GLOBAL_UNIT_CACHE", None)
                    os.environ.pop("NAV_GLOBAL_UNIT_CACHE_DIR", None)
                with sqlite3.connect(self.graph) as graph:
                    graph.row_factory = sqlite3.Row
                    result = build_parallel_entrypoint_evidence(
                        graph, [str(self.archive)], progress=lambda _: None)
            return result[:3]

        old = run(False)
        cold = run(True)
        warm = run(True)
        self.assertEqual(old, cold)
        self.assertEqual(old, warm)

        self._write_zip(self.ids[-1])
        modified_old = run(False)
        modified_cached = run(True)
        self.assertEqual(modified_old, modified_cached)
        self.assertNotEqual(old[0], {})  # non-empty source index, not mock output

    def test_cross_object_subscriber_publisher_relink_parity(self):
        publisher = (
            "OBJECT Codeunit 50000 Publisher\n"
            "  CODE\n"
            "    [IntegrationEvent(false,false)]\n"
            "    LOCAL PROCEDURE OnAfterPost()\n"
            "    BEGIN\n"
            "    END;\n"
        )
        subscriber = (
            "OBJECT Codeunit 50001 Subscriber\n"
            "  CODE\n"
            "    [EventSubscriber(ObjectType::Codeunit, Codeunit::50000, 'OnAfterPost', '', false, false)]\n"
            "    LOCAL PROCEDURE HandleEvent()\n"
            "    BEGIN\n"
            "    END;\n"
        )
        with zipfile.ZipFile(self.archive, "w") as archive:
            archive.writestr("objects.txt", "\n".join(
                (publisher if oid == self.ids[0] else
                 subscriber if oid == self.ids[1] else
                 fixture_source(oid))
                for oid in self.ids
            ))

        def analyze(unit):
            with mock.patch.dict(
                os.environ,
                {"NAV_GLOBAL_UNIT_CACHE": "1",
                 "NAV_GLOBAL_UNIT_CACHE_DIR": str(self.root / "cross-unit")}
                if unit else {},
            ):
                if not unit:
                    os.environ.pop("NAV_GLOBAL_UNIT_CACHE", None)
                    os.environ.pop("NAV_GLOBAL_UNIT_CACHE_DIR", None)
                with sqlite3.connect(self.graph) as graph:
                    graph.row_factory = sqlite3.Row
                    return build_parallel_entrypoint_evidence(
                        graph, [str(self.archive)], progress=lambda _: None)[:3]

        original = analyze(False)
        optin = analyze(True)
        repeated = analyze(True)
        self.assertEqual(original, optin)
        self.assertEqual(original, repeated)
        self.assertTrue(original[2]["event_subscribers"])
        self.assertTrue(original[2]["event_publishers"])
        self.assertTrue(original[2]["event_subscribers"][0]["publisher_declaration_found"])

        # The separate Extended Validation producer must also preserve
        # cross-object publisher/subscriber linkage after worker aggregation.
        items = [
            (f"Codeunit{oid}.txt", f"Codeunit{oid}.txt",
             publisher if oid == self.ids[0] else
             subscriber if oid == self.ids[1] else fixture_source(oid))
            for oid in self.ids
        ]
        validation._CACHE_OBJECT_LINE_OFFSETS.clear()

        def extended_extract(unit):
            with mock.patch.dict(
                os.environ, {"NAV_EXTENDED_UNIT_CACHE": "1"} if unit else {},
            ):
                if not unit:
                    os.environ.pop("NAV_EXTENDED_UNIT_CACHE", None)
                output, _metrics = validation._parallel_extended_extract(
                    items, self.graph, {}, {},
                    self.root / ("extended-cross-unit" if unit else "extended-cross-legacy"),
                )
                return output

        old_extended = extended_extract(False)
        new_extended = extended_extract(True)
        warmed_extended = extended_extract(True)
        self.assertEqual(old_extended, new_extended)
        self.assertEqual(old_extended, warmed_extended)
        self.assertTrue(old_extended["event_subscribers"])
        self.assertTrue(old_extended["event_subscribers"][0]["publisher_declaration_found"])

    def test_extended_full_vs_unit_cold_and_warm_same_source(self):
        items = [
            (f"Codeunit{oid}.txt", f"Codeunit{oid}.txt", fixture_source(oid))
            for oid in self.ids
        ]
        validation._CACHE_OBJECT_LINE_OFFSETS.clear()
        def extract(unit):
            with mock.patch.dict(
                os.environ, {"NAV_EXTENDED_UNIT_CACHE": "1"} if unit else {},
                clear=False,
            ):
                if not unit:
                    os.environ.pop("NAV_EXTENDED_UNIT_CACHE", None)
                result, _ = validation._parallel_extended_extract(
                    items, self.graph, {}, {},
                    self.root / ("extended-unit" if unit else "extended-legacy"),
                )
            return result
        old = extract(False)
        new = extract(True)
        warm = extract(True)
        self.assertEqual(old, new)
        self.assertEqual(old, warm)
