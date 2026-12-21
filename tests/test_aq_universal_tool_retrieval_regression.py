"""Generalized retrieval and source consistency regressions.

These fixtures use synthetic unseen NAV objects, not production IDs or
question-to-object mappings. They test capability behavior across domains.
"""
from __future__ import annotations

import sqlite3

import pytest

from nav_ai.business_discovery import discover_nav_entrypoint_candidates
from nav_ai.mcp_recursive import search_nav_object_source_previews
from nav_ai.agent import _condition_evidence
from nav_ai.object_resolver import discover


def _indexes(root, company, objects, edges=()):
    folder = root / "search" / company
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "search.db") as db:
        db.execute(
            "CREATE TABLE symbols(kind TEXT,name TEXT,object_type TEXT,"
            "object_id INTEGER,object_name TEXT,detail TEXT,"
            "source_file TEXT,line INTEGER)"
        )
        db.executemany(
            "INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?)", objects
        )
    folder = root / "depgraph" / company
    folder.mkdir(parents=True)
    with sqlite3.connect(folder / "depgraph.db") as db:
        db.execute(
            "CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT,count INTEGER)"
        )
        db.execute(
            "CREATE TABLE table_usage(src TEXT,src_object TEXT,"
            "table_node TEXT,usage TEXT,count INTEGER)"
        )
        db.executemany(
            "INSERT INTO edges VALUES (?,?,?,1)", [(s, t, "CALL") for s, t in edges]
        )


@pytest.mark.parametrize(
    ("domain", "procedure", "other"),
    [
        ("Purchase", "ReceiveOrder", "CalculateGL"),
        ("Transfer", "PostTransferReceipt", "PostFinance"),
        ("Manufacturing", "ReleaseProduction", "PostSales"),
    ],
)
def test_business_intent_ranks_domain_source_over_generic_call(
    tmp_path, domain, procedure, other
):
    source = [
        ("procedure", other, "Codeunit", 101, "General Ledger",
         other, "codeunit/Codeunit101.txt", 3),
        ("procedure", procedure, "Codeunit", 880, domain + " Processing",
         procedure, "codeunit/Codeunit880.txt", 6),
    ]
    _indexes(tmp_path, "sample", source, [
        (f"Codeunit 101.{other}", "Codeunit 100.GenericPost"),
        (f"Codeunit 880.{procedure}", "Codeunit 880.PostDocument"),
    ])
    result = discover_nav_entrypoint_candidates(
        "sample", f"How does {domain} posting call the {procedure} action?",
        str(tmp_path)
    )
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == f"Codeunit 880.{procedure}"
    assert result["candidates"][0]["runtime_executed"] is False if (
        "runtime_executed" in result["candidates"][0]
    ) else result["candidates"][0]["confidence_basis"]["runtime_executed"] is False


def test_natural_language_source_search_lists_multiple_source_backed_objects(tmp_path):
    company = "sample"
    root = tmp_path / "input" / company
    root.mkdir(parents=True)
    source = """OBJECT Codeunit 880 Process Quantity
{
  CODE
  {
    PROCEDURE ReceiveQuantity()
    BEGIN
      IF Quantity > 0 THEN
        MESSAGE('yes');
    END;
  }
}
"""
    (root / "Codeunit880.txt").write_text(source, encoding="utf-8")
    _indexes(tmp_path, company, [
        ("procedure", "ReceiveQuantity", "Codeunit", 880,
         "Process Quantity", "ReceiveQuantity", "Codeunit880.txt", 5),
    ])
    result = search_nav_object_source_previews(
        company, "receive quantity", tmp_path, limit=5
    )
    assert result["status"] == "found"
    assert result["matches"][0]["object"] == "Codeunit 880"
    assert "IF Quantity > 0" in result["matches"][0]["preview"]
    assert result["matches"][0]["source_sha256"]


