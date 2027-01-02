"""Offline acceptance tests for synthetic C/AL history using original source.

The oracle compares independent raw object bytes across V0/V1/V2, rather
than trusting the mutation script's summary. No actual NAV business runtime,
deploy, production snapshot or real Git history is claimed.
"""
import io
import json
import os
import sqlite3
import zipfile
from pathlib import Path
from unittest import mock

from scripts.nav_history.build_synthetic_datascrip import HEADING, sha
from src.nav_history.zip_history import extract, init_db, ingest_snapshot
from src.nav_history.history_integrity import verify_history_database
from src.nav_history.mcp_readonly import search_history, source_change_report
from src.nav_history.mcp_compare import compare_historical_versions
from src.nav_history.historical_call_impact import trace_historical_call_impact

ROOT = Path(__file__).resolve().parents[1]
BEFORE = "a" * 40
FIRST = "b" * 40
SECOND = "c" * 40


def _source_objects(archive_bytes):
    """Independent byte-exact ZIP reader with no use of indexer object parser."""
    found = {}
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        for info in archive.infolist():
            if not info.filename.lower().endswith((".txt", ".cal")) or info.is_dir():
                continue
            original = archive.read(info)
            heading = HEADING.search(original)
            assert heading is not None and len(HEADING.findall(original)) == 1
            name = heading.group("type").decode() + str(int(heading.group("id")))
            assert name not in found
            found[name] = original
    return found


def _delta(first, second):
    return {
        key: ("added" if key not in first else
              "removed" if key not in second else "modified")
        for key in first.keys() | second.keys()
        if first.get(key) != second.get(key)
    }


