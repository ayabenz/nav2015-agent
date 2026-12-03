#!/usr/bin/env python3
import json
import os
import shutil
import tempfile
import zipfile
from pathlib import Path

from inventory_utils import slug


def main() -> None:
    base = Path("reports/datascrip/business_process")
    manifest_path = base / "candidate_manifest.json"
    fingerprint = os.environ["EXPECTED_GLOBAL_FINGERPRINT"]
    analysis_fp = os.environ["ANALYSIS_FINGERPRINT"]
    expected_count = int(os.environ["EXPECTED_CANDIDATE_COUNT"])

    state = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    if state.get("global_analysis_fingerprint") != fingerprint:
        state = {
            "schema_version": 1,
            "global_analysis_fingerprint": fingerprint,
            "analysis_fingerprint": analysis_fp,
            "source_sha": os.environ["SOURCE_SHA"],
            "total_candidate_count": expected_count,
            "candidates": {},
        }

    records = state.setdefault("candidates", {})
    destination = base / "candidates"
    destination.mkdir(parents=True, exist_ok=True)
    merged = 0

    result_roots = []
    extraction_root = Path(tempfile.mkdtemp(prefix="candidate-results-"))
    zip_paths = sorted(Path("candidate-results").rglob("*.zip"))
    for zip_path in zip_paths:
        extracted = extraction_root / zip_path.parent.name / zip_path.stem
        extracted.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(zip_path) as archive:
            for member in archive.infolist():
                member_path = Path(member.filename)
                if member_path.is_absolute() or ".." in member_path.parts:
                    raise SystemExit(
                        f"Unsafe path in candidate ZIP {zip_path}: {member.filename}"
                    )
            archive.extractall(extracted)
        result_roots.append(extracted)

    # Backward compatibility: accept uncompressed artifacts from older workflow runs.
    result_roots.extend(
        path.parent for path in Path("candidate-results").rglob("process_inventory.json")
    )

    for artifact in result_roots:
        inventory_path = artifact / "process_inventory.json"
        progress_path = artifact / "candidate_progress.json"
        if not inventory_path.is_file() or not progress_path.is_file():
            raise SystemExit(f"Incomplete candidate artifact: {artifact}")

        inventory = json.loads(inventory_path.read_text())
        progress = json.loads(progress_path.read_text())
        candidates = inventory.get("mapping", {}).get("candidates", [])
        if (
            len(candidates) != 1
            or progress.get("batch_complete") is not True
            or int(progress.get("completed_count", 0)) != 1
        ):
            raise SystemExit(f"Candidate artifact failed validation: {artifact}")

        candidate = candidates[0]
        candidate_id = str(candidate["object"])
        metadata_path = artifact / "candidate_metadata.json"
        if metadata_path.is_file():
            metadata = json.loads(metadata_path.read_text())
            if str(metadata.get("candidate_id")) != candidate_id:
                raise SystemExit(f"Candidate metadata identity mismatch: {artifact}")
            if metadata.get("global_analysis_fingerprint") != fingerprint:
                raise SystemExit(
                    f"Candidate artifact Global Analysis fingerprint mismatch: {artifact}"
                )
            index = int(metadata["candidate_index"])
        else:
            # Backward compatibility for pre-metadata numeric-folder artifacts.
            try:
                index = int(artifact.name)
            except ValueError:
                raise SystemExit(f"Missing candidate metadata: {artifact}")

        trace = inventory.get("traces", {}).get(candidate_id, {})
        report_name = f"{slug(candidate_id)}.md"
        report_src = artifact / "objects" / report_name
        if not report_src.is_file():
            objects = list((artifact / "objects").glob("*.md"))
            if len(objects) != 1:
                raise SystemExit(
                    f"Expected one candidate report in {artifact}, found {len(objects)}"
                )
            report_src = objects[0]

        shutil.copy2(report_src, destination / report_name)
        status = (
            "completed"
            if trace.get("status") == "generated"
            else "completed_with_gaps"
        )
        records[candidate_id] = {
            "candidate_id": candidate_id,
            "candidate_index": index,
            "status": status,
            "global_analysis_fingerprint": fingerprint,
            "analysis_fingerprint": analysis_fp,
            "report": f"candidates/{report_name}",
            "trace_status": trace.get("status", "unknown"),
            "procedure_count": trace.get("procedure_count", 0),
            "truncated": trace.get("truncated", False),
            "completed_run_id": os.environ["GITHUB_RUN_ID"],
            "source_sha": os.environ["SOURCE_SHA"],
        }
        merged += 1

    shutil.rmtree(extraction_root, ignore_errors=True)

    if merged == 0:
        raise SystemExit("No candidate results were found to aggregate")

    completed_count = sum(
        1
        for x in records.values()
        if x.get("status") in ("completed", "completed_with_gaps")
        and x.get("global_analysis_fingerprint") == fingerprint
        and x.get("analysis_fingerprint") == analysis_fp
    )

    state.update(
        {
            "schema_version": 1,
            "global_analysis_fingerprint": fingerprint,
            "analysis_fingerprint": analysis_fp,
            "source_sha": os.environ["SOURCE_SHA"],
            "total_candidate_count": expected_count,
            "completed_candidate_count": completed_count,
            "remaining_candidate_count": expected_count - completed_count,
            "last_updated_run_id": os.environ["GITHUB_RUN_ID"],
        }
    )
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({k: v for k, v in state.items() if k != "candidates"}, indent=2))
    print(f"Updated candidate records: {merged}")


if __name__ == "__main__":
    main()
