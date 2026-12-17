#!/usr/bin/env python3
"""Fail-closed, source-bound Rust release binary cache for NAV workflows.

Only seal after cargo test --release and cargo build --release succeed.
Warm caches bypass Rust installation and Cargo. Source changes invalidate cache.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess

SOURCE = Path("native/nav_intel_rs")
BINARY = SOURCE / "target/release/nav-intel-rs"
BUNDLE = Path(".cache/nav-rust-release")
CACHE_BINARY = BUNDLE / "nav-intel-rs"
MANIFEST = BUNDLE / "manifest.json"
SCHEMA = 1


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inputs():
    paths = [SOURCE / "Cargo.toml"]
    paths.extend(sorted((SOURCE / "src").rglob("*.rs")))
    # Native engine embeds its pinned candidate catalog, so it participates
    # in the exact binary fingerprint even when only condition CLI is used.
    if (SOURCE / "data").is_dir():
        paths.extend(sorted(p for p in (SOURCE / "data").rglob("*") if p.is_file()))
    if (SOURCE / "build.rs").is_file():
        paths.append(SOURCE / "build.rs")
    if not all(p.is_file() for p in paths):
        raise ValueError("NAV Rust release source tree incomplete")
    return {
        p.relative_to(SOURCE).as_posix(): digest(p.read_bytes())
        for p in sorted(set(paths))
    }


def source_hash():
    files = inputs()
    return digest(json.dumps(files, sort_keys=True, separators=(",", ":")).encode()), files


def architecture():
    return f"{platform.system().lower()}-{platform.machine().lower()}"


def verify():
    if not MANIFEST.is_file() or not CACHE_BINARY.is_file():
        raise ValueError("Exact release cache missing manifest or binary")
    record = json.loads(MANIFEST.read_text())
    expected, files = source_hash()
    if (
        record.get("schema_version") != SCHEMA
        or record.get("profile") != "release"
        or record.get("tests") != "nav-rust-focused-contracts-v1"
        or record.get("test_status") != "passed"
        or record.get("platform") != architecture()
        or record.get("source_sha256") != expected
        or record.get("source_files") != files
        or record.get("binary_sha256") != digest(CACHE_BINARY.read_bytes())
        or not record.get("rustc_version", "").startswith("rustc ")
    ):
        raise ValueError("Cached binary fingerprint, tests, or checksum mismatch")
    lock = BUNDLE / "Cargo.lock"
    if record.get("cargo_lock_sha256") != (
        digest(lock.read_bytes()) if lock.exists() else None
    ):
        raise ValueError("Cached Cargo.lock digest mismatch")
    if not CACHE_BINARY.stat().st_size:
        raise ValueError("Cached Rust binary empty")
    return record


def seal():
    if not BINARY.is_file() or not BINARY.stat().st_size:
        raise ValueError("Cargo release executable missing; refusing cache publication")
    rustc = subprocess.check_output(["rustc", "--version"], text=True).strip()
    fingerprint, files = source_hash()
    BUNDLE.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BINARY, CACHE_BINARY)
    lock = SOURCE / "Cargo.lock"
    if lock.is_file():
        shutil.copy2(lock, BUNDLE / "Cargo.lock")
    elif (BUNDLE / "Cargo.lock").exists():
        (BUNDLE / "Cargo.lock").unlink()
    record = {
        "schema_version": SCHEMA,
        "profile": "release",
        "platform": architecture(),
        "source_sha256": fingerprint,
        "source_files": files,
        "binary_sha256": digest(CACHE_BINARY.read_bytes()),
        "cargo_lock_sha256": digest(lock.read_bytes()) if lock.is_file() else None,
        "rustc_version": rustc,
        "tests": "nav-rust-focused-contracts-v1",
        "test_status": "passed",
    }
    MANIFEST.write_text(json.dumps(record, sort_keys=True, indent=2) + "\n")
    verify()
    print(f"NAV Rust release cache sealed; source={fingerprint} binary={record['binary_sha256']}")


def install():
    record = verify()
    BINARY.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(CACHE_BINARY, BINARY)
    BINARY.chmod(0o755)
    if digest(BINARY.read_bytes()) != record["binary_sha256"]:
        raise ValueError("Installed binary checksum mismatch")
    print(f"NAV Rust release cache HIT verified, Cargo and rustup skipped; source={record['source_sha256']}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["seal", "install", "verify"])
    args = parser.parse_args()
    {"seal": seal, "install": install, "verify": verify}[args.command]()


if __name__ == "__main__":
    main()
