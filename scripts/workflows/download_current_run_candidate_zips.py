#!/usr/bin/env python3
"""Download every candidate-result artifact produced by the current workflow run.

The GitHub download-artifact action's pattern-based aggregate download did not
reliably surface every candidate ZIP in large runs. This downloader explicitly
paginates the run-artifact API and verifies the expected pending-candidate count.
"""
from __future__ import annotations

import concurrent.futures
import hashlib
import io
import json
import os
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path
from typing import Callable

RETRYABLE_HTTP_CODES = {403, 408, 425, 429, 500, 502, 503, 504}

try:
    from .inventory_utils import slug
    from .download_reusable_zips import download_artifact_with_retry
except ImportError:  # direct script execution from the workflow runner
    from inventory_utils import slug
    from download_reusable_zips import download_artifact_with_retry


def collect_candidate_artifacts(
    fetch_page: Callable[[int], dict], *, per_page: int = 100,
    manifest_sink: list[dict] | None = None
) -> list[dict]:
    """Collect all non-expired candidate-result artifacts across API pages."""
    if per_page < 1:
        raise ValueError("per_page must be positive")

    selected: list[dict] = []
    seen_ids: set[int] = set()
    page = 1
    while True:
        payload = fetch_page(page)
        artifacts = payload.get("artifacts", [])
        if not isinstance(artifacts, list):
            raise ValueError(f"Invalid artifact list on page {page}")
        for artifact in artifacts:
            name = str(artifact.get("name", ""))
            if artifact.get("expired"):
                continue
            if name.startswith("candidate-manifest-"):
                if manifest_sink is not None:
                    manifest_sink.append(artifact)
                continue
            if not name.startswith("candidate-result-"):
                continue
            artifact_id = int(artifact["id"])
            if artifact_id in seen_ids:
                continue
            seen_ids.add(artifact_id)
            selected.append(artifact)
        if len(artifacts) < per_page:
            break
        page += 1

    selected.sort(key=lambda item: str(item["name"]))
    names = [str(item["name"]) for item in selected]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate candidate-result artifact names in current run")
    return selected


def _download_one(
    artifact: dict, destination: Path, downloader: Callable[[int], bytes]
) -> tuple[str, int]:
    name = str(artifact["name"])
    candidate_slug = name.removeprefix("candidate-result-")
    if not candidate_slug or slug(candidate_slug) != candidate_slug:
        raise ValueError(f"Unsafe candidate artifact name: {name}")

    outer_bytes = downloader(int(artifact["id"]))
    expected_size = artifact.get("size_in_bytes")
    if expected_size is None or int(expected_size) != len(outer_bytes):
        raise ValueError(
            f"{name}: downloaded artifact size mismatch; "
            f"expected={expected_size}, actual={len(outer_bytes)}"
        )
    expected_digest = str(artifact.get("digest") or "")
    if not expected_digest.startswith("sha256:"):
        raise ValueError(f"{name}: GitHub artifact SHA-256 digest is missing")
    actual_digest = hashlib.sha256(outer_bytes).hexdigest()
    if actual_digest != expected_digest.removeprefix("sha256:"):
        raise ValueError(
            f"{name}: GitHub artifact SHA-256 mismatch; "
            f"expected={expected_digest}, actual=sha256:{actual_digest}"
        )

    with zipfile.ZipFile(io.BytesIO(outer_bytes)) as outer:
        members = [
            member
            for member in outer.namelist()
            if not member.endswith("/") and member.lower().endswith(".zip")
        ]
        if len(members) != 1:
            raise ValueError(
                f"{name}: expected exactly one nested candidate ZIP; found {members[:5]}"
            )
        candidate_zip = outer.read(members[0])

    target_dir = destination / candidate_slug
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / f"{candidate_slug}.zip"
    target.write_bytes(candidate_zip)
    return name, len(candidate_zip)


