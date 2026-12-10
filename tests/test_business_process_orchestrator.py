"""Focused Stage 5 canonical orchestration tests."""
from pathlib import Path

from nav_ai.business_process_orchestrator import orchestrate_business_process

ROOT = str(Path(__file__).resolve().parents[1] / "reports/datascrip/business_process")


def test_sales_order_orchestrates_verified_canonical_report():
    result = orchestrate_business_process("jelaskan alur posting order di datascrip", ROOT)
    assert result["status"] == "success", result
    assert result["trace_executed"] is False
    assert result["source_reads"] == 0
    assert result["runtime_verified"] is False
    assert result["steps"]
    assert all(step["artifact_id"] == "datascrip:bpr:sales_order" for step in result["steps"])
    assert all(step["ledger_effect_verified"] is False for step in result["steps"])
    assert any(step["source_pointers"] for step in result["steps"])


def test_warehouse_variant_and_budget():
    result = orchestrate_business_process("posting order WMS", ROOT, max_steps=3)
    assert result["status"] == "success", result
    assert result["related_paths"] == ["sales_order", "warehouse"]
    assert len(result["steps"]) <= 3
    assert result["ambiguous"] is True
    assert {step["process"] for step in result["steps"]} == {"sales_order", "warehouse"}


def test_source_inspection_is_bounded_and_uses_existing_reader(monkeypatch):
    from nav_ai import agent_contract
    calls = []

    def fake_call(name, arguments):
        calls.append((name, arguments))
        return {"status": "success", "source": "static example"}

    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    result = orchestrate_business_process("posting order", ROOT, company="datascrip",
                                          inspect_source=True, max_steps=8,
                                          max_source_reads=1)
    assert result["status"] == "success", result
    assert result["source_reads"] == 1
    assert [name for name, _ in calls] == [
        "discover_business_process", "analyze_business_process", "get_object_source"]
    assert calls[1][1]["max_nodes"] == 40
    assert calls[2][1]["max_chars"] == 4000
    assert result["source_discovery"]["status"] == "success"
    assert result["graph_analysis"]["status"] == "success"
    assert result["trace_executed"] is False


def test_invalid_limits_and_company():
    assert orchestrate_business_process("posting order", ROOT, max_steps=0)["status"] == "invalid_limit"
    assert orchestrate_business_process("posting order", ROOT, max_source_reads=-1)["status"] == "invalid_limit"
    assert orchestrate_business_process("posting order", ROOT, inspect_source=True)["status"] == "company_required"


def test_missing_canonical_artifact_fails_closed(tmp_path):
    result = orchestrate_business_process("posting order", str(tmp_path))
    assert result["status"] == "unresolved"
    assert result["steps"] == []
    assert result["trace_executed"] is False
