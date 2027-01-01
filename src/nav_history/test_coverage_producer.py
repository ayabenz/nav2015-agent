"""Independently reproducible, conservative NAV source-to-test coverage facts.

No keyword/object-ID mapping. Proof of *non-dependency* is limited to a
small, closed Python grammar incapable of importing or calling source-reading
code. Everything else remains mandatory until separately verified coverage
with branch-complete source access is available.
"""
from __future__ import annotations

import ast
import hashlib
import hmac
import json
import os
import subprocess
from pathlib import Path

_PURE_EXPR = (
    ast.Constant, ast.Name, ast.BinOp, ast.UnaryOp, ast.BoolOp, ast.Compare,
    ast.Load, ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod,
    ast.Pow, ast.USub, ast.UAdd, ast.And, ast.Or, ast.Not, ast.Eq, ast.NotEq,
    ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Is, ast.IsNot,
    ast.Tuple, ast.List, ast.Set,
)


def read_pinned_test_bytes(repository: Path, relative_name: str) -> bytes:
    """Read exact test bytes from checkout or HEAD when CI uses sparse checkout."""
    root = repository.resolve()
    relative = Path(relative_name)
    if (relative.is_absolute() or ".." in relative.parts
            or not relative_name.startswith("tests/test_")
            or not relative_name.endswith(".py")):
        raise ValueError("Unsafe NAV test path")
    target = (root / relative).resolve()
    target.relative_to(root)
    if target.is_file():
        body = target.read_bytes()
    elif os.environ.get("NAV_SPARSE_TEST_SELECTION") == "1":
        try:
            body = subprocess.check_output(
                ["git", "show", f"HEAD:{relative.as_posix()}"], cwd=root,
                stderr=subprocess.DEVNULL, timeout=10,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            raise ValueError("NAV test Git blob unavailable from pinned HEAD") from exc
    else:
        raise ValueError("NAV test file not materialized")
    if len(body) > 2 * 1024 * 1024:
        raise ValueError("NAV test exceeds bounded static coverage proof size")
    return body


def has_untrusted_pytest_hooks(root: Path) -> bool:
    """Check both materialized and sparse Git HEAD for auto-executed fixtures."""
    root = root.resolve()
    for relative in ("conftest.py", "tests/conftest.py"):
        if (root / relative).exists():
            return True
        if os.environ.get("NAV_SPARSE_TEST_SELECTION") == "1":
            try:
                result = subprocess.run(
                    ["git", "cat-file", "-e", f"HEAD:{relative}"],
                    cwd=root, stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL, check=False, timeout=10,
                )
                if result.returncode == 0:
                    return True
                if result.returncode not in (1, 128):
                    return True
            except (OSError, subprocess.SubprocessError):
                return True
    return False


def isolated_pytest_runner_attested() -> bool:
    # The same flag must apply both when selecting tests and executing them.
    # Without explicit runner isolation, arbitrary autoloaded pytest plugins
    # could turn a syntactically pure test into a source-dependent test.
    return (os.environ.get("NAV_TEST_COVERAGE_ISOLATED_RUNNER") == "1"
            and os.environ.get("PYTEST_DISABLE_PLUGIN_AUTOLOAD") == "1")


def _pure_expression(node) -> bool:
    return all(isinstance(element, _PURE_EXPR) for element in ast.walk(node))


def is_source_independent_by_closed_ast(source: bytes) -> bool:
    """Only closed constant/local assertions, with no calls/imports/fixtures.

    Deliberately excludes decorators, classes, attributes, subscripts,
    comprehension, async, I/O, monkeypatch, and every dynamic Python feature.
    """
    try:
        tree = ast.parse(source.decode("utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return False
    if not tree.body:
        return False
    for item in tree.body:
        if not isinstance(item, ast.FunctionDef) or not item.name.startswith("test_"):
            return False
        if (item.decorator_list or item.returns is not None
                or item.args.posonlyargs or item.args.args or item.args.kwonlyargs
                or item.args.vararg or item.args.kwarg or not item.body):
            return False
        locally_bound = set()
        for statement in item.body:
            if isinstance(statement, ast.Assign) and len(statement.targets) == 1:
                target = statement.targets[0]
                if not isinstance(target, ast.Name) or not _pure_expression(statement.value):
                    return False
                used = {n.id for n in ast.walk(statement.value)
                        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
                if not used.issubset(locally_bound):
                    return False
                locally_bound.add(target.id)
            elif isinstance(statement, ast.Assert) and statement.msg is None:
                if not _pure_expression(statement.test):
                    return False
                used = {n.id for n in ast.walk(statement.test)
                        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
                if not used.issubset(locally_bound):
                    return False
            else:
                return False
    return True


def produce_conservative_coverage(impact: dict, test_files: list[str],
                                   repository: Path, signing_key: str) -> dict:
    """Reproduce all negative-dependency proofs before signing.

    Tests with a single unknown dependency are mandatory. This is not an
    invented claim of branch-complete runtime coverage.
    """
    if not isinstance(signing_key, str) or len(signing_key) < 32:
        raise ValueError("Trusted independent coverage signing key unavailable")
    root = repository.resolve()
    if not isinstance(impact, dict) or not impact.get("plan_sha256"):
        raise ValueError("Source-backed NAV change manifest required")
    # Auto-loaded fixtures can run arbitrary source-reading code even when an
    # individual test module is pure. Reject all skips if such hooks exist.
    hooks_present = has_untrusted_pytest_hooks(root)
    isolation_attested = isolated_pytest_runner_attested()
    tests = {}
    for name in sorted(set(test_files)):
        rel = Path(name)
        if (rel.is_absolute() or ".." in rel.parts
                or not name.startswith("tests/test_") or not name.endswith(".py")):
            raise ValueError("Untrusted NAV test inventory")
        body = read_pinned_test_bytes(root, name)
        pure = (not hooks_present and isolation_attested
                and is_source_independent_by_closed_ast(body))
        tests[name] = {
            "test_sha256": hashlib.sha256(body).hexdigest(),
            "source_dependencies": [],
            "dynamic_dependencies_resolved": pure,
            "static_source_independence_proved": pure,
            "mandatory": not pure,
        }
    report = {
        "schema": "nav-test-coverage-v1",
        "source_impact_sha256": impact["plan_sha256"],
        "complete": True,
        "scope": "certified-static-source-independence-only",
        "tests": tests,
    }
    serialized = json.dumps(report, sort_keys=True, separators=(",", ":")).encode()
    report["independent_attestation_sha256"] = hmac.new(
        signing_key.encode(), serialized, hashlib.sha256
    ).hexdigest()
    return report