def download_candidate_artifacts(
    artifacts: list[dict],
    destination: Path,
    *,
    expected_count: int,
    downloader: Callable[[int], bytes] = download_artifact_with_retry,
    max_workers: int = 10,
) -> int:
    if len(artifacts) != expected_count:
        raise RuntimeError(
            "Current-run candidate artifact count mismatch: "
            f"expected={expected_count}, discovered={len(artifacts)}. "
            "Refusing to publish a partial candidate registry."
        )
    if not artifacts:
        print("[current-run ZIP] No pending candidates produced artifacts.")
        return 0

    destination.mkdir(parents=True, exist_ok=True)
    started_at = time.monotonic()
    workers = max(1, min(max_workers, len(artifacts)))
    completed = 0
    failures: list[tuple[str, Exception]] = []
    total_bytes = 0
    print(
        f"[current-run ZIP] Downloading {len(artifacts)} artifacts; "
        f"max_workers={workers}",
        flush=True,
    )
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(_download_one, artifact, destination, downloader): artifact
            for artifact in artifacts
        }
        for future in concurrent.futures.as_completed(futures):
            artifact = futures[future]
            name = str(artifact["name"])
            try:
                _, size = future.result()
                completed += 1
                total_bytes += size
                if completed == 1 or completed % 25 == 0 or completed == len(artifacts):
                    print(
                        f"[current-run ZIP] PROGRESS {completed}/{len(artifacts)} "
                        f"verified_bytes={total_bytes}",
                        flush=True,
                    )
            except Exception as exc:
                failures.append((name, exc))
                print(
                    f"[current-run ZIP] FAILED {name}: {type(exc).__name__}: {exc}",
                    flush=True,
                )

    if failures:
        details = "; ".join(
            f"{name}: {type(exc).__name__}: {exc}" for name, exc in failures[:10]
        )
        raise RuntimeError(
            f"{len(failures)} of {len(artifacts)} candidate ZIP downloads failed. {details}"
        )
    print(
        f"[current-run ZIP] COMPLETE {completed}/{len(artifacts)}; "
        f"verified_bytes={total_bytes} elapsed_seconds={time.monotonic() - started_at:.3f}",
        flush=True,
    )
    return completed


def _fetch_artifact_page(
    page: int,
    *,
    opener: Callable = urllib.request.urlopen,
    sleep: Callable[[float], None] = time.sleep,
    max_attempts: int = 6,
) -> dict:
    repository = os.environ["GH_REPOSITORY"]
    run_id = verified_artifact_run_id(os.environ)
    token = os.environ["GH_TOKEN"]
    url = (
        f"https://api.github.com/repos/{repository}/actions/runs/{run_id}/artifacts"
        f"?per_page=100&page={page}"
    )
    request = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "nav2015-candidate-inventory",
        },
    )
    last_error: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            with opener(request, timeout=60) as response:
                payload = json.loads(response.read().decode("utf-8"))
            if not isinstance(payload, dict):
                raise ValueError(f"Invalid artifact API response on page {page}")
            return payload
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code not in RETRYABLE_HTTP_CODES or attempt == max_attempts:
                raise
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            try:
                delay = max(1.0, float(retry_after)) if retry_after else min(30.0, 2.0 ** attempt)
            except (TypeError, ValueError):
                delay = min(30.0, 2.0 ** attempt)
            print(
                f"[current-run ZIP] API RETRY page={page} "
                f"attempt={attempt}/{max_attempts} HTTP={exc.code} wait={delay:g}s",
                flush=True,
            )
            sleep(delay)
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as exc:
            last_error = exc
            if attempt == max_attempts:
                raise
            delay = min(30.0, 2.0 ** attempt)
            print(
                f"[current-run ZIP] API RETRY page={page} "
                f"attempt={attempt}/{max_attempts} error={type(exc).__name__} wait={delay:g}s",
                flush=True,
            )
            sleep(delay)
    assert last_error is not None
    raise last_error


