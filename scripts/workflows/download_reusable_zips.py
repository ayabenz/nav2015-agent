#!/usr/bin/env python3
import hashlib
import io
import json
import zipfile
from pathlib import Path

from inventory_utils import download_artifact, slug


def main() -> None:
    index_path = Path("candidate-reuse-index/validated_candidate_artifacts.json")
    if not index_path.is_file():
        print("No reusable artifact index; using this run's candidate ZIPs only.")
        raise SystemExit(0)

    records = json.loads(index_path.read_text())
    root = Path("candidate-results/reused")
    root.mkdir(parents=True, exist_ok=True)

    for candidate_id, record in records.items():
        print(
            f"[reusable ZIP] START candidate={candidate_id} "
            f"artifact={record['result_artifact_name']} id={record['result_artifact_id']}",
            flush=True,
        )
        try:
            outer_bytes = download_artifact(
                int(record["result_artifact_id"]),
                api_timeout=120,
                redirect_timeout=180,
            )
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
            (target / f"{candidate_key}.zip").write_bytes(zip_bytes)
            print(
                f"[reusable ZIP] COMPLETE candidate={candidate_id} bytes={len(zip_bytes)} checksum=verified",
                flush=True,
            )
        except Exception as exc:
            raise SystemExit(
                f"Failed to retrieve reusable ZIP for {candidate_id}: {type(exc).__name__}: {exc}"
            )


if __name__ == "__main__":
    main()
