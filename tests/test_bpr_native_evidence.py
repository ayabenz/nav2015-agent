from nav_ai import bpr_native_evidence as module


def test_native_exact_candidate_fallback_on_fts_miss(monkeypatch):
    source = "a" * 40
    analysis = "b" * 64
    monkeypatch.setattr(module, "native_search", lambda *args, **kwargs: {"status": "ok", "results": []})
    monkeypatch.setattr(module, "native_sections", lambda candidate: {
        "status": "ok", "source_sha": source, "detail_sha256": "d" * 64,
        "sections": [{"section": "procedure_call_paths", "member_count": 1}]})
    monkeypatch.setattr(module, "native_records", lambda *args, **kwargs: {
        "status": "ok", "records": [{"ordinal": 0, "member_name": "OnRun", "evidence_sha256": "e" * 64}]})
    monkeypatch.setattr(module, "native_evidence", lambda *args, **kwargs: {
        "status": "ok", "source_sha": source, "analysis_fingerprint": analysis,
        "detail_sha256": "d" * 64, "candidate_zip_sha256": "f" * 64,
        "evidence_sha256": "e" * 64, "payload_chunk": "source", "complete": True})
    result = module.correlate("Jelaskan alur posting Sales Order", [
        {"process": "sales_order", "source_sha": source, "analysis_fingerprint": analysis,
         "sections": [{"object_references": ["Codeunit 90"]}]}])
    assert result["status"] == "correlated"
    assert result["matches"][0]["candidate_id"] == "Codeunit 80"
    assert result["matches"][0]["retrieval_method"] == "exact_candidate_fallback"


def test_native_exact_candidate_fallback_rejects_foreign_generation(monkeypatch):
    source = "a" * 40
    analysis = "b" * 64
    monkeypatch.setattr(module, "native_search", lambda *args, **kwargs: {"status": "ok", "results": []})
    monkeypatch.setattr(module, "native_sections", lambda candidate: {
        "status": "ok", "source_sha": source, "detail_sha256": "d" * 64,
        "sections": [{"section": "a", "member_count": 1}]})
    monkeypatch.setattr(module, "native_records", lambda *args, **kwargs: {
        "status": "ok", "records": [{"ordinal": 0, "evidence_sha256": "e" * 64}]})
    monkeypatch.setattr(module, "native_evidence", lambda *args, **kwargs: {
        "status": "ok", "source_sha": source, "analysis_fingerprint": "foreign",
        "detail_sha256": "d" * 64})
    result = module.correlate("posting sales order", [
        {"process": "sales_order", "source_sha": source, "analysis_fingerprint": analysis,
         "sections": []}])
    assert result["status"] == "incompatible_generation"
    assert not result["matches"]



def test_incidental_purchase_fts_hit_never_consumed_for_sales_flow(monkeypatch):
    source = "a" * 40
    analysis = "b" * 64
    monkeypatch.setattr(module, "native_search", lambda *args, **kwargs: {
        "status": "ok", "results": [
            {"candidate_id": "Codeunit90", "section": "calls", "ordinal": 0,
             "source_sha": source, "analysis_fingerprint": analysis,
             "candidate_zip_sha256": "f" * 64}]})
    monkeypatch.setattr(module, "native_sections", lambda candidate: {
        "status": "ok", "source_sha": source, "detail_sha256": "d" * 64,
        "sections": [{"section": "calls", "member_count": 1}]})
    monkeypatch.setattr(module, "native_records", lambda *args, **kwargs: {
        "status": "ok", "records": [{"ordinal": 0, "evidence_sha256": "e" * 64}]})
    monkeypatch.setattr(module, "native_evidence", lambda *args, **kwargs: {
        "status": "ok", "source_sha": source, "analysis_fingerprint": analysis,
        "detail_sha256": "d" * 64, "candidate_zip_sha256": "f" * 64,
        "evidence_sha256": "e" * 64, "payload_chunk": "source", "complete": True})
    result = module.correlate("alur posting sales order", [
        {"process": "sales_order", "source_sha": source,
         "analysis_fingerprint": analysis, "sections": []}])
    assert result["status"] == "correlated"
    assert {row["candidate_id"] for row in result["matches"]} == {"Codeunit 80"}



def test_sales_warehouse_cross_process_does_not_discard_warehouse_native_hit(monkeypatch):
    source = "a" * 40
    analysis = "b" * 64
    row = {"candidate_id": "Codeunit 5763", "section": "calls", "ordinal": 0,
           "source_sha": source, "analysis_fingerprint": analysis,
           "candidate_zip_sha256": "f" * 64}
    monkeypatch.setattr(module, "native_search", lambda *args, **kw: {
        "status": "ok", "results": [row]})
    monkeypatch.setattr(module, "native_evidence", lambda *args, **kw: {
        "status": "ok", "source_sha": source, "analysis_fingerprint": analysis,
        "detail_sha256": "d" * 64, "candidate_zip_sha256": "f" * 64,
        "evidence_sha256": "e" * 64, "payload_chunk": "source", "complete": True})
    reports = [{"process": process, "source_sha": source,
                "analysis_fingerprint": analysis,
                "sections": [{"object_references": ["Codeunit 5763"]}]}
               for process in ("sales_order", "warehouse")]
    result = module.correlate("hubungan warehouse shipment posting sales order", reports)
    assert result["status"] == "correlated"
    assert result["matches"][0]["candidate_id"] == "Codeunit 5763"
