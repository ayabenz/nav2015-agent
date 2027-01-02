"""Read-only 4-snapshot test: pinned real Datascrip + 40 synthetic cases.

The source oracle checks byte-exact original membership independently of the
history index and independently of the generator's declared expected counts.
No ZIP or SQLite output is published to GitHub artifacts, private storage,
active NAV history or production.
"""
import hashlib
import io
import json
import os
import sqlite3
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.history_integrity import verify_history_database
from src.nav_history.mcp_compare import compare_historical_versions
from src.nav_history.mcp_readonly import search_history
from src.nav_history.source_diff import get_nav_source_diff, get_nav_change_log
from scripts.nav_history.build_expanded_matrix import HEADING, EXPECTED_BASELINE_SHA

ROOT = Path(__file__).resolve().parents[1]
COMMITS = ["1"*40, "2"*40, "3"*40, "4"*40]
COUNT = 4696


def _contents(data: bytes) -> dict[str, bytes]:
    found = {}
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for info in archive.infolist():
            if info.is_dir() or not info.filename.lower().endswith((".txt", ".cal")):
                continue
            source = archive.read(info)
            match = HEADING.search(source)
            assert match is not None, info.filename
            assert len(HEADING.findall(source)) == 1
            key = match.group("type").decode() + str(int(match.group("id")))
            assert key not in found
            found[key] = source
    return found


