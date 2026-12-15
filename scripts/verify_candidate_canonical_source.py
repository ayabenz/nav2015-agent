"""Read-only, fail-closed comparison of two NAV source ZIP archives.

This compares archive member bytes, not commit SHAs, semantic fingerprints,
per-candidate subset ZIPs, or generated reports. No rebuild is performed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import zipfile
from pathlib import Path


def _members(path: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            name = info.filename.replace("\\", "/")
            if name.startswith("/") or ".." in name.split("/") or name in result:
                raise ValueError(f"Unsafe or duplicate archive member: {name}")
            digest = hashlib.sha256()
            with archive.open(info) as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            result[name] = digest.hexdigest()
    if not result:
        raise ValueError("Empty source archive")
    return result


def verify_archives(candidate_zip: Path, canonical_zip: Path) -> dict:
    """Verify full archive-member identity; missing evidence never means equality."""
    result = {
        "schema_version": 1,
        "proof_scope": "complete_source_archive_member_bytes",
        "candidate_archive": str(candidate_zip),
        "canonical_archive": str(canonical_zip),
        "equivalent": False,
        "fusion_allowed": False,
    }
    try:
        candidate = _members(candidate_zip)
        canonical = _members(canonical_zip)
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as exc:
        result.update(status="unproved", reason="source_archive_unavailable_or_invalid",
                      error_type=type(exc).__name__)
        return result
    changed = sorted(name for name in candidate.keys() & canonical.keys()
                     if candidate[name] != canonical[name])
    missing = sorted(canonical.keys() - candidate.keys())
    extra = sorted(candidate.keys() - canonical.keys())
    equivalent = not (changed or missing or extra)
    result.update(
        status="archive_members_identical" if equivalent else "archive_members_differ",
        equivalent=equivalent,
        candidate_member_count=len(candidate),
        canonical_member_count=len(canonical),
        changed_members=changed,
        missing_candidate_members=missing,
        extra_candidate_members=extra,
        # Byte-identical archives alone do not attest analysis fingerprints,
        # immutable generation provenance, or candidate report equivalence.
        fusion_allowed=False,
        reason="generation_analysis_and_report_provenance_not_attested",
    )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate-zip", type=Path, required=True)
    parser.add_argument("--canonical-zip", type=Path, required=True)
    args = parser.parse_args()
    proof = verify_archives(args.candidate_zip, args.canonical_zip)
    print(json.dumps(proof, indent=2, sort_keys=True))
    return 0 if proof["equivalent"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
