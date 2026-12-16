#!/usr/bin/env python3
"""Fail-closed semantic equality for all NAV candidate artifacts from two runs.

Use the verified Codeunit 80 contract for runtime-only differences; never discard
analysis evidence, array order or arbitrary unknown metadata.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import sys
import time
import urllib.request
import urllib.error
import zipfile
from pathlib import Path

PAGE_SIZE = 25


def request(url: str) -> bytes:
    token = os.environ["GH_TOKEN"]
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=180) as response:
                return response.read()
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2**attempt)
    raise AssertionError("unreachable")


def retrieve(artifact: dict, repository: str) -> bytes:
    # GitHub API 302 redirect points to a signed blob URL. Never forward the
    # GitHub bearer token to artifact blob storage (it causes HTTP 401).
    api_url = f"https://api.github.com/repos/{repository}/actions/artifacts/{artifact['id']}/zip"
    headers = {
        "Authorization": f"Bearer {os.environ['GH_TOKEN']}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "nav2015-parity-validation",
    }

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    payload = None
    for attempt in range(3):
        try:
            try:
                with opener.open(urllib.request.Request(api_url, headers=headers), timeout=90) as response:
                    payload = response.read()
            except urllib.error.HTTPError as redirect:
                if redirect.code not in (301, 302, 303, 307, 308):
                    raise
                url = redirect.headers.get("Location")
                if not url:
                    raise RuntimeError("Artifact API redirect missing Location")
                with urllib.request.urlopen(url, timeout=180) as response:
                    payload = response.read()
            break
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)
    assert payload is not None
    digest = artifact.get("digest")
    if not isinstance(digest, str) or not digest.startswith("sha256:"):
        raise ValueError(f"Missing attested artifact digest: {artifact.get('name')}")
    expected = digest.removeprefix("sha256:")
    actual = hashlib.sha256(payload).hexdigest()
    if actual != expected:
        raise ValueError(f"Artifact ZIP sha256 mismatch: {artifact['name']}")
    return payload


def unpack(root_zip: bytes) -> dict[str, bytes]:
    result: dict[str, bytes] = {}

    def add(name: str, data: bytes, depth: int = 0):
        if depth < 3 and zipfile.is_zipfile(io.BytesIO(data)):
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                for member in archive.namelist():
                    if not member.endswith("/"):
                        add(f"{name}!{member}", archive.read(member), depth + 1)
        else:
            result[name] = data

    with zipfile.ZipFile(io.BytesIO(root_zip)) as archive:
        for member in archive.namelist():
            if not member.endswith("/"):
                add(member, archive.read(member))
    if not result:
        raise ValueError("Empty nested candidate artifact")
    return result


def normalize(name: str, value: object) -> object:
    if not isinstance(value, dict):
        return value
    relative_name = name.rsplit("!", 1)[-1]
    if relative_name.endswith("candidate_metadata.json"):
        # The native/Python runtime choice changes the execution identity only.
        # Keep analysis/semantic/source fingerprints in the equality gate.
        value.pop("execution_fingerprint", None)
    elif relative_name.endswith("candidate_progress.json"):
        value.pop("global_analysis_fingerprint", None)
        for entry in value.get("candidate_timings", {}).values():
            entry.pop("duration_seconds", None)
    elif relative_name.startswith("checkpoints/"):
        value.pop("identity", None)
        for entry in value.get("condition_cache", {}).values():
            entry.pop("key", None)
        if isinstance(value.get("local_analysis_cache"), dict):
            value["local_analysis_cache"] = sorted(
                value["local_analysis_cache"].values(),
                key=lambda obj: json.dumps(obj, sort_keys=True),
            )
    elif relative_name.startswith("objects/"):
        checkpoint = value.get("traversal_checkpoint", {})
        if isinstance(checkpoint, dict):
            checkpoint.pop("identity", None)
            for entry in checkpoint.get("condition_cache", {}).values():
                entry.pop("key", None)
            if isinstance(checkpoint.get("local_analysis_cache"), dict):
                checkpoint["local_analysis_cache"] = sorted(
                    checkpoint["local_analysis_cache"].values(),
                    key=lambda obj: json.dumps(obj, sort_keys=True),
                )
    elif relative_name.endswith("process_inventory.json"):
        value.pop("global_analysis_fingerprint", None)
        value.get("limits", {}).pop("checkpoint_identity", None)
        value.get("debug_artifact", {}).pop("global_analysis_fingerprint", None)
        for entry in value.get("candidate_timings", {}).values():
            entry.pop("duration_seconds", None)
    return value


def semantic_equal(left: dict[str, bytes], right: dict[str, bytes]) -> tuple[list[str], list[dict], list[str]]:
    matched: list[str] = []
    changed: list[dict] = []
    excluded: list[str] = []
    for name in sorted(set(left) | set(right)):
        if name not in left or name not in right:
            changed.append({"file": name, "reason": "missing"})
            continue
        if left[name] == right[name]:
            matched.append(name)
            continue
        if name.endswith("debug_metadata.json"):
            excluded.append(name)
            continue
        if name.lower().endswith(".json"):
            try:
                a = normalize(name, json.loads(left[name]))
                b = normalize(name, json.loads(right[name]))
                if a == b:
                    matched.append(name)
                    continue
            except (UnicodeError, ValueError, TypeError, AttributeError) as exc:
                changed.append({"file": name, "reason": "invalid-json", "error": str(exc)})
                continue
        changed.append({
            "file": name,
            "reason": "semantic-or-byte-difference",
            "python_sha256": hashlib.sha256(left[name]).hexdigest(),
            "rust_sha256": hashlib.sha256(right[name]).hexdigest(),
        })
    return matched, changed, excluded


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--index", type=Path, required=True)
    p.add_argument("--batch", type=int, required=True)
    p.add_argument("--report", type=Path, required=True)
    args = p.parse_args()
    index = json.loads(args.index.read_text())
    names = sorted(set(index["python"]) | set(index["rust"]))
    selected = names[PAGE_SIZE * args.batch: PAGE_SIZE * (args.batch + 1)]
    if not selected:
        raise ValueError(f"Empty batch {args.batch}")
    summary = {
        "schema_version": 1,
        "python_run": index["python_run"],
        "rust_run": index["rust_run"],
        "batch": args.batch,
        "candidate_count": len(selected),
        "matched": 0,
        "differences": [],
        "candidate_reports": [],
    }
    for n, name in enumerate(selected, 1):
        if name not in index["python"] or name not in index["rust"]:
            report = {"name": name, "match": False, "reason": "candidate-artifact-missing"}
        else:
            try:
                python = unpack(retrieve(index["python"][name], index["repository"]))
                rust = unpack(retrieve(index["rust"][name], index["repository"]))
                matched, changed, excluded = semantic_equal(python, rust)
                report = {
                    "name": name,
                    "match": not changed,
                    "matched_files": len(matched),
                    "changed": changed[:15],
                    "excluded_runtime_diagnostics": excluded,
                }
            except Exception as exc:
                report = {"name": name, "match": False, "reason": f"{type(exc).__name__}: {exc}"}
        if report["match"]:
            summary["matched"] += 1
        else:
            summary["differences"].append(report)
        summary["candidate_reports"].append(report)
        print(f"[{n}/{len(selected)}] {name}: {'MATCH' if report['match'] else 'DIFF'}", flush=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"PARITY batch={args.batch} matched={summary['matched']}/{len(selected)} differences={len(summary['differences'])}")
    if summary["differences"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
