"""Immutable, source-backed change impact plan for all NAV pipeline stages.

Planning is independent of business domains and never treats a static edge as
runtime execution. Missing graph evidence forces full invalidation.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
from pathlib import Path

from src.nav_history.impact_plan import plan_change_impact
from nav_ai.analysis.semantic_diff import lexical_tokens

_SHA = re.compile(r"^[0-9a-f]{64}$")
_COMMIT = re.compile(r"^[0-9a-f]{40,64}$")
_STAGES = ("nav_test", "extended_validation", "global_analysis",
           "hardened_stage_knowledge", "current_evidence")


def _hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _snapshot(db: sqlite3.Connection, commit: str) -> tuple[dict[str, str], str]:
    row = db.execute(
        "SELECT zip_sha256,object_count FROM snapshots WHERE commit_sha=?", (commit,)
    ).fetchone()
    if row is None or not _SHA.fullmatch(row[0]):
        raise ValueError("Unknown historical snapshot or invalid source digest")
    rows = db.execute(
        "SELECT object_key,source_sha256 FROM snapshot_objects WHERE commit_sha=?",
        (commit,),
    ).fetchall()
    if len(rows) != row[1] or any(not _SHA.fullmatch(sha) for _, sha in rows):
        raise ValueError("History snapshot source mappings incomplete")
    mapped = dict(rows)
    if len(mapped) != len(rows):
        raise ValueError("Duplicate historical source mapping")
    normalized = {key.casefold(): digest for key, digest in mapped.items()}
    if len(normalized) != len(mapped):
        raise ValueError("Ambiguous NAV object identity after case normalization")
    # SQLite structural integrity is not enough: a deleted or swapped original
    # C/AL source would otherwise poison reuse without breaking the database.
    verified = 0
    for source_hash, data in db.execute("""
        SELECT o.source_sha256, v.source_data
        FROM snapshot_objects o
        LEFT JOIN object_versions v ON v.source_sha256=o.source_sha256
        WHERE o.commit_sha=?
    """, (commit,)):
        if data is None or hashlib.sha256(data).hexdigest() != source_hash:
            raise ValueError("Original NAV source digest mismatch or missing")
        verified += 1
    if verified != len(mapped):
        raise ValueError("History snapshot original source coverage incomplete")
    return normalized, row[0]


def _lexically_equivalent(db: sqlite3.Connection, before_sha: str, after_sha: str) -> bool:
    """Only C/AL whitespace and line comments may differ.

    Structural braces are preserved deliberately; this is not an assertion
    that arbitrary C/AL refactoring is semantically equivalent.
    """
    evidence = []
    for digest in (before_sha, after_sha):
        row = db.execute(
            "SELECT source_data FROM object_versions WHERE source_sha256=?",
            (digest,),
        ).fetchone()
        if row is None or row[0] is None:
            raise ValueError("Source version unavailable during change classification")
        evidence.append(lexical_tokens(
            row[0].decode("utf-8", "surrogateescape"), strip_braces=False,
        ))
    return evidence[0] == evidence[1]


def make_impact_manifest(database: Path, before: str, after: str,
                         previous_graph: Path | None = None,
                         current_graph: Path | None = None,
                         analyzer_fingerprint: str = "",
                         previous_analyzer_fingerprint: str = "") -> dict:
    if not _COMMIT.fullmatch(before) or not _COMMIT.fullmatch(after):
        raise ValueError("Snapshot identifiers must be immutable Git SHA")
    if analyzer_fingerprint and not _SHA.fullmatch(analyzer_fingerprint):
        raise ValueError("Invalid analyzer fingerprint")
    if previous_analyzer_fingerprint and not _SHA.fullmatch(previous_analyzer_fingerprint):
        raise ValueError("Invalid previous analyzer fingerprint")
    if not database.is_file():
        raise ValueError("History database missing")
    with sqlite3.connect(f"file:{database.resolve()}?mode=ro", uri=True) as db:
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("History SQLite integrity check failed")
        old, old_zip = _snapshot(db, before)
        new, new_zip = _snapshot(db, after)
        if before != after:
            ancestor = set()
            pointer = after
            while pointer and pointer not in ancestor:
                ancestor.add(pointer)
                row = db.execute(
                    "SELECT parent_snapshot FROM snapshots WHERE commit_sha=?",
                    (pointer,),
                ).fetchone()
                pointer = row[0] if row else None
            if before not in ancestor:
                raise ValueError("Previous snapshot is not an ancestor of current source")
        before_set, after_set = set(old), set(new)
        changes = []
        for key in sorted(before_set | after_set):
            if old.get(key) == new.get(key):
                continue
            kind = ("added" if key not in before_set else
                    "removed" if key not in after_set else "modified")
            classification = "structural_or_behavioral_change"
            if kind == "modified" and _lexically_equivalent(
                    db, old[key], new[key]):
                classification = "non_executable_source_edit"
            changes.append({"object_key": key, "kind": kind,
                            "classification": classification,
                            "before_sha256": old.get(key),
                            "after_sha256": new.get(key)})
        if before == after and changes:
            raise ValueError("Same source snapshot has unexpected changes")
        if before != after and old_zip == new_zip and changes:
            raise ValueError("Same ZIP source digest has conflicting object versions")
    # A present-but-missing graph must not be mistaken for an optional one.
    for graph_path in (previous_graph, current_graph):
        if graph_path is not None and not graph_path.is_file():
            raise ValueError("Required versioned dependency graph is missing")
    analyzer_same = bool(analyzer_fingerprint and previous_analyzer_fingerprint
                         and analyzer_fingerprint == previous_analyzer_fingerprint)
    impact = plan_change_impact(changes, previous_graph, current_graph)
    # Neither a graph of only the old source nor a graph of only the new source
    # safely captures newly introduced or removed dependencies.
    all_affected = [entry["object"] for entry in impact.get("affected_objects", [])]
    # A metadata-only object edit may still affect reports and validation,
    # so it is not silently omitted from change impact.
    no_source_change = not changes and old_zip == new_zip
    # Source identity alone never proves graph or analyzer identity. A new
    # dependency graph can change the meaning of unchanged C/AL source.
    previous_graph_sha = _hash(previous_graph) if previous_graph and previous_graph.is_file() else None
    current_graph_sha = _hash(current_graph) if current_graph and current_graph.is_file() else None
    graph_same = bool(previous_graph_sha and current_graph_sha
                      and previous_graph_sha == current_graph_sha)
    require_full = bool(
        impact["requires_full_analysis"] or
        not analyzer_same or
        (no_source_change and not graph_same)
    )
    reusable = sorted(after_set - set(all_affected)) if not require_full else []
    stages = {}
    for stage in _STAGES:
        mode = ("reuse_verified" if no_source_change and analyzer_same and graph_same else
                "selective_candidate" if not require_full and changes else
                "revalidate_all")
        stages[stage] = {
            "mode": mode,
            "safe_to_skip_producer": mode == "reuse_verified",
            "must_verify_artifact_sha": True,
            "affected_objects": all_affected if mode == "selective_candidate" else [],
            "reusable_objects": reusable if mode == "selective_candidate" else [],
            "requires_validation": True,
        }
    body = {
        "schema": "nav-universal-change-impact-v1",
        "before_snapshot": before,
        "after_snapshot": after,
        "before_zip_sha256": old_zip,
        "after_zip_sha256": new_zip,
        "analyzer_fingerprint": analyzer_fingerprint or None,
        "previous_analyzer_fingerprint": previous_analyzer_fingerprint or None,
        "source_changes": changes,
        "previous_graph_sha256": previous_graph_sha,
        "current_graph_sha256": current_graph_sha,
        "current_object_sha256": {key.casefold(): digest for key, digest in sorted(new.items())},
        "impact": impact,
        "requires_full_analysis": require_full,
        "stages": stages,
        "runtime_verified": False,
        "semantic_answer_correctness_verified": False,
    }
    encoded = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    body["plan_sha256"] = hashlib.sha256(encoded).hexdigest()
    return body


def verify_impact_manifest(plan: dict, database: Path,
                           previous_graph: Path | None = None,
                           current_graph: Path | None = None) -> dict:
    if plan.get("schema") != "nav-universal-change-impact-v1":
        raise ValueError("Unsupported impact manifest schema")
    expected = make_impact_manifest(
        database, plan["before_snapshot"], plan["after_snapshot"],
        previous_graph, current_graph,
        plan.get("analyzer_fingerprint") or "",
        plan.get("previous_analyzer_fingerprint") or "",
    )
    if plan != expected:
        raise ValueError("Impact plan differs from verified source evidence")
    return expected


def main() -> None:
    parser = argparse.ArgumentParser(description="NAV source-backed pipeline change plan")
    parser.add_argument("--database", required=True, type=Path)
    parser.add_argument("--before", required=True)
    parser.add_argument("--after", required=True)
    parser.add_argument("--previous-graph", type=Path)
    parser.add_argument("--current-graph", type=Path)
    parser.add_argument("--analyzer-fingerprint", default="")
    parser.add_argument("--previous-analyzer-fingerprint", default="")
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = make_impact_manifest(
        args.database, args.before, args.after, args.previous_graph,
        args.current_graph, args.analyzer_fingerprint,
        args.previous_analyzer_fingerprint,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2) + "\n")
    print(json.dumps({"plan_sha256": result["plan_sha256"],
                      "changed": len(result["source_changes"]),
                      "requires_full_analysis": result["requires_full_analysis"]}))


if __name__ == "__main__":
    main()
