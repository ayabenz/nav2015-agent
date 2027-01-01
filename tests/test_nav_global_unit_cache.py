"""Opt-in parallel Global Analysis source-unit cache and context invalidation."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from nav_ai.analysis import global_analysis_parallel as global_analysis


class GlobalUnitCacheTests(unittest.TestCase):
    def test_unit_hash_does_not_depend_on_python_set_order(self):
        left = {"tables": {2, 1}, "queries": {7: {"B", "A"}}}
        right = {"queries": {7: {"A", "B"}}, "tables": {1, 2}}
        self.assertEqual(
            global_analysis._canonical_cache_context(left),
            global_analysis._canonical_cache_context(right),
        )

    def test_only_changed_source_unit_recomputed_with_same_shared_context(self):
        source = [
            ("Codeunit1", "Unit1", "OBJECT Codeunit 1 Unit1"),
            ("Codeunit2", "Unit2", "OBJECT Codeunit 2 Unit2"),
        ]
        extended_keys = (
            "typed_variable_calls", "dynamic_run_targets",
            "event_subscribers", "event_publishers",
            "job_queue_evidence", "table_field_triggers",
        )
        calls = []

        def discovery(*, source_items, **_):
            calls.append(source_items[0][0])
            return {"entries": [], "semantics": {"source": True},
                    "entrypoint_count": 0}

        def bodies(*, source_items, **_):
            return {"entries": [], "semantics": {"body": True},
                    "entry_body_count": 0}

        def extended(*, source_items, **_):
            return {**{key: [] for key in extended_keys},
                    "semantics": {"extended": True}}

        with tempfile.TemporaryDirectory() as folder:
            with mock.patch.object(global_analysis, "discover_source_entrypoints",
                                   side_effect=discovery), mock.patch.object(
                    global_analysis, "discover_entrypoint_bodies",
                    side_effect=bodies), mock.patch.object(
                    global_analysis, "discover_extended_entrypoints",
                    side_effect=extended):
                baseline = global_analysis._global_unit_results(
                    source, object(), {}, {}, folder, "a" * 64)
                self.assertEqual(len(calls), 2)
                unchanged = global_analysis._global_unit_results(
                    source, object(), {}, {}, folder, "a" * 64)
                self.assertEqual(baseline, unchanged)
                self.assertEqual(len(calls), 2)

                newer = [source[0], ("Codeunit2", "Unit2", "changed code")]
                global_analysis._global_unit_results(
                    newer, object(), {}, {}, folder, "a" * 64)
                self.assertEqual(calls[-1], "Codeunit2")
                self.assertEqual(len(calls), 3)

                global_analysis._global_unit_results(
                    newer, object(), {}, {}, folder, "b" * 64)
                self.assertEqual(len(calls), 5)

    def test_invalid_cached_payload_is_recomputed(self):
        sample = [("Table1", "Table1", "OBJECT Table 1")]
        keys = ("typed_variable_calls", "dynamic_run_targets", "event_subscribers",
                "event_publishers", "job_queue_evidence", "table_field_triggers")
        with tempfile.TemporaryDirectory() as folder:
            with mock.patch.object(global_analysis, "discover_source_entrypoints",
                                   return_value={"entries": [], "semantics": {}}) as counter, mock.patch.object(
                    global_analysis, "discover_entrypoint_bodies",
                    return_value={"entries": [], "semantics": {}}), mock.patch.object(
                    global_analysis, "discover_extended_entrypoints",
                    return_value={**{key: [] for key in keys}, "semantics": {}}):
                global_analysis._global_unit_results(
                    sample, object(), {}, {}, folder, "d" * 64)
                cached = next(Path(folder).glob("*.json"))
                cached.write_text("{}")
                global_analysis._global_unit_results(
                    sample, object(), {}, {}, folder, "d" * 64)
                self.assertEqual(counter.call_count, 2)


if __name__ == "__main__":
    unittest.main()
