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
        if tool == "search_nav_source_symbols":
            return {"status":"answered","result":{"evidence":[
                hit("object","Page",91252,"Allocation Reconcile Matrix"),
                hit("object","Table",91251,"Allocation Reconcile Matrix"),
                hit("variable","Codeunit",92102,"Text003","Inventory Journal")]}}
        if tool == "inspect_nav_object_structure":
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
    assert ("search_nav_source_symbols", {"company":"datascrip",
        "query":"Allocation Reconcile Matrix","data_dir":"data"}) in calls
    assert ("inspect_nav_object_structure", {"company":"datascrip",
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


def test_p0_full_index_recovers_table_beyond_top_n_provider_result(tmp_path):
    import sqlite3
    from nav_ai.answer_quality_p0 import scan_original_symbol_index
    root = tmp_path / "search" / "datascrip"
    root.mkdir(parents=True)
    with sqlite3.connect(root / "search.db") as db:
        db.execute("CREATE TABLE symbols (kind TEXT,name TEXT,num INT,"
                   "object_type TEXT,object_id INT,object_name TEXT,"
                   "detail TEXT,source_file TEXT,line INT,line_end INT)")
        for index in range(35):
            db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                ("object", f"Service Dispatch Card {index}", None, "Page",
                 92000 + index, f"Service Dispatch Card {index}", None,
                 f"page/Page{92000 + index}.txt", 1, 40))
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
            ("object", "Service Dispatch", None, "Table", 92411,
             "Service Dispatch", None, "table/Table92411.txt", 1, 60))
    query = "Ketika Service Dispatch diubah, trigger apa yang berlaku?"
    result = scan_original_symbol_index(query, data_dir=str(tmp_path))
    assert result["status"] == "found"
    assert result["full_scan_complete"] is True
    assert result["source_verified"] is False
    assert any(item["object_id"] == 92411 for item in result["evidence"])
    ranked = rank_entity_hits(query, [{"query":"indexed_original_object_titles",
                                      "evidence": result["evidence"]}])
    assert ranked["candidates"][0]["target"] == "Table 92411"


def test_missing_or_truncated_index_does_not_claim_complete_coverage(tmp_path):
    from nav_ai.answer_quality_p0 import scan_original_symbol_index
    assert scan_original_symbol_index("Unknown Entity", data_dir=str(tmp_path))[
        "full_scan_complete"] is False
    import sqlite3
    root = tmp_path / "search" / "datascrip"
    root.mkdir(parents=True)
    with sqlite3.connect(root / "search.db") as db:
        db.execute("CREATE TABLE symbols (kind TEXT,name TEXT,num INT,"
                   "object_type TEXT,object_id INT,object_name TEXT,"
                   "detail TEXT,source_file TEXT,line INT,line_end INT)")
        for index in range(4):
            db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                ("object", f"Warehouse Audit {index}", None, "Table",
                 92600 + index, f"Warehouse Audit {index}", None,
                 f"table/Table{92600 + index}.txt", 1, 60))
    limited = scan_original_symbol_index("Warehouse Audit",
        data_dir=str(tmp_path), max_objects=2)
    assert limited["full_scan_complete"] is False
    assert not limited["source_verified"]



def test_index_candidate_budget_does_not_hide_later_exact_table(tmp_path):
    """Selection cap must not become an early-stop in object discovery."""
    import sqlite3
    from nav_ai.answer_quality_p0 import scan_original_symbol_index
    root = tmp_path / "search" / "datascrip"
    root.mkdir(parents=True)
    with sqlite3.connect(root / "search.db") as db:
        db.execute("CREATE TABLE symbols (kind TEXT,name TEXT,num INT,"
                   "object_type TEXT,object_id INT,object_name TEXT,"
                   "detail TEXT,source_file TEXT,line INT,line_end INT)")
        for i in range(90):
            db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                ("object", f"Repair Schedule Page {i}", None, "Page", 80000+i,
                 f"Repair Schedule Page {i}", None,
                 f"page/Page{80000+i}.txt", 1, 30))
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
            ("object", "Repair Schedule", None, "Table", 81234,
             "Repair Schedule", None, "table/Table81234.txt", 1, 50))
    result = scan_original_symbol_index(
        "Ketika Repair Schedule diubah, apa dampaknya?",
        data_dir=str(tmp_path), max_candidates=3)
    assert result["scanned"] == 91
    assert result["matched"] == 91
    assert result["candidate_results_truncated"] is True
    assert result["full_scan_complete"] is True
    assert len(result["evidence"]) == 3
    assert result["evidence"][0]["object_type"] == "Table"
    assert result["evidence"][0]["object_id"] == 81234
    assert result["source_verified"] is False


