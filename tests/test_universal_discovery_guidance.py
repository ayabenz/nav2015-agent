"""General NAV discovery guidance must not force process-specific BPR routing."""
from nav_ai.datascrip_context import get_datascrip_context


def test_context_routes_unknown_questions_to_universal_source_first(tmp_path):
    result = get_datascrip_context(str(tmp_path / "data"),
                                   str(tmp_path / "reports"))
    guidance = result["guidance"]
    assert "retrieve_universal_evidence" in guidance[0]
    assert "search_business_knowledge" in " ".join(guidance)
    assert "not exhaustive" in " ".join(guidance).lower()
    assert result["availability"]["source_archive"] is False
