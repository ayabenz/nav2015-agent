"""Construct a minimal public Docker context from an explicit source allowlist.

Never use the full private repository as Docker context. In particular exclude
NAV source exports, SQLite, candidate archives, BPR, receipts, and secrets.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil

ALLOWED_ROOT_FILES = ("pyproject.toml", "Dockerfile.public", "Dockerfile.public.onnx")
ALLOWED_RUNTIME = (
    "scripts/workflows/start_public_mcp.py",
    "scripts/workflows/verify_prebuilt_semantic.py",
    "scripts/workflows/load_bucket_evidence.py",
)
ALLOWED_PYTHON_SUFFIX = ".py"


def make_context(repository: Path, destination: Path) -> dict:
    repository = repository.resolve()
    destination = destination.resolve()
    if destination == repository or destination.is_relative_to(repository):
        raise ValueError("Public image build context must be outside private repository")
    if destination.exists() and any(destination.iterdir()):
        raise ValueError("Public build context must be a new empty directory")
    destination.mkdir(parents=True, exist_ok=True)
    checked = []
    for relative in ALLOWED_ROOT_FILES + ALLOWED_RUNTIME:
        src = repository / relative
        if not src.is_file() or src.is_symlink():
            raise ValueError("Required application file missing or symlinked: " + relative)
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)
        checked.append(relative)
    srcroot = repository / "src"
    for src in sorted(srcroot.rglob("*")):
        if src.is_symlink():
            raise ValueError("Application source symlink is not allowed")
        if not src.is_file():
            continue
        # Python imports during the ONNX build create bytecode caches under
        # source directories. They are not application source and must not be
        # copied into a public image; all other unexpected files still fail.
        if "__pycache__" in src.relative_to(srcroot).parts and src.suffix == ".pyc":
            continue
        if src.suffix != ALLOWED_PYTHON_SUFFIX:
            raise ValueError("Application tree contains a non-Python file: "
                             + src.relative_to(repository).as_posix())
        relative = src.relative_to(repository)
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)
        checked.append(relative.as_posix())
    if not any(item.startswith("src/nav_ai/") for item in checked):
        raise ValueError("No MCP Python application code was packaged")
    for forbidden in ("data", "reports", "knowledge", "native-candidates",
                      ".git", ".github", ".cache", ".env", "tests"):
        if (destination / forbidden).exists():
            raise ValueError("Proprietary or nonruntime files entered public context")
    receipt = {
        "status": "SOURCE_FREE_CONTEXT_VERIFIED",
        "files": len(checked),
        "paths": checked,
        "source_archive_included": False,
        "sqlite_included": False,
        "bpr_included": False,
        "checksum": {
            name: hashlib.sha256((destination / name).read_bytes()).hexdigest()
            for name in checked
        }
    }
    (destination / "public-context-manifest.json").write_text(
        json.dumps(receipt, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    return receipt


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    receipt = make_context(args.repo, args.out)
    print(json.dumps({key: value for key, value in receipt.items()
                      if key not in ("paths", "checksum")}, sort_keys=True))


if __name__ == "__main__":
    main()
