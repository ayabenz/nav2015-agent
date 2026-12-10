from nav_ai.reconstruction_search import search_reconstructions
from tests.test_process_reconstruction_reader import _fixture


def test_indonesian_posting_order_resolves_verified_sales_order(tmp_path):
    root, _ = _fixture(tmp_path)
    result = search_reconstructions("jelaskan alur posting order di datascrip", str(root))
    assert result["status"] == "success"
    assert result["results"][0]["artifact_id"] == "datascrip:bpr:sales_order"
    assert result["results"][0]["status"] == "success"
    assert result["trace_required"] is False


def test_warehouse_and_sales_are_distinct_candidates(tmp_path):
    root, _ = _fixture(tmp_path)
    result = search_reconstructions("posting order lewat gudang WMS", str(root))
    assert {r["process"] for r in result["results"]} == {"sales_order", "warehouse"}
    assert result["ambiguous"] is True


def test_unknown_question_does_not_invent_process(tmp_path):
    result = search_reconstructions("jelaskan fitur rahasia", str(tmp_path))
    assert result["results"] == []
    assert result["trace_required"] is True


def test_unavailable_artifact_not_misrepresented_as_verified(tmp_path):
    result = search_reconstructions("posting order", str(tmp_path))
    assert result["results"][0]["status"] == "artifact_unavailable"
    assert result["trace_required"] is True


def test_bad_inputs(tmp_path):
    assert search_reconstructions("", str(tmp_path))["status"] == "invalid_query"
    assert search_reconstructions("posting order", str(tmp_path), limit=0)["status"] == "invalid_limit"
