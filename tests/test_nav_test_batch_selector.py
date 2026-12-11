import runpy
from pathlib import Path

import pytest

select = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/select_nav_test_batch.py"))["select"]


def test_source_only_does_not_run_recursive():
    assert select({"nav_scopes": ["source"]}) == ("selected", ["tests/test_source_audit.py"])


def test_shared_tests_deduplicated():
    mode, files = select({"nav_scopes": ["recursive", "mcp_recursive", "source"]})
    assert mode == "selected"
    assert files == ["tests/test_mcp_recursive.py", "tests/test_recursive_dispatch.py", "tests/test_source_audit.py"]


def test_legacy_and_exclusive_modes():
    assert select({"nav_scope": "recursive"}) == select({"nav_scopes": ["recursive"]})
    assert select({"nav_scopes": ["skip"]}) == ("skip", [])
    assert select({"nav_scope": "full"}) == ("full", [])


@pytest.mark.parametrize("scopes", [[], ["unknown"], ["full", "source"], ["skip", "source"], "source"])
def test_invalid_scopes(scopes):
    with pytest.raises(ValueError):
        select({"nav_scopes": scopes})
