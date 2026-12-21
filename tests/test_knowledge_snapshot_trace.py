"""P1 test for original immutable generation wrapper and per-call traces."""
import hashlib
import inspect
import json

import pytest

from nav_ai.knowledge_snapshot import KnowledgeSnapshot


def _snapshot(tmp_path):
    source = b"synthetic source content only"
    relative = "data/input/datascrip/datascrip.zip"
    manifest = {
        "schema_version": 1,
        "snapshot": {"source_sha256": hashlib.sha256(source).hexdigest()},
        "files": {relative: hashlib.sha256(source).hexdigest()},
        "dependencies": {relative: {}},
    }
    generation = hashlib.sha256(json.dumps(
        manifest, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    folder = tmp_path / generation
    (folder / "data/input/datascrip").mkdir(parents=True)
    (folder / relative).write_bytes(source)
    (folder / "generation.json").write_text(json.dumps(manifest))
    return KnowledgeSnapshot(folder)


def test_knowledge_bound_callback_reports_original_top_level_evidence(tmp_path):
    snapshot = _snapshot(tmp_path)

    def search_nav_source_symbols(company: str, query: str, data_dir: str = "data") -> dict:
        return {"status": "success", "evidence": [{"kind": "object"}]}

    tool = snapshot.tool(search_nav_source_symbols)
    assert inspect.signature(tool) == inspect.signature(search_nav_source_symbols)
    result = tool(company="datascrip", query="private original question",
                  data_dir="data")
    assert result["status"] == "success"
    assert result["knowledge_generation"] == snapshot.generation
    assert result["knowledge_snapshot"] == snapshot.snapshot
    trace = result["investigation_trace"]
    assert trace["tool"] == "search_nav_source_symbols"
    assert trace["observed_result"]["knowledge_generation"] == snapshot.generation
    assert trace["observed_result"]["evidence_returned"] == 1
    assert trace["observed_parameters"]["redacted_argument_names"] == [
        "query", "data_dir"]
    assert "private original question" not in repr(trace)
    assert "result" not in result


def test_snapshot_tool_failure_preserves_original_exception(tmp_path):
    snapshot = _snapshot(tmp_path)

    def fail(company: str, query: str):
        raise RuntimeError("source lookup failed")

    tool = snapshot.tool(fail)
    with pytest.raises(RuntimeError, match="source lookup failed") as exc:
        tool(company="datascrip", query="private")
    assert any(note.startswith("NAV_MCP_TRACE_ID=")
               for note in exc.value.__notes__)