def configured_download_workers(raw: str) -> int:
    """Bound artifact download concurrency to avoid unbounded API pressure."""
    try:
        workers = int(raw)
    except (TypeError, ValueError) as exc:
        raise ValueError("CURRENT_RUN_DOWNLOAD_WORKERS must be an integer from 1 to 32") from exc
    if not 1 <= workers <= 32:
        raise ValueError("CURRENT_RUN_DOWNLOAD_WORKERS must be an integer from 1 to 32")
    return workers


def validate_recovery_run_metadata(
    run: dict, jobs: list[dict], *, expected_run_id: str, expected_source_sha: str,
    verified_global_manifest: dict | None = None
) -> None:
    """Fail closed unless GitHub confirms a completed worker generation."""
    if str(run.get("id")) != expected_run_id:
        raise ValueError("Recovery GitHub run ID mismatch")
    if run.get("status") != "completed" or run.get("event") != "workflow_dispatch":
        raise ValueError("Recovery run must be a completed explicit dispatch")
    if run.get("head_branch") != "datascrip":
        raise ValueError("Recovery run branch mismatch")
    inputs = run.get("inputs") or {}
    pinned_sha = inputs.get("expected_commit_sha")
    # The workflow-run REST response may omit dispatch inputs. A run whose
    # immutable head SHA is exactly the expected source is still safe to reuse.
    # Never allow an absent input to authorize a different source revision.
    if pinned_sha:
        if pinned_sha != expected_source_sha:
            raise ValueError("Recovery run pinned source revision mismatch")
    elif run.get("head_sha") != expected_source_sha:
        # A Hardened workflow dispatched after Global checkpoint publication can
        # have a newer branch head than the exact validated SOURCE SHA. Permit
        # this only with the original run's digest-verified Global artifact,
        # never from a caller's unauthenticated source revision assertion.
        if not verified_global_manifest or verified_global_manifest.get("source_commit_sha") != expected_source_sha:
            raise ValueError("Recovery run source SHA is not authenticated by GitHub or verified Global artifact")
    if not jobs or sum(job.get("name") == "prepare" and job.get("conclusion") == "success" for job in jobs) != 1:
        raise ValueError("Recovery prepare job not uniquely verified")
    if sum(job.get("name") == "bootstrap" and job.get("conclusion") == "success" for job in jobs) != 1:
        raise ValueError("Recovery bootstrap job not uniquely verified")
    workers = [job for job in jobs if str(job.get("name", "")).startswith("worker(")]
    if not workers or any(job.get("conclusion") != "success" for job in workers):
        raise ValueError("Recovery worker generation is incomplete")
    import re
    shard_ids = []
    for job in workers:
        match = re.fullmatch(r"worker\(shard (\d+), (\d+) candidates\)", str(job["name"]))
        if not match or int(match.group(2)) < 1:
            raise ValueError("Recovery worker shard identity is invalid")
        shard_ids.append(int(match.group(1)))
    if sorted(shard_ids) != list(range(len(workers))):
        raise ValueError("Recovery worker shards are missing or duplicated")


