#!/usr/bin/env python3
import concurrent.futures
import hashlib
import io
import json
import os
import time
import threading
import urllib.error
import zipfile
from pathlib import Path
from typing import Callable
from urllib.parse import urlsplit

try:
    from .inventory_utils import artifact_cache_path, download_artifact, read_cached_artifact, slug, write_cached_artifact
except ImportError:  # direct script execution from the workflow runner
    from inventory_utils import artifact_cache_path, download_artifact, read_cached_artifact, slug, write_cached_artifact


_rate_lock = threading.Lock()
_rate_until = 0.0

RETRYABLE_HTTP_CODES = {403, 408, 425, 429, 500, 502, 503, 504}


def select_reusable_records(
    records: dict,
    *,
    shard_candidates: list[dict] | None = None,
    pending_candidate_ids: set[str] | None = None,
) -> dict:
    """Select old ZIPs needed for checkpoint restore or zero-work aggregation."""
    selected = records
    if shard_candidates is not None:
        resume_ids = {
            str(item["candidate_id"])
            for item in shard_candidates
            if item.get("resume_checkpoint") is True
        }
        selected = {
            candidate_id: record
            for candidate_id, record in selected.items()
            if candidate_id in resume_ids
        }
    if pending_candidate_ids:
        selected = {
            candidate_id: record
            for candidate_id, record in selected.items()
            if candidate_id not in pending_candidate_ids
        }
    return selected


def download_artifact_with_retry(
    artifact_id: int,
    *,
    downloader: Callable[[int], bytes] | None = None,
    sleep: Callable[[float], None] = time.sleep,
    max_attempts: int = 6,
) -> bytes:
    """Retry transient artifact API/blob failures, refreshing the signed URL each time."""
    if downloader is None:
        downloader = lambda value: download_artifact(
            value, api_timeout=120, redirect_timeout=180
        )
    global _rate_until
    last_error: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        with _rate_lock:
            wait = max(0.0, _rate_until - time.time())
        if wait:
            sleep(wait)
        try:
            return downloader(artifact_id)
        except urllib.error.HTTPError as exc:
            last_error = exc
            if exc.code not in RETRYABLE_HTTP_CODES or attempt == max_attempts:
                raise
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            try:
                delay = max(1.0, float(retry_after)) if retry_after else min(30.0, 2.0 ** attempt)
            except (TypeError, ValueError):
                delay = min(30.0, 2.0 ** attempt)
            host = urlsplit(exc.url).hostname or "unknown"
            if host == "api.github.com" and exc.code in (403, 429):
                headers = exc.headers or {}
                if headers.get("X-RateLimit-Remaining") == "0":
                    try:
                        delay = max(delay, float(headers["X-RateLimit-Reset"]) - time.time() + 5)
                    except (KeyError, ValueError, TypeError):
                        delay = max(delay, 60)
                elif not retry_after:
                    delay = max(delay, 60)
                with _rate_lock:
                    _rate_until = max(_rate_until, time.time() + delay)
            print(
                f"[reusable ZIP] RETRY artifact={artifact_id} "
                f"attempt={attempt}/{max_attempts} HTTP={exc.code} "
                f"host={host} wait={delay:g}s",
                flush=True,
            )
            sleep(delay)
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as exc:
            last_error = exc
            if attempt == max_attempts:
                raise
            delay = min(30.0, 2.0 ** attempt)
            print(
                f"[reusable ZIP] RETRY artifact={artifact_id} "
                f"attempt={attempt}/{max_attempts} "
                f"error={type(exc).__name__} wait={delay:g}s",
                flush=True,
            )
            sleep(delay)
    assert last_error is not None
    raise last_error


