"""Pytest runtime NAV source evidence observer (optional; NEVER skips tests).

Hooks setup, call and teardown for each test. Uses Python audit events for
file/SQLite access and flags network/subprocess uncertainty. The resulting
source-access evidence is descriptive, not complete control-flow coverage.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path

import pytest

from nav_history.test_runtime_coverage import (
    observe_nav_test_source_access, readonly_trace_receipt,
)


def _configuration():
    raw = os.environ.get("NAV_TEST_RUNTIME_SOURCE_FILES")
    folder = os.environ.get("NAV_TEST_RUNTIME_COVERAGE_DIR")
    if raw is None and not folder:
        return None
    if not raw or not folder:
        raise ValueError("P10 audit requires both source file inventory and isolated output")
    files = json.loads(raw)
    if not isinstance(files, list) or not files or not all(isinstance(x, str) for x in files):
        raise ValueError("P10 source file inventory invalid")
    files = [Path(name).resolve(strict=True) for name in files]
    source_sha = os.environ.get("NAV_TEST_ORIGINAL_SOURCE_SHA256", "")
    if len(source_sha) != 64 or any(x not in "0123456789abcdef" for x in source_sha):
        raise ValueError("P10 original source SHA is not pinned")
    path = Path(folder).resolve()
    path.mkdir(parents=True, exist_ok=True)
    return files, source_sha, path


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_protocol(item, nextitem):
    config = _configuration()
    if config is None:
        yield
        return
    files, source_sha, folder = config
    test_file = Path(str(item.fspath)).resolve(strict=True)
    test_sha = hashlib.sha256(test_file.read_bytes()).hexdigest()
    with observe_nav_test_source_access(files) as record:
        outcome = yield
    receipt = readonly_trace_receipt(record, test_sha, source_sha)
    receipt["test_id_sha256"] = hashlib.sha256(
        item.nodeid.encode("utf-8", "surrogatepass")
    ).hexdigest()
    receipt["pytest_outcome_verified"] = False
    # A hookwrapper cannot assert that subprocesses did not bypass this hook;
    # trace remains unknown even when a particular observed test passed.
    filename = (folder / (
        "nav-runtime-" + str(os.getpid()) + "-" + receipt["test_id_sha256"] + ".json"))
    filename.write_text(json.dumps(receipt, sort_keys=True, indent=2))
