"""Focused stateless BPR continuation tests. No Hardened rebuild is involved."""
from pathlib import Path

from nav_ai.business_process_orchestrator import orchestrate_business_process

REPORTS = str(Path(__file__).resolve().parents[1] / "reports/datascrip/business_process")


def _page(query="posting Sales Order di Datascrip", **kwargs):
    return orchestrate_business_process(
        query, results_dir=REPORTS, inspect_source=False, max_steps=2, **kwargs)


def _ids(page):
    return {
        (step["artifact_id"], step["report_line_start"], step["report_line_end"])
        for step in page.get("steps", [])
    }


def test_cursor_returns_new_sections_without_replaying_previous_sections():
    first = _page()
    assert first["status"] == "success"
    assert first["steps"]
    assert first["continuation_has_more"] is True
    token = first["continuation_cursor"]
    assert isinstance(token, str) and token
    second = _page(continuation_cursor=token)
    assert second["status"] == "success"
    assert second["steps"]
    assert not (_ids(first) & _ids(second))
    assert second["response_index"]["page_positions"] != first["response_index"]["page_positions"]
    assert second["trace_executed"] is False


def test_cursor_rejects_another_query_and_corruption_fail_closed():
    first = _page()
    token = first["continuation_cursor"]
    stale = _page("posting Purchase Order di Datascrip", continuation_cursor=token)
    assert stale["status"] == "invalid_continuation"
    assert stale["reason"] == "continuation_cursor_stale"
    assert stale["trace_executed"] is False
    corrupt = _page(continuation_cursor="definitely!not!base64")
    assert corrupt["status"] == "invalid_continuation"
    assert corrupt["trace_executed"] is False


def test_bounded_pages_progress_monotonically_without_duplicates():
    # Canonical Sales Order report is large; do not assume a fixed total page count.
    current = _page()
    seen = set()
    positions = None
    for _ in range(6):
        assert current["status"] == "success"
        ids = _ids(current)
        assert ids and not (seen & ids)
        seen.update(ids)
        latest = current["response_index"]["page_positions"]
        assert positions is None or any(b > a for a, b in zip(positions, latest))
        positions = latest
        if not current["continuation_has_more"]:
            assert current["continuation_cursor"] is None
            assert "step_budget_reached" not in current["answer_gate"]["unresolved_reasons"]
            break
        current = _page(continuation_cursor=current["continuation_cursor"])
    assert len(seen) >= 6


def test_invalid_cursor_type_is_rejected():
    invalid = _page(continuation_cursor={"positions": [0]})
    assert invalid["status"] == "invalid_continuation"
    assert invalid["answer_ready"] is False
