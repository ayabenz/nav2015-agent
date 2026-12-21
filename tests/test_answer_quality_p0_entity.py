"""P0 entity/evidence planning: generic source-backed identity tests.

Old failed business questions become regression; invented names are development
fixtures and do not count as untouched semantic acceptance.
"""
from nav_ai.answer_quality_p0 import (
    entity_mentions, lookup_queries, rank_entity_hits,
    requested_triggers, confirm_indexed_target,
)


def hit(kind, typ, ident, name, parent=None):
    return {"kind":kind,"object_type":typ,"object_id":ident,"name":name,
            "object_name":parent or name,
            "source_file":f"{typ.casefold()}/{typ}{ident}.txt"}


def test_multiword_entity_anchor_before_trailing_terms():
    q = ("Ketika Credit Policy Matrix dihapus, apa yang dilakukan trigger "
         "OnDelete terhadap data terkait dan apakah customer diperiksa?")
    mentions = entity_mentions(q)
    assert mentions[0]["phrase"] == "Credit Policy Matrix"
    assert "OnDelete" not in [m["phrase"] for m in mentions]
    assert lookup_queries(q)[0]["query"] == "Credit Policy Matrix"
    assert requested_triggers(q) == ["OnDelete"]
    assert not any(q["query"] == "OnDelete" for q in lookup_queries(q))


def test_source_object_anchor_outweighs_provider_noise_and_page():
    q = "Ketika Credit Policy Matrix dihapus, apa dampaknya?"
    result = rank_entity_hits(q, [{"query":"Credit Policy Matrix", "evidence":[
        hit("variable","Codeunit",91642,"Text001","Other Journal"),
        hit("object","Page",91603,"Credit Policy Matrix"),
        hit("object","Table",91602,"Credit Policy Matrix")]}])
    assert result["candidates"][0]["target"] == "Table 91602"
    assert result["candidates"][0]["match_class"] == "exact_object_phrase"
    assert result["candidates"][0]["strong_entity_anchor"]
    assert result["required_trigger_names"] == ["OnDelete"]
    assert not result["semantic_answer_verified"]


def test_canonical_type_qualifier_and_explicit_identity_are_grounded():
    q = "Tunjukkan Page Vendor Assessment Matrix"
    assert any(m["phrase"] == "Vendor Assessment Matrix"
               for m in entity_mentions(q))
    ranked = rank_entity_hits(q, [{"query": "Vendor Assessment Matrix",
        "evidence": [hit("object","Table",92221,"Vendor Assessment Matrix"),
                     hit("object","Page",92220,"Vendor Assessment Matrix")]}])
    assert ranked["candidates"][0]["target"] == "Page 92220"
    explicit = rank_entity_hits("Audit Table 99232", [])
    assert explicit["candidates"][0]["target"] == "Table 99232"
    assert not explicit["candidates"][0]["source_retrieved"]


def test_noise_fails_closed_and_never_selects_a_causal_target():
    q = "Mengapa Shipping Queue Matrix menolak penghapusan?"
    result = rank_entity_hits(q, [{"query":"gagal","evidence":[
        hit("procedure","Codeunit",92111,"PrintItemJnlLine","Item Journal"),
        hit("variable","Page",99120,"Text0007","Credit Approval")]}])
    assert result["candidates"] == []
    assert result["status"] == "insufficient_entity_evidence"
    assert result["weak_candidates"] and not result["semantic_answer_verified"]


def test_original_audit_confirms_declaration_not_effect_or_runtime():
    q = "Ketika Credit Policy Matrix dihapus, apa akibatnya?"
    candidate = rank_entity_hits(q, [{"query":"Credit Policy Matrix",
        "evidence":[hit("object","Table",91602,"Credit Policy Matrix")]}])[
            "candidates"][0]
    audit = {"status":"success","result":{"target":"Table 91602",
        "source":{"file":"snapshot.zip!/table/Table91602.txt",
                  "sha256":"b"*64},
        "triggers":[{"name":"OnDelete","line":13}]}}
    observed = confirm_indexed_target(candidate, audit,
        requested_trigger_names=["OnDelete"])
    assert observed["status"] == "source_identity_audited"
    assert observed["matched_triggers"][0]["name"] == "OnDelete"
    assert not observed["effects_verified"]
    assert not observed["trigger_body_verified"]
    assert not observed["semantic_verified"]
    audit["result"]["target"] = "Table 91603"
    assert confirm_indexed_target(candidate, audit)["status"] == "unresolved"
    audit["result"]["target"] = "Table 91602"
    audit["result"]["source"]["file"] = "snapshot.zip!/table/Table91603.txt"
    assert confirm_indexed_target(candidate, audit)["reason"] == "source_file_mismatch"


