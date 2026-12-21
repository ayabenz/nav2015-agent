"""Novel object-level entrypoint discovery tests, no known NAV object IDs."""
from zipfile import ZipFile

from nav_ai.entrypoint_investigation import discover_entrypoint_paths


def test_unseen_entrypoint_is_reachable_without_named_procedure(tmp_path):
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    source = """OBJECT Codeunit 87394 ReturnInventory Adjustment Posting
{
  PROPERTIES
  {
    OnRun=VAR
            Something@1000 : Record 27;
          BEGIN
            VerifyAdjustment(Rec);
          END;
  }
  CODE
  {
    LOCAL PROCEDURE VerifyAdjustment@1(Line : Record 99);
    BEGIN
      IF Line.Quantity = 0 THEN
        ERROR('Zero quantity');
      ApplyInventory(Line);
    END;
    LOCAL PROCEDURE ApplyInventory@2(Line : Record 99);
    BEGIN
      Line.TESTFIELD("Location Code");
    END;
  }
}
"""
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit87394.txt", source)
        z.writestr("codeunit/Codeunit87395.txt", """OBJECT Codeunit 87395 Some Unrelated Process
{
 PROPERTIES
 {
  OnRun=BEGIN
   MESSAGE('Other');
  END;
 }
}
""")
    r = discover_entrypoint_paths(
        "Kapan posting adjustment inventory return gagal?", data_dir=str(tmp_path))
    assert r["status"] == "success"
    assert r["no_question_object_mapping"]
    candidate = next(x for x in r["paths"] if x["path"].endswith("87394.txt"))
    nodes = candidate["investigated"]
    assert any(x["symbol"] == "OnRun" for x in nodes)
    assert any(x["symbol"] == "VerifyAdjustment" for x in nodes)
    assert any(x["symbol"] == "ApplyInventory" for x in nodes)
    assert any("ERROR" in e["source"]
               for x in nodes for e in x["effects"])
    assert all(x["citation"].startswith("datascrip.zip!/") for x in nodes)
    assert r["runtime_verified"] is False
    assert r["complete_cfg_verified"] is False


def test_absence_of_original_source_fails_closed(tmp_path):
    r = discover_entrypoint_paths("Posting adjustment inventory", data_dir=str(tmp_path))
    assert r["status"] == "source_unavailable"
    assert r["paths"] == []


def test_adaptive_engine_prefers_entrypoint_reachable_error_procedure(tmp_path, monkeypatch):
    """New symbols/names, no question→object mapping and no known failing case."""
    from nav_ai import adaptive_investigation as engine
    from nav_ai.entrypoint_investigation import _read_object
    import hashlib

    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    source = """OBJECT Codeunit 87396 FreightInvoice Posting
{
 PROPERTIES
 {
   OnRun=BEGIN
     VerifyFreight(Rec);
   END;
 }
 CODE
 {
   LOCAL PROCEDURE VerifyFreight@12(VAR Invoice : Record 99);
   VAR
     Deny : Boolean;
   BEGIN
     IF Invoice.Amount < 0 THEN
       Deny := TRUE;
     IF Deny THEN
       ERROR('Freight blocked');
   END;
 }
}
"""
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit87396.txt", source)
    sha = hashlib.sha256(source.encode()).hexdigest()
    monkeypatch.setattr(engine, "inspect_nav_question", lambda *args, **kwargs: {
        "status": "success",
        "source_archive_sha256": "c"*64,
        "next_offset": None,
        "procedures": [{
            "path": "codeunit/Codeunit87396.txt",
            "procedure": "VerifyFreight",
            "source_member_sha256": sha,
            "source_statements": [{"line": 11}],
        }],
    })
    monkeypatch.setattr(engine, "walk_original_source_graph", lambda *a, **kw: {
        "status": "success", "edges": [], "truncated": False,
    })
    # Intentionally replace noisy independent procedure shortlist: the
    # structurally discovered entrypoint must still supply the causal witness.
    monkeypatch.setattr(engine, "discover_joint_procedures", lambda *a, **kw: {
        "status": "no_joint_procedure", "procedures": [],
    })
    result = engine.investigate_nav_question(
        "Why is freight invoice posting rejected?", data_dir=str(tmp_path))
    assert result["status"] == "partial_source_evidence"
    selected = result["answer"]
    assert selected["status"] == "conditional_source_explanation"
    assert selected["selected_source_path"] == "codeunit/Codeunit87396.txt"
    assert "Deny" in selected["text"]
    assert "ERROR" in selected["text"]
    assert "OnRun" in selected["business_summary"]
    assert selected["complete_answer_ready"] is False


def test_posting_intent_prefers_codeunit_onrun_over_similar_page_action(tmp_path):
    """Syntactic code-execution prior must not be an object ID exception."""
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("page/Page87712.txt", """OBJECT Page 87712 Pallet Adjustment Posting
{
 PROPERTIES
 {
   OnAction=BEGIN
     MESSAGE('UI action');
   END;
 }
}
""")
        z.writestr("codeunit/Codeunit87713.txt", """OBJECT Codeunit 87713 Pallet-Post Adjustment
{
 PROPERTIES
 {
   OnRun=BEGIN
     IF Rec.Quantity = 0 THEN
       ERROR('No quantity');
   END;
 }
}
""")
    result = discover_entrypoint_paths(
        "Pada posting pallet adjustment, kapan gagal?",
        data_dir=str(tmp_path), max_objects=2)
    assert result["status"] == "success"
    assert result["paths"][0]["object_type"] == "Codeunit"
    assert result["paths"][0]["investigated"][0]["symbol"] == "OnRun"


