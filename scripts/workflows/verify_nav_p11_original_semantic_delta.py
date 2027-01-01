"""Staging-only original Datascrip ZIP semantic delta proof.

Input old root must contain independently verified original ZIP, FTS and
multilingual vectors. Output uses a private synthetic copy. The original ZIP,
Railway active generation, GHCR, and production are never modified.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
import zipfile

from build_nav_incremental_semantic import build, digest
from verify_prebuilt_semantic import verify

CODEUNIT = re.compile(r"(?m)^OBJECT\s+Codeunit\s+\d+\b")
PROCEDURE = re.compile(r"(?mi)^\s*(?:LOCAL\s+)?PROCEDURE\s+")
BEGIN = re.compile(r"(?mi)^\s*BEGIN\s*$")


def simulate_verified_delta(previous_root: Path, output_root: Path,
                            producer_commit: str) -> dict:
    old = previous_root.resolve(strict=True)
    next_root = output_root.resolve()
    if old == next_root or next_root.is_relative_to(old):
        raise ValueError("Synthetic output must be isolated from original source")
    if next_root.exists() and any(next_root.iterdir()):
        raise ValueError("Refusing nonempty synthetic staging destination")
    previous = verify(old)
    archive = old / "data/input/datascrip/datascrip.zip"
    target = next_root / "data/input/datascrip/datascrip.zip"
    target.parent.mkdir(parents=True)
    selected = None
    with zipfile.ZipFile(archive) as src, zipfile.ZipFile(target, "w") as dst:
        for member in src.infolist():
            data = src.read(member.filename)
            if not member.is_dir() and member.filename.casefold().endswith(".txt") and selected is None:
                text = data.decode("cp1252", errors="replace")
                object_match = CODEUNIT.search(text)
                procedure = (PROCEDURE.search(text, object_match.end())
                             if object_match else None)
                begin = (BEGIN.search(text, procedure.end()) if procedure else None)
                if begin:
                    # First independently discoverable procedure, no fixed
                    # object ID/process rule, no executable C/AL mutation.
                    newline = "\r\n" if "\r\n" in text else "\n"
                    insertion = newline + "  // P11 source-only test comment"
                    text = text[:begin.end()] + insertion + text[begin.end():]
                    data = text.encode("cp1252")
                    selected = object_match.group(0)
            dst.writestr(member, data)
    if selected is None:
        shutil.rmtree(next_root, ignore_errors=True)
        raise ValueError("Original source contains no discoverable procedure to test")
    new_source_sha = digest(target)
    if new_source_sha == previous["source_sha256"]:
        raise ValueError("Synthetic NAV ZIP did not change source hash")
    result = build(old, next_root, producer_commit=producer_commit)
    current = verify(next_root, expected_producer_commit=producer_commit)
    if (result["source_sha256"] != new_source_sha
            or current["source_sha256"] != new_source_sha
            or current["unit_count"] != previous["unit_count"]
            or result["incremental"]["reencoded_units"] != 0
            or result["incremental"]["reused_units"] != current["unit_count"]):
        raise ValueError("P11 original-source semantic incremental generation mismatch")
    report = {
        "schema": "nav-p11-real-original-source-semantic-delta-v1",
        "before_original_source_sha256": previous["source_sha256"],
        "after_synthetic_source_sha256": new_source_sha,
        "old_unit_count": previous["unit_count"],
        "new_unit_count": current["unit_count"],
        "old_vector_count": previous["vector_count"],
        "new_vector_count": current["vector_count"],
        "reused_units": result["incremental"]["reused_units"],
        "reencoded_units": result["incremental"]["reencoded_units"],
        "original_source_mutated": False,
        "synthetic_source_published": False,
        "active_pointer_changed": False,
        "semantic_answer_quality_verified": False,
        "authenticated_remote_generation_verified": False,
        "status": "SOURCE_SEMANTIC_INCREMENTAL_VERIFIED_STAGING_ONLY",
    }
    print("NAV_P11_ORIGINAL_SEMANTIC_DELTA_VERIFIED", json.dumps(report, sort_keys=True))
    return report
