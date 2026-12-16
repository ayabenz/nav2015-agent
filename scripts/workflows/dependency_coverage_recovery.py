#!/usr/bin/env python3
"""Select and verify bounded testing-only NAV dependency coverage recovery."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import urllib.request
import zipfile

from inventory_utils import assess_candidate_source_impact, slug


def read(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def active_dependency_metadata(consolidated: dict, candidate_id: str) -> dict:
    metadata = consolidated.get("dependency_metadata") or {}
    return (metadata.get("candidates") or {}).get(candidate_id, {})


SOURCE_ARCHIVE_PATH = "data/input/datascrip/datascrip.zip"


def same_immutable_source_archive(old_commit: str, new_commit: str) -> bool:
    """Compare Git blob identities without downloading two large NAV archives.

    This is only a selector baseline check. It never authorizes cross-analyzer
    candidate reuse, which is evaluated independently by the worker planner.
    """
    if old_commit == new_commit:
        return True
    for commit in (old_commit, new_commit):
        if not re.fullmatch(r"[0-9a-f]{40}", str(commit or "")):
            return False
        test = subprocess.run(
            ["git", "cat-file", "-e", f"{commit}^{{commit}}"], capture_output=True
        )
        if test.returncode:
            subprocess.run(
                ["git", "fetch", "--no-tags", "--depth=1", "--filter=blob:none",
                 "origin", commit], check=True, capture_output=True
            )
    blobs = [
        subprocess.check_output(
            ["git", "rev-parse", f"{commit}:{SOURCE_ARCHIVE_PATH}"], text=True
        ).strip()
        for commit in (old_commit, new_commit)
    ]
    return bool(blobs[0]) and blobs[0] == blobs[1]


def validate_inputs(global_doc: dict, catalog: dict, generation: dict, expected_fingerprint: str) -> list[str]:
    if (global_doc.get("schema_version") != 3
            or global_doc.get("complete") is not True
            or global_doc.get("global_analysis_fingerprint") != expected_fingerprint):
        raise ValueError("Global Analysis snapshot does not match current analyzer")
    for name, digest in global_doc.get("files", {}).items():
        if Path(name).name != name:
            raise ValueError("Unsafe Global Analysis member name")
        path = Path("global-analysis") / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError("Global Analysis member SHA256 mismatch: " + name)
    candidates = catalog.get("candidates")
    if not isinstance(candidates, list) or not candidates:
        raise ValueError("No candidate catalog")
    ids = [str(row["object"]) for row in candidates]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate candidate catalog IDs")
    metadata = generation.get("dependency_metadata") or {}
    if (generation.get("schema_version") != 1
            or not isinstance(generation.get("manifests"), dict)
            or metadata.get("schema_version") != 1
            or not re.fullmatch(r"[0-9a-f]{40}", str(metadata.get("source_sha") or ""))
            or not re.fullmatch(r"[0-9a-f]{64}", str(metadata.get("global_analysis_fingerprint") or ""))
            or set((metadata.get("candidates") or {})) != set(ids)):
        raise ValueError("Consolidated generation does not match pinned Global Analysis catalog/source")
    if not same_immutable_source_archive(
        metadata["source_sha"], global_doc["source_commit_sha"]
    ):
        raise ValueError(
            "Prior generation uses a different source ZIP blob; cannot use it "
            "even as a coverage-selection baseline"
        )
    return ids


def select(args) -> None:
    global_doc = read("global-analysis/manifest.json")
    catalog = read("global-analysis/candidate_catalog.json")
    generation = read("previous-generation/consolidated-candidate-manifest.json")
    ids = validate_inputs(global_doc, catalog, generation, args.fingerprint)
    incomplete = {
        cid for cid in ids
        if active_dependency_metadata(generation, cid).get("coverage_complete") is False
    }
    # Rank actionable unfinished CALL frontiers first. Historic candidate
    # snapshots are selection hints only: the actual recovery always retraces.
    footprints = {}
    for manifest in generation["manifests"].values():
        cid = manifest.get("candidate_id")
        if cid not in incomplete:
            continue
        snapshot = manifest.get("dependency_snapshot")
        if not isinstance(snapshot, dict):
            continue
        encoded = json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode("utf-8")
        expected_sha = active_dependency_metadata(generation, cid).get("snapshot_sha256")
        if hashlib.sha256(encoded).hexdigest() != expected_sha:
            continue
        footprints[cid] = snapshot.get("coverage") or {}

    def selection_rank(cid: str) -> tuple:
        evidence = footprints.get(cid, {})
        frontier = evidence.get("frontier_count")
        dispatch = evidence.get("object_dispatch_target_count") or 0
        if isinstance(frontier, int) and frontier > 0:
            category = 0 if dispatch == 0 else 1
        elif frontier == 0:
            category = 2
        else:
            category = 3
        return category, cid.casefold()

    if args.candidate_ids.strip():
        requested = [s.strip() for s in re.split(r"[,;\n]+", args.candidate_ids) if s.strip()]
        if len(set(requested)) != len(requested) or not set(requested) <= incomplete:
            raise ValueError("Requested candidates must be unique and in the incomplete catalog")
        chosen = requested
    else:
        chosen = sorted(incomplete, key=selection_rank)[:args.max_candidates]
    if not 1 <= args.max_candidates <= 25 or len(chosen) > args.max_candidates:
        raise ValueError("Selected candidate count outside bounded recovery limit (1..25)")
    report = {
        "schema_version": 1,
        "scope": "testing_only_dependency_coverage_recovery",
        "global_analysis_fingerprint": args.fingerprint,
        "baseline_global_analysis_fingerprint": (generation["dependency_metadata"]["global_analysis_fingerprint"]),
        "baseline_role": "selection_only_never_cross_analyzer_reuse_proof",
        "baseline_source_sha": generation["dependency_metadata"]["source_sha"],
        "baseline_archive_equivalence": "exact_git_blob_identity_only",
        "source_sha": global_doc["source_commit_sha"],
        "candidate_ids": chosen,
        "old_coverage": {
            cid: active_dependency_metadata(generation, cid).get("coverage_complete")
            for cid in chosen
        },
        "selection_evidence": {cid: footprints.get(cid, {}) for cid in chosen},
        "incomplete_catalog_count": len(incomplete),
        "max_candidates": args.max_candidates,
    }
    Path("coverage-selection.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as stream:
        stream.write("candidate_ids=" + ",".join(chosen) + "\n")
        stream.write("count=" + str(len(chosen)) + "\n")
        stream.write("fingerprint=" + args.fingerprint + "\n")
        stream.write("source_sha=" + global_doc["source_commit_sha"] + "\n")
    print(f"Selected {len(chosen)} of {len(incomplete)} incomplete candidates; source-bound GA verified")


def github_artifacts(run_id: str) -> list[dict]:
    base = f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{run_id}/artifacts"
    result = []
    for page in range(1, 20):
        req = urllib.request.Request(
            f"{base}?per_page=100&page={page}",
            headers={
                "Authorization": "Bearer " + os.environ["GH_TOKEN"],
                "Accept": "application/vnd.github+json",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as response:
            group = json.load(response)["artifacts"]
        result.extend(group)
        if len(group) < 100:
            return result
    raise ValueError("Artifact listing exceeded bounded pagination")


def github_download(artifact_id: int) -> bytes:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{os.environ['GITHUB_REPOSITORY']}/actions/artifacts/{artifact_id}/zip",
        headers={
            "Authorization": "Bearer " + os.environ["GH_TOKEN"],
            "Accept": "application/vnd.github+json",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read()


def verify(args) -> None:
    selection = read("coverage-selection/coverage-selection.json")
    expected = set(selection["candidate_ids"])
    records = {}
    artifacts = github_artifacts(args.run_id)
    for artifact in artifacts:
        name = artifact.get("name", "")
        if not name.startswith("candidate-manifest-") or artifact.get("expired"):
            continue
        blob = github_download(int(artifact["id"]))
        digest = (artifact.get("digest") or "").removeprefix("sha256:")
        if not digest or hashlib.sha256(blob).hexdigest() != digest:
            raise ValueError("Manifest artifact digest mismatch: " + name)
        with zipfile.ZipFile(io.BytesIO(blob)) as archive:
            entries = [n for n in archive.namelist() if n.endswith("candidate-manifest.json")]
            if len(entries) != 1:
                raise ValueError("Ambiguous manifest: " + name)
            manifest = json.loads(archive.read(entries[0]))
        cid = manifest.get("candidate_id")
        if cid not in expected or name != "candidate-manifest-" + slug(cid) or cid in records:
            raise ValueError("Unexpected/duplicate candidate manifest: " + name)
        if (manifest.get("status") != "completed"
                or manifest.get("global_analysis_fingerprint") != selection["global_analysis_fingerprint"]
                or manifest.get("source_commit_sha") != selection["source_sha"]
                or manifest.get("schema_version") != 1):
            raise ValueError("Wrong source, fingerprint or status: " + name)
        snapshot = manifest.get("dependency_snapshot")
        if not isinstance(snapshot, dict) or snapshot.get("candidate_id") != cid:
            raise ValueError("Missing candidate dependency snapshot: " + name)
        coverage = snapshot.get("coverage") or {}
        complete = assess_candidate_source_impact(snapshot, set()).get("reusable") is True
        records[cid] = {
            "previous_complete": False,
            "current_complete": complete,
            "coverage": coverage,
            "snapshot_sha256": hashlib.sha256(
                json.dumps(snapshot, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest(),
            "manifest_artifact_id": artifact["id"],
        }
    if set(records) != expected:
        raise ValueError("Candidate manifests missing: " + str(sorted(expected - set(records))))
    report = {
        "schema_version": 1,
        "scope": "testing_only_dependency_coverage_recovery_not_production_acceptance",
        "run_id": args.run_id,
        "source_sha": selection["source_sha"],
        "global_analysis_fingerprint": selection["global_analysis_fingerprint"],
        "candidate_count": len(expected),
        "recovered_count": sum(v["current_complete"] for v in records.values()),
        "still_incomplete_count": sum(not v["current_complete"] for v in records.values()),
        "candidates": records,
    }
    Path("coverage-recovery-report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(f"Recovery verified: {report['recovered_count']} complete, "
          f"{report['still_incomplete_count']} still incomplete; all artifact digests validated")


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("select")
    p.add_argument("--fingerprint", required=True)
    p.add_argument("--candidate-ids", default="")
    p.add_argument("--max-candidates", type=int, default=3)
    p = sub.add_parser("verify")
    p.add_argument("--run-id", type=int, required=True)
    args = parser.parse_args()
    if args.command == "select":
        select(args)
    else:
        verify(args)


if __name__ == "__main__":
    main()
