from nav_ai.reconstruction_index import classify_report_section
from nav_ai.reconstruction_search import ranked_sections_for_query


def test_cited_metadata_is_not_an_executed_business_phase():
    meta = classify_report_section("## Provenance", "## Provenance\nCodeunit 80:42 referenced")
    assert meta["section_kind"] == "source_evidence"
    assert not meta["counts_as_process_phase"]
    assert not classify_report_section("### Codeunit 80 / object scope",
                                       "### Codeunit 80 / object scope\nCodeunit 80:42")["counts_as_process_phase"]


def test_action_heading_is_candidate_not_runtime_proof():
    action = classify_report_section("### Page 42 / ActionPostInvoiceClick",
                                     "### Page 42 / ActionPostInvoiceClick\npage/Page42.txt:895")
    assert action["counts_as_process_phase"]
    assert action["classification_scope"] == "heading_semantics_not_executed_control_flow"


def test_generic_sales_posting_ranking_diversifies_canonical_families():
    names = ["## Provenance", "### Page 42 / Post", "### Page 42 / Validate",
             "### Codeunit 80 / PostItemJnlLine", "### Codeunit 12 / Post",
             "### Codeunit 22 / Post"]
    sections = [{"heading": name, "body": name, "section_kind": "source_evidence"}
                for name in names]
    selected = ranked_sections_for_query("jelaskan alur posting order Datascrip", sections)
    assert [s["heading"] for s in selected[:4]] == [
        "### Page 42 / Post", "### Codeunit 80 / PostItemJnlLine",
        "### Codeunit 22 / Post", "### Codeunit 12 / Post"]
    assert len(selected) == len(sections)
    assert selected[-1]["heading"] == "## Provenance"


def test_explicit_purchase_query_preserves_original_ranking_policy():
    sections = [{"heading": "## provenance", "body": "x"},
                {"heading": "### Codeunit 90 / Post", "body": "y"}]
    assert ranked_sections_for_query("jelaskan posting Purchase Order", sections) == sections