def verify_recovery_run_with_github(
    environment: dict[str, str],
    *,
    fetch_json: Callable[[str], dict] | None = None,
) -> None:
    """Attest the source run using authenticated GitHub API, never caller assertions."""
    run_id = environment.get("CANDIDATE_ARTIFACT_RUN_ID", "").strip()
    if not run_id or run_id == environment.get("GITHUB_RUN_ID"):
        return
    if not run_id.isdecimal() or int(run_id) <= 0:
        raise ValueError("Invalid recovery run ID")
    source_sha = environment.get("SOURCE_SHA", "")
    if len(source_sha) != 40 or any(c not in "0123456789abcdef" for c in source_sha):
        raise ValueError("Recovery source SHA must be an exact lowercase commit SHA")
    repo = environment["GH_REPOSITORY"]
    if not repo or "/" not in repo:
        raise ValueError("Invalid GitHub repository")
    token = environment["GH_TOKEN"]
    def github_json(url: str) -> dict:
        request = urllib.request.Request(url, headers={
            "Authorization": f"Bearer {token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "nav2015-recovery-verifier",
        })
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.load(response)
    fetch = fetch_json or github_json
    base = f"https://api.github.com/repos/{repo}/actions/runs/{run_id}"
    run = fetch(base)
    jobs: list[dict] = []
    page = 1
    while True:
        payload = fetch(f"{base}/jobs?filter=latest&per_page=100&page={page}")
        batch = payload.get("jobs", [])
        if not isinstance(batch, list):
            raise ValueError("Malformed recovery jobs API response")
        jobs.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    verified_global_manifest = None
    manifest_path = environment.get("RECOVERY_PINNED_GLOBAL_MANIFEST_PATH", "").strip()
    if manifest_path:
        manifest_file = Path(manifest_path)
        catalog_file = manifest_file.with_name("candidate_catalog.json")
        if not manifest_file.is_file() or not catalog_file.is_file():
            raise ValueError("Pinned recovery Global artifact is missing")
        verified_global_manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
        if (verified_global_manifest.get("complete") is not True
                or verified_global_manifest.get("source_commit_sha") != source_sha
                or verified_global_manifest.get("global_analysis_fingerprint") != environment["EXPECTED_GLOBAL_FINGERPRINT"]
                or verified_global_manifest.get("files", {}).get("candidate_catalog.json") !=
                hashlib.sha256(catalog_file.read_bytes()).hexdigest()):
            raise ValueError("Pinned Global candidate catalog/source/fingerprint integrity mismatch")
    validate_recovery_run_metadata(
        run, jobs, expected_run_id=run_id, expected_source_sha=source_sha,
        verified_global_manifest=verified_global_manifest,
    )
    # The source workflow must belong to the exact Hardened workflow definition.
    # A successful unrelated dispatch must never authorize candidate recovery.
    expected_workflow_path = ".github/workflows/datascrip-candidate-inventory-hardened.yml"
    if run.get("path") != expected_workflow_path:
        raise ValueError("Recovery run workflow path mismatch")
    if run.get("repository", {}).get("full_name") != repo:
        raise ValueError("Recovery run repository identity mismatch")
    # Bind the caller's pending count to authenticated source worker declarations.
    # Otherwise a recovery caller could silently request only a subset of shards.
    import re
    worker_counts = [
        int(re.fullmatch(r"worker\(shard (\d+), (\d+) candidates\)", job["name"]).group(2))
        for job in jobs if str(job.get("name", "")).startswith("worker(")
    ]
    authenticated_pending = sum(worker_counts)
    try:
        requested_pending = int(environment["EXPECTED_PENDING_COUNT"])
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError("Recovery pending candidate count is missing or invalid") from exc
    if requested_pending != authenticated_pending:
        raise ValueError(
            f"Recovery pending candidate count mismatch: requested={requested_pending}, "
            f"authenticated={authenticated_pending}"
        )
    # Authenticate the complete artifact inventory before downloading any result.
    # A count of result ZIPs alone cannot prove corresponding manifest retention.
    artifact_names: set[str] = set()
    artifact_page = 1
    while True:
        payload = fetch(
            f"{base}/artifacts?per_page=100&page={artifact_page}"
        )
        batch = payload.get("artifacts", [])
        if not isinstance(batch, list):
            raise ValueError("Malformed recovery artifacts API response")
        for artifact in batch:
            name = str(artifact.get("name", ""))
            if name.startswith(("candidate-result-", "candidate-manifest-")) or name == f"candidate-global-analysis-{run_id}":
                if name in artifact_names:
                    raise ValueError("Duplicate recovery artifact name")
                if artifact.get("expired") or int(artifact.get("size_in_bytes") or 0) <= 0:
                    raise ValueError("Recovery artifact expired or empty")
                digest = str(artifact.get("digest") or "")
                if not digest.startswith("sha256:") or len(digest) != 71 or any(
                    char not in "0123456789abcdef" for char in digest[7:]
                ):
                    raise ValueError("Recovery artifact lacks authenticated SHA-256 digest")
                artifact_names.add(name)
        if len(batch) < 100:
            break
        artifact_page += 1
    results = {name.removeprefix("candidate-result-") for name in artifact_names if name.startswith("candidate-result-")}
    manifests = {name.removeprefix("candidate-manifest-") for name in artifact_names if name.startswith("candidate-manifest-")}
    if len(results) != authenticated_pending or results != manifests:
        raise ValueError("Recovery candidate result/manifest artifact set incomplete")
    if f"candidate-global-analysis-{run_id}" not in artifact_names:
        raise ValueError("Recovery Global Analysis artifact missing")
    # Verify that the run actually produced a complete artifact set separately;
    # the downloader checks artifact count and each outer archive SHA-256.
    environment["RECOVERY_VERIFIED_RUN_ID"] = run_id
    environment["RECOVERY_SOURCE_SHA"] = source_sha
    environment["RECOVERY_GLOBAL_FINGERPRINT"] = environment["EXPECTED_GLOBAL_FINGERPRINT"]
    environment["RECOVERY_ANALYSIS_FINGERPRINT"] = environment["ANALYSIS_FINGERPRINT"]


