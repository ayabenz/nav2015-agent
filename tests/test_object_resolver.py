"""Focused tests for source-index NAV terminology and object identity resolution."""
import sqlite3

import pytest

from nav_ai.object_resolver import discover, normalize, resolve_unique


def _index(tmp_path):
    folder = tmp_path / "search" / "datascrip"
    folder.mkdir(parents=True)
    db = sqlite3.connect(folder / "search.db")
    db.execute("CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,object_id INT,object_name TEXT,source_file TEXT,line INT)")
    db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", [
        ("object", "Sales-Post", "Codeunit", 80, "Sales-Post", "codeunit/Codeunit80.txt", 1),
        ("object", "Gen. Journal Line", "Table", 81, "Gen. Journal Line", "table/Table81.txt", 1),
        ("object", "General Journal", "Page", 39, "General Journal", "page/Page39.txt", 1),
        ("object", "DSProcess01", "Codeunit", 60010, "DSProcess01", "codeunit/Codeunit60010.txt", 1),
        ("procedure", "PostWarehouse", "Codeunit", 60010, "DSProcess01", "codeunit/Codeunit60010.txt", 41),
    ])
    db.commit()
    db.close()


def test_nav_abbreviation_and_punctuation():
    assert normalize("Sales Post") == normalize("Sales-Post")
    assert normalize("General Journal") == normalize("Gen. Journal")
    assert normalize("Warehouse Shipment") == normalize("Whse. Shipment")


def test_sales_post_resolves(tmp_path):
    _index(tmp_path)
    assert resolve_unique("datascrip", "Sales Post", str(tmp_path)) == "Codeunit 80"


def test_canonical_remains_backward_compatible(tmp_path):
    assert resolve_unique("datascrip", "Codeunit 80", str(tmp_path)) == "Codeunit 80"


def test_custom_procedure_discovery(tmp_path):
    _index(tmp_path)
    result = discover("datascrip", "PostWarehouse", str(tmp_path))
    assert result["candidates"][0]["identity"] == "Codeunit 60010.PostWarehouse"


def test_general_journal_prefers_exact_page_name(tmp_path):
    _index(tmp_path)
    result = discover("datascrip", "General Journal", str(tmp_path))
    assert len(result["candidates"]) >= 2
    assert resolve_unique("datascrip", "General Journal", str(tmp_path)) == "Page 39"


def test_invalid_company_rejected(tmp_path):
    with pytest.raises(ValueError, match="Invalid company"):
        discover("../secret", "Sales Post", str(tmp_path))


def test_ambiguous_alias_fails_closed(tmp_path):
    _index(tmp_path)
    db = sqlite3.connect(tmp_path / "search" / "datascrip" / "search.db")
    db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)", ("object", "Sales Post", "Page", 60020, "Sales Post", "page/Page60020.txt", 1))
    db.commit()
    db.close()
    with pytest.raises(ValueError, match="Ambiguous"):
        resolve_unique("datascrip", "Sales Post", str(tmp_path))


def test_business_alias_is_source_backed(tmp_path):
    _index(tmp_path)
    result = discover("datascrip", "sales posting", str(tmp_path))
    assert result["candidates"][0]["identity"] == "Codeunit 80"
    assert result["candidates"][0]["match_reason"].startswith("business_alias:")


def test_context_filter_disambiguates_name(tmp_path):
    _index(tmp_path)
    db = sqlite3.connect(tmp_path / "search" / "datascrip" / "search.db")
    db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)",
               ("object", "Sales Post", "Page", 60020, "Sales Post", "page/Page60020.txt", 1))
    db.commit()
    db.close()
    assert resolve_unique("datascrip", "Sales Post", str(tmp_path), object_type="Codeunit") == "Codeunit 80"


def test_query_token_ranking_and_provenance(tmp_path):
    _index(tmp_path)
    result = discover("datascrip", "general journal", str(tmp_path))
    assert result["candidates"][0]["identity"] == "Page 39"
    assert result["candidates"][0]["match_reason"] == "exact_normalized_name"
    assert result["candidates"][0]["source_file"] == "page/Page39.txt"


