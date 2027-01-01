"""Opt-in extended per-object cache: source and shared-graph fingerprints."""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import validate_extended_entrypoints as extended


class ExtendedUnitCacheTests(unittest.TestCase):
    def test_content_addressed_reuse_changes_only_one_object(self):
        with tempfile.TemporaryDirectory() as tmp:
            units = [
                ("Codeunit1", "Unit1", "OBJECT Codeunit 1 Unit 1"),
                ("Codeunit2", "Unit2", "OBJECT Codeunit 2 Unit 2"),
            ]
            calls = []

            def extractor(*, source_items, graph, shared_table_catalog,
                          shared_query_catalog, source_items_are_objects):
                calls.append(source_items[0][0])
                result = {key: [] for key in extended.EXTENDED_KEYS}
                result["semantics"] = {"original_source_only": True}
                return result

            with mock.patch.object(extended, "discover_extended_entrypoints",
                                   side_effect=extractor):
                initial = extended._extract_with_individual_cache(
                    units, object(), {}, {}, tmp, "a" * 64)
                self.assertEqual(len(calls), 2)
                repeated = extended._extract_with_individual_cache(
                    units, object(), {}, {}, tmp, "a" * 64)
                self.assertEqual(len(calls), 2)
                self.assertEqual(initial, repeated)

                changed = [units[0], ("Codeunit2", "Unit2", "CHANGED CONTENT")]
                extended._extract_with_individual_cache(
                    changed, object(), {}, {}, tmp, "a" * 64)
                self.assertEqual(calls[-1], "Codeunit2")
                self.assertEqual(len(calls), 3)

                # Same source with different complete graph/catalog fingerprint
                # cannot reuse any previous extraction evidence.
                extended._extract_with_individual_cache(
                    changed, object(), {}, {}, tmp, "b" * 64)
                self.assertEqual(len(calls), 5)

    def test_tampered_unit_receipt_fails_open_only_to_recompute(self):
        with tempfile.TemporaryDirectory() as tmp:
            source_items = [("Table1", "Table1", "OBJECT Table 1")]
            with mock.patch.object(extended, "discover_extended_entrypoints") as mocker:
                mocker.side_effect = lambda **_: {
                    **{key: [] for key in extended.EXTENDED_KEYS},
                    "semantics": {},
                }
                extended._extract_with_individual_cache(
                    source_items, object(), {}, {}, tmp, "c" * 64)
                files = list(Path(tmp).glob("*.json"))
                self.assertEqual(len(files), 1)
                files[0].write_text("{}")
                extended._extract_with_individual_cache(
                    source_items, object(), {}, {}, tmp, "c" * 64)
                self.assertEqual(mocker.call_count, 2)


if __name__ == "__main__":
    unittest.main()