def verified_artifact_run_id(environment: dict[str, str]) -> str:
    """Select a recovery run only with explicit immutable snapshot attestation.

    A caller must supply the expected source SHA and both analysis fingerprints;
    the actual candidate ZIP metadata is independently verified by the merger.
    """
    current = environment["GITHUB_RUN_ID"]
    requested = environment.get("CANDIDATE_ARTIFACT_RUN_ID", "").strip()
    if not requested:
        return current
    if not requested.isdecimal() or int(requested) <= 0:
        raise ValueError("Recovery artifact run ID must be a positive integer")
    if requested == current:
        return current
    required = (
        "RECOVERY_SOURCE_SHA",
        "RECOVERY_GLOBAL_FINGERPRINT",
        "RECOVERY_ANALYSIS_FINGERPRINT",
        "RECOVERY_VERIFIED_RUN_ID",
    )
    missing = [key for key in required if not environment.get(key)]
    if missing or environment["RECOVERY_VERIFIED_RUN_ID"] != requested:
        raise ValueError("Cross-run recovery requires verified immutable run provenance")
    if environment.get("SOURCE_SHA") != environment["RECOVERY_SOURCE_SHA"]:
        raise ValueError("Cross-run recovery source revision mismatch")
    if environment.get("EXPECTED_GLOBAL_FINGERPRINT") != environment["RECOVERY_GLOBAL_FINGERPRINT"]:
        raise ValueError("Cross-run recovery global fingerprint mismatch")
    if environment.get("ANALYSIS_FINGERPRINT") != environment["RECOVERY_ANALYSIS_FINGERPRINT"]:
        raise ValueError("Cross-run recovery analyzer fingerprint mismatch")
    return requested