def test_english_and_nav_abbreviations_expand_symmetrically():
    from nav_ai.semantic_concepts import concepts
    warehouse = next(c for c in concepts("warehouse") if c["concept"] == "warehouse")
    assert "whse" in warehouse["alternatives"]
    receipt = next(c for c in concepts("receipt") if c["concept"] == "receipt")
    assert "rcpt" in receipt["alternatives"]
    production = next(c for c in concepts("production") if c["concept"] == "production")
    assert "prod" in production["alternatives"]


def test_entrypoint_follows_parameterless_local_procedure_call(tmp_path):
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit87714.txt", """OBJECT Codeunit 87714 Bottle-Post Audit
{
 PROPERTIES
 {
   OnRun=BEGIN
     Code;
   END;
 }
 CODE
 {
   LOCAL PROCEDURE Code@9();
   BEGIN
     TESTFIELD("Posting Date");
     IF "Quantity" = 0 THEN
       ERROR('No lines');
   END;
 }
}
""")
    result = discover_entrypoint_paths(
        "Pada posting bottle audit, kapan transaksi ditolak?",
        data_dir=str(tmp_path))
    assert result["status"] == "success"
    candidate = result["paths"][0]
    nodes = candidate["investigated"]
    assert any(edge["callee"] == "Code"
               for node in nodes if node["symbol"] == "OnRun"
               for edge in node["callees"])
    assert any(node["symbol"] == "Code" and
               any("ERROR" in effect["source"] for effect in node["effects"])
               for node in nodes)


def test_operation_role_outranks_document_converter_with_more_noun_matches(tmp_path):
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit88901.txt", """OBJECT Codeunit 88901 Parcel Order to Dispatch Converter
{
 PROPERTIES
 {
   OnRun=BEGIN
     MESSAGE('Converted');
   END;
 }
}
""")
        z.writestr("codeunit/Codeunit88902.txt", """OBJECT Codeunit 88902 Parcel-Post
{
 PROPERTIES
 {
   OnRun=BEGIN
     TESTFIELD("Posting Date");
     IF NOT Approved THEN
       ERROR('Not approved');
   END;
 }
}
""")
        # More than the historical 30-header cap; irrelevant high lexical
        # candidates must not evict a genuine executable posting role.
        for index in range(50):
            z.writestr(f"page/Page{89000+index}.txt",
                       f"""OBJECT Page {89000+index} Parcel Order Dispatch Statistics
{{
 PROPERTIES
 {{
   OnAction=BEGIN
     MESSAGE('Statistics');
   END;
 }}
}}
""")
    result = discover_entrypoint_paths(
        "Saat posting parcel order dispatch, apa yang menyebabkan penolakan?",
        data_dir=str(tmp_path), max_objects=3)
    assert result["status"] == "success"
    assert result["paths"][0]["path"] == "codeunit/Codeunit88902.txt", [
        (p["path"], p["process_role_score"], p["matched_distinctive_concepts"],
         p["matched_total_concepts"], p["entity_anchor"])
        for p in result["paths"]
    ]
    assert result["paths"][0]["investigated"][0]["symbol"] == "OnRun"
    assert any("TESTFIELD" in effect["source"]
               for effect in result["paths"][0]["investigated"][0]["effects"])


def test_primary_business_entity_outranks_secondary_document_noun(tmp_path):
    root = tmp_path / "input" / "datascrip"
    root.mkdir(parents=True)
    with ZipFile(root / "datascrip.zip", "w") as z:
        z.writestr("codeunit/Codeunit88970.txt", """OBJECT Codeunit 88970 Canvas-Post
{
 PROPERTIES
 {
   OnRun=BEGIN
     TESTFIELD("Posting Date");
   END;
 }
}
""")
        z.writestr("codeunit/Codeunit88971.txt", """OBJECT Codeunit 88971 Transfer-Post Canvas Shipment
{
 PROPERTIES
 {
   OnRun=BEGIN
     ERROR('Transfer shipment unrelated');
   END;
 }
}
""")
    result = discover_entrypoint_paths(
        "Pada posting Canvas Order, apa yang menghentikan proses?",
        data_dir=str(tmp_path), max_objects=2)
    assert result["status"] == "success"
    # Both contain the primary noun; generic operation role and evidence
    # remain distinct from mere secondary shipment terminology.
    assert result["paths"][0]["entity_anchor"] == "canvas"
    assert result["paths"][0]["entity_anchor_hit"]


def test_generic_fixed_asset_alias_resolves_fa_header_without_object_mapping(tmp_path):
    from nav_ai.semantic_concepts import concepts
    assert "fa" in next(c for c in concepts("fixed") if c["concept"] == "fixed")["alternatives"]
    assert "fa" in next(c for c in concepts("asset") if c["concept"] == "asset")["alternatives"]
    assert "serv" in next(c for c in concepts("service") if c["concept"] == "service")["alternatives"]
