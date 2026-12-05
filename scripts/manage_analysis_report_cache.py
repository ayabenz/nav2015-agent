from __future__ import annotations

import argparse
import hashlib
import json
import os
import zipfile
from pathlib import Path

SCHEMA_VERSION = 1


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate(stage: str, report: Path, manifest_path: Path, input_fingerprint: str, parent_fingerprint: str) -> tuple[bool, str, str]:
    if not report.is_file() or report.stat().st_size == 0:
        return False, "report missing or empty", ""
    if not manifest_path.is_file():
        return False, "cache manifest missing", ""
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        actual = sha256(report)
        expected = {
            "schema_version": SCHEMA_VERSION,
            "stage": stage,
            "input_fingerprint": input_fingerprint,
            "parent_fingerprint": parent_fingerprint or None,
            "artifact_sha256": actual,
        }
        for key, value in expected.items():
            if manifest.get(key) != value:
                return False, f"manifest mismatch: {key}", ""
        with zipfile.ZipFile(report) as archive:
            bad_member = archive.testzip()
            if bad_member:
                return False, f"corrupt XLSX member: {bad_member}", ""
        return True, "fingerprints, checksum and XLSX archive verified", actual
    except Exception as exc:
        return False, f"validation error: {exc}", ""


def publish(stage: str, report: Path, manifest_path: Path, input_fingerprint: str, parent_fingerprint: str) -> str:
    if not report.is_file() or report.stat().st_size == 0:
        raise SystemExit(f"Cannot publish missing/empty report: {report}")
    with zipfile.ZipFile(report) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise SystemExit(f"Invalid XLSX archive {report}: {bad_member}")
    digest = sha256(report)
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "stage": stage,
        "input_fingerprint": input_fingerprint,
        "parent_fingerprint": parent_fingerprint or None,
        "artifact_path": str(report),
        "artifact_sha256": digest,
        "artifact_size": report.stat().st_size,
    }
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return digest


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or publish fingerprinted NAV analysis report caches.")
    parser.add_argument("operation", choices=("validate", "publish"))
    parser.add_argument("--stage", choices=("semantic-diff", "audit"), required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--input-fingerprint", required=True)
    parser.add_argument("--parent-fingerprint", default="")
    args = parser.parse_args()

    if args.operation == "publish":
        digest = publish(args.stage, args.report, args.manifest, args.input_fingerprint, args.parent_fingerprint)
        valid, reason = True, "report manifest published"
    elif os.environ.get("ANALYSIS_MODE") == "full":
        valid, reason, digest = False, "full mode forces report rebuild", ""
    else:
        valid, reason, digest = validate(args.stage, args.report, args.manifest, args.input_fingerprint, args.parent_fingerprint)

    print(f"{args.stage} cache valid: {valid} ({reason})")
    output = os.environ.get("GITHUB_OUTPUT")
    if output:
        with open(output, "a", encoding="utf-8") as stream:
            stream.write(f"valid={'true' if valid else 'false'}\n")
            stream.write(f"sha256={digest}\n")
    if args.operation == "validate" and not valid:
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
