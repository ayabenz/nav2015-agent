"""P9 real producer: incremental symbol SQLite is equivalent to full rebuild."""
import json
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from nav_ai.analysis.search import build_index
from nav_ai.analysis import search
from scripts.workflows.build_knowledge_generation import refresh_search


def nav_object(object_id, body="MESSAGE('old');"):
    return (
        f"OBJECT Codeunit {object_id} Unit{object_id}\n"
        "{\n"
        "  OBJECT-PROPERTIES\n  {\n    Modified=Yes;\n  }\n"
        "  CODE\n  {\n"
        "    PROCEDURE Example()\n    BEGIN\n"
        f"      {body}\n"
        "    END;\n"
        "  }\n"
        "}\n"
    )


def zip_source(path, objects):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for oid, code in sorted(objects.items()):
            archive.writestr(f"Codeunit{oid}.txt", nav_object(oid, code))


def rows(path):
    with sqlite3.connect(path) as db:
        return db.execute(
            "SELECT kind,name,num,object_type,object_id,object_name,"
            "detail,source_file,line,line_end FROM symbols "
            "ORDER BY object_type,object_id,kind,name,num"
        ).fetchall()


class IncrementalSymbolProducerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.zip = self.root / "data/input/datascrip/datascrip.zip"
        self.index = self.root / "data/search/datascrip/search.db"
        self.index.parent.mkdir(parents=True)

    def test_modify_add_delete_and_nochange_match_independent_full_build(self):
        zip_source(self.zip, {1: "MESSAGE('first');",
                              2: "MESSAGE('second');",
                              3: "MESSAGE('third');"})
        first = refresh_search(self.root)
        self.assertEqual(first["action"], "rebuild")
        self.assertEqual(first["objects"], 3)
        with sqlite3.connect(self.index) as db:
            self.assertEqual(db.execute(
                "SELECT COUNT(*) FROM discovery_source_state"
            ).fetchone()[0], 3)

        unchanged = refresh_search(self.root)
        self.assertEqual(unchanged["action"], "reuse")

        zip_source(self.zip, {1: "MESSAGE('first');",
                              2: "MESSAGE('updated');",
                              4: "MESSAGE('added');"})
        delta = refresh_search(self.root)
        self.assertEqual(delta["action"], "incremental")
        self.assertEqual(delta["changed"], 2)
        self.assertEqual(delta["removed"], 1)
        self.assertEqual(delta["objects"], 3)

        reference = self.root / "independent-full-reference.sqlite"
        count, counts, errors = build_index([self.zip], reference)
        self.assertEqual(errors, [])
        self.assertEqual(count, 3)
        self.assertEqual(rows(self.index), rows(reference))
        self.assertEqual(delta["objects"], count)

        with sqlite3.connect(self.index) as db:
            self.assertEqual(db.execute(
                "SELECT COUNT(*) FROM discovery_source_state"
            ).fetchone()[0], 3)
            self.assertEqual(db.execute(
                "PRAGMA integrity_check"
            ).fetchone()[0], "ok")

    def test_initial_index_seeds_receipts_in_one_parse_and_delta_parses_only_changed(self):
        zip_source(self.zip, {
            5: "MESSAGE('first');",
            6: "MESSAGE('second');",
            7: "MESSAGE('third');",
        })
        original = search.parse_nav_text
        counts = []

        def counted(*args, **kwargs):
            counts.append(args[0])
            return original(*args, **kwargs)

        # The same producer wrapper code is used in both runs, so analyzer
        # identity remains constant while invocation count is independently
        # measured. No object-specific caching rules are introduced.
        with mock.patch.object(search, "parse_nav_text", counted):
            refresh_search(self.root)
            self.assertEqual(len(counts), 3)
            counts.clear()
            zip_source(self.zip, {
                5: "MESSAGE('first');",
                6: "MESSAGE('updated');",
                7: "MESSAGE('third');",
            })
            delta = refresh_search(self.root)
            self.assertEqual(delta["action"], "incremental")
            self.assertEqual(delta["changed"], 1)
            self.assertEqual(len(counts), 1)

    def test_untrusted_existing_database_forces_full_rebuild(self):
        zip_source(self.zip, {11: "MESSAGE('before');"})
        refresh_search(self.root)
        with sqlite3.connect(self.index) as db:
            db.execute("UPDATE symbols SET name='invalid' WHERE kind='procedure'")
        zip_source(self.zip, {11: "MESSAGE('after');"})
        result = refresh_search(self.root)
        self.assertEqual(result["action"], "rebuild")
        reference = self.root / "reference.sqlite"
        build_index([self.zip], reference)
        self.assertEqual(rows(self.index), rows(reference))


if __name__ == "__main__":
    unittest.main()