def download_one(
    item: tuple[str, dict], root: Path, max_attempts: int = 6
) -> tuple[str, int]:
    candidate_id, record = item
    print(
        f"[reusable ZIP] START candidate={candidate_id} "
        f"artifact={record['result_artifact_name']} id={record['result_artifact_id']}",
        flush=True,
    )
    artifact_id = int(record["result_artifact_id"])
    expected_size = int(record["zip_size_bytes"])
    expected_sha256 = str(record["zip_sha256"])
    zip_bytes = read_cached_artifact("results", artifact_id, expected_size=expected_size)
    if zip_bytes is not None and hashlib.sha256(zip_bytes).hexdigest() != expected_sha256:
        artifact_cache_path("results", artifact_id).unlink(missing_ok=True)
        print(f"[artifact cache] INVALID kind=results id={artifact_id} checksum mismatch; evicted", flush=True)
        zip_bytes = None

    if zip_bytes is None and os.environ.get('NAV_BUNDLE_ONLY') == 'true':
        raise RuntimeError(f'Result bundle missing artifact {artifact_id}; individual download disabled')
    if zip_bytes is None:
        # prepare already downloaded and validated this immutable artifact while
        # checking its manifest. Reuse that outer artifact ZIP instead of making
        # a second GitHub API/blob request for the same artifact ID.
        manifest_cache_path = artifact_cache_path("manifests", artifact_id)
        outer_bytes = read_cached_artifact("manifests", artifact_id)
        if outer_bytes is not None:
            try:
                with zipfile.ZipFile(io.BytesIO(outer_bytes)) as outer:
                    members = [
                        name for name in outer.namelist()
                        if name.lower().endswith(".zip")
                    ]
                    if len(members) != 1:
                        raise ValueError(
                            f"expected one candidate ZIP; found {members[:5]}"
                        )
                    zip_bytes = outer.read(members[0])
                if len(zip_bytes) != expected_size:
                    raise ValueError("ZIP size does not match manifest")
                if hashlib.sha256(zip_bytes).hexdigest() != expected_sha256:
                    raise ValueError("ZIP SHA-256 does not match manifest")
                print(
                    f"[reusable ZIP] SOURCE=validated-manifest-cache artifact={artifact_id}",
                    flush=True,
                )
            except (OSError, ValueError, zipfile.BadZipFile):
                manifest_cache_path.unlink(missing_ok=True)
                print(
                    f"[artifact cache] INVALID kind=manifests id={artifact_id}; "
                    "candidate ZIP extraction/checksum failed; evicted",
                    flush=True,
                )
                zip_bytes = None

        if zip_bytes is None:
            outer_bytes = download_artifact_with_retry(
                artifact_id,
                max_attempts=max_attempts,
            )
            with zipfile.ZipFile(io.BytesIO(outer_bytes)) as outer:
                members = [
                    name for name in outer.namelist()
                    if name.lower().endswith(".zip")
                ]
                if len(members) != 1:
                    raise ValueError(f"expected one candidate ZIP; found {members[:5]}")
                zip_bytes = outer.read(members[0])

            if len(zip_bytes) != expected_size:
                raise ValueError("ZIP size does not match manifest")
            if hashlib.sha256(zip_bytes).hexdigest() != expected_sha256:
                raise ValueError("ZIP SHA-256 does not match manifest")
            print(
                f"[reusable ZIP] SOURCE=github-artifact-download artifact={artifact_id}",
                flush=True,
            )

        write_cached_artifact("results", artifact_id, zip_bytes)

    candidate_key = slug(candidate_id)
    target = root / candidate_key
    target.mkdir(parents=True, exist_ok=True)
    output = target / f"{candidate_key}.zip"
    output.write_bytes(zip_bytes)
    print(
        f"[reusable ZIP] COMPLETE candidate={candidate_id} "
        f"bytes={len(zip_bytes)} checksum=verified",
        flush=True,
    )
    return candidate_id, len(zip_bytes)


