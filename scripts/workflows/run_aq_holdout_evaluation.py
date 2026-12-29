#!/usr/bin/env python3
"""Run the sealed NAV2015 AQ holdout against exact original-source bytes."""
from __future__ import annotations
import hashlib, json, sys, tempfile, zipfile, subprocess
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



def _git(root: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args], check=check,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def verify_sealed_blind_gold(
    root: Path, *, seal_commit: str, gold_relative_path: str,
    observed_relative_path: str, engine_commit: str,
) -> dict:
    """Fail closed unless gold was committed unchanged before answers existed.

    This is a provenance check, not proof that gold facts are independently correct.
    All arguments are literals to subprocess, never shell-interpolated.
    """
    import re
    if not re.fullmatch(r"[0-9a-f]{40}", seal_commit):
        raise ValueError("sealed gold commit must be a full immutable SHA")
    if not re.fullmatch(r"[0-9a-f]{40}", engine_commit):
        raise ValueError("engine commit must be a full immutable SHA")
    if _git(root, "merge-base", "--is-ancestor", engine_commit, seal_commit,
            check=False).returncode:
        raise ValueError("sealed gold must postdate the engine commit")
    if _git(root, "merge-base", "--is-ancestor", seal_commit, "HEAD",
            check=False).returncode:
        raise ValueError("sealed gold must be an ancestor of this checkout")
    original = _git(root, "show", f"{seal_commit}:{gold_relative_path}",
                    check=False)
    if original.returncode:
        raise ValueError("sealed gold is absent at the asserted commit")
    if _git(root, "cat-file", "-e", f"{seal_commit}:{observed_relative_path}",
            check=False).returncode == 0:
        raise ValueError("answer observations already existed at gold-seal time")
    current = (root / gold_relative_path).read_bytes()
    if original.stdout != current:
        raise ValueError("gold was changed after the blind seal; mark cases spent")
    return {
        "sealed_gold_commit": seal_commit,
        "sealed_gold_sha256": hashlib.sha256(original.stdout).hexdigest(),
        "observations_absent_at_seal": True,
        "engine_ancestor_of_seal": True,
        "gold_unchanged_since_seal": True,
    }


def verify_independent_review_receipt(
    reviews_path: Path, pinned_digest_path: Path,
) -> str:
    """Require reviewers' exact bytes to have a pre-recorded immutable digest."""
    import re
    if not reviews_path.is_file() or not pinned_digest_path.is_file():
        raise ValueError("independent reviews and pinned receipt are required")
    expected = pinned_digest_path.read_text(encoding="ascii").strip()
    actual = hashlib.sha256(reviews_path.read_bytes()).hexdigest()
    if not re.fullmatch(r"[0-9a-f]{64}", expected) or actual != expected:
        raise ValueError("independent review receipt does not match pinned bytes")
    return actual

def main_eval() -> None:
    root = Path(__file__).resolve().parents[2]
    holdout = root / "reports/datascrip/aq/holdout"
    gold_path = holdout / "holdout-20261229.jsonl"
    observed_path = holdout / "observed-20261229.jsonl"
    reviews_path = holdout / "reviews-20261229.jsonl"
    archive = root / "data/input/datascrip/datascrip.zip"
    engine_sha = (holdout / "engine-commit.txt").read_text().strip()
    generation_sha = (holdout / "source-generation.txt").read_text().strip()
    sealed_commit_path = holdout / "sealed-gold-commit.txt"
    if not sealed_commit_path.is_file():
        raise ValueError(
            "No blind gold seal; this portfolio is spent regression, NOT untouched holdout")
    gold_seal = verify_sealed_blind_gold(
        root, seal_commit=sealed_commit_path.read_text(encoding="ascii").strip(),
        gold_relative_path=gold_path.relative_to(root).as_posix(),
        observed_relative_path=observed_path.relative_to(root).as_posix(),
        engine_commit=engine_sha)
    pinned_review_digest = verify_independent_review_receipt(
        reviews_path, holdout / "sealed-reviews.sha256")
    gold, observed, reviews = read_jsonl(gold_path), read_jsonl(observed_path), read_jsonl(reviews_path)
    gold_by_id = {row["case_id"]: row for row in gold}
    observed_by_id = {row["case_id"]: row for row in observed}
    review_ids = [row.get("case_id") for row in reviews]
    if set(gold_by_id) != set(observed_by_id) or set(gold_by_id) != set(review_ids):
        raise ValueError("gold, observed and independent review case IDs must match exactly")
    for review in reviews:
        expected_observation_digest = canonical_digest(observed_by_id[review["case_id"]])
        if review.get("observation_sha256") != expected_observation_digest:
            raise ValueError(
                "review is not bound to exact answer bytes; never rewrite reviewer output")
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
            "engine_commit":engine_sha,"source_generation_sha256":generation_sha,
            "sealed_gold":gold_seal,"pinned_review_bytes_sha256":pinned_review_digest},sort_keys=True))
        main()

if __name__ == "__main__":
    main_eval()
