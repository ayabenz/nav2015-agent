"""Focused historical ZIP extraction and checkpoint regression tests."""
import io
import hashlib
import sqlite3
import unittest
import zipfile
import tempfile
import os
import subprocess
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import extract, init_db, ingest_snapshot, resolve_lfs, index_history, validate_split_archive
from src.nav_history.procedure_diff import symbol_sections, field_declarations, structural_delta
from src.nav_history.mcp_readonly import history_status, search_history, read_historical_source, source_change_report
from src.nav_history.impact_plan import plan_change_impact


def archive(source):
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("objects.txt", source.encode("cp1252"))
    return out.getvalue()


def source(obj_id, date="01/01/26", expression="ERROR('No');"):
    return (f"OBJECT Codeunit {obj_id} Unit {obj_id}\n{{\n"
            f"OBJECT-PROPERTIES\n{{\n Date={date};\n Time=12:00:00;\n Modified=Yes;\n Version List=TEST;\n}}\n"
            f"CODE\n{{\n PROCEDURE Run();\n BEGIN\n {expression}\n END;\n}}\n}}\n")


class HistoryTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        init_db(self.db)

    def test_git_snapshots_after_baseline_only(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            prior = Path.cwd()
            try:
                os.chdir(root)
                def git(*args):
                    return subprocess.check_output(
                        ["git", *args], stderr=subprocess.DEVNULL
                    ).decode().strip()
                git("init", "-q")
                git("config", "user.name", "NAV Test")
                git("config", "user.email", "test@example.invalid")
                source_dir = root / "data/input/datascrip"
                source_dir.mkdir(parents=True)
                zip_path = source_dir / "datascrip.zip"
                zip_path.write_bytes(archive(source(80, expression="ERROR('Legacy');")))
                git("add", ".")
                git("commit", "-qm", "legacy")
                legacy = git("rev-parse", "HEAD")
                zip_path.write_bytes(archive(source(80, expression="ERROR('Baseline');")))
                git("add", ".")
                git("commit", "-qm", "baseline")
                baseline = git("rev-parse", "HEAD")
                zip_path.write_bytes(archive(source(80, expression="ERROR('New');")))
                git("add", ".")
                git("commit", "-qm", "new snapshot")
                latest = git("rev-parse", "HEAD")
                db_path = root / "history.sqlite"
                results = index_history(
                    db_path, "HEAD", "data/input/datascrip/datascrip.zip", baseline
                )
                self.assertEqual([x["commit"] for x in results], [baseline, latest])
                conn = sqlite3.connect(db_path)
                rows = conn.execute("SELECT commit_sha,kind FROM changes ORDER BY rowid").fetchall()
                self.assertEqual(rows, [(baseline, "baseline"), (latest, "modified")])
                self.assertEqual(conn.execute("SELECT count(*) FROM snapshots").fetchone()[0], 2)
                self.assertNotIn(legacy, [row[0] for row in rows])
                before_replay = hashlib.sha256(db_path.read_bytes()).hexdigest()
                again = index_history(
                    db_path, "HEAD", "data/input/datascrip/datascrip.zip", baseline
                )
                self.assertEqual([x["status"] for x in again],
                                 ["already_indexed", "already_indexed"])
                self.assertEqual(
                    hashlib.sha256(db_path.read_bytes()).hexdigest(), before_replay,
                    "Read-only no-source-change replay must preserve SQLite bytes",
                )
                # A Git commit that does not change the ZIP is not a new
                # NAV snapshot and must not create a new history generation.
                (root / "readme.txt").write_text("unrelated change")
                git("add", ".")
                git("commit", "-qm", "unrelated metadata")
                unchanged_zip = index_history(
                    db_path, "HEAD", "data/input/datascrip/datascrip.zip", baseline
                )
                self.assertEqual(len(unchanged_zip), 2)
                self.assertTrue(all(x["status"] == "already_indexed"
                                    for x in unchanged_zip))
                with sqlite3.connect(db_path) as checked:
                    self.assertEqual(
                        checked.execute("SELECT COUNT(*) FROM snapshots").fetchone()[0], 2
                    )
                # A persisted checkpoint from a newer ZIP must never be
                # silently published under a rollback/stale Git source ref.
                with self.assertRaisesRegex(ValueError, "ahead of requested"):
                    index_history(
                        db_path, baseline, "data/input/datascrip/datascrip.zip", baseline
                    )
            finally:
                os.chdir(prior)

    def test_unresolved_lfs_fails_closed(self):
        pointer = b"version https://git-lfs.github.com/spec/v1\noid sha256:" + b"0" * 64 + b"\nsize 3\n"
        with mock.patch("src.nav_history.zip_history.subprocess.run", side_effect=FileNotFoundError):
            with self.assertRaisesRegex(ValueError, "cannot be resolved"):
                resolve_lfs(pointer, "abc")

    def test_malformed_lfs_rejected(self):
        with self.assertRaisesRegex(ValueError, "Malformed"):
            resolve_lfs(b"version https://git-lfs.github.com/spec/v1\n", "abc")

    def test_lossless_non_utf8_source_bytes(self):
        out = io.BytesIO()
        raw = source(80).encode("ascii") + b"// raw NAV bytes: \\x9d \\x80\\n"
        with zipfile.ZipFile(out, "w") as z:
            z.writestr("object.txt", raw)
        result = extract(out.getvalue())
        self.assertEqual(len(result), 1)
        self.assertIn("Codeunit80", result)

    def test_parse_object_metadata(self):
        obj = extract(archive(source(80)))["Codeunit80"]
        self.assertEqual(obj["metadata"]["Date"], "01/01/26")
        self.assertIn("Run", obj["procedures"])

    def test_metadata_change_only(self):
        a = archive(source(80))
        b = archive(source(80, "02/01/26"))
        ingest_snapshot(self.db, "a", None, "blob-a", a, "2026-01-01", "export", "a")
        result = ingest_snapshot(self.db, "b", "a", "blob-b", b, "2026-01-02", "export", "b")
        self.assertEqual(result["modified"], 1)
        status = self.db.execute("SELECT semantic_status FROM changes WHERE commit_sha='b'").fetchone()[0]
        self.assertEqual(status, "metadata_only")

    def test_added_deleted_objects_preserve_history(self):
        a = archive(source(80) + source(90))
        b = archive(source(90) + source(91))
        ingest_snapshot(self.db, "a", None, "blob-a", a, "2026-01-01", "export", "a")
        result = ingest_snapshot(self.db, "b", "a", "blob-b", b, "2026-01-02", "export", "b")
        self.assertEqual((result["added"], result["removed"]), (1, 1))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM snapshot_objects WHERE commit_sha='a'").fetchone()[0], 2)

    def test_history_mcp_queries_original_source_private_db(self):
        with tempfile.TemporaryDirectory() as td:
            db_path = Path(td) / "private.sqlite"
            conn = sqlite3.connect(db_path)
            init_db(conn)
            digest = "a" * 40
            ingest_snapshot(conn, digest, None, "blob", archive(source(80)),
                            "2026-01-01", "export", "baseline")
            conn.close()
            with mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(db_path)}):
                status = history_status()
                self.assertEqual(status["status"], "success")
                self.assertEqual(status["last_indexed_commit"], digest)
                query = search_history(object_key="Codeunit80")
                self.assertEqual(query["results"][0]["kind"], "baseline")
                by_nav_date = search_history(query="01/01/26")
                self.assertEqual(by_nav_date["results"][0]["object_key"], "Codeunit80")
                self.assertEqual(
                    by_nav_date["results"][0]["details"]["metadata_after"]["Date"],
                    "01/01/26"
                )
                first_report = source_change_report(digest)
                self.assertEqual(first_report["status"], "success")
                self.assertTrue(first_report["baseline_snapshot"])
                self.assertEqual(first_report["counts"]["baseline"], 1)
                self.assertEqual(first_report["counts"]["added"], 0)
                self.assertEqual(first_report["deployed_to_production"],
                                 "unknown_without_deployment_record")
                source_search = search_history(query="ERROR")
                self.assertEqual(source_search["source_hits"][0]["object_key"], "Codeunit80")
                self.assertEqual(source_search["source_hits"][0]["evidence_status"],
                                 "fulltext_candidate_not_semantic_proof")
                read = read_historical_source(digest, "Codeunit80")
                self.assertEqual(read["status"], "success")
                self.assertIn("OBJECT Codeunit 80", read["result"]["source"])
                self.assertEqual(read["result"]["evidence_status"], "verified_source_bytes")
                self.assertFalse(read["result"]["truncated"])

    def test_history_mcp_rejects_invalid_or_missing_private_db(self):
        with mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": "/not-here/history.sqlite"}):
            self.assertEqual(history_status()["error"]["code"], "NAV_HISTORY_UNAVAILABLE")
            self.assertEqual(search_history()["error"]["code"], "NAV_HISTORY_UNAVAILABLE")
        self.assertEqual(read_historical_source("bad", "Codeunit80")["error"]["code"],
                         "NAV_HISTORY_ARGUMENT")

    def test_existing_duplicated_fts_is_migrated_without_losing_source(self):
        ingest_snapshot(self.db, "a", None, "blob", archive(source(80)),
                        "2026-01-01", "export", "baseline")
        row = self.db.execute(
            "SELECT source_sha256,source_data FROM object_versions"
        ).fetchone()
        self.db.execute("DROP TABLE history_source_fts")
        self.db.execute("DROP TABLE history_fts_sources")
        self.db.execute("""CREATE VIRTUAL TABLE history_source_fts USING fts5(
                           object_key,source_sha256 UNINDEXED,body)""")
        self.db.execute(
            "INSERT INTO history_source_fts(object_key,source_sha256,body) VALUES(?,?,?)",
            ("Codeunit80", row[0], row[1].decode("utf-8")),
        )
        init_db(self.db)
        columns = {
            r[1] for r in self.db.execute("PRAGMA table_info(history_source_fts)")
        }
        self.assertEqual(columns, {"body"})
        joined = self.db.execute(
            """SELECT m.object_key FROM history_source_fts f
               JOIN history_fts_sources m ON m.rowid=f.rowid
               WHERE history_source_fts MATCH 'ERROR'"""
        ).fetchone()
        self.assertEqual(joined, ("Codeunit80",))
        self.assertEqual(self.db.execute(
            "SELECT COUNT(*) FROM snapshot_objects"
        ).fetchone()[0], 1)

    def test_history_search_paginates_all_change_rows_and_scoped_fts(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "private.sqlite"
            with sqlite3.connect(path) as db:
                init_db(db)
                first = archive(source(80, expression="ERROR('First');") + source(90))
                second = archive(source(80, expression="ERROR('Second');") + source(90))
                ingest_snapshot(db, "a"*40, None, "blob-a", first,
                                "2026-01-01", "export", "baseline")
                ingest_snapshot(db, "b"*40, "a"*40, "blob-b", second,
                                "2026-01-02", "export", "changed")
            with mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(path)}):
                first_page = search_history(object_key="Codeunit80", limit=1)
                self.assertEqual(first_page["results"][0]["kind"], "modified")
                self.assertTrue(first_page["truncated"])
                self.assertEqual(first_page["next_offset"], 1)
                second_page = search_history(object_key="Codeunit80",
                                             limit=1, offset=1)
                self.assertEqual(second_page["results"][0]["kind"], "baseline")
                scoped = search_history(query="ERROR", object_key="Codeunit80",
                                        limit=1, offset=1)
                self.assertEqual(len(scoped["source_hits"]), 1)
                self.assertEqual(scoped["source_hits"][0]["object_key"], "Codeunit80")
                self.assertEqual(search_history(offset=-1)["error"]["code"],
                                 "NAV_HISTORY_ARGUMENT")

    def test_original_source_is_stored_by_content_hash(self):
        a = archive(source(80))
        ingest_snapshot(self.db, "a", None, "blob", a, "2026-01-01", "export", "baseline")
        row = self.db.execute(
            "SELECT source_sha256,source_data FROM object_versions"
        ).fetchone()
        import hashlib
        self.assertEqual(row[0], hashlib.sha256(row[1]).hexdigest())

    def test_impact_includes_old_and_new_dependency_graphs(self):
        with tempfile.TemporaryDirectory() as td:
            old = Path(td) / "old.sqlite"
            new = Path(td) / "new.sqlite"
            for path, edges in (
                (old, [("Codeunit1", "Table2"), ("Codeunit3", "Codeunit1")]),
                (new, [("Codeunit1", "Table2"), ("Codeunit4", "Table2")]),
            ):
                db = sqlite3.connect(path)
                db.execute("CREATE TABLE edges(src_object TEXT,dst_object TEXT)")
                db.executemany("INSERT INTO edges VALUES(?,?)", edges)
                db.commit()
                db.close()
            report = plan_change_impact(
                [{"object_key": "Table2", "kind": "modified"}], old, new
            )
            self.assertFalse(report["requires_full_analysis"])
            self.assertEqual(
                {x["object"] for x in report["affected_objects"]},
                {"table2", "codeunit1", "codeunit3", "codeunit4"},
            )
            self.assertFalse(report["runtime_verified"])

    def test_missing_graph_prevents_selective_invalidation(self):
        report = plan_change_impact(
            [{"object_key": "Codeunit80", "kind": "modified"}], None, None
        )
        self.assertEqual(report["mode"], "full_invalidation")
        self.assertTrue(report["requires_full_analysis"])

    def test_baseline_is_not_reported_as_new_business_object(self):
        a = archive(source(80))
        ingest_snapshot(self.db, "a", None, "blob", a, "2026-01-01", "export", "baseline")
        row = self.db.execute(
            "SELECT kind, semantic_status FROM changes WHERE commit_sha='a'"
        ).fetchone()
        self.assertEqual(row, ("baseline", "verified_initial_snapshot"))

    def test_identical_snapshot_is_idempotent(self):
        a = archive(source(80))
        ingest_snapshot(self.db, "a", None, "blob", a, "2026-01-01", "export", "a")
        duplicate = ingest_snapshot(self.db, "a", None, "blob", a, "2026-01-01", "export", "a")
        self.assertEqual(duplicate["status"], "already_indexed")

    def test_split_per_object_layout_is_verified_generically(self):
        with tempfile.TemporaryDirectory() as td:
            out = io.BytesIO()
            with zipfile.ZipFile(out, "w") as z:
                z.writestr("Codeunit/Codeunit80.txt", source(80))
                z.writestr("Table/Table90.cal", source(90).replace("Codeunit", "Table"))
            result = validate_split_archive(out.getvalue())
            self.assertEqual(result["layout"], "split_per_object_verified")
            self.assertEqual(result["object_files"], 2)

    def test_combined_source_member_cannot_be_a_history_baseline(self):
        with self.assertRaisesRegex(ValueError, "split-per-object"):
            validate_split_archive(archive(source(80) + source(90)))

    def test_partial_archive_rejected_without_checkpoint(self):
        a = archive("Not NAV source")
        with self.assertRaises(ValueError):
            ingest_snapshot(self.db, "bad", None, "blob", a, "2026-01-01", "export", "bad")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM snapshots").fetchone()[0], 0)

    def test_stream_combined_source_larger_than_single_object_limit(self):
        import src.nav_history.zip_history as history
        data = archive(source(80) + source(90) + source(91))
        individual = len(source(80))
        with mock.patch.object(history, "MAX_MEMBER", individual + 10):
            obj = history.extract(data)
        self.assertEqual(set(obj), {"Codeunit80", "Codeunit90", "Codeunit91"})

    def test_duplicate_object_rejected(self):
        with self.assertRaisesRegex(ValueError, "Duplicate object"):
            extract(archive(source(80) + source(80)))

    def test_procedure_comments_do_not_trigger_exec_token_diff(self):
        old = source(80, expression="ERROR('A');")
        new = source(80, expression="// developer note\n ERROR('A');")
        previous, current = symbol_sections(old), symbol_sections(new)
        delta = structural_delta(previous, current)
        self.assertEqual(delta["modified"], ["procedure:run"])
        self.assertEqual(delta["code_token_modified"], [])
        self.assertEqual(delta["non_token_modifications"], ["procedure:run"])

    def test_procedure_body_change_is_detected(self):
        old = source(80, expression="ERROR('A');")
        new = source(80, expression="ERROR('B');")
        a = symbol_sections(old)
        b = symbol_sections(new)
        delta = structural_delta(a, b)
        self.assertEqual(delta["modified"], ["procedure:run"])
        self.assertEqual(delta["runtime_effect"], "unknown")

    def test_procedure_change_in_database_evidence(self):
        a = archive(source(80, expression="ERROR('A');"))
        b = archive(source(80, expression="ERROR('B');"))
        ingest_snapshot(self.db, "a", None, "blob-a", a, "2026-01-01", "export", "a")
        ingest_snapshot(self.db, "b", "a", "blob-b", b, "2026-01-02", "export", "b")
        import json
        details = json.loads(self.db.execute(
            "SELECT details_json FROM changes WHERE commit_sha='b'"
        ).fetchone()[0])
        self.assertEqual(details["procedure_changes"]["modified"], ["procedure:run"])
        timeline = details["versioned_control_dataflow"]
        self.assertFalse(timeline["partial"])
        self.assertEqual(timeline["analyzed"], 1)
        self.assertTrue(timeline["symbols"]["procedure:run"]["cfg_changed"])
        self.assertFalse(timeline["interprocedural_runtime_verified"])
        self.assertEqual(details["procedure_changes"]["runtime_effect"], "unknown")

    def test_page_control_ids_are_not_table_fields(self):
        control = "FIELDS\\n{\\n { 1 ; ; Label A ; Text[10] }\\n { 1 ; ; Label B ; Text[10] }\\n}"
        self.assertEqual(field_declarations(control, "Page"), {})

    def test_quoted_annotated_procedure_names(self):
        block = 'PROCEDURE "Special Post"@100000();\\nBEGIN\\n EXIT;\\nEND;'
        named = symbol_sections(block)
        self.assertIn('procedure:"special post"', named)

    def test_field_declaration_change_is_detected(self):
        a = field_declarations("FIELDS\n{\n { 50001 ; ; Custom Field ; Text[10] }\n}")
        b = field_declarations("FIELDS\n{\n { 50001 ; ; Renamed Field ; Text[10] }\n}")
        self.assertEqual(structural_delta(a, b)["modified"], ["50001"])

    def test_source_change_not_claimed_semantic_verified(self):
        a = archive(source(80))
        b = archive(source(80, expression="TESTFIELD('Field');"))
        ingest_snapshot(self.db, "a", None, "blob-a", a, "2026-01-01", "export", "a")
        ingest_snapshot(self.db, "b", "a", "blob-b", b, "2026-01-02", "export", "b")
        status = self.db.execute("SELECT semantic_status FROM changes WHERE commit_sha='b'").fetchone()[0]
        self.assertEqual(status, "unverified_structural_change")


if __name__ == "__main__":
    unittest.main()