def test_real_failure_becomes_regression_not_holdout():
    q = ("Ketika Payment Terms dihapus, apa yang dilakukan trigger OnDelete "
         "terhadap data terjemahannya, filter apa yang digunakan, dan apakah "
         "trigger itu memeriksa pemakaian oleh customer?")
    indexed = [{"query":"Payment Terms","evidence":[
        hit("object","Page",4,"Payment Terms"),
        hit("object","Table",3,"Payment Terms"),
        hit("variable","Codeunit",442,"Text0005","Sales-Post")]}]
    result = rank_entity_hits(q, indexed)
    assert lookup_queries(q)[0]["query"] == "Payment Terms"
    assert result["candidates"][0]["target"] == "Table 3"
    assert result["required_trigger_names"] == ["OnDelete"]
    assert not result["semantic_answer_verified"]


def test_orchestrator_p0_audits_original_target_without_answer_promotion(monkeypatch):
    from nav_ai import agent_contract, business_process_orchestrator, bpr_native_evidence
    calls = []
    def fake_call(tool, args):
        calls.append((tool, args))
        if tool == "search_symbols":
            return {"status":"answered","result":{"evidence":[
                hit("object","Page",91252,"Allocation Reconcile Matrix"),
                hit("object","Table",91251,"Allocation Reconcile Matrix"),
                hit("variable","Codeunit",92102,"Text003","Inventory Journal")]}}
        if tool == "audit_object":
            return {"status":"success","result":{
                "target": args["target"],
                "source":{"file":"archive.zip!/table/Table91251.txt",
                          "sha256":"c"*64},
                "triggers":[{"name":"OnModify","line":17}]}}
        return {"status":"unresolved","result":{}}
    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    monkeypatch.setattr(business_process_orchestrator, "retrieve_business_evidence",
        lambda *a, **k: {"status":"unresolved","evidence":[],
                          "ambiguous":False,"related_paths":[]})
    monkeypatch.setattr(bpr_native_evidence, "correlate",
                        lambda *a, **k: {"status":"unavailable"})
    answer = business_process_orchestrator.orchestrate_business_process(
        "Ketika Allocation Reconcile Matrix diubah, bagaimana efeknya?",
        max_steps=6, max_source_reads=2)
    assert ("search_symbols", {"company":"datascrip",
        "query":"Allocation Reconcile Matrix","data_dir":"data"}) in calls
    assert ("audit_object", {"company":"datascrip",
        "target":"Table 91251","data_dir":"data"}) in calls
    selected = answer["p0_entity_resolution"]
    assert selected["target"] == "Table 91251"
    assert selected["matched_triggers"][0]["name"] == "OnModify"
    assert selected["object_identity_verified"] is True
    assert not selected["effects_verified"]
    assert answer["answer_ready"] is False
    assert answer["answer_contract"]["answer_semantically_verified"] is False


def test_generic_lifecycle_inflections_prefer_source_table_over_page():
    from nav_ai.answer_quality_p0 import requested_triggers
    assert requested_triggers("apabila baris ditambahkan") == ["OnInsert"]
    assert requested_triggers("bila data diubah") == ["OnModify"]
    assert requested_triggers("jika record dihapus") == ["OnDelete"]
    assert requested_triggers("if an item was renamed") == ["OnRename"]
    q = "Apa yang terjadi apabila Billing Posting Setup ditambahkan?"
    ranked = rank_entity_hits(q, [{"query":"Billing Posting Setup","evidence":[
        hit("object","Page",90401,"Billing Posting Setup"),
        hit("object","Table",90402,"Billing Posting Setup")]}])
    assert ranked["candidates"][0]["target"] == "Table 90402"
    assert ranked["required_trigger_names"] == ["OnInsert"]


def test_generic_header_and_line_are_ambiguous_without_source_distinction():
    q = "Ketika Work Allocation BOM diubah, apa efeknya?"
    ranked = rank_entity_hits(q, [{"query":"Work Allocation BOM","evidence":[
        hit("object","Page",90403,"Work Allocation BOM"),
        hit("object","Table",90404,"Work Allocation BOM Header"),
        hit("object","Table",90405,"Work Allocation BOM Line")]}])
    assert {item["target"] for item in ranked["candidates"][:2]} == {
        "Table 90404", "Table 90405"}
    assert ranked["ambiguous_object_identity"] is True
    assert not ranked["semantic_answer_verified"]