def test_index_object_scan_budget_independent_of_candidate_limit(tmp_path):
    import sqlite3
    from nav_ai.answer_quality_p0 import scan_original_symbol_index
    root = tmp_path / "search" / "datascrip"
    root.mkdir(parents=True)
    with sqlite3.connect(root / "search.db") as db:
        db.execute("CREATE TABLE symbols (kind TEXT,name TEXT,num INT,"
                   "object_type TEXT,object_id INT,object_name TEXT,"
                   "detail TEXT,source_file TEXT,line INT,line_end INT)")
        for i in range(5):
            db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                ("object", f"Quality Review Page {i}", None, "Page", 70000+i,
                 f"Quality Review Page {i}", None,
                 f"page/Page{70000+i}.txt", 1, 30))
    result = scan_original_symbol_index(
        "Ketika Quality Review diubah", data_dir=str(tmp_path),
        max_objects=2, max_candidates=1)
    assert result["scanned"] == 2
    assert result["full_scan_complete"] is False
    assert result["candidate_results_truncated"] is True
    assert result["source_verified"] is False


def test_generic_imperatives_are_not_treated_as_source_entity_names():
    """Business object identity must not include an instruction verb."""
    for question in (
        "Periksa Quality Review",
        "Telusuri Quality Review",
        "Inspect Quality Review",
        "Analyze Quality Review",
    ):
        names = [entry["normalized"] for entry in entity_mentions(question)]
        assert names and names[0] == "quality review"
    ranked = rank_entity_hits("Periksa Quality Review",
        [{"query": "Quality Review", "evidence": [
            hit("object", "Table", 70011, "Quality Review")]}])
    assert ranked["candidates"][0]["target"] == "Table 70011"
    assert ranked["candidates"][0]["strong_entity_anchor"]


def test_source_title_phrase_matches_lowercase_query_without_object_mapping():
    """Case-insensitive grounded object title must survive incidental mentions."""
    question = "Bagaimana status production order memengaruhi consumption journal?"
    ranked = rank_entity_hits(question, [{
        "query": "original_object_titles",
        "evidence": [
            hit("object", "Table", 87101, "Production Order"),
            hit("object", "Page", 87102, "Consumption Journal"),
            hit("object", "Table", 87103, "Production Order Line"),
            hit("object", "Codeunit", 87104, "Unrelated Control"),
        ]}])
    targets = {item["target"] for item in ranked["candidates"]}
    assert {"Table 87101", "Page 87102"}.issubset(targets)
    assert "Codeunit 87104" not in targets
    assert any(item["match_class"] == "source_title_in_question"
               for item in ranked["candidates"])
    assert ranked["semantic_answer_verified"] is False


def test_one_word_overlap_does_not_become_grounded_source_identity():
    ranked = rank_entity_hits("Mengapa posting gagal?", [{
        "query": "posting",
        "evidence": [hit("object", "Codeunit", 87201, "Posting Check")]
    }])
    assert ranked["candidates"] == []
    assert not ranked["semantic_answer_verified"]


def test_distinct_named_entities_are_not_a_single_identity_collision():
    """Question may ask about relationships between two grounded objects."""
    q = "Bagaimana status Material Request memengaruhi Batch Journal?"
    result = rank_entity_hits(q, [{"query": "source_index_object_titles",
        "evidence": [
            hit("object", "Table", 88001, "Material Request"),
            hit("object", "Page", 88002, "Batch Journal"),
        ]}])
    assert {item["target"] for item in result["candidates"]} == {
        "Table 88001", "Page 88002"}
    assert result["multi_entity_question"] is True
    assert result["distinct_grounded_entity_count"] == 2
    assert result["ambiguous_object_identity"] is False
    assert result["semantic_answer_verified"] is False


def test_identity_collision_still_blocks_competing_sources_for_one_entity():
    """A single title naming two NAV object identities must stay ambiguous."""
    result = rank_entity_hits("Apa isi Master Configuration?", [{
        "query": "Master Configuration",
        "evidence": [
            hit("object", "Table", 88003, "Master Configuration"),
            hit("object", "Page", 88004, "Master Configuration"),
        ]}])
    assert result["distinct_grounded_entity_count"] == 1
    assert result["multi_entity_question"] is False
    assert result["ambiguous_object_identity"] is True
    assert not result["semantic_answer_verified"]