def test_condition_source_does_not_depend_on_top_n_symbol_search(tmp_path):
    company = "sample"
    root = tmp_path / "input" / company
    root.mkdir(parents=True)
    (root / "Codeunit880.txt").write_text(
        """OBJECT Codeunit 880 Conditional Handler
{
  CODE
  {
    PROCEDURE ValidateQuantity()
    BEGIN
      IF Quantity > 0 THEN
        MESSAGE('yes');
    END;
  }
}
""",
        encoding="utf-8",
    )
    with sqlite3.connect(":memory:") as symbols:
        evidence = _condition_evidence(
            symbols, tmp_path, company, "Codeunit 880.ValidateQuantity"
        )
    assert evidence["source_resolution"] == "original_source"
    assert evidence["source_sha256"]
    assert evidence["control_flow"]["nodes"]
    assert evidence["runtime_evaluated"] is False


def test_partial_natural_language_object_discovery_not_exact_phrase_bound(tmp_path):
    _indexes(tmp_path, "sample", [
        ("object", "Purchase Pipeline", "Codeunit", 880,
         "Purchase Pipeline", "", "Codeunit880.txt", 1),
        ("object", "Finance General", "Codeunit", 101,
         "Finance General", "", "Codeunit101.txt", 1),
    ])
    result = discover(
        "sample", "Why does purchase pipeline posting validate remaining quantity?",
        data_dir=str(tmp_path)
    )
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == "Codeunit 880"


def test_static_dispatch_resolves_named_and_numeric_targets_without_guessing():
    from nav_ai.recursive_dispatch import explicit_run_targets

    with sqlite3.connect(":memory:") as graph:
        graph.execute(
            "CREATE TABLE objects(node TEXT,type TEXT,id INTEGER,name TEXT)"
        )
        graph.executemany("INSERT INTO objects VALUES (?,?,?,?)", [
            ("Codeunit 880", "Codeunit", 880, "Purchase Handler"),
            ("Codeunit 881", "Codeunit", 881, "Transfer Handler"),
            ("Codeunit 882", "Codeunit", 882, "Duplicate"),
            ("Codeunit 883", "Codeunit", 883, "Duplicate"),
        ])
        body = (
            'CODEUNIT.RUN(CODEUNIT::"Purchase Handler", Record);\\n'
            'CODEUNIT.RUN(881, Record);\\n'
            'CODEUNIT.RUN(CODEUNIT::"Duplicate", Record);\\n'
            'CODEUNIT.RUN(TargetCodeunit, Record);\\n'
        )
        resolved = explicit_run_targets(body, graph)
    assert [(item["target"], item["kind"]) for item in resolved] == [
        ("Codeunit 880", "named_codeunit_run"),
        ("Codeunit 881", "literal_codeunit_run"),
    ]
    assert all(item["span_start"] >= 0 for item in resolved)


def test_discovery_context_prefers_source_domain_over_generic_matching_edges(tmp_path):
    objects = [
        ("procedure", "PostLine", "Codeunit", 300, "TransferOrder-Post Receipt",
         "", "Codeunit300.txt", 4),
        ("object", "Purch.-Post", "Codeunit", 301, "Purch.-Post",
         "", "Codeunit301.txt", 1),
        ("procedure", "PostLine", "Codeunit", 302, "Undo Purchase Receipt Line",
         "", "Codeunit302.txt", 4),
    ]
    _indexes(tmp_path, "sample", objects, [
        ("Codeunit 300.PostLine", "Codeunit 800.PostReceipt"),
        ("Codeunit 302.PostLine", "Codeunit 800.PostReceipt"),
    ])
    result = discover_nav_entrypoint_candidates(
        "sample",
        "How does purchase order posting validate quantity before receipt?",
        str(tmp_path),
    )
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == "Codeunit 301"
    assert result["candidates"][0]["contextual_match_score"] > (
        result["candidates"][-1]["contextual_match_score"]
    )


