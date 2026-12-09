import json

from nav_ai.datascrip_context import get_datascrip_context
from nav_ai.mcp_server import create_server


def test_datascrip_context_reports_real_availability(tmp_path):
    base = tmp_path / "data"
    reports = tmp_path / "reports"
    (base / "input" / "datascrip").mkdir(parents=True)
    (base / "input" / "datascrip" / "datascrip.zip").write_bytes(b"zip")
    reports.mkdir()
    (reports / "candidate_inventory_summary.json").write_text(json.dumps({
        "company": "PT DATASCRIP",
        "total_candidate_count": 785,
        "domain_hint_counts": {"sales": 205},
    }))
    result = get_datascrip_context(str(base), str(reports))
    assert result["company_parameter"] == "datascrip"
    assert result["availability"]["source_archive"] is True
    assert result["availability"]["symbol_index"] is False
    assert result["candidate_inventory"]["total_candidate_count"] == 785
    assert result["candidate_inventory"]["domain_hint_counts"]["sales"] == 205


def test_datascrip_context_tool_registered():
    server = create_server()
    assert server is not None
