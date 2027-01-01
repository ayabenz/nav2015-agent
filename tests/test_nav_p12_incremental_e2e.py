"""P12 independent two-ZIP NAV source update through all offline generation gates.

No production pointers, no hardcoded business answers and no paid models.
This proves generic machinery on synthetic branch changes; real new Datascrip ZIP
and remote authenticated staging remain separate acceptance prerequisites.
"""
from __future__ import annotations

import hashlib
import io
import json
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import zipfile
from pathlib import Path

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.incremental_pipeline import make_impact_manifest, verify_impact_manifest
from src.nav_history.knowledge_delta import reconcile_knowledge_units
from src.nav_history.current_generation_gate import propose_current_generation
from src.nav_history.runtime_evidence_gate import verify_runtime_evidence_roles
from src.nav_history.current_generation_bundle import package_current_generation
from scripts.workflows.verify_nav_incremental_generation import verify_staging_config
from scripts.workflows.build_nav_incremental_units import stage_from_config
from scripts.workflows.stage_nav_complete_generation import stage_from_config as stage_complete_current
from knowledge_generation import GenerationStore, verify_incremental_unit_link, _staged_verified_unit_files, bind_incremental_source_snapshot


def cal_source(oid, suffix=""):
    return (f"OBJECT Codeunit {oid} Demo{oid}\n{{\n"
            "OBJECT-PROPERTIES\n{\n Date=01/01/26;\n Modified=Yes;\n}\n"
            f"CODE\n{{\n PROCEDURE Run();\n BEGIN\n {suffix}\n END;\n}}\n}}\n")


def archive(objects):
    file = io.BytesIO()
    with zipfile.ZipFile(file, "w", compression=zipfile.ZIP_DEFLATED) as zipfile_:
        zipfile_.writestr("all.txt", "".join(objects).encode("cp1252"))
    return file.getvalue()


def make_graph(path, edges):
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE edges(src_object TEXT, dst_object TEXT)")
        db.executemany("INSERT INTO edges VALUES (?,?)", edges)


def digest(payload):
    return hashlib.sha256(json.dumps(
        payload, sort_keys=True, separators=(",", ":")
    ).encode()).hexdigest()