def main() -> None:
    index_path = Path("candidate-reuse-index/validated_candidate_artifacts.json")
    if not index_path.is_file():
        print("No reusable artifact index; using this run's candidate ZIPs only.")
        raise SystemExit(0)

    records = json.loads(index_path.read_text())
    shard_raw = os.environ.get("SHARD_CANDIDATES", "").strip()
    shard_candidates = json.loads(shard_raw) if shard_raw else None
    pending_raw = os.environ.get("PENDING_CANDIDATE_IDS", "").strip()
    pending_ids = None
    if pending_raw:
        pending_values = json.loads(pending_raw)
        if not isinstance(pending_values, list) or any(
            not isinstance(item, str) for item in pending_values
        ):
            raise SystemExit("PENDING_CANDIDATE_IDS must be a JSON array of candidate IDs")
        pending_ids = set(pending_values)
    records = select_reusable_records(
        records,
        shard_candidates=shard_candidates,
        pending_candidate_ids=pending_ids,
    )
    if shard_candidates is None and os.environ.get("SUMMARY_CACHE_REUSE") == "true":
        base = Path("reports/datascrip/business_process")
        try:
            registry = json.loads((base / "candidate_manifest.json").read_text())
            cache = json.loads((base / "candidate_summary_cache.json").read_text())
            identity = hashlib.sha256(Path(__file__).with_name("build_candidate_inventory_summary.py").read_bytes()).hexdigest()
            if (cache.get("identity") == identity
                    and registry.get("global_analysis_fingerprint") == os.environ.get("EXPECTED_GLOBAL_FINGERPRINT")
                    and registry.get("analysis_fingerprint") == os.environ.get("ANALYSIS_FINGERPRINT")
                    and registry.get("source_sha") == os.environ.get("SOURCE_SHA")):
                retained = {}
                for cid, artifact in records.items():
                    record = registry.get("candidates", {}).get(cid, {})
                    digest = artifact.get("zip_sha256")
                    report = Path(str(record.get("report") or ""))
                    if (digest and record.get("zip_sha256") == digest
                            and cache.get("metrics", {}).get(cid, {}).get("sha256") == digest
                            and record.get("status") == "completed"
                            and record.get("candidate_id") == cid
                            and not report.is_absolute() and ".." not in report.parts
                            and (base / report).is_file()
                            and record.get("report_sha256") == hashlib.sha256((base / report).read_bytes()).hexdigest()):
                        continue
                    retained[cid] = artifact
                print(f"[reusable ZIP] Digest-bound registry/cache reuse: {len(records)-len(retained)} skipped", flush=True)
                records = retained
        except (OSError, ValueError, TypeError, AttributeError):
            print("[reusable ZIP] Cache unavailable; downloading normally", flush=True)
    root = Path("candidate-results/reused")
    root.mkdir(parents=True, exist_ok=True)
    if not records:
        print("[reusable ZIP] No reusable ZIPs to download.")
        return

    if os.environ.get("NAV_BUNDLE_ONLY") == "true":
        from restore_candidate_bundle import restore
        restore(records)
    max_workers = max(1, min(6, int(os.environ.get("REUSABLE_DOWNLOAD_WORKERS", "4"))))
    max_attempts = max(1, min(8, int(os.environ.get("REUSABLE_DOWNLOAD_ATTEMPTS", "6"))))
    print(
        f"[reusable ZIP] Downloading {len(records)} artifacts concurrently; "
        f"max_workers={max_workers}",
        flush=True,
    )
    failures = []
    completed = 0
    total_bytes = 0
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(download_one, item, root, max_attempts): item[0]
            for item in records.items()
        }
        for future in concurrent.futures.as_completed(futures):
            candidate_id = futures[future]
            try:
                _, size = future.result()
                completed += 1
                total_bytes += size
                if completed == 1 or completed % 25 == 0 or completed == len(records):
                    print(
                        f"[reusable ZIP] PROGRESS {completed}/{len(records)} "
                        f"bytes={total_bytes}",
                        flush=True,
                    )
            except Exception as exc:
                failures.append((candidate_id, exc))
                print(
                    f"[reusable ZIP] FAILED candidate={candidate_id}: "
                    f"{type(exc).__name__}: {exc}",
                    flush=True,
                )

    if failures:
        details = "; ".join(
            f"{candidate_id}: {type(exc).__name__}: {exc}"
            for candidate_id, exc in failures[:10]
        )
        raise SystemExit(
            f"{len(failures)} of {len(records)} reusable ZIP downloads failed. {details}"
        )
    print(
        f"[reusable ZIP] COMPLETE {completed}/{len(records)}; "
        f"verified_bytes={total_bytes}",
        flush=True,
    )


if __name__ == "__main__":
    main()