def test_qa_original_split_source_snapshots_end_to_end(tmp_path):
    fixture_dir = Path(os.environ["NAV_HISTORY_TEST_FIXTURE_DIR"])
    original = (ROOT / "data/input/datascrip/datascrip.zip").read_bytes()
    one = (fixture_dir / "datascrip-history-v1.zip").read_bytes()
    two = (fixture_dir / "datascrip.zip").read_bytes()
    oracle = json.loads((fixture_dir / "expected-history-changes.json").read_text())
    assert oracle["simulation_only"] and oracle["never_deploy_or_publish"]
    assert sha(original) == oracle["original_source_zip_sha256"]

    baseline, snap1, snap2 = map(_source_objects, (original, one, two))
    diff1, diff2 = _delta(baseline, snap1), _delta(snap1, snap2)
    assert len(baseline) == 4696
    assert len(snap1) == 4698
    assert len(snap2) == 4697
    assert set(diff1) == set(oracle["changed_objects_v1"])
    assert set(diff2) == set(oracle["changed_objects_v2"])
    assert {diff1[x] for x in oracle["added_objects"]} == {"added"}
    assert diff2[oracle["removed_original_object"]] == "removed"
    assert len({x["object_key"] for x in oracle["scenarios"].values()}) == len(oracle["scenarios"])

    # Explicitly prove untouched NAV source is reused bit-for-bit.
    unchanged = baseline.keys() & snap1.keys() & snap2.keys()
    unchanged = [k for k in unchanged if k not in diff1 and k not in diff2]
    assert len(unchanged) > 4600
    assert all(baseline[key] == snap1[key] == snap2[key] for key in unchanged)

    dbpath = tmp_path / "history.sqlite"
    with sqlite3.connect(dbpath) as db:
        init_db(db)
        baseline_result = ingest_snapshot(db, BEFORE, None, "synthetic-git-baseline",
                                          original, "2027-01-02", "qa", "existing pinned original")
        snap1_result = ingest_snapshot(db, FIRST, BEFORE, "synthetic-git-v1",
                                       one, "2027-01-02", "qa", "test version 1")
        snap2_result = ingest_snapshot(db, SECOND, FIRST, "synthetic-git-v2",
                                       two, "2027-01-02", "qa", "test version 2")
        assert baseline_result["objects"] == 4696
        assert snap1_result["objects"] == 4698
        assert snap2_result["objects"] == 4697
        assert snap1_result["added"] == sum(x == "added" for x in diff1.values())
        assert snap1_result["modified"] == sum(x == "modified" for x in diff1.values())
        assert snap2_result["removed"] == sum(x == "removed" for x in diff2.values())
        assert snap2_result["modified"] == sum(x == "modified" for x in diff2.values())
        actual_versions = db.execute("SELECT COUNT(*) FROM object_versions").fetchone()[0]
        independent_versions = len({sha(v) for version in (baseline, snap1, snap2)
                                    for v in version.values()})
        assert actual_versions == independent_versions
        assert actual_versions < len(baseline) + len(snap1) + len(snap2)

    attested = verify_history_database(dbpath, expected_commit=SECOND)
    assert attested["snapshot_count"] == 3
    assert attested["latest_object_count"] == 4697
    assert attested["unique_original_source_versions"] == independent_versions
    assert attested["source_mapping_count"] == (4696 + 4698 + 4697)
    assert attested["source_zip_sha256"] == sha(two)
    before_noop_sha = sha(dbpath.read_bytes())
    with sqlite3.connect(dbpath) as db:
        again = ingest_snapshot(db, SECOND, FIRST, "synthetic-git-v2",
                                two, "2027-01-02", "qa", "test version 2")
        assert again["status"] == "already_indexed"
    assert sha(dbpath.read_bytes()) == before_noop_sha

    with mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(dbpath)}):
        expected_proc = oracle["scenarios"]["procedure_added"]["object_key"]
        before_after = compare_historical_versions(BEFORE, FIRST, expected_proc)
        after_rollback = compare_historical_versions(FIRST, SECOND, expected_proc)
        assert before_after["status"] == "success"
        assert after_rollback["status"] == "success"
        assert "procedure:synthetichistoryprobe" in before_after["procedure_changes"]["added"]
        assert "procedure:synthetichistoryprobe" in after_rollback["procedure_changes"]["removed"]
        # Historical explanations must be tied to original source bytes and
        # must never upgrade possible effects into runtime business facts.
        for comparison in (before_after, after_rollback):
            semantic = comparison["semantic_change_evidence"]
            assert semantic["verified_scope"] == "original_source_static_evidence"
            assert not semantic["runtime_execution_verified"]
            assert not semantic["business_effect_verified"]
            assert not semantic["active_deployment_verified"]
            assert semantic["total_claim_count"] >= 1
            for claim in semantic["claims"]:
                assert claim["runtime_effect"] == "unknown"
                assert claim["business_outcome"] == "unknown"
                assert claim["source_evidence"]["source_sha256"] in {
                    comparison["before"]["source_sha256"],
                    comparison["after"]["source_sha256"],
                }
        field_key = oracle["scenarios"]["table_field_added"]["object_key"]
        field_added = compare_historical_versions(BEFORE, FIRST, field_key)
        field_removed = compare_historical_versions(FIRST, SECOND, field_key)
        assert field_added["field_changes"]["added"]
        assert field_removed["field_changes"]["removed"]
        # P1/P3 are source facts only. The existing source history object
        # comparison must surface both with original snapshot provenance.
        assignment_key = oracle["scenarios"]["numeric_assignment"]["object_key"]
        assignment = compare_historical_versions(BEFORE, FIRST, assignment_key)
        assert assignment["status"] == "success"
        assert not assignment["historical_dataflow"]["runtime_value_verified"]
        assert any(x["added_total"] > 0 for x in
                   assignment["historical_dataflow"]["symbols"].values())
        guarded_key = oracle["scenarios"]["if_guard"]["object_key"]
        guarded = compare_historical_versions(BEFORE, FIRST, guarded_key)
        assert guarded["status"] == "success"
        assert not guarded["historical_cfg_paths"]["business_behavior_verified"]
        assert any(x["added_total"] > 0 for x in
                   guarded["historical_cfg_paths"]["symbols"].values())
        assert any(
            c["change_category"] == "table_field_declaration_changed"
            for c in field_added["semantic_change_evidence"]["claims"]
        )
        assert any(
            c["change_category"] == "table_field_declaration_changed"
            for c in field_removed["semantic_change_evidence"]["claims"]
        )
        deleted = compare_historical_versions(FIRST, SECOND, oracle["removed_original_object"])
        assert deleted["change_kind"] == "removed"
        callee = oracle["synthetic_CALL_edge"]["callee"]
        impact = trace_historical_call_impact(FIRST, SECOND, callee, "Apply",
                                              max_depth=1, max_candidates=80)
        assert impact["status"] == "success", impact
        assert any(e["caller_object"] == oracle["synthetic_CALL_edge"]["caller"]
                   for e in impact["removed_call_paths"]), impact
        assert not impact["runtime_executed"] and not impact["deployment_verified"]
        result = search_history(query="SyntheticHistoryProbe")
        assert result["status"] == "success"
        assert any(hit["object_key"] == expected_proc for hit in result["source_hits"])
        assert not result["evidence_sufficiency"]["sufficient_for_business_outcome"]
        assert result["evidence_sufficiency"]["status"] in {
            "POSSIBLE_RELEVANCE", "UNKNOWN",
        }
        report = source_change_report(SECOND)
        assert report["status"] == "success"
        assert report["deployed_to_production"] == "unknown_without_deployment_record"

    print("NAV_HISTORY_SYNTHETIC_OFFLINE_ACCEPTANCE", {
        "original_object_count": len(baseline),
        "version1_count": len(snap1),
        "version2_count": len(snap2),
        "v1_changed": len(diff1), "v2_changed": len(diff2),
        "unique_source_versions": independent_versions,
        "snapshots": 3,
        "same_source_reuse": True,
        "procedure_add_and_remove": True,
        "field_add_and_remove": True,
        "object_delete": True,
        "typed_call_change": True,
        "model_semantic_accuracy_proved": False,
    })
