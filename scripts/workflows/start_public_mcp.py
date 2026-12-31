"""Start the source-free public MCP image against separately mounted NAV evidence.

No network retrieval and no implicit fallback to embedded data. The original
C/AL archive and semantic SQLite must exist on the private Railway volume.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import sys

from verify_prebuilt_semantic import verify


def prepare_private_evidence(app: Path = Path("/app")) -> dict:
    if os.environ.get("NAV_EVIDENCE_BUCKET_NAME"):
        from load_bucket_evidence import install as install_bucket
        install_bucket()
    mount = os.environ.get("NAV_PRIVATE_EVIDENCE_ROOT", "")
    if not mount:
        raise RuntimeError(
            "NAV_PRIVATE_EVIDENCE_ROOT is missing. Configure an authenticated "
            "private Railway volume or external evidence mount; the public MCP "
            "image deliberately includes no Datascrip source or SQLite.")
    root = Path(mount).resolve(strict=True)
    if not root.is_dir() or root.is_symlink():
        raise RuntimeError("Private evidence root must be an existing directory")
    data = root / "data"
    if not data.is_dir() or data.is_symlink() or not data.resolve().is_relative_to(root):
        raise RuntimeError(
            "Private evidence 'data' directory unavailable or unsafe. "
            "Provision the SHA-verified original Datascrip source and semantic indexes.")
    receipt = verify(root)
    if receipt["status"] != "VERIFIED_PREBUILT_DATASCRIP_SOURCE_INDEX":
        raise RuntimeError("Private NAV evidence did not pass source integrity checks")
    # Never inherit a stale source-history pointer across runtime starts.
    os.environ.pop("NAV_HISTORY_DATABASE", None)
    history = {"status": "not_configured"}
    if os.environ.get("NAV_EVIDENCE_BUCKET_NAME"):
        try:
            from load_bucket_evidence import _client
            from nav_history.runtime_install import install_history
            history = install_history(_client(), os.environ["NAV_EVIDENCE_BUCKET_NAME"],
                                      root, receipt["source_sha256"])
        except Exception as exc:
            os.environ.pop("NAV_HISTORY_DATABASE", None)
            history = {"status": "rejected", "reason": type(exc).__name__}
    # Historical source is optional. Current source/graph remains independently
    # validated and must not be invalidated by an unavailable timeline.
    # Fail closed: a pre-existing /app/data may not override the mounted evidence.
    target = app / "data"
    if target.is_symlink():
        if target.resolve() != data.resolve():
            raise RuntimeError("Public MCP data link points at a different generation")
    elif target.exists():
        raise RuntimeError("Public MCP image unexpectedly includes /app/data")
    else:
        target.symlink_to(data, target_is_directory=True)
    # Business-process reports and native candidate receipts also remain private.
    reports = root / "reports"
    destination = app / "reports"
    if reports.is_dir():
        if reports.is_symlink() or not reports.resolve().is_relative_to(root):
            raise RuntimeError("Unsafe private NAV report directory")
        if destination.is_symlink():
            if destination.resolve() != reports.resolve():
                raise RuntimeError("Public MCP reports link points to another generation")
        elif destination.exists():
            raise RuntimeError("Public MCP image unexpectedly includes NAV reports")
        else:
            destination.symlink_to(reports, target_is_directory=True)
    return {
        "status": "PRIVATE_SOURCE_VERIFIED",
        "units": receipt["unit_count"],
        "vectors": receipt["vector_count"],
        "source_sha256": receipt["source_sha256"],
        "model_revision": receipt["model_revision"],
        "evidence_root": "private_bucket" if os.environ.get("NAV_EVIDENCE_BUCKET_NAME") else "private_volume",
        "history": history,
    }


def main() -> None:
    try:
        result = prepare_private_evidence()
    except (OSError, ValueError, RuntimeError, KeyError, TypeError) as exc:
        print(json.dumps({
            "status": "PRIVATE_EVIDENCE_NOT_READY",
            "cause": str(exc),
            "remediation": "Provision the exact verified NAV source, FTS and "
                           "semantic SQLite in NAV_PRIVATE_EVIDENCE_ROOT; "
                           "check SHA-256 and source generation; do not publish "
                           "private data to GHCR Public.",
        }, ensure_ascii=False), file=sys.stderr, flush=True)
        raise SystemExit(78) from exc
    print(json.dumps(result, sort_keys=True), flush=True)
    port = os.environ.get("PORT", "8000")
    if not port.isdigit() or not 1 <= int(port) <= 65535:
        raise SystemExit("Invalid server PORT")
    os.execvp("uvicorn", ["uvicorn", "nav_ai.mcp_http:create_http_app",
                          "--factory", "--host", "0.0.0.0", "--port", port])


if __name__ == "__main__":
    main()