def test_unrelated_alias_not_fabricated(tmp_path):
    _index(tmp_path)
    assert discover("datascrip", "inventory replenishment", str(tmp_path))["status"] == "not_found"


def test_canonical_kind_context_validation(tmp_path):
    with pytest.raises(ValueError, match="Expected procedure"):
        resolve_unique("datascrip", "Codeunit 80", str(tmp_path), kind="procedure")
    with pytest.raises(ValueError, match="Expected Table"):
        resolve_unique("datascrip", "Codeunit 80", str(tmp_path), object_type="Table")


def test_context_rejects_invalid_kind(tmp_path):
    _index(tmp_path)
    with pytest.raises(ValueError, match="Invalid symbol kind"):
        discover("datascrip", "Sales Post", str(tmp_path), kind="field")


def test_qualified_procedure_is_not_parent_object(tmp_path):
    _index(tmp_path)
    result = discover("datascrip", "Codeunit 60010.PostWarehouse", str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == "Codeunit 60010.PostWarehouse"
    assert result["candidates"][0]["kind"] == "procedure"
    assert result["candidates"][0]["source_file"] == "codeunit/Codeunit60010.txt"
    assert discover("datascrip", "Codeunit 60010.PostWarehouse", str(tmp_path),
                    kind="object")["status"] == "not_found"
    assert discover("datascrip", "Codeunit 60010.Missing", str(tmp_path))["status"] == "not_found"


def test_duplicate_index_symbol_does_not_cause_false_ambiguity(tmp_path):
    _index(tmp_path)
    with sqlite3.connect(tmp_path / "search" / "datascrip" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)",
                   ("object", "Sales-Post", "Codeunit", 80, "Sales-Post",
                    "codeunit/Codeunit80.txt", 1))
    result = discover("datascrip", "Sales Post", str(tmp_path))
    assert result["ambiguous"] is False
    assert len(result["candidates"]) == 1
    assert resolve_unique("datascrip", "Sales Post", str(tmp_path)) == "Codeunit 80"


def test_case_whitespace_punctuation_and_source_display_name(tmp_path):
    _index(tmp_path)
    assert resolve_unique("datascrip", "  SALES POST  ", str(tmp_path)) == "Codeunit 80"
    assert resolve_unique("datascrip", "sAlEs-pOsT", str(tmp_path)) == "Codeunit 80"
    result = discover("datascrip", "Sales.Post", str(tmp_path))
    assert result["candidates"][0]["name"] == "Sales-Post"
    assert result["candidates"][0]["source_file"] == "codeunit/Codeunit80.txt"
    assert discover("datascrip", "Object Definitely Missing", str(tmp_path))["status"] == "not_found"


def test_stage2a_source_provenance_and_curated_alias(tmp_path):
    _index(tmp_path)
    result = discover("datascrip", "sales posting", str(tmp_path))
    first = result["candidates"][0]
    assert first["identity"] == "Codeunit 80"
    assert first["provenance"]["origin"] == "indexed_source"
    assert first["provenance"]["scope"] == "datascrip"
    assert first["provenance"]["validated"] is True
    assert first["provenance"]["alias_origin"] == "curated"
    assert first["provenance"]["source_file"] == first["source_file"]


def test_stage2a_typo_fallback_and_short_query_guard(tmp_path):
    _index(tmp_path)
    result = discover("datascrip", "Slaes-Post", str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["match_reason"] == "bounded_fuzzy_name"
    assert result["candidates"][0]["identity"] == "Codeunit 80"
    assert discover("datascrip", "xx", str(tmp_path))["status"] == "not_found"


def test_stage2a_general_journal_one_to_many_and_context(tmp_path):
    _index(tmp_path)
    with sqlite3.connect(tmp_path / "search" / "datascrip" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)",
                   ("object", "General Journal", "Codeunit", 60015,
                    "General Journal", "codeunit/Codeunit60015.txt", 1))
    with pytest.raises(ValueError, match="Ambiguous"):
        resolve_unique("datascrip", "General Journal", str(tmp_path))
    assert resolve_unique("datascrip", "General Journal", str(tmp_path),
                          object_type="Page") == "Page 39"
    assert resolve_unique("datascrip", "Gen. Journal Line", str(tmp_path)) == "Table 81"


