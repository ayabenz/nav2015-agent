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


def test_published_candidate_fingerprint_unchanged_by_discovery_indexer(monkeypatch):
    """Compatibility anchors preserve published tracing identities exactly."""
    import importlib.util
    import hashlib
    script = Path(__file__).resolve().parents[1] / "scripts" / "verify_inventory_fingerprint.py"
    spec = importlib.util.spec_from_file_location("fingerprint_contract", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    paths = [*module.SOURCE_PATHS, "src/nav_ai/analysis/parser.py", "src/nav_ai/analysis/search.py",
             "src/nav_ai/analysis/depgraph.py", "pyproject.toml"]
    blobs = {path: ("f" * 40) for path in paths}
    blobs.update(module.DISCOVERY_COMPATIBILITY_BLOBS)
    monkeypatch.setattr(module, "_tracked_paths", lambda: paths)
    monkeypatch.setattr(module, "_blob", lambda path: blobs[path])
    expected = sorted([f"{path}:{blobs[path]}" for path in paths])
    expected_hash = hashlib.sha256(
        ("|".join(expected) + "|" + module.CONFIG + "|fingerprint-contract=" +
         str(module.FINGERPRINT_CONTRACT_VERSION)).encode()
    ).hexdigest()
    assert module.calculate_fingerprint() == expected_hash
    baseline = module.calculate_fingerprint()
    blobs["src/nav_ai/analysis/search.py"] = "a" * 40
    blobs["src/nav_ai/analysis/depgraph.py"] = "b" * 40
    assert module.calculate_fingerprint() == baseline
    assert module.calculate_discovery_index_fingerprint("search") != module.calculate_discovery_index_fingerprint("depgraph")
    blobs["src/nav_ai/analysis/parser.py"] = "c" * 40
    assert module.calculate_fingerprint() != baseline
