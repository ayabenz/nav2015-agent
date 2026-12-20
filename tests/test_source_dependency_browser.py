"""Navigation is model-selected, bounded, and source-only."""
from nav_ai import source_dependency_browser


def test_navigation_returns_compact_source_graph_without_business_answer(monkeypatch):
    seen = []
    def fake_walk(seeds, **options):
        seen.append((seeds, options))
        return {
            "status": "static_traversal_finished",
            "source_provenance": "original_zip_member_sha256",
            "visited_objects": ["codeunit/Codeunit71234.txt", "table/Table92345.txt"],
            "truncated": False,
            "edges": [{
                "source_path": "codeunit/Codeunit71234.txt",
                "source_line": 74, "source_sha256": "d" * 64,
                "citation": "datascrip.zip!/codeunit/Codeunit71234.txt:74",
                "target_path": "table/Table92345.txt",
                "target_object": "Table92345",
                "kind": "typed_member_access", "hop": 0,
                "target_method_resolution": "not_checked_intrinsic_or_non_codeunit",
                "VAR_parameter_evidence": {"bindings": [{"extra": "not for model"}]},
            }],
        }
    monkeypatch.setattr(source_dependency_browser, "walk_original_source_graph", fake_walk)
    result = source_dependency_browser.navigate_source_dependencies(
        "codeunit/Codeunit71234.txt", max_depth=2, max_edges=20)
    assert seen[0][0] == ["codeunit/Codeunit71234.txt"]
    assert seen[0][1]["max_depth"] == 2
    assert len(result["edges"]) == 1
    assert result["edges"][0]["target_path"] == "table/Table92345.txt"
    assert result["edges"][0]["source_sha256"] == "d" * 64
    assert "VAR_parameter_evidence" not in str(result)
    assert result["runtime_verified"] is False
    assert result["cfg_branch_feasibility_verified"] is False


def test_navigation_rejects_unsafe_and_unbounded_requests():
    assert source_dependency_browser.navigate_source_dependencies("../private")["status"] == "invalid_source_path"
    assert source_dependency_browser.navigate_source_dependencies(
        "table/Table92345.txt", max_depth=5)["status"] == "invalid_budget"
    assert source_dependency_browser.navigate_source_dependencies(
        "table/Table92345.txt", ranking_query="x" * 401)["status"] == "invalid_query"
