"""Independent fixture-based tests for universal incremental pipeline plans."""
import io
import json
import hashlib
import hmac
import os
from unittest import mock
import zipfile
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.incremental_pipeline import make_impact_manifest, verify_impact_manifest
from src.nav_history.stage_reuse import plan_verified_unit_reuse
from src.nav_history.knowledge_delta import reconcile_knowledge_units, write_immutable_generation_manifest
from src.nav_history.test_impact import plan_nav_test_impact
from scripts.select_nav_test_batch import select_source_impact
from src.nav_history.current_generation_gate import propose_current_generation
def archive(body):
    target = io.BytesIO()
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as z:
        z.writestr("objects.txt", body.encode("cp1252"))
    return target.getvalue()


def source(object_id, expression="ERROR('No');"):
    return (f"OBJECT Codeunit {object_id} Unit {object_id}\n{{\n"
            "OBJECT-PROPERTIES\n{\n Date=01/01/26;\n Time=12:00:00;\n"
            " Modified=Yes;\n Version List=TEST;\n}\n"
            f"CODE\n{{\n PROCEDURE Run();\n BEGIN\n {expression}\n END;\n}}\n}}\n")



class UniversalPipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.path = root / "history.sqlite"
        self.old_graph = root / "old-graph.sqlite"
        self.new_graph = root / "new-graph.sqlite"
        self.a = "a" * 40
        self.b = "b" * 40
        self.fp = "f" * 64
        with sqlite3.connect(self.path) as db:
            init_db(db)
            ingest_snapshot(db, self.a, None, "blob-a",
                            archive(source(1) + source(2)),
                            "2026-12-31", "test", "initial")
            ingest_snapshot(db, self.b, self.a, "blob-b",
                            archive(source(1) + source(2, expression="ERROR('Updated');")),
                            "2027-01-01", "test", "update")
        for path, edges in ((self.old_graph, [("Codeunit1", "Codeunit2")]),
                            (self.new_graph, [("Codeunit1", "Codeunit2")])):
            with sqlite3.connect(path) as db:
                db.execute("CREATE TABLE edges(src_object TEXT,dst_object TEXT)")
                db.executemany("INSERT INTO edges VALUES(?,?)", edges)

    def plan(self, before=None, after=None, prior=True, current=True, **kwargs):
        return make_impact_manifest(
            self.path, before or self.a, after or self.b,
            self.old_graph if prior else None,
            (self.old_graph if kwargs.get("same_graph") else self.new_graph) if current else None,
            kwargs.get("analyzer_fingerprint", self.fp),
            kwargs.get("previous_analyzer_fingerprint", self.fp),
        )

    def test_source_unchanged_skips_producer_but_keeps_integrity_gates(self):
        result = self.plan(before=self.b, after=self.b, same_graph=True)
        self.assertEqual(result["source_changes"], [])
        self.assertFalse(result["requires_full_analysis"])
        for stage in result["stages"].values():
            self.assertTrue(stage["safe_to_skip_producer"])
            self.assertTrue(stage["must_verify_artifact_sha"])
            self.assertTrue(stage["requires_validation"])
        self.assertEqual(
            verify_impact_manifest(result, self.path, self.old_graph, self.old_graph), result
        )

    def test_no_source_change_requires_verified_graph_and_analyzer(self):
        without_graph = self.plan(before=self.b, after=self.b, prior=False, current=False)
        self.assertTrue(without_graph["requires_full_analysis"])
        self.assertTrue(all(not row["safe_to_skip_producer"]
                            for row in without_graph["stages"].values()))
        with sqlite3.connect(self.new_graph) as db:
            db.execute("INSERT INTO edges VALUES (?, ?)", ("Codeunit1", "Codeunit1"))
        different_graph = self.plan(before=self.b, after=self.b)
        self.assertTrue(different_graph["requires_full_analysis"])
        self.assertEqual(different_graph["stages"]["global_analysis"]["mode"],
                         "revalidate_all")

    def test_comment_only_nav_source_change_reindexes_unit_not_every_caller(self):
        dbpath = Path(self.tmp.name) / "comment-only.sqlite"
        with sqlite3.connect(dbpath) as db:
            init_db(db)
            ingest_snapshot(
                db, self.a, None, "comment-zip-a",
                archive(source(1) + source(2)), "2027-01-01",
                "test", "baseline",
            )
            ingest_snapshot(
                db, self.b, self.a, "comment-zip-b",
                archive(source(1) + source(2, expression="// safe comment\n ERROR('No');")),
                "2027-01-01", "test", "comment only",
            )
        plan = make_impact_manifest(
            dbpath, self.a, self.b, self.old_graph, self.new_graph,
            self.fp, self.fp,
        )
        self.assertEqual(len(plan["source_changes"]), 1)
        self.assertEqual(
            plan["source_changes"][0]["classification"],
            "non_executable_source_edit",
        )
        self.assertEqual(
            [row["object"] for row in plan["impact"]["affected_objects"]],
            ["codeunit2"],
        )
        self.assertEqual(plan["impact"]["non_executable_source_edits"], ["codeunit2"])
        self.assertFalse(plan["requires_full_analysis"])
        artifacts = Path(self.tmp.name) / "comment-artifacts"
        artifacts.mkdir()
        receipts = {}
        for unit, sha in plan["current_object_sha256"].items():
            filename = unit + ".json"
            (artifacts / filename).write_text(unit)
            receipts[unit] = {
                "stage": "hardened_stage_knowledge",
                "object_source_sha256": sha,
                "analyzer_fingerprint": self.fp,
                "artifact_path": filename,
                "artifact_sha256": hashlib.sha256(unit.encode()).hexdigest(),
            }
        generation = reconcile_knowledge_units(
            plan, "hardened_stage_knowledge",
            {"codeunit1": receipts["codeunit1"]},
            {"codeunit2": receipts["codeunit2"]},
            artifacts,
        )
        self.assertEqual(generation["reused"], ["codeunit1"])
        self.assertEqual(generation["replaced"], ["codeunit2"])
        self.assertFalse(generation["activation_authorized"])

    def test_string_literal_change_is_not_treated_as_comment_only(self):
        dbpath = Path(self.tmp.name) / "string-change.sqlite"
        with sqlite3.connect(dbpath) as db:
            init_db(db)
            ingest_snapshot(
                db, self.a, None, "string-a",
                archive(source(1) + source(2, expression="MESSAGE('https://first');")),
                "2027-01-01", "test", "baseline",
            )
            ingest_snapshot(
                db, self.b, self.a, "string-b",
                archive(source(1) + source(2, expression="MESSAGE('https://second');")),
                "2027-01-01", "test", "string changed",
            )
        plan = make_impact_manifest(
            dbpath, self.a, self.b, self.old_graph, self.new_graph,
            self.fp, self.fp,
        )
        self.assertEqual(
            plan["source_changes"][0]["classification"],
            "structural_or_behavioral_change",
        )
        self.assertEqual(
            set(row["object"] for row in plan["impact"]["affected_objects"]),
            {"codeunit1", "codeunit2"},
        )

    def test_graph_closure_includes_caller(self):
        plan = self.plan()
        self.assertEqual(plan["stages"]["global_analysis"]["mode"], "selective_candidate")
        self.assertEqual(
            set(plan["stages"]["global_analysis"]["affected_objects"]),
            {"codeunit1", "codeunit2"},
        )
        self.assertFalse(plan["runtime_verified"])

    def test_provenance_bound_unit_reuse_and_selective_update(self):
        result = self.plan()
        artifacts = Path(self.tmp.name) / "artifacts"
        artifacts.mkdir()
        file = artifacts / "cached.json"
        file.write_text('{"previous":"valid"}')
        sha = hashlib.sha256(file.read_bytes()).hexdigest()
        prior = {
            "codeunit1": {
                "stage": "global_analysis",
                "object_source_sha256": result["current_object_sha256"]["codeunit1"],
                "analyzer_fingerprint": self.fp,
                "artifact_sha256": sha,
                "artifact_path": "cached.json",
            },
        }
        select = plan_verified_unit_reuse(result, "global_analysis", prior, artifacts)
        self.assertEqual(select["reusable_count"], 0)
        self.assertEqual(select["rebuild_count"], 2)
        self.assertFalse(select["activation_permitted"])

        # Remove all graph edges; the unchanged neighbor is then reusable
        # by source and SHA, while the changed procedure is rebuilt.
        for graph in (self.old_graph, self.new_graph):
            with sqlite3.connect(graph) as db:
                db.execute("DELETE FROM edges")
        isolated = self.plan()
        select = plan_verified_unit_reuse(isolated, "global_analysis", prior, artifacts)
        self.assertEqual(select["reusable_objects"], ["codeunit1"])
        self.assertEqual(select["rebuild_objects"], ["codeunit2"])
        self.assertFalse(select["producer_skip_permitted"])
        self.assertTrue(select["requires_global_attestation"])

        file.write_text('{"tampered":true}')
        reject = plan_verified_unit_reuse(isolated, "global_analysis", prior, artifacts)
        self.assertEqual(reject["reusable_count"], 0)

    def test_unit_reuse_never_authorizes_activation(self):
        plan = self.plan(before=self.b, after=self.b, same_graph=True)
        root = Path(self.tmp.name)
        receipts = {}
        for name, source_sha in plan["current_object_sha256"].items():
            filename = name + ".json"
            (root / filename).write_text(name)
            receipts[name] = {
                "stage": "extended_validation",
                "analyzer_fingerprint": self.fp,
                "object_source_sha256": source_sha,
                "artifact_path": filename,
                "artifact_sha256": hashlib.sha256(name.encode()).hexdigest(),
            }
        select = plan_verified_unit_reuse(plan, "extended_validation", receipts, root)
        self.assertEqual(select["rebuild_count"], 0)
        self.assertTrue(select["producer_skip_permitted"])
        self.assertFalse(select["activation_permitted"])

    def test_knowledge_generation_nochange_reuses_but_never_activates(self):
        impact = self.plan(before=self.b, after=self.b, same_graph=True)
        root = Path(self.tmp.name) / "knowledge"
        root.mkdir()
        previous = {}
        for unit, digest in impact["current_object_sha256"].items():
            filename = unit + ".json"
            (root / filename).write_text(unit)
            previous[unit] = {
                "stage": "hardened_stage_knowledge",
                "object_source_sha256": digest,
                "analyzer_fingerprint": self.fp,
                "artifact_path": filename,
                "artifact_sha256": hashlib.sha256(unit.encode()).hexdigest(),
            }
        generation = reconcile_knowledge_units(
            impact, "hardened_stage_knowledge", previous, {}, root)
        self.assertEqual(generation["unit_count"], len(previous))
        self.assertEqual(generation["replaced"], [])
        self.assertEqual(set(generation["reused"]), set(previous))
        self.assertFalse(generation["activation_authorized"])
        destination = root / "staged-generation.json"
        write_immutable_generation_manifest(generation, destination)
        self.assertTrue(destination.exists())
        self.assertFalse((root / "active.json").exists())

    def test_p9_selective_knowledge_reuse_requires_complete_external_attestation(self):
        for graph in (self.old_graph, self.new_graph):
            with sqlite3.connect(graph) as db:
                db.execute("DELETE FROM edges")
        impact = self.plan()
        self.assertEqual(impact["stages"]["hardened_stage_knowledge"]["mode"],
                         "selective_candidate")
        root = Path(self.tmp.name) / "p9-knowledge"
        root.mkdir()
        previous, fresh = {}, {}
        for unit, source_sha in impact["current_object_sha256"].items():
            filename = unit + ".json"
            (root / filename).write_text(unit)
            record = {
                "stage": "hardened_stage_knowledge",
                "object_source_sha256": source_sha,
                "analyzer_fingerprint": self.fp,
                "artifact_path": filename,
                "artifact_sha256": hashlib.sha256(unit.encode()).hexdigest(),
            }
            if unit == "codeunit1":
                previous[unit] = record
            else:
                fresh[unit] = record
        attestation = {
            "schema": "nav-dependency-completeness-v1",
            "impact_sha256": impact["plan_sha256"],
            "previous_graph_sha256": impact["previous_graph_sha256"],
            "current_graph_sha256": impact["current_graph_sha256"],
            "analyzer_fingerprint": self.fp,
            "complete": True,
            "unresolved_dependencies": 0,
            "unit_inventory": sorted(impact["current_object_sha256"]),
            "safe_reuse_candidates": ["codeunit1"],
        }
        digest = hashlib.sha256(json.dumps(
            attestation, sort_keys=True, separators=(",", ":")
        ).encode()).hexdigest()
        with self.assertRaisesRegex(ValueError, "Missing or invalid"):
            reconcile_knowledge_units(
                impact, "hardened_stage_knowledge", previous, fresh, root)
        generation = reconcile_knowledge_units(
            impact, "hardened_stage_knowledge", previous, fresh, root,
            attestation, digest)
        self.assertEqual(generation["reused"], ["codeunit1"])
        self.assertEqual(generation["replaced"], ["codeunit2"])
        self.assertFalse(generation["activation_authorized"])
        attestation["unresolved_dependencies"] = 1
        compromised = hashlib.sha256(json.dumps(
            attestation, sort_keys=True, separators=(",", ":")
        ).encode()).hexdigest()
        with self.assertRaisesRegex(ValueError, "Missing or invalid"):
            reconcile_knowledge_units(
                impact, "hardened_stage_knowledge", previous, fresh, root,
                attestation, compromised)

    def test_knowledge_generation_source_change_refuses_unproved_partial_merge(self):
        impact = self.plan()
        root = Path(self.tmp.name) / "delta"
        root.mkdir()
        previous = {}
        new = {}
        for unit, digest in impact["current_object_sha256"].items():
            filename = unit + ".json"
            (root / filename).write_text(unit)
            record = {
                "stage": "hardened_stage_knowledge",
                "object_source_sha256": digest,
                "analyzer_fingerprint": self.fp,
                "artifact_path": filename,
                "artifact_sha256": hashlib.sha256(unit.encode()).hexdigest(),
            }
            previous[unit] = record
            new[unit] = record
        with self.assertRaisesRegex(ValueError, "Missing or invalid"):
            reconcile_knowledge_units(
                impact, "hardened_stage_knowledge", previous,
                {"codeunit2": new["codeunit2"]}, root)
        generation = reconcile_knowledge_units(
            impact, "hardened_stage_knowledge", previous, new, root)
        self.assertEqual(set(generation["replaced"]),
                         set(impact["current_object_sha256"]))
        self.assertEqual(generation["reused"], [])
        self.assertFalse(generation["activation_authorized"])

    def test_reuse_rejects_path_traversal_and_unknown_analyzer(self):
        plan = self.plan(before=self.b, after=self.b)
        unit = sorted(plan["current_object_sha256"])[0]
        proof = {"stage": "nav_test", "object_source_sha256": plan["current_object_sha256"][unit],
                 "analyzer_fingerprint": self.fp, "artifact_sha256": "0" * 64,
                 "artifact_path": "../outside.bin"}
        select = plan_verified_unit_reuse(plan, "nav_test", {unit: proof}, Path(self.tmp.name))
        self.assertEqual(select["reusable_count"], 0)
        changed = self.plan(before=self.b, after=self.b,
                            previous_analyzer_fingerprint="1" * 64)
        select = plan_verified_unit_reuse(changed, "nav_test", {unit: proof}, Path(self.tmp.name))
        self.assertEqual(select["reusable_count"], 0)

    def test_p10_selector_directly_verifies_source_graph_and_fails_closed(self):
        impact = self.plan()
        file = Path(self.tmp.name) / "impact.json"
        file.write_text(json.dumps(impact))
        mode, chosen, decision = select_source_impact(
            file, self.path, self.old_graph, self.new_graph,
            None, None, ["selector"],
        )
        self.assertEqual(mode, "selected")
        self.assertEqual(chosen, ["tests/test_nav_test_batch_selector.py"])
        self.assertEqual(decision, "conservative_all")
        completed = subprocess.run([
            sys.executable, "scripts/select_nav_test_batch.py",
            "--source-impact", str(file),
            "--database", str(self.path),
            "--previous-graph", str(self.old_graph),
            "--current-graph", str(self.new_graph),
            "--scopes", "selector",
        ], check=True, capture_output=True, text=True)
        self.assertIn("mode=selected", completed.stdout)
        self.assertIn("source_impact_mode=conservative_all", completed.stdout)
        with sqlite3.connect(self.old_graph) as db:
            db.execute("INSERT INTO edges VALUES(?,?)", ("Codeunit1", "Codeunit3"))
        with self.assertRaisesRegex(ValueError, "differs"):
            select_source_impact(
                file, self.path, self.old_graph, self.new_graph,
                None, None, ["selector"],
            )

    def test_nav_test_requires_independent_coverage_digest(self):
        plan = self.plan()
        base = Path(self.tmp.name)
        names = ["tests/test_source.py", "tests/test_unrelated.py"]
        for name in names:
            f = base / name
            f.parent.mkdir(exist_ok=True)
            f.write_text("def test_pure():\n    assert 1 + 1 == 2\n" if name == names[1] else name)
        receipt = {
            "schema": "nav-test-coverage-v1",
            "source_impact_sha256": plan["plan_sha256"],
            "complete": True,
            "tests": {
                names[0]: {"source_dependencies": ["codeunit2"],
                           "test_sha256": hashlib.sha256(names[0].encode()).hexdigest(),
                           "dynamic_dependencies_resolved": True},
                names[1]: {"source_dependencies": [],
                           "test_sha256": hashlib.sha256((base / names[1]).read_bytes()).hexdigest(),
                           "dynamic_dependencies_resolved": True,
                           "static_source_independence_proved": True},
            },
        }
        safe_default = plan_nav_test_impact(plan, receipt, names, base)
        self.assertEqual(safe_default["mode"], "conservative_all")
        self.assertEqual(safe_default["selected"], names)
        sha = hashlib.sha256(json.dumps(
            receipt, sort_keys=True, separators=(",", ":")
        ).encode()).hexdigest()
        unsigned = plan_nav_test_impact(plan, receipt, names, base, sha)
        self.assertEqual(unsigned["mode"], "conservative_all")
        self.assertEqual(unsigned["reason"], "coverage_provenance_not_authenticated")
        # Only a separately authenticated coverage producer may authorize skip.
        secret = "independent-coverage-test-key-" + "x" * 48
        receipt["independent_attestation_sha256"] = hmac.new(
            secret.encode(),
            json.dumps(receipt, sort_keys=True, separators=(",", ":")).encode(),
            hashlib.sha256,
        ).hexdigest()
        signed_sha = hashlib.sha256(json.dumps(
            receipt, sort_keys=True, separators=(",", ":")
        ).encode()).hexdigest()
        with mock.patch.dict(os.environ, {
            "NAV_TEST_COVERAGE_ATTESTATION_KEY": secret,
            "NAV_TEST_COVERAGE_ISOLATED_RUNNER": "1",
            "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
        }):
            selection = plan_nav_test_impact(plan, receipt, names, base, signed_sha)
            self.assertEqual(selection["selected"], [names[0]])
            self.assertEqual(selection["skipped"], [names[1]])
            # Unknown dependency and tampered receipts must never omit tests,
            # even with a freshly calculated matching file SHA.
            receipt["tests"][names[1]]["source_dependencies"] = ["unindexed_object"]
            tampered_sha = hashlib.sha256(json.dumps(
                receipt, sort_keys=True, separators=(",", ":")
            ).encode()).hexdigest()
            self.assertEqual(
                plan_nav_test_impact(plan, receipt, names, base, tampered_sha)["mode"],
                "conservative_all",
            )

    def test_p10_certified_static_strategy_is_optional_and_safe(self):
        impact = self.plan()
        root = Path(self.tmp.name)
        impact_file = root / "p10-impact.json"
        impact_file.write_text(json.dumps(impact))
        (root / "tests").mkdir(exist_ok=True)
        names = ["tests/test_source_dependent.py", "tests/test_pure_static.py"]
        (root / names[0]).write_text(
            "from pathlib import Path\n"
            "def test_source():\n    assert Path('datascrip.zip').read_bytes()\n"
        )
        (root / names[1]).write_text("def test_pure():\n    assert 2 + 3 == 5\n")
        with mock.patch.dict(os.environ, {
            "NAV_TEST_COVERAGE_ATTESTATION_KEY":
                "independent-p10-static-source-evidence-key-" + "x" * 48,
            "NAV_TEST_COVERAGE_ISOLATED_RUNNER": "1",
            "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1",
        }), mock.patch(
            "scripts.select_nav_test_batch.select", return_value=("selected", names)
        ):
            decision = select_source_impact(
                impact_file, self.path, self.old_graph, self.new_graph,
                None, None, ["selector"], "certified_static", root,
            )
        self.assertEqual(decision, (
            "selected", [names[0]], "verified_coverage_selection"
        ))
        with mock.patch.dict(os.environ, {
            "NAV_TEST_COVERAGE_ATTESTATION_KEY": "",
        }), mock.patch(
            "scripts.select_nav_test_batch.select", return_value=("selected", names)
        ):
            unchanged = select_source_impact(
                impact_file, self.path, self.old_graph, self.new_graph,
                None, None, ["selector"], "certified_static", root,
            )
        self.assertEqual(unchanged[1], sorted(names))
        self.assertEqual(unchanged[2], "conservative_all")

    def test_current_generation_candidate_requires_complete_stage_and_evidence(self):
        impact = self.plan(before=self.b, after=self.b)
        root = Path(self.tmp.name) / "generation"
        root.mkdir()
        stages = {}
        for stage in ("extended_validation", "global_analysis",
                      "hardened_stage_knowledge"):
            fresh = {}
            for unit, digest in impact["current_object_sha256"].items():
                filename = stage + "." + unit + ".json"
                (root / filename).write_text(stage + unit)
                fresh[unit] = {
                    "stage": stage,
                    "object_source_sha256": digest,
                    "analyzer_fingerprint": self.fp,
                    "artifact_path": filename,
                    "artifact_sha256": hashlib.sha256(
                        (stage + unit).encode()).hexdigest(),
                }
            stages[stage] = reconcile_knowledge_units(
                impact, stage, {}, fresh, root)
        evidence = {}
        roles = ("native_sqlite", "semantic_index", "dependency_graph", "symbol_index")
        for role in roles:
            artifact = root / (role + ".bin")
            artifact.write_bytes(("fixture-" + role).encode())
            evidence[role] = {
                "path": artifact.name,
                "sha256": hashlib.sha256(artifact.read_bytes()).hexdigest(),
                "source_zip_sha256": impact["after_zip_sha256"],
                "analyzer_fingerprint": self.fp,
            }
        proposed = propose_current_generation(
            impact, stages, evidence, list(roles), root)
        self.assertFalse(proposed["activation_authorized"])
        self.assertFalse(proposed["semantic_answer_accuracy_verified"])
        with self.assertRaisesRegex(ValueError, "mandatory"):
            propose_current_generation(
                impact, {"extended_validation": stages["extended_validation"]},
                evidence, list(roles), root)
        with self.assertRaisesRegex(ValueError, "mandatory current MCP evidence"):
            propose_current_generation(
                impact, stages, {"native_sqlite": evidence["native_sqlite"]},
                ["native_sqlite"], root)
        (root / "native_sqlite.bin").write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            propose_current_generation(
                impact, stages, evidence, list(roles), root)

    def test_missing_graph_fails_closed(self):
        plan = self.plan(prior=False)
        self.assertTrue(plan["requires_full_analysis"])
        self.assertEqual(plan["stages"]["extended_validation"]["mode"], "revalidate_all")
        self.assertFalse(plan["stages"]["nav_test"]["safe_to_skip_producer"])

    def test_analyzer_changed_invalidates_source_reuse(self):
        plan = self.plan(before=self.b, after=self.b, analyzer_fingerprint="1" * 64)
        self.assertTrue(plan["requires_full_analysis"])
        for stage in plan["stages"].values():
            self.assertEqual(stage["mode"], "revalidate_all")

    def test_tampered_manifest_is_rejected(self):
        plan = self.plan()
        plan["stages"]["global_analysis"]["safe_to_skip_producer"] = True
        with self.assertRaisesRegex(ValueError, "differs"):
            verify_impact_manifest(plan, self.path, self.old_graph, self.new_graph)

    def test_graph_bytes_change_invalidates_attested_plan(self):
        plan = self.plan()
        with sqlite3.connect(self.old_graph) as db:
            db.execute("INSERT INTO edges VALUES(?,?)", ("Codeunit1", "Codeunit2"))
        with self.assertRaisesRegex(ValueError, "differs"):
            verify_impact_manifest(plan, self.path, self.old_graph, self.new_graph)

    def test_missing_explicit_graph_is_not_accepted(self):
        with self.assertRaisesRegex(ValueError, "missing"):
            make_impact_manifest(
                self.path, self.a, self.b,
                Path(self.tmp.name) / "deleted.db", self.new_graph,
                self.fp, self.fp,
            )

    def test_snapshot_reverse_ancestry_rejected(self):
        with self.assertRaisesRegex(ValueError, "ancestor"):
            self.plan(before=self.b, after=self.a)

    def test_modified_original_source_bytes_are_rejected(self):
        with sqlite3.connect(self.path) as db:
            db.execute(
                "UPDATE object_versions SET source_data=? WHERE source_sha256=("
                "SELECT source_sha256 FROM snapshot_objects LIMIT 1)",
                (b"tampered evidence",),
            )
        with self.assertRaisesRegex(ValueError, "Original NAV source digest mismatch"):
            self.plan()

    def test_corrupted_source_mapping_rejected(self):
        with sqlite3.connect(self.path) as db:
            db.execute("DELETE FROM snapshot_objects WHERE commit_sha=?", (self.b,))
        with self.assertRaisesRegex(ValueError, "incomplete"):
            self.plan()


if __name__ == "__main__":
    unittest.main()
