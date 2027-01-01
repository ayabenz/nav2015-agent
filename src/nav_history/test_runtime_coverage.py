"""Generic runtime NAV source access provenance, NOT a test skipping oracle.

A Python audit hook records direct file/SQLite/network/subprocess side effects
while a test executes. Observed accesses are source-backed *possible* coverage,
never a proof that every conditional branch was visited. This is an evidence
producer for a future independently certified test-to-original-source map.
"""
from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
import hashlib
import json
import os
from pathlib import Path
import sys
import zipfile

_ACTIVE = ContextVar("nav_test_source_trace", default=None)
_INSTALLED = False
_ORIGINAL_ZIP_OPEN = zipfile.ZipFile.open


def _observe_zip_member(self, name, *args, **kwargs):
    state = _ACTIVE.get()
    if state is not None:
        archive = getattr(self, 'filename', None)
        if isinstance(archive, (str, bytes, os.PathLike)):
            try:
                canonical = str(Path(os.fsdecode(archive)).resolve())
            except (OSError, ValueError):
                state['unknown_archive_access'] += 1
            else:
                if canonical in state['tracked_files']:
                    member = name.filename if isinstance(name, zipfile.ZipInfo) else name
                    if isinstance(member, str):
                        identity = canonical.encode('utf-8', 'surrogatepass') + b'\0' + member.encode('utf-8', 'surrogatepass')
                        state['archive_members'].add(hashlib.sha256(identity).hexdigest())
                    else:
                        state['unknown_archive_access'] += 1
        else:
            state['unknown_archive_access'] += 1
    return _ORIGINAL_ZIP_OPEN(self, name, *args, **kwargs)


def _observe(event, args):
    state = _ACTIVE.get()
    if state is None:
        return
    if event in ("open", "sqlite3.connect", "sqlite3.connect/handle"):
        if not args:
            return
        filename = args[0]
        if not isinstance(filename, (str, bytes, os.PathLike)):
            state["unknown_file_access"] += 1
            return
        try:
            canonical = str(Path(os.fsdecode(filename)).resolve())
        except (OSError, ValueError):
            state["unknown_file_access"] += 1
            return
        # Store salted hashes, not original paths or source bytes.
        digest = hashlib.sha256(canonical.encode("utf-8", "surrogatepass")).hexdigest()
        state["file_accesses"].add(digest)
        if canonical in state["tracked_files"]:
            state["tracked_reads"].add(digest)
    elif event in ("socket.connect", "subprocess.Popen",
                   "os.system", "os.exec", "os.posix_spawn"):
        state["unresolved_side_effects"].add(event)


@contextmanager
def observe_nav_test_source_access(source_files):
    """Capture runtime reads; dynamic evidence cannot independently allow skips."""
    global _INSTALLED
    if not _INSTALLED:
        sys.addaudithook(_observe)
        zipfile.ZipFile.open = _observe_zip_member
        _INSTALLED = True
    files = set()
    for item in source_files:
        path = Path(item).resolve(strict=True)
        if not path.is_file():
            raise ValueError("NAV source evidence path missing")
        files.add(str(path))
    state = {
        "tracked_files": files, "file_accesses": set(),
        "tracked_reads": set(), "unresolved_side_effects": set(),
        "unknown_file_access": 0, "unknown_archive_access": 0,
        "archive_members": set(),
    }
    token = _ACTIVE.set(state)
    try:
        yield state
    finally:
        _ACTIVE.reset(token)


def readonly_trace_receipt(trace, test_sha256: str, source_sha256: str):
    if not all(isinstance(x, str) and len(x) == 64
               and all(c in "0123456789abcdef" for c in x)
               for x in (test_sha256, source_sha256)):
        raise ValueError("Unverified test or NAV source fingerprint")
    return {
        "schema": "nav-test-runtime-source-observation-v1",
        "test_sha256": test_sha256,
        "original_source_sha256": source_sha256,
        "observed_file_accesses": sorted(trace["file_accesses"]),
        "observed_source_accesses": sorted(trace["tracked_reads"]),
        "unresolved_side_effects": sorted(trace["unresolved_side_effects"]),
        "unknown_file_access": trace["unknown_file_access"],
        "observed_archive_member_accesses": sorted(trace["archive_members"]),
        "unknown_archive_access": trace["unknown_archive_access"],
        "trace_completeness_proved": False,
        "safe_to_skip": False,
        "semantic_correctness_verified": False,
    }
