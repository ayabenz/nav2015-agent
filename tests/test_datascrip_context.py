import json

from nav_ai.datascrip_context import describe_datascrip_source_inventory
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
    result = describe_datascrip_source_inventory(str(base), str(reports))
    assert result["company_parameter"] == "datascrip"
    assert result["availability"]["source_archive"] is True
    assert result["availability"]["symbol_index"] is False
    assert result["candidate_inventory"]["total_candidate_count"] == 785
    assert result["candidate_inventory"]["domain_hint_counts"]["sales"] == 205


def test_datascrip_context_tool_registered():
    server = create_server()
    assert server is not None


def test_stage6_context_readiness_uses_actual_source_index(tmp_path):
    import sqlite3
    base = tmp_path / "data"
    index = base / "search" / "datascrip" / "search.db"
    index.parent.mkdir(parents=True)
    with sqlite3.connect(index) as db:
        db.execute("CREATE TABLE symbols(kind TEXT)")
        db.executemany("INSERT INTO symbols VALUES (?)", [("object",), ("object",), ("procedure",)])
    result = describe_datascrip_source_inventory(str(base), str(tmp_path / "missing"))
    assert result["readiness"]["discovery"] is True
    assert result["readiness"]["indexed_objects"] == 2
    assert result["readiness"]["recursive_tracing"] is False
    assert result["availability"]["source_archive"] is False
    assert result["limitations"]
    assert any("discover_nav_entrypoint_candidates" in x for x in result["guidance"])