def test_discovery_limits_duplicate_procedures_from_one_object(tmp_path):
    objects = [
        ("procedure", "PostOne" + str(index), "Codeunit", 501,
         "Purchase Posting", "", "Codeunit501.txt", index + 1)
        for index in range(9)
    ]
    objects.append(
        ("object", "Purchase Receipt", "Codeunit", 502,
         "Purchase Receipt", "", "Codeunit502.txt", 1)
    )
    _indexes(tmp_path, "sample", objects)
    result = discover_nav_entrypoint_candidates(
        "sample", "purchase posting receipt", str(tmp_path)
    )
    candidates = result["candidates"]
    assert "Codeunit 502" in {item["identity"] for item in candidates}
    assert sum(item["object_identity"] == "Codeunit 501" for item in candidates) <= 3


def test_recursive_coverage_refuses_completion_on_depth_or_dispatch_gaps():
    from nav_ai.mcp_recursive import _bounded_trace
    result = _bounded_trace(
        {
            "start": "Codeunit 880.Run",
            "truncated": False,
            "traversal_checkpoint": {
                "partial_reason": "depth_budget",
                "visited_count": 3,
                "completed_depth": 1,
                "frontier": ["Codeunit 881.Run"],
            },
            "dispatch_unresolved": [{"reason": "dynamic target"}],
            "call_edges": [],
        },
        include_source=False,
        max_chars=3000,
    )
    assert result["coverage_complete"] is False
    assert result["recovery_required"] is True
    assert set(result["incomplete_reasons"]) == {"depth_budget", "unresolved_dispatch"}
    assert result["semantic_answer_verified"] is False


def test_compound_nav_identifiers_are_tokenized_without_business_object_mapping():
    from nav_ai.object_resolver import normalize

    assert normalize("PostItemJnlLine") == "post item journal line"
    assert normalize("TransferOrder-PostReceipt") == "transfer order post receipt"
    assert normalize("ProdOrder") == "production order"


def test_symbol_search_recovers_ranked_partial_evidence_without_inventing_source():
    from nav_ai.agent import _adaptive_symbol_search

    with sqlite3.connect(":memory:") as db:
        db.row_factory = sqlite3.Row
        db.execute(
            "CREATE TABLE symbols(kind TEXT,name TEXT,num INTEGER,"
            "object_type TEXT,object_id INTEGER,object_name TEXT,"
            "detail TEXT,source_file TEXT,line INTEGER,line_end INTEGER)"
        )
        db.executemany("INSERT INTO symbols VALUES (?,?,?,?,?,?,?,?,?,?)", [
            ("object", "Purch.-Post", 880, "Codeunit", 880,
             "Purch.-Post", "", "Codeunit880.txt", 1, 40),
            ("object", "General Posting", 881, "Codeunit", 881,
             "General Posting", "", "Codeunit881.txt", 1, 30),
        ])
        rows, recovered = _adaptive_symbol_search(
            db, ["purchase", "posting", "quantity", "validation"], limit=10
        )
    assert recovered is True
    assert rows
    assert rows[0]["object_id"] == 880
    assert all(row["source_file"] for row in rows)


def test_indonesian_operational_verbs_normalize_without_process_specific_mapping():
    from nav_ai.object_resolver import normalize

    assert normalize("status dokumen diperiksa sebelum diposting") == (
        "status dokumen check sebelum posting"
    )
    assert normalize("kuantitas divalidasi") == "kuantitas validation"


