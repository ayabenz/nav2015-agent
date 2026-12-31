"""Content-addressed, authenticated cache for a private Docker image in a public repo.

Never store the plaintext image in GitHub Actions cache. Cache decryption is
allowed only with the repository-scoped AQ_IMAGE_CACHE_KEY secret. The full
Docker image is still built locally and never pushed to any registry.
"""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import secrets
import subprocess

MAGIC = b"AQIMG1\0"
CHUNK = 8 * 1024 * 1024
ROOTS = ("Dockerfile", ".dockerignore", "pyproject.toml", "src/",
         "scripts/", "data/", "reports/", ".github/workflows/")
EXCLUDED = ("scripts/workflows/aq_isolated_authenticated_smoke.py",)


def image_fingerprint(repo: Path) -> str:
    """Fingerprint exact tracked image inputs, independent of test/trigger commits.

    Docker build context is a clean GitHub checkout. Ignored/generated source
    data must never be silently treated as represented by the Git index.
    """
    raw = subprocess.check_output(
        ["git", "ls-files", "--stage", "-z", "--", *ROOTS], cwd=repo)
    records = []
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        info, path = entry.split(b"\t", 1)
        name = path.decode("utf-8")
        if name in EXCLUDED:
            continue
        records.append((name, info.decode("ascii")))
    if not records:
        raise ValueError("no tracked Docker image inputs")
    payload = b"aq-image-v1\0" + b"".join(
        name.encode() + b"\0" + info.encode() + b"\0"
        for name, info in sorted(records))
    return hashlib.sha256(payload).hexdigest()


def _key() -> bytes:
    secret = os.environ.get("AQ_IMAGE_CACHE_KEY", "")
    if len(secret) < 32:
        raise ValueError("AQ_IMAGE_CACHE_KEY must contain at least 32 characters")
    return hashlib.sha256(b"nav2015-aq-image-cache-v1\0" +
                          secret.encode("utf-8")).digest()


def encrypt_file(source: Path, destination: Path) -> None:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce = secrets.token_bytes(12)
    cipher = Cipher(algorithms.AES(_key()), modes.GCM(nonce)).encryptor()
    destination.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as reader, destination.open("wb") as writer:
        writer.write(MAGIC + nonce)
        while part := reader.read(CHUNK):
            writer.write(cipher.update(part))
        writer.write(cipher.finalize())
        writer.write(cipher.tag)


def decrypt_file(source: Path, destination: Path) -> None:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    with source.open("rb") as reader:
        if reader.read(len(MAGIC)) != MAGIC:
            raise ValueError("invalid image cache format")
        nonce = reader.read(12)
        if len(nonce) != 12:
            raise ValueError("truncated image cache nonce")
        size = source.stat().st_size
        ciphertext_len = size - len(MAGIC) - 12 - 16
        if ciphertext_len < 1:
            raise ValueError("truncated image cache body")
        reader.seek(size - 16)
        tag = reader.read(16)
        reader.seek(len(MAGIC) + 12)
        cipher = Cipher(algorithms.AES(_key()), modes.GCM(nonce, tag)).decryptor()
        destination.parent.mkdir(parents=True, exist_ok=True)
        try:
            with destination.open("wb") as writer:
                remaining = ciphertext_len
                while remaining:
                    part = reader.read(min(CHUNK, remaining))
                    if not part:
                        raise ValueError("truncated encrypted image")
                    writer.write(cipher.update(part))
                    remaining -= len(part)
                writer.write(cipher.finalize())  # Raises on wrong key or tampering.
        except BaseException:
            destination.unlink(missing_ok=True)
            raise


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=("fingerprint", "encrypt", "decrypt"))
    parser.add_argument("source", nargs="?")
    parser.add_argument("destination", nargs="?")
    args = parser.parse_args()
    if args.operation == "fingerprint":
        print(image_fingerprint(Path.cwd()))
    else:
        if not args.source or not args.destination:
            parser.error("encrypt/decrypt require source and destination paths")
        if args.operation == "encrypt":
            encrypt_file(Path(args.source), Path(args.destination))
        else:
            decrypt_file(Path(args.source), Path(args.destination))


if __name__ == "__main__":
    main()