def test_structural_source_discovery_joins_object_and_member_concepts(tmp_path):
    """Unseen question can correlate an object's title and its field lineage."""
    import sqlite3
    from nav_ai.answer_quality_p0 import scan_structural_symbol_index
    root = tmp_path / "search" / "datascrip"
    root.mkdir(parents=True)
    with sqlite3.connect(root / "search.db") as db:
        db.execute("CREATE TABLE symbols (kind TEXT,name TEXT,num INT,"
                   "object_type TEXT,object_id INT,object_name TEXT,"
                   "detail TEXT,source_file TEXT,line INT,line_end INT)")
        for kind, name, typ, ident, title, line in (
            ("object", "Batch Manifest", "Table", 81201, "Batch Manifest", 1),
            ("field", "Serial Reference", "Table", 81201, "Batch Manifest", 31),
            ("object", "Batch Posting", "Codeunit", 81202, "Batch Posting", 1),
            ("field", "Document Number", "Codeunit", 81202, "Batch Posting", 52),
            ("object", "Serial Reference", "Page", 81203, "Serial Reference", 1),
        ):
            db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                (kind, name, None, typ, ident, title, None,
                 f"{typ.casefold()}/{typ}{ident}.txt", line, line+2))
    q = "Mengapa batch ditolak ketika serial tidak sesuai?"
    result = scan_structural_symbol_index(q, data_dir=str(tmp_path))
    assert result["status"] == "hypotheses_found"
    assert result["full_scan_complete"]
    assert len(result["evidence"]) == 1
    row = result["evidence"][0]
    assert row["object_id"] == 81201
    assert row["structural_query_terms"] == ["batch", "serial"]
    assert row["structural_title_terms"] == ["batch"]
    assert row["structural_source_symbols"][0]["name"] == "Serial Reference"
    ranked = rank_entity_hits(q, [{"query": "structural", "evidence": result["evidence"]}])
    assert ranked["candidates"][0]["target"] == "Table 81201"
    assert ranked["candidates"][0]["structural_source_hypothesis"] is True
    assert not ranked["candidates"][0]["strong_entity_anchor"]
    assert not ranked["semantic_answer_verified"]


def test_structural_discovery_rejects_one_concept_without_member_support(tmp_path):
    import sqlite3
    from nav_ai.answer_quality_p0 import scan_structural_symbol_index
    root = tmp_path / "search" / "datascrip"
    root.mkdir(parents=True)
    with sqlite3.connect(root / "search.db") as db:
        db.execute("CREATE TABLE symbols (kind TEXT,name TEXT,num INT,"
                   "object_type TEXT,object_id INT,object_name TEXT,"
                   "detail TEXT,source_file TEXT,line INT,line_end INT)")
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
            ("object", "Queue Transaction", None, "Table", 81204,
             "Queue Transaction", None, "table/Table81204.txt", 1, 25))
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
            ("field", "Internal Number", None, "Table", 81204,
             "Queue Transaction", None, "table/Table81204.txt", 15, 15))
    result = scan_structural_symbol_index(
        "Mengapa queue gagal jika serial tidak sesuai?", data_dir=str(tmp_path))
    assert result["status"] == "no_structural_match"
    assert result["evidence"] == []
    assert not result["semantic_verified"]


def test_structural_discovery_marks_incomplete_index_scan(tmp_path):
    import sqlite3
    from nav_ai.answer_quality_p0 import scan_structural_symbol_index
    root = tmp_path / "search" / "datascrip"
    root.mkdir(parents=True)
    with sqlite3.connect(root / "search.db") as db:
        db.execute("CREATE TABLE symbols (kind TEXT,name TEXT,num INT,"
                   "object_type TEXT,object_id INT,object_name TEXT,"
                   "detail TEXT,source_file TEXT,line INT,line_end INT)")
        for i in range(5):
            db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)",
                ("object", f"Sequence Register {i}", None, "Table",
                 81300+i, f"Sequence Register {i}", None,
                 f"table/Table{81300+i}.txt", 1, 20))
    result = scan_structural_symbol_index(
        "Apakah sequence memiliki serial?", data_dir=str(tmp_path),
        max_symbols=2)
    assert result["scanned"] == 2
    assert result["full_scan_complete"] is False
    assert result["source_verified"] is False
