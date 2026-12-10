"""Keep discovery-only indexer changes out of candidate tracing invalidation."""
from pathlib import Path


def test_discovery_indexers_excluded_from_candidate_fingerprint():
    import importlib.util
    script = Path(__file__).resolve().parents[1] / "scripts" / "verify_inventory_fingerprint.py"
    spec = importlib.util.spec_from_file_location("inventory_fingerprint", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert {"src/nav_ai/analysis/search.py", "src/nav_ai/analysis/depgraph.py"} <= module.NON_ANALYZER_MODULES
    assert "src/nav_ai/analysis/parser.py" not in module.NON_ANALYZER_MODULES
    assert "src/nav_ai/analysis/ingest.py" not in module.NON_ANALYZER_MODULES


def test_discovery_only_changes_do_not_dispatch_candidate_analysis():
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/python-tests.yml").read_text()
    assert "'src/nav_ai/analysis/search.py'" in workflow
    assert "'src/nav_ai/analysis/depgraph.py'" in workflow
    assert "path.startsWith('src/nav_ai/analysis/')" in workflow
    assert "].includes(path)) ||" in workflow
