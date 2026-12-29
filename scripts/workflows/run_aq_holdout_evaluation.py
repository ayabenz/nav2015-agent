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

def verify_not_spent_questions(root: Path, gold: list[dict]) -> dict:
    """Reject questions previously used by development or earlier AQ diagnostics.

    Only prior top-level historical AQ data is used; the current sealed cohort
    lives in its own subdirectory. Not a business-question/answer mapping.
    """
    import re
    historical = root / "reports" / "datascrip" / "aq" / "holdout"
    observed = set()
    scanned = []
    for path in sorted(historical.glob("*.jsonl"))[:64]:
        if path.stat().st_size > 8 * 1024 * 1024:
            raise ValueError("Historical spent-question registry is oversized")
        scanned.append(path.name)
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            entry = json.loads(line)
            if isinstance(entry, dict) and isinstance(entry.get("question"), str):
                normalized = " ".join(
                    re.findall(r"\\w+", entry["question"].casefold(), re.UNICODE))
                if normalized:
                    observed.add(normalized)
    if not scanned:
        raise ValueError("Historical AQ spent-question registry unavailable")
    repeated = []
    for row in gold:
        question = row.get("question")
        if not isinstance(question, str):
            raise ValueError("Gold question is missing")
        normalized = " ".join(re.findall(r"\\w+", question.casefold(), re.UNICODE))
        if normalized in observed:
            repeated.append(row.get("case_id", "unknown"))
    if repeated:
        raise ValueError(
            "Acceptance questions already spent in previous diagnostics: "
            + ",".join(map(str, repeated[:12])))
    return {"historical_registry_files": scanned, "spent_questions_count": len(observed),
            "reused_historical_questions": 0}


def acceptance_cohort(root: Path, cohort: str) -> Path:
    """Explicit non-spent cohort; never silently reuse historical questions."""
    import re
    if not isinstance(cohort, str) or not re.fullmatch(r"[0-9]{8}-[a-z0-9][a-z0-9-]{2,50}", cohort):
        raise ValueError("Explicit --cohort YYYYMMDD-slug is required for fresh acceptance")
    base = root / "reports/datascrip/aq/holdout"
    selected = base / cohort
    if selected.is_symlink() or not selected.resolve().is_relative_to(base.resolve()):
        raise ValueError("Unsafe holdout cohort path")
    return selected


def verify_review_seal(root: Path, *, gold_commit: str, answer_commit: str,
                       review_commit: str, observed_path: str, reviews_path: str,
                       digest_path: str) -> dict:
    """Verify immutable ordering and bytes, not substantive reviewer correctness."""
    import re
    if any(not re.fullmatch(r"[a-f0-9]{40}", value)
           for value in (gold_commit, answer_commit, review_commit)):
        raise ValueError("Invalid gold/answer/review commit SHA")
    for first, second in ((gold_commit, answer_commit),
                          (answer_commit, review_commit),
                          (review_commit, "HEAD")):
        if _git(root, "merge-base", "--is-ancestor", first, second,
                check=False).returncode:
            raise ValueError("Gold, answer, and review seals are not in commit order")
    observed = _git(root, "show", f"{answer_commit}:{observed_path}", check=False)
    if observed.returncode or observed.stdout != (root / observed_path).read_bytes():
        raise ValueError("Observations missing or modified after answer seal")
    for path in (reviews_path, digest_path):
        if _git(root, "cat-file", "-e", f"{answer_commit}:{path}",
                check=False).returncode == 0:
            raise ValueError("Reviews were present before answers were sealed")
    reviews = _git(root, "show", f"{review_commit}:{reviews_path}", check=False)
    digest = _git(root, "show", f"{review_commit}:{digest_path}", check=False)
    if reviews.returncode or digest.returncode:
        raise ValueError("Independent reviews and receipt absent at review seal")
    if (reviews.stdout != (root / reviews_path).read_bytes()
            or digest.stdout != (root / digest_path).read_bytes()):
        raise ValueError("Reviews or receipt were modified after sealing")
    expected = digest.stdout.decode("ascii").strip()
    actual = hashlib.sha256(reviews.stdout).hexdigest()
    if not re.fullmatch(r"[a-f0-9]{64}", expected) or actual != expected:
        raise ValueError("Independently sealed review digest mismatch")
    return {"answer_seal_commit": answer_commit,
            "review_seal_commit": review_commit,
            "observations_unchanged": True, "reviews_unchanged": True,
            "review_sha256": actual}


def main_eval(cohort: str) -> None:
    root = Path(__file__).resolve().parents[2]
    holdout = acceptance_cohort(root, cohort)
    if not holdout.is_dir():
        raise ValueError("Requested untouched cohort is not available: " + cohort)
    gold_path = holdout / "gold.jsonl"
    observed_path = holdout / "observed.jsonl"
    reviews_path = holdout / "reviews.jsonl"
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
    review_seal = verify_review_seal(
        root,
        gold_commit=sealed_commit_path.read_text(encoding="ascii").strip(),
        answer_commit=(holdout / "sealed-answers-commit.txt").read_text(encoding="ascii").strip(),
        review_commit=(holdout / "sealed-reviews-commit.txt").read_text(encoding="ascii").strip(),
        observed_path=observed_path.relative_to(root).as_posix(),
        reviews_path=reviews_path.relative_to(root).as_posix(),
        digest_path=(holdout / "sealed-reviews.sha256").relative_to(root).as_posix())
    gold, observed, reviews = read_jsonl(gold_path), read_jsonl(observed_path), read_jsonl(reviews_path)
    spent_check = verify_not_spent_questions(root, gold)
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
            "sealed_gold":gold_seal,"sealed_review":review_seal,
            "spent_question_check":spent_check,
            "pinned_review_bytes_sha256":pinned_review_digest,"cohort":cohort},sort_keys=True))
        main()

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--cohort", required=True, help="YYYYMMDD-slug, sealed before answers")
    main_eval(parser.parse_args().cohort)