class TwoVersionSourceToCurrentEvidence(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.history = self.root / "history.sqlite"
        self.before_graph = self.root / "before.sqlite"
        self.after_graph = self.root / "after.sqlite"
        self.initial = "1" * 40
        self.updated = "2" * 40
        self.analyzer = "f" * 64
        with sqlite3.connect(self.history) as db:
            init_db(db)
            first = archive([cal_source(1), cal_source(2), cal_source(3)])
            second = archive([cal_source(1), cal_source(2, "ERROR('changed');"),
                              cal_source(4)])
            (self.root / "current-nav-source.zip").write_bytes(second)
            ingest_snapshot(db, self.initial, None, "zip-one", first,
                            "2027-01-01", "fixture", "baseline")
            ingest_snapshot(db, self.updated, self.initial, "zip-two", second,
                            "2027-01-01", "fixture", "one change, one deletion, one addition")
        make_graph(self.before_graph, [("Codeunit3", "Codeunit2")])
        make_graph(self.after_graph, [("Codeunit4", "Codeunit2")])
        self.impact = make_impact_manifest(
            self.history, self.initial, self.updated,
            self.before_graph, self.after_graph, self.analyzer, self.analyzer)

    def receipt(self, stage, unit):
        name = f"{stage}.{unit}.json"
        file = self.root / name
        file.write_text(f'{{"unit":"{unit}","stage":"{stage}"}}')
        return {
            "stage": stage,
            "object_source_sha256": self.impact["current_object_sha256"][unit],
            "analyzer_fingerprint": self.analyzer,
            "artifact_path": name,
            "artifact_sha256": hashlib.sha256(file.read_bytes()).hexdigest(),
        }

    def attestation(self, reuse=None):
        record = {
            "schema": "nav-dependency-completeness-v1",
            "impact_sha256": self.impact["plan_sha256"],
            "previous_graph_sha256": self.impact["previous_graph_sha256"],
            "current_graph_sha256": self.impact["current_graph_sha256"],
            "analyzer_fingerprint": self.analyzer,
            "complete": True,
            "unresolved_dependencies": 0,
            "unit_inventory": sorted(self.impact["current_object_sha256"]),
            "safe_reuse_candidates": reuse or ["codeunit1"],
        }
        return record, digest(record)

    def test_cross_version_source_to_inactive_complete_current_evidence(self):
        plan = verify_impact_manifest(
            self.impact, self.history, self.before_graph, self.after_graph)
        self.assertEqual(
            {entry["object_key"] for entry in plan["source_changes"]},
            {"codeunit2", "codeunit3", "codeunit4"})
        self.assertEqual(
            {entry["kind"] for entry in plan["source_changes"]},
            {"modified", "removed", "added"})
        self.assertEqual(set(plan["stages"]["global_analysis"]["affected_objects"]),
                         {"codeunit2", "codeunit3", "codeunit4"})
        self.assertNotIn("codeunit1", plan["stages"]["global_analysis"]["affected_objects"])

        proof, sha = self.attestation()
        stages = {}
        for stage in ("extended_validation", "global_analysis",
                      "hardened_stage_knowledge"):
            previous = {"codeunit1": self.receipt(stage, "codeunit1")}
            new = {unit: self.receipt(stage, unit) for unit in ("codeunit2", "codeunit4")}
            stages[stage] = reconcile_knowledge_units(
                plan, stage, previous, new, self.root, proof, sha)
            self.assertEqual(stages[stage]["reused"], ["codeunit1"])
            self.assertEqual(stages[stage]["replaced"], ["codeunit2", "codeunit4"])
            self.assertFalse(stages[stage]["activation_authorized"])
        roles = ("native_sqlite", "semantic_index", "dependency_graph", "symbol_index")
        evidence = {}
        for role in roles:
            target = self.root / (role + ".db")
            with sqlite3.connect(target) as conn:
                conn.execute("CREATE TABLE original_source_evidence (role TEXT, source_sha TEXT)")
                conn.execute("INSERT INTO original_source_evidence VALUES (?,?)",
                             (role, plan["after_zip_sha256"]))
            evidence[role] = {
                "path": target.name,
                "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
                "source_zip_sha256": plan["after_zip_sha256"],
                "analyzer_fingerprint": self.analyzer,
            }
        candidate = propose_current_generation(
            plan, stages, evidence, list(roles), self.root)
        self.assertFalse(candidate["activation_authorized"])
        self.assertFalse(candidate["semantic_answer_accuracy_verified"])
        self.assertEqual(set(candidate["evidence"]), set(roles))
        semantic_manifest = self.root / "source_semantic_manifest.json"
        semantic_manifest.write_text(json.dumps({
            "original_source_zip_sha256": plan["after_zip_sha256"],
            "semantic_index_sha256": evidence["semantic_index"]["sha256"],
            "units_in_semantic_index": len(plan["current_object_sha256"]),
        }))
        candidate["runtime_evidence_integrity"] = verify_runtime_evidence_roles(
            evidence, self.root, plan["after_zip_sha256"],
            semantic_manifest.name)
        candidate["candidate_sha256"] = digest({
            k: v for k, v in candidate.items() if k != "candidate_sha256"
        })
        # The real Native engine consists of a global catalog plus separate
        # original-source candidate SQLite and structural evidence files.
        native_root = self.root / "native"
        (native_root / "candidates").mkdir(parents=True)
        (native_root / "structural").mkdir()
        native_catalog = native_root / "catalog.sqlite"
        with sqlite3.connect(native_catalog) as db:
            db.execute("CREATE TABLE metadata(key TEXT PRIMARY KEY,value TEXT)")
            db.executemany("INSERT INTO metadata VALUES (?,?)", [
                ("schema_version", "1"), ("candidate_count", "2"),
                ("inventory_count", "2"),
                ("source_sha", json.dumps(plan["after_snapshot"])),
            ])
            db.execute("CREATE TABLE candidates("
                       "candidate_id TEXT PRIMARY KEY,source_sha TEXT,"
                       "detail_path TEXT,detail_sha256 TEXT,detail_bytes INTEGER,"
                       "extra_path TEXT,extra_sha256 TEXT,status TEXT)")
            for number in (1, 2):
                name = "native/candidates/" + str(number) + ".sqlite"
                file = self.root / name
                with sqlite3.connect(file) as candidate_db:
                    candidate_db.execute("CREATE TABLE evidence(id INTEGER,source TEXT)")
                    candidate_db.execute("INSERT INTO evidence VALUES (?,?)",
                                         (number, plan["after_snapshot"]))
                structural = self.root / "native/structural" / (str(number) + ".json")
                structural.write_text(json.dumps({"unit": number}))
                db.execute("INSERT INTO candidates VALUES(?,?,?,?,?,?,?,?)", (
                    "Object " + str(number), plan["after_snapshot"], name,
                    hashlib.sha256(file.read_bytes()).hexdigest(),
                    file.stat().st_size,
                    str(structural.relative_to(self.root)),
                    hashlib.sha256(structural.read_bytes()).hexdigest(),
                    "generated",
                ))
        complete_store = GenerationStore(self.root / "complete-current-generation")
        with self.assertRaisesRegex(ValueError, "per-candidate Native SQLite"):
            package_current_generation(
                candidate, evidence, stages, self.root, complete_store,
                "current-nav-source.zip", semantic_manifest.name,
            )
        bundled = package_current_generation(
            candidate, evidence, stages, self.root, complete_store,
            "current-nav-source.zip", semantic_manifest.name,
            "native/catalog.sqlite",
        )
        self.assertFalse(bundled["activation_authorized"])
        self.assertTrue(bundled["native_candidate_inventory_verified"])
        self.assertEqual(bundled["native_candidate_count"], 2)
        self.assertEqual(bundled["unit_artifact_count"],
                         3 * len(plan["current_object_sha256"]))
        folder, manifest = complete_store.validate(bundled["generation"])
        self.assertEqual(len(manifest["files"]), bundled["artifact_count"])
        self.assertTrue((folder / "source/original-nav.zip").is_file())
        self.assertTrue((folder / "evidence/native_sqlite.sqlite").is_file())
        self.assertTrue((folder / "evidence/semantic_index.sqlite").is_file())
        self.assertTrue((folder / "evidence/dependency_graph.sqlite").is_file())
        self.assertTrue((folder / "evidence/symbol_index.sqlite").is_file())
        self.assertTrue((folder / "native/catalog.sqlite").is_file())
        self.assertTrue((folder / "native/candidates/1.sqlite").is_file())
        self.assertTrue((folder / "native/candidates/2.sqlite").is_file())
        self.assertIsNone(complete_store.state()["active"])
        replay = package_current_generation(
            candidate, evidence, stages, self.root, complete_store,
            "current-nav-source.zip", semantic_manifest.name,
            "native/catalog.sqlite",
        )
        self.assertEqual(replay["generation"], bundled["generation"])
        # An independently rehashed but missing stage byte cannot be used to
        # smuggle an incomplete current MCP generation into staging.
        original = self.root / stages["global_analysis"]["receipts"]["codeunit1"]["artifact_path"]
        saved = original.read_bytes()
        original.write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "checksum mismatch"):
            package_current_generation(
                candidate, evidence, stages, self.root,
                complete_store, "current-nav-source.zip", semantic_manifest.name,
                "native/catalog.sqlite",
            )
        original.write_bytes(saved)
        # P9 producer is now materialized as real immutable bytes, not merely
        # a candidate list, and must attach to the *same* P11 current snapshot.
        p9_old = {"codeunit1": self.receipt("hardened_stage_knowledge", "codeunit1")}
        p9_new = {unit: self.receipt("hardened_stage_knowledge", unit)
                  for unit in ("codeunit2", "codeunit4")}
        for filename, payload in (
            ("p9-impact.json", plan),
            ("p9-old.json", p9_old),
            ("p9-new.json", p9_new),
            ("p9-proof.json", proof),
        ):
            (self.root / filename).write_text(json.dumps(payload))
        config = {
            "schema": "nav-unit-stage-config-v1",
            "stage": "hardened_stage_knowledge",
            "impact_manifest": "p9-impact.json",
            "history_database": "history.sqlite",
            "previous_graph": "before.sqlite",
            "current_graph": "after.sqlite",
            "previous_receipts": "p9-old.json",
            "new_receipts": "p9-new.json",
            "dependency_attestation": "p9-proof.json",
            "dependency_attestation_sha256": sha,
            "artifact_directory": ".",
            "isolated_store": "p9-units",
        }
        (self.root / "p9-config.json").write_text(json.dumps(config))
        unit_receipt = stage_from_config(
            self.root / "p9-config.json", self.root / "p9-receipt.json")
        unit_store = GenerationStore(self.root / "p9-units")
        linked = verify_incremental_unit_link(candidate, unit_receipt, unit_store)
        self.assertEqual(linked["unit_count"], len(plan["current_object_sha256"]))
        self.assertEqual(linked["reused_unit_count"], 1)
        self.assertEqual(linked["replaced_unit_count"], 2)
        self.assertFalse(linked["activation_authorized"])
        self.assertIsNone(unit_store.state()["active"])
        snapshot = bind_incremental_source_snapshot(
            {"source_zip_sha256": plan["after_zip_sha256"]},
            plan["after_zip_sha256"], candidate, linked)
        self.assertEqual(
            snapshot["incremental_current_evidence_candidate"]["candidate_sha256"],
            candidate["candidate_sha256"])
        self.assertEqual(
            snapshot["incremental_verified_unit_generation"]["generation"],
            unit_receipt["generation"])
        self.assertNotIn("unit_directory",
                         snapshot["incremental_verified_unit_generation"])
        self.assertNotIn("unit_files",
                         snapshot["incremental_verified_unit_generation"])

        # Actual Staging producer MUST pack bytes, not only an external P9 ID.
        output_store = GenerationStore(self.root / "main-staged-knowledge")
        paths = set()
        dependency_records = {}
        with _staged_verified_unit_files(
                self.root, linked, paths, dependency_records, "history.sqlite"):
            self.assertEqual(len(paths), len(plan["current_object_sha256"]))
            self.assertTrue(all((self.root / relative).is_file()
                                for relative in paths))
            file_digests = {
                relative: hashlib.sha256((self.root / relative).read_bytes()).hexdigest()
                for relative in paths
            }
            generation = output_store.stage(
                self.root, snapshot=snapshot,
                files=file_digests,
                dependencies={relative: {} for relative in paths},
            )
        self.assertFalse((self.root / ".nav-incremental-unit-overlay").exists())
        _, stored = output_store.validate(generation)
        self.assertEqual(set(stored["files"]), paths)
        self.assertIsNone(output_store.state()["active"])
        corrupted_candidate = dict(candidate)
        corrupted_candidate["source_zip_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "exact subset"):
            verify_incremental_unit_link(corrupted_candidate, unit_receipt, unit_store)
        (self.root / "impact.json").write_text(json.dumps(plan))
        for stage, receipt in stages.items():
            (self.root / (stage + ".json")).write_text(json.dumps(receipt))
        config = self.root / "staging-config.json"
        config.write_text(json.dumps({
            "schema": "nav-staging-current-evidence-config-v1",
            "impact_manifest": "impact.json",
            "history_database": "history.sqlite",
            "previous_graph": "before.sqlite",
            "current_graph": "after.sqlite",
            "artifact_root": ".",
            "stage_receipts": {
                stage: stage + ".json" for stage in stages
            },
            "evidence_artifacts": evidence,
            "required_evidence_roles": list(roles),
            "verify_runtime_sqlite_integrity": True,
            "semantic_manifest_path": semantic_manifest.name,
            "source_zip_path": "current-nav-source.zip",
            "native_candidate_catalog": "native/catalog.sqlite",
            "isolated_current_store": "staging-complete-current",
        }))
        self.assertEqual(
            verify_staging_config(config)["candidate_sha256"],
            candidate["candidate_sha256"],
        )
        complete_receipt = self.root / "complete-current-receipt.json"
        complete_cli = stage_complete_current(config, complete_receipt)
        self.assertFalse(complete_cli["activation_authorized"])
        self.assertEqual(complete_cli["candidate_sha256"], candidate["candidate_sha256"])
        self.assertEqual(
            complete_cli["generation"],
            stage_complete_current(config, complete_receipt)["generation"],
        )
        self.assertIsNone(GenerationStore(
            self.root / "staging-complete-current").state()["active"])
        incomplete = json.loads(config.read_text())
        incomplete.pop("verify_runtime_sqlite_integrity")
        config.write_text(json.dumps(incomplete))
        with self.assertRaisesRegex(ValueError, "physical SQLite"):
            verify_staging_config(config)
        incomplete["verify_runtime_sqlite_integrity"] = True
        incomplete.pop("semantic_manifest_path")
        config.write_text(json.dumps(incomplete))
        with self.assertRaisesRegex(ValueError, "semantic manifest"):
            verify_staging_config(config)
        incomplete["semantic_manifest_path"] = semantic_manifest.name
        config.write_text(json.dumps(incomplete))
        result_file = self.root / "candidate-verified.json"
        subprocess.run([
            sys.executable, "scripts/workflows/verify_nav_incremental_generation.py",
            "--config", str(config), "--output", str(result_file),
        ], check=True, capture_output=True, text=True)
        self.assertEqual(
            json.loads(result_file.read_text())["candidate_sha256"],
            candidate["candidate_sha256"],
        )

        unchanged = make_impact_manifest(
            self.history, self.updated, self.updated, self.after_graph,
            self.after_graph, self.analyzer, self.analyzer)
        self.assertEqual(unchanged["source_changes"], [])
        self.assertTrue(all(row["safe_to_skip_producer"]
                            for row in unchanged["stages"].values()))

    def test_p9_actual_immutable_unit_generation_reuses_verified_only(self):
        import shutil
        proof, proof_sha = self.attestation()
        stage = "hardened_stage_knowledge"
        old = {"codeunit1": self.receipt(stage, "codeunit1")}
        changed = {unit: self.receipt(stage, unit)
                   for unit in ("codeunit2", "codeunit4")}
        files = {
            "impact.json": self.impact,
            "old.json": old,
            "new.json": changed,
            "completeness.json": proof,
        }
        for name, value in files.items():
            (self.root / name).write_text(json.dumps(value))
        config = {
            "schema": "nav-unit-stage-config-v1",
            "stage": stage,
            "impact_manifest": "impact.json",
            "history_database": "history.sqlite",
            "previous_graph": "before.sqlite",
            "current_graph": "after.sqlite",
            "previous_receipts": "old.json",
            "new_receipts": "new.json",
            "dependency_attestation": "completeness.json",
            "dependency_attestation_sha256": proof_sha,
            "artifact_directory": ".",
            "isolated_store": "isolated-knowledge-store",
        }
        config_path = self.root / "unit-stage-config.json"
        config_path.write_text(json.dumps(config))
        output = self.root / "p9-generation-receipt.json"
        result = stage_from_config(config_path, output)
        self.assertEqual(result["reused"], ["codeunit1"])
        self.assertEqual(result["replaced"], ["codeunit2", "codeunit4"])
        self.assertFalse(result["activation_authorized"])
        self.assertTrue(output.is_file())
        from knowledge_generation import GenerationStore
        store = GenerationStore(self.root / config["isolated_store"])
        _, manifest = store.validate(result["generation"])
        self.assertEqual(len(manifest["files"]), 3)
        self.assertIsNone(store.state()["active"])
        # Replaying an identical source/receipt must be idempotent.
        repeated = stage_from_config(config_path, output)
        self.assertEqual(repeated["generation"], result["generation"])
        # Active source generations must be rejected before staging writes.
        with mock.patch.object(GenerationStore, "state",
                               return_value={"active": "f" * 64}):
            with self.assertRaisesRegex(ValueError, "isolated store"):
                stage_from_config(config_path, output)
        # Multiple logical units must not silently refer to the same source
        # artifact, even when the file bytes and SHA appear valid.
        duplicate = {key: dict(value) for key, value in changed.items()}
        duplicate["codeunit2"]["artifact_path"] = old["codeunit1"]["artifact_path"]
        duplicate["codeunit2"]["artifact_sha256"] = old["codeunit1"]["artifact_sha256"]
        (self.root / "new.json").write_text(json.dumps(duplicate))
        with self.assertRaisesRegex(ValueError, "Duplicate per-unit artifact path"):
            stage_from_config(config_path, output)
        (self.root / "new.json").write_text(json.dumps(changed))
        # A changed source byte without changing its receipt is always rejected.
        (self.root / old["codeunit1"]["artifact_path"]).write_text("corrupt")
        with self.assertRaisesRegex(ValueError, "Missing or invalid"):
            stage_from_config(config_path, output)
        self.assertIsNone(store.state()["active"])

    def test_partial_or_untrusted_dependency_attestation_cannot_reuse(self):
        proof, sha = self.attestation()
        old = {"codeunit1": self.receipt("hardened_stage_knowledge", "codeunit1")}
        new = {u: self.receipt("hardened_stage_knowledge", u)
               for u in ("codeunit2", "codeunit4")}
        with self.assertRaisesRegex(ValueError, "Missing or invalid"):
            reconcile_knowledge_units(
                self.impact, "hardened_stage_knowledge", old, new, self.root,
                proof, "0" * 64)
        proof["unresolved_dependencies"] = 1
        with self.assertRaisesRegex(ValueError, "Missing or invalid"):
            reconcile_knowledge_units(
                self.impact, "hardened_stage_knowledge", old, new, self.root,
                proof, digest(proof))
        proof["unresolved_dependencies"] = 0
        proof["safe_reuse_candidates"] = ["codeunit2"]
        with self.assertRaisesRegex(ValueError, "Missing or invalid"):
            reconcile_knowledge_units(
                self.impact, "hardened_stage_knowledge", old, new, self.root,
                proof, digest(proof))

    def test_graph_tampering_and_analyzer_change_force_invalidation(self):
        with sqlite3.connect(self.after_graph) as graph:
            graph.execute("INSERT INTO edges VALUES(?,?)",
                          ("Codeunit1", "Codeunit4"))
        with self.assertRaisesRegex(ValueError, "differs"):
            verify_impact_manifest(
                self.impact, self.history, self.before_graph, self.after_graph)
        mutated = make_impact_manifest(
            self.history, self.initial, self.updated, self.before_graph,
            self.after_graph, "0" * 64, self.analyzer)
        self.assertTrue(mutated["requires_full_analysis"])
        self.assertTrue(all(s["mode"] == "revalidate_all"
                            for s in mutated["stages"].values()))


if __name__ == "__main__":
    unittest.main()
