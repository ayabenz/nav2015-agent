#!/usr/bin/env python3
import concurrent.futures
import hashlib
import io
import json
import os
import time
import urllib.error
import zipfile
from pathlib import Path

from inventory_utils import download_artifact, slug


def _download_reusable_artifact(artifact_id: int) -> bytes:
    """Retry transient GitHub artifact/API/blob-storage failures with a fresh URL."""
    retryable_statuses = {403, 408, 429, 500, 502, 503, 504}
    for attempt in range(5):
        try:
            # download_artifact requests a fresh API redirect on every attempt.
            return download_artifact(
                artifact_id,
                api_timeout=120,
                redirect_timeout=180,
            )
        except urllib.error.HTTPError as exc:
            if exc.code not in retryable_statuses or attempt == 4:
                raise
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            delay = min(30, int(retry_after)) if retry_after and retry_after.isdigit() else min(30, 2 ** (attempt + 1))
            print(
                f"[reusable ZIP] RETRY artifact_id={artifact_id} "
                f"attempt={attempt + 2}/5 http={exc.code} wait={delay}s",
                flush=True,
            )
            time.sleep(delay)
        except (TimeoutError, OSError) as exc:
            if attempt == 4:
                raise
            delay = min(30, 2 ** (attempt + 1))
            print(
                f"[reusable ZIP] RETRY artifact_id={artifact_id} "
                f"attempt={attempt + 2}/5 error={type(exc).__name__} wait={delay}s",
                flush=True,
            )
            time.sleep(delay)
    raise RuntimeError(f"artifact {artifact_id} exhausted retry attempts")


def download_one(item: tuple[str, dict], root: Path) -> tuple[str, int]:
    candidate_id, record = item
    print(
        f"[reusable ZIP] START candidate={candidate_id} "
        f"artifact={record['result_artifact_name']} id={record['result_artifact_id']}",
        flush=True,
    )
    outer_bytes = _download_reusable_artifact(int(record["result_artifact_id"]))
    with zipfile.ZipFile(io.BytesIO(outer_bytes)) as outer:
        members = [
            name for name in outer.namelist() if name.lower().endswith(".zip")
        ]
        if len(members) != 1:
            raise ValueError(f"expected one candidate ZIP; found {members[:5]}")
        zip_bytes = outer.read(members[0])

    if len(zip_bytes) != record["zip_size_bytes"]:
        raise ValueError("ZIP size does not match manifest")
    if hashlib.sha256(zip_bytes).hexdigest() != record["zip_sha256"]:
        raise ValueError("ZIP SHA-256 does not match manifest")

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
    root = Path("candidate-results/reused")
    root.mkdir(parents=True, exist_ok=True)
    if not records:
        print("[reusable ZIP] No reusable ZIPs to download.")
        return

    # Cross-run artifact downloads are served through short-lived signed URLs.
    # Keep concurrency conservative to avoid intermittent blob-storage HTTP 403s.
    max_workers = max(1, min(5, int(os.environ.get("REUSABLE_DOWNLOAD_WORKERS", "4"))))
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
            executor.submit(download_one, item, root): item[0]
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