def download_worker_manifest_metrics(
    artifacts: list[dict], candidate_zips: list[dict], destination: Path,
    *, downloader: Callable[[int], bytes] = download_artifact_with_retry,
    max_workers: int = 8,
) -> None:
    """Read small Worker manifests from the same paginated API inventory as ZIPs.

    The GitHub outer archive SHA-256 is checked before trusting the embedded
    manifest. Summary verifies the candidate ZIP digest and fingerprints again.
    Legacy manifests without metrics are allowed for immutable recovery.
    """
    expected = {str(item["name"]).removeprefix("candidate-result-") for item in candidate_zips}
    names = [str(item.get("name", "")) for item in artifacts]
    received = [name.removeprefix("candidate-manifest-") for name in names]
    if len(received) != len(set(received)) or set(received) != expected:
        raise ValueError("Worker manifest/ZIP artifact sets disagree")
    destination.mkdir(parents=True, exist_ok=True)

    def read_one(artifact: dict) -> tuple[str, dict | None]:
        name = str(artifact["name"])
        candidate_slug = name.removeprefix("candidate-manifest-")
        if not candidate_slug or slug(candidate_slug) != candidate_slug:
            raise ValueError(f"Unsafe worker manifest artifact: {name}")
        outer_bytes = downloader(int(artifact["id"]))
        if int(artifact.get("size_in_bytes") or -1) != len(outer_bytes):
            raise ValueError(f"{name}: manifest outer archive size mismatch")
        expected_digest = str(artifact.get("digest") or "")
        if not expected_digest.startswith("sha256:") or len(expected_digest) != 71:
            raise ValueError(f"{name}: missing authenticated outer archive digest")
        if hashlib.sha256(outer_bytes).hexdigest() != expected_digest[7:]:
            raise ValueError(f"{name}: manifest outer archive checksum mismatch")
        with zipfile.ZipFile(io.BytesIO(outer_bytes)) as archive:
            members = [item for item in archive.namelist() if not item.endswith("/")]
            if len(members) != 1 or Path(members[0]).name != "candidate-manifest.json":
                raise ValueError(f"{name}: unexpected worker manifest archive members")
            manifest = json.loads(archive.read(members[0]))
        if (not isinstance(manifest, dict)
                or manifest.get("candidate_id", "").replace(" ", "_") != candidate_slug
                or manifest.get("status") != "completed"):
            raise ValueError(f"{name}: worker manifest identity/status mismatch")
        record = manifest.get("aggregate_metrics")
        if record is not None:
            if (not isinstance(record, dict)
                    or record.get("schema") != "nav-worker-aggregate-metrics-v1"
                    or record.get("candidate_id") != manifest["candidate_id"]
                    or record.get("candidate_zip_sha256") != manifest.get("zip_sha256")
                    or record.get("sqlite_sha256") != manifest.get("sqlite_sha256")
                    or record.get("global_analysis_fingerprint") != manifest.get("global_analysis_fingerprint")
                    or record.get("analysis_fingerprint") != manifest.get("analysis_fingerprint")):
                raise ValueError(f"{name}: invalid Worker metric provenance")
        return candidate_slug, record

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=max(1, min(max_workers, len(artifacts) or 1))
    ) as pool:
        results = list(pool.map(read_one, artifacts))
    for candidate_slug, record in results:
        if record is not None:
            (destination / (candidate_slug + ".json")).write_text(
                json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n",
                encoding="utf-8",
            )
    print(f"[worker metrics] VERIFIED manifests={len(artifacts)} metric_receipts={sum(record is not None for _, record in results)}", flush=True)


def main() -> None:
    expected_count = int(os.environ["EXPECTED_PENDING_COUNT"])
    verify_recovery_run_with_github(os.environ)
    manifest_artifacts: list[dict] = []
    artifacts = collect_candidate_artifacts(_fetch_artifact_page, manifest_sink=manifest_artifacts)
    print(
        f"[current-run ZIP] discovered={len(artifacts)} "
        f"expected_pending={expected_count}",
        flush=True,
    )
    download_candidate_artifacts(
        artifacts,
        Path("candidate-results/current-run"),
        expected_count=expected_count,
        max_workers=configured_download_workers(os.environ.get("CURRENT_RUN_DOWNLOAD_WORKERS", "24")),
    )
    if os.environ.get("DOWNLOAD_WORKER_METRICS", "false").lower() == "true":
        download_worker_manifest_metrics(
            manifest_artifacts, artifacts, Path("candidate-metrics"),
            max_workers=min(8, configured_download_workers(os.environ.get("CURRENT_RUN_DOWNLOAD_WORKERS", "24"))),
        )


if __name__ == "__main__":
    main()