def test_stage2a_custom_source_name_not_fabricated(tmp_path):
    _index(tmp_path)
    found = discover("datascrip", "DSProcess01", str(tmp_path))
    assert found["candidates"][0]["identity"] == "Codeunit 60010"
    assert found["candidates"][0]["provenance"]["alias_origin"] == "source_name"
    assert discover("datascrip", "WMS Custom Hidden Posting", str(tmp_path))["status"] == "not_found"


def test_stage2a_graph_intent_evidence_is_static_and_read_only(tmp_path):
    _index(tmp_path)
    folder = tmp_path / "depgraph" / "datascrip"
    folder.mkdir(parents=True)
    graph_path = folder / "depgraph.db"
    with sqlite3.connect(graph_path) as db:
        db.execute("CREATE TABLE edges(src TEXT, dst TEXT, kind TEXT, count INT)")
        db.execute("INSERT INTO edges VALUES ('Codeunit 80', 'Table 36', 'CALL', 2)")
    before = graph_path.read_bytes()
    result = discover("datascrip", "sales posting", str(tmp_path))
    item = result["candidates"][0]
    assert item["identity"] == "Codeunit 80"
    assert item["graph_evidence"]["relations"] == [{"kind": "CALL", "count": 2}]
    assert item["graph_evidence"]["score_boost"] == 2
    assert item["graph_evidence"]["runtime_executed"] is False
    assert item["graph_evidence"]["policy"] == "static_index_only"
    assert graph_path.read_bytes() == before


def test_stage2a_missing_or_legacy_graph_does_not_break_resolver(tmp_path):
    _index(tmp_path)
    without = discover("datascrip", "sales posting", str(tmp_path))
    assert without["candidates"][0]["identity"] == "Codeunit 80"
    folder = tmp_path / "depgraph" / "datascrip"
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "depgraph.db") as db:
        db.execute("CREATE TABLE legacy_table(id INT)")
    with_legacy = discover("datascrip", "sales posting", str(tmp_path))
    assert with_legacy["candidates"][0]["identity"] == "Codeunit 80"
    assert "graph_evidence" not in with_legacy["candidates"][0]


def test_stage2a_warehouse_shipment_alias_source_backed(tmp_path):
    _index(tmp_path)
    with sqlite3.connect(tmp_path / "search" / "datascrip" / "search.db") as db:
        db.execute("INSERT INTO symbols VALUES (?,?,?,?,?,?,?)",
                   ("object", "Whse. Shipment", "Page", 7335,
                    "Whse. Shipment", "page/Page7335.txt", 1))
    result = discover("datascrip", "Warehouse Shipment", str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == "Page 7335"
    assert result["candidates"][0]["source_file"] == "page/Page7335.txt"
    assert resolve_unique("datascrip", "Whse. Shipment", str(tmp_path)) == "Page 7335"


def test_canonical_nav_identity_accepts_source_entrypoint_targets():
    from nav_ai.object_resolver import canonical_nav_identity
    assert canonical_nav_identity("Codeunit80.@OnRun") == "Codeunit 80.@OnRun"
    assert canonical_nav_identity("Page42.@OnOpenPage") == "Page 42.@OnOpenPage"


def test_canonical_nav_identity_accepts_page_action_entrypoint_target():
    from nav_ai.object_resolver import canonical_nav_identity
    assert canonical_nav_identity("Page42.@Action:7") == "Page 42.@Action:7"
