"""P12 synthetic single-procedure comment update derived from ORIGINAL NAV ZIP.

Never modifies tracked Datascrip ZIP or active SQLite. Does not publish the
synthetic snapshot. Uses the real source version, graph and history as inputs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sqlite3
import tempfile
import zipfile
from pathlib import Path

from src.nav_history.zip_history import ingest_snapshot
from src.nav_history.incremental_pipeline import make_impact_manifest, verify_impact_manifest

OBJECT = re.compile(r"(?m)^OBJECT\s+Codeunit\s+\d+\b")
BEGIN = re.compile(r"(?mi)^\s*BEGIN\s*$")


def simulate(original: Path, history: Path, graph: Path, report_path: Path) -> dict:
    for source in (original, history, graph):
        if not source.is_file():
            raise ValueError("Missing original-source simulation input")
    # Entire simulation stays in ephemeral temporary storage. No output ZIP or
    # source SQLite generation can be accidentally published to Railway.
    with tempfile.TemporaryDirectory(prefix="nav-synthetic-p12-") as folder:
        root = Path(folder)
        clone = root / "history-local.sqlite"
        altered = root / "datascrip-synthetic.zip"
        shutil.copyfile(history, clone)
        target_identity = None
        with zipfile.ZipFile(original) as archive, zipfile.ZipFile(altered, "w") as output:
            for member in archive.infolist():
                original_member = archive.read(member.filename)
                modified_member = original_member
                if target_identity is None and member.filename.lower().endswith(".txt"):
                    source_text = original_member.decode("cp1252", errors="replace")
                    head = OBJECT.search(source_text)
                    procedure = (re.search(
                        r"(?mi)^\s*(?:LOCAL\s+)?PROCEDURE\s+",
                        source_text[head.end():],
                    ) if head else None)
                    statement = (BEGIN.search(
                        source_text, head.end() + procedure.end()
                    ) if procedure else None)
                    if statement:
                        # A genuine procedure body revision without changing a
                        # business action; no object IDs or process rules are chosen.
                        marker = "  // synthetic-source-history-integrity-test"
                        source_text = (source_text[:statement.end()] + "\n" +
                                       marker + source_text[statement.end():])
                        modified_member = source_text.encode("cp1252", errors="replace")
                        target_identity = head.group(0)
                output.writestr(member, modified_member)
        if target_identity is None:
            raise ValueError("No independently discoverable procedure available for synthetic edit")
        content = altered.read_bytes()
        fake_commit = hashlib.sha256(content).hexdigest()[:40]
        with sqlite3.connect(clone) as connection:
            baseline = connection.execute(
                "SELECT commit_sha,object_count FROM snapshots ORDER BY rowid DESC LIMIT 1"
            ).fetchone()
            if baseline is None or baseline[1] < 2:
                raise ValueError("Real NAV baseline inventory incomplete")
            prior_object_count = connection.execute(
                "SELECT COUNT(*) FROM object_versions"
            ).fetchone()[0]
            result = ingest_snapshot(
                connection, fake_commit, baseline[0], "synthetic-not-git",
                content, "2027-01-01", "local-integration-test",
                "Never upload or publish this synthetic NAV source",
            )
            revisions = connection.execute(
                "SELECT kind,object_key FROM changes WHERE commit_sha=?", (fake_commit,)
            ).fetchall()
            source_version_growth = connection.execute(
                "SELECT COUNT(*) FROM object_versions"
            ).fetchone()[0] - prior_object_count
        if (result["modified"] != 1 or result["added"] != 0
                or result["removed"] != 0 or result["objects"] != baseline[1]
                or len(revisions) != 1 or revisions[0][0] != "modified"
                or source_version_growth != 1):
            raise ValueError("Incremental history simulation did not isolate one source revision")
        # A comment-only procedure edit cannot introduce new static graph edges.
        # The identical original graph is intentionally verified on both sides.
        analyzer = hashlib.sha256(
            Path(__file__).read_bytes()
        ).hexdigest()
        impact = make_impact_manifest(
            clone, baseline[0], fake_commit, graph, graph,
            analyzer, analyzer,
        )
        verify_impact_manifest(impact, clone, graph, graph)
        changed = impact["source_changes"]
        affected = impact["stages"]["global_analysis"]["affected_objects"]
        if (len(changed) != 1
                or changed[0]["kind"] != "modified"
                or changed[0]["classification"] != "non_executable_source_edit"
                or impact["requires_full_analysis"]
                or affected != [changed[0]["object_key"]]):
            raise ValueError("Comment-only original source revision must invalidate only its own evidence")
        report = {
            "schema": "nav-p12-original-source-synthetic-update-v1",
            "baseline_objects": baseline[1],
            "reused_object_versions": prior_object_count,
            "new_object_versions": source_version_growth,
            "changed_source_objects": len(impact["source_changes"]),
            "affected_objects": len(impact["stages"]["global_analysis"]["affected_objects"]),
            "source_impact_sha256": impact["plan_sha256"],
            "graph_sha256": impact["current_graph_sha256"],
            "synthetic": True,
            "modified_tracked_source": False,
            "published_synthetic_generation": False,
            "active_pointer_changed": False,
        }
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, sort_keys=True, indent=2) + "\n")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--history", required=True, type=Path)
    parser.add_argument("--graph", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()
    result = simulate(args.source, args.history, args.graph, args.report)
    print("NAV_P12_REAL_SOURCE_SYNTHETIC_DELTA_VERIFIED", json.dumps(result))


if __name__ == "__main__":
    main()
