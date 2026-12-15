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


select_changed = runpy.run_path(str(Path(__file__).resolve().parents[1] / "scripts/select_nav_test_batch.py"))["select_changed"]


def test_changed_groups_union_without_full_suite():
    mode, files = select_changed(["src/nav_ai/recursive_dispatch.py", "src/nav_ai/mcp_recursive.py"])
    assert mode == "selected"
    assert files == ["tests/test_mcp_recursive.py", "tests/test_recursive_dispatch.py"]


def test_changed_docs_and_unknown():
    assert select_changed(["EXECUTION_STATE.json", "docs/example.md"]) == ("skip", [])
    assert select_changed(["pyproject.toml"]) == ("full", [])


def test_changed_source_includes_dependents():
    mode, files = select_changed(["src/nav_ai/source_audit.py"])
    assert mode == "selected"
    assert "tests/test_source_audit.py" in files
    assert "tests/test_recursive_dispatch.py" in files
    assert "tests/test_mcp_recursive.py" in files


def test_stage17_orchestrator_changes_select_focused_tests():
    from scripts.select_nav_test_batch import select_changed
    mode, files = select_changed(["src/nav_ai/business_process_orchestrator.py", "HANDOFF.md"])
    assert mode == "selected"
    assert "tests/test_business_process_orchestrator.py" in files
    assert "tests/test_business_process_analysis.py" in files


def test_stage17_baseline_change_runs_only_baseline_tests():
    from scripts.select_nav_test_batch import select_changed
    mode, files = select_changed(["scripts/stage17_answer_baseline.py",
                                  ".github/nav-stage17-ci-request.txt",
                                  "EXECUTION_STATE.json"])
    assert mode == "selected"
    assert files == ["tests/test_stage17_answer_baseline.py"]


def test_stage17_request_does_not_trigger_mcp_suite():
    from scripts.select_nav_test_batch import select_changed
    assert select_changed([".github/nav-stage17-ci-request.txt"]) == (
        "selected", ["tests/test_stage17_answer_baseline.py"])


def test_stage17_corpus_change_is_focused():
    from scripts.select_nav_test_batch import select_changed
    assert select_changed(["reports/stage17/answer_baseline_corpus.json"]) == (
        "selected", ["tests/test_stage17_answer_baseline.py"])
