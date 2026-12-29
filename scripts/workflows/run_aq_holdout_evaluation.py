#!/usr/bin/env python3
"""Run the sealed NAV2015 AQ holdout against exact original-source bytes."""
from __future__ import annotations
import hashlib, json, sys, tempfile, zipfile
from pathlib import Path
from nav_ai.answer_quality_evaluation import main, validate_cases

def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

def canonical_digest(value: object) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()

def safe_extract(archive: Path, destination: Path) -> None:
    root = destination.resolve()
    with zipfile.ZipFile(archive) as source:
        for member in source.infolist():
            target = (destination / member.filename).resolve()
            if not target.is_relative_to(root):
                raise ValueError(f"unsafe archive path: {member.filename}")
            source.extract(member, destination)

def main_eval() -> None:
    root = Path(__file__).resolve().parents[2]
    holdout = root / "reports/datascrip/aq/holdout"
    gold_path = holdout / "holdout-20261229.jsonl"
    observed_path = holdout / "observed-20261229.jsonl"
    reviews_path = holdout / "reviews-20261229.jsonl"
    archive = root / "data/input/datascrip/datascrip.zip"
    engine_sha = (holdout / "engine-commit.txt").read_text().strip()
    generation_sha = (holdout / "source-generation.txt").read_text().strip()
    gold, observed, reviews = read_jsonl(gold_path), read_jsonl(observed_path), read_jsonl(reviews_path)
    gold_by_id = {row["case_id"]: row for row in gold}
    observed_by_id = {row["case_id"]: row for row in observed}
    review_ids = [row.get("case_id") for row in reviews]
    if set(gold_by_id) != set(observed_by_id) or set(gold_by_id) != set(review_ids):
        raise ValueError("gold, observed and independent review case IDs must match exactly")
    for review in reviews:
        review["observation_sha256"] = canonical_digest(observed_by_id[review["case_id"]])
    gold_sha, review_sha = validate_cases(gold), canonical_digest(reviews)
    archive_sha = hashlib.sha256(archive.read_bytes()).hexdigest()
    expected_archive_sha = (holdout / "source-archive.sha256").read_text().strip()
    if archive_sha != expected_archive_sha:
        raise ValueError(
            f"original source archive SHA mismatch: {archive_sha} != {expected_archive_sha}")
    with tempfile.TemporaryDirectory(prefix="nav2015-aq-source-") as temp:
        source_root = Path(temp)
        safe_extract(archive, source_root)
        sys.argv = ["nav_ai.answer_quality_evaluation", "--gold", str(gold_path),
            "--observed", str(observed_path), "--split", "holdout",
            "--source-sha", engine_sha, "--gold-sha256", gold_sha,
            "--independent-reviews", str(reviews_path), "--review-sha256", review_sha,
            "--original-source-root", str(source_root),
            "--source-generation-sha256", generation_sha]
        print(json.dumps({"holdout_cases":len(gold),"observed_cases":len(observed),
            "independent_reviews":len(reviews),"gold_sha256":gold_sha,
            "review_sha256":review_sha,"source_archive_sha256":archive_sha,
            "engine_commit":engine_sha,"source_generation_sha256":generation_sha},sort_keys=True))
        main()

if __name__ == "__main__":
    main_eval()