def test_original_source_four_snapshots_incremental_and_history(tmp_path):
    out = Path(os.environ["NAV_HISTORY_EXPANDED_FIXTURE_DIR"])
    baseline = (ROOT / "data/input/datascrip/datascrip.zip").read_bytes()
    assert hashlib.sha256(baseline).hexdigest() == EXPECTED_BASELINE_SHA
    manifest = json.loads((out / "expanded-history-matrix.json").read_text())
    assert manifest["simulation_only"] and manifest["never_deploy_or_publish"]
    assert manifest["case_count"] == 40
    original = _contents(baseline)
    assert len(original) == COUNT
    files = [baseline]
    for number in (1, 2, 3):
        path = out / f"datascrip-expanded-v{number}.zip"
        file_data = path.read_bytes()
        assert hashlib.sha256(file_data).hexdigest() == manifest["files"][path.name]["sha256"]
        files.append(file_data)
    snapshots = list(map(_contents, files))
    assert list(map(len, snapshots)) == [COUNT, COUNT+40, COUNT+39, COUNT+40]
    for version in snapshots[1:]:
        for key, raw in original.items():
            assert version[key] == raw, key
    cases = manifest["scenarios"]
    assert len(set(v["object_key"] for v in cases.values())) == 40
    for name, case in cases.items():
        ident = case["object_key"]
        assert ident not in original
        for i, version in enumerate(snapshots[1:]):
            raw = version.get(ident)
            expected = case["v1_v2_v3_sha256"][i]
            assert (raw is None) == (expected is None), (name, i)
            if raw is not None:
                assert hashlib.sha256(raw).hexdigest() == expected, (name, i)

    observed_unique = {hashlib.sha256(raw).hexdigest()
                       for version in snapshots for raw in version.values()}
    change_counts = [
        sum(snapshots[i-1].get(k) != snapshots[i].get(k)
            for k in snapshots[i-1].keys() | snapshots[i].keys())
        for i in range(1, 4)
    ]
    assert change_counts[0] == 40
    assert change_counts[1] > 25
    assert change_counts[2] >= 5

    dbpath = tmp_path / "expanded-history.sqlite"
    with sqlite3.connect(dbpath) as db:
        init_db(db)
        indexed = []
        for i, raw in enumerate(files):
            indexed.append(ingest_snapshot(
                db, COMMITS[i], COMMITS[i-1] if i else None,
                f"qa-extended-{i}", raw, "2027-01-02", "qa",
                "synthetic offline only",
            ))
        for i in range(4):
            assert indexed[i]["objects"] == len(snapshots[i])
        assert db.execute("SELECT COUNT(*) FROM object_versions").fetchone()[0] == len(observed_unique)
        assert db.execute("SELECT COUNT(*) FROM snapshots").fetchone()[0] == 4

    integrity = verify_history_database(dbpath, expected_commit=COMMITS[-1])
    assert integrity["status"] == "verified"
    assert integrity["snapshot_count"] == 4
    assert integrity["unique_original_source_versions"] == len(observed_unique)
    assert integrity["source_mapping_count"] == sum(len(x) for x in snapshots)
    assert integrity["latest_object_count"] == COUNT + 40

    initial_sha = hashlib.sha256(dbpath.read_bytes()).hexdigest()
    with sqlite3.connect(dbpath) as db:
        repeated = ingest_snapshot(
            db, COMMITS[-1], COMMITS[-2], "qa-extended-3", files[-1],
            "2027-01-02", "qa", "synthetic offline only")
        assert repeated["status"] == "already_indexed"
    assert hashlib.sha256(dbpath.read_bytes()).hexdigest() == initial_sha

    with mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(dbpath)}):
        selected = {
            "procedure_added": ("procedure_changes", "added"),
            "procedure_removed": ("procedure_changes", "removed"),
            "table_field_add": ("field_changes", "added"),
            "table_field_delete": ("field_changes", "removed"),
        }
        for name, (section, direction) in selected.items():
            check = compare_historical_versions(
                COMMITS[1], COMMITS[2], cases[name]["object_key"])
            assert check["status"] == "success", (name, check)
            assert check[section][direction], (name, check)
            assert not check["runtime_verified"]
        deleted = compare_historical_versions(
            COMMITS[1], COMMITS[2], cases["history_delete_recreate"]["object_key"])
        resurrected = compare_historical_versions(
            COMMITS[2], COMMITS[3], cases["history_delete_recreate"]["object_key"])
        assert deleted["change_kind"] == "removed"
        assert resurrected["change_kind"] == "added"
        reverted = compare_historical_versions(
            COMMITS[1], COMMITS[3], cases["history_rollback"]["object_key"])
        assert reverted["change_kind"] == "unchanged"
        # Source-backed Git-style diffs, not model-generated patches.
        procedure_key = cases["procedure_added"]["object_key"]
        procedure_diff = get_nav_source_diff(
            COMMITS[1], COMMITS[2], procedure_key,
            procedure="AddedHistoryProcedure", context_lines=1,
        )
        assert procedure_diff["status"] == "success", procedure_diff
        assert procedure_diff["before"]["present"]
        assert procedure_diff["after"]["present"]
        assert procedure_diff["unified_diff"].startswith("--- a/")
        assert "+    PROCEDURE AddedHistoryProcedure();" in procedure_diff["unified_diff"]
        assert procedure_diff["source_verified"]
        assert not procedure_diff["runtime_verified"]
        field_key = cases["table_field_add"]["object_key"]
        field_diff = get_nav_source_diff(COMMITS[1], COMMITS[2], field_key)
        assert field_diff["status"] == "success", field_diff
        assert "+    { 3; ; HistoryFlag; Boolean }" in field_diff["unified_diff"]
        removed_key = cases["history_delete_recreate"]["object_key"]
        removed_diff = get_nav_source_diff(COMMITS[1], COMMITS[2], removed_key)
        readded_diff = get_nav_source_diff(COMMITS[2], COMMITS[3], removed_key)
        assert removed_diff["change_kind"] == "removed"
        assert readded_diff["change_kind"] == "added"
        rolled_key = cases["history_rollback"]["object_key"]
        rolled = get_nav_source_diff(COMMITS[1], COMMITS[3], rolled_key)
        assert rolled["status"] == "success" and rolled["unified_diff"] == ""
        logs = get_nav_change_log(object_key=removed_key, include_diff=True, limit=3)
        assert logs["status"] == "success", logs
        assert {x["change_kind"] for x in logs["entries"]} == {"added", "removed"}
        assert all(x["diff"]["source_verified"] for x in logs["entries"])
        search = search_history(query="SyntheticQA", limit=10)
        assert search["status"] == "success"
        assert search["source_hits"]
        assert not search["runtime_verified"]
        assert not search["evidence_sufficiency"]["sufficient_for_business_outcome"]

    print("NAV_HISTORY_EXPANDED_ORIGINAL_VERIFIED", json.dumps({
        "real_original_objects": COUNT,
        "snapshot_object_counts": [len(x) for x in snapshots],
        "source_unique_versions": len(observed_unique),
        "source_mappings": sum(len(x) for x in snapshots),
        "source_changes_per_revision": change_counts,
        "scenario_count": 40,
        "unchanged_real_sources": True,
        "sqlite_sha_unchanged_after_noop": True,
        "model_answer_quality_proved": False,
    }, sort_keys=True))