@pytest.mark.parametrize(
    ("domain", "workflow", "decoy"),
    [
        ("Inventory", "Material Reclass. Journal", "Material Tracking Code"),
        ("Finance", "Bank Reconciliation Journal", "Bank Account Code"),
        ("Manufacturing", "Production Output Journal", "Production Output Code"),
    ],
)
def test_multi_term_business_process_outranks_generic_object_name(
    tmp_path, domain, workflow, decoy
):
    _indexes(tmp_path, "sample", [
        ("object", workflow, "Page", 880, workflow, "", "page/Page880.txt", 1),
        ("object", decoy, "Page", 881, decoy, "", "page/Page881.txt", 1),
        ("procedure", "GetJournalCode", "Page", 882, domain + " Tracking",
         "", "page/Page882.txt", 8),
    ])
    query = "When the " + workflow.replace("Reclass.", "Reclassification") + (
        " is posted, how is the entry source selected?"
    )
    result = discover_nav_entrypoint_candidates("sample", query, str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == "Page 880"
    assert result["candidates"][0]["contextual_match_score"] > (
        result["candidates"][1]["contextual_match_score"]
    )


def test_bounded_structural_recursive_tracing_preserves_frontier_and_recovery(
    tmp_path, monkeypatch
):
    from nav_ai import recursive_dispatch as dispatch

    with sqlite3.connect(":memory:") as graph:
        graph.execute("CREATE TABLE objects(node TEXT,type TEXT,id INTEGER,name TEXT)")
        graph.execute("CREATE TABLE procedures(node TEXT,object_node TEXT)")
        graph.executemany("INSERT INTO procedures VALUES (?,?)", [
            ("Codeunit 880.Start", "Codeunit 880"),
            ("Codeunit 880.Next", "Codeunit 880"),
            ("Codeunit 881.Final", "Codeunit 881"),
        ])
        graph.executemany("INSERT INTO objects VALUES (?,?,?,?)", [
            ("Codeunit 880", "Codeunit", 880, "Entry"),
            ("Codeunit 881", "Codeunit", 881, "Next"),
        ])
        class StaticSourceProvider:
            def __init__(self, graph, company, data_dir):
                self.procedures = {
                    "Codeunit 880.Start", "Codeunit 880.Next", "Codeunit 881.Final"
                }
                self.objects = {"Codeunit 880", "Codeunit 881"}
                self.evidence = []
                self.unresolved = []
            def neighbors(self, node):
                return {
                    "Codeunit 880.Start": ["Codeunit 880.Next"],
                    "Codeunit 880.Next": ["Codeunit 881.Final"],
                    "Codeunit 881.Final": [],
                }[node]
        monkeypatch.setattr(dispatch, "LazyDispatchIndex", StaticSourceProvider)
        initial = dispatch.trace_recursive_structural(
            graph, "Codeunit 880.Start", "sample", tmp_path,
            max_depth=1, max_nodes=10, checkpoint_identity="new-mode",
        )
        ck = initial["traversal_checkpoint"]
        assert ck["visited_count"] == 2
        assert ck["partial_reason"] == "depth_budget"
        assert ck["frontier"] == ["Codeunit 880.Next"]
        expanded = dispatch.trace_recursive_structural(
            graph, "Codeunit 880.Start", "sample", tmp_path,
            max_depth=3, max_nodes=10, checkpoint=ck,
            checkpoint_identity="new-mode",
        )
        assert expanded["traversal_checkpoint"]["visited_count"] == 3
        assert expanded["traversal_checkpoint"]["partial_reason"] is None
        assert {(edge["src"], edge["dst"]) for edge in expanded["call_edges"]} == {
            ("Codeunit 880.Start", "Codeunit 880.Next"),
            ("Codeunit 880.Next", "Codeunit 881.Final"),
        }
        assert len(expanded["traversal_checkpoint"]["structural_call_edges"]) == 2
        assert all(not edge["runtime_executed"] for edge in expanded["call_edges"])


@pytest.mark.parametrize(
    ("workflow", "distractor", "later_action"),
    [
        ("Material Reclass. Journal", "Asset Reclass. Journal Transfer", "transfer"),
        ("Bank Reconciliation Worksheet", "Reconciliation Worksheet Payment", "payment"),
        ("Production Output Journal", "Output Journal Consumption", "consumption"),
    ],
)
def test_discovery_does_not_create_false_phrases_across_query_clauses(
    tmp_path, workflow, distractor, later_action
):
    _indexes(tmp_path, "sample", [
        ("object", workflow, "Page", 880, workflow, "", "page/Page880.txt", 1),
        ("object", distractor, "Codeunit", 881, distractor, "", "codeunit/Codeunit881.txt", 1),
    ])
    query = (
        "When " + workflow.replace("Reclass.", "Reclassification") +
        " is posted, how does it handle " + later_action + " and validation?"
    )
    result = discover_nav_entrypoint_candidates("sample", query, str(tmp_path))
    assert result["status"] == "found"
    assert result["candidates"][0]["identity"] == "Page 880"
