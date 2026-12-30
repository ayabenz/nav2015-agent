"""Full original NAV body index tests across unrelated business functions.

Gold is defined by synthetic source *before* query, never from retrieved
candidates; these are development contract tests, not untouched holdout.
"""
from __future__ import annotations

import hashlib
import sqlite3
import zipfile

import pytest

from nav_ai.source_body_index import build_source_body_index
from nav_ai.source_body_retrieval import retrieve_nav_source_body_evidence


def _create_source(tmp_path, company="example"):
    root = tmp_path / "input" / company
    root.mkdir(parents=True)
    blocks = [
        ("Codeunit", 62001, "Contract Billing", "EvaluateCharge",
         'IF InvoiceLine."Outstanding Charge" <> 0 THEN',
         'InvoiceLine.VALIDATE("Charge Amount",InvoiceLine."Outstanding Charge");'),
        ("Codeunit", 62002, "Inventory Transfer", "HandleReservation",
         'IF Reservation."Transfer Quantity" > 0 THEN',
         'Reservation."Allocated Quantity" := Reservation."Transfer Quantity";'),
        ("Codeunit", 62003, "Resource Cost", "ApplyAdjustment",
         'IF ResourceLine."Cost Adjustment" <> 0 THEN',
         'ResourceLine.MODIFY;'),
    ]
    source = []
    for typ, oid, objname, proc, condition, effect in blocks:
        source.extend([
            f"OBJECT {typ} {oid} {objname}",
            "{", "  OBJECT-PROPERTIES", "  {", "  }",
            "  PROPERTIES", "  {", "  }", "  CODE", "  {",
            f"    PROCEDURE {proc}()", "    BEGIN", f"      {condition}",
            f"        {effect}", "    END;", "  }", "}",
        ])
    data = "\n".join(source) + "\n"
    archive = root / f"{company}.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", data)
    db_path = tmp_path / "search" / company / "source_body.db"
    return archive, db_path, blocks


@pytest.mark.parametrize("query,expected", [
    ("when is outstanding invoice charge validated", "Codeunit 62001.EvaluateCharge"),
    ("how does transfer reservation allocated quantity change",
     "Codeunit 62002.HandleReservation"),
    ("when is resource cost adjustment modified", "Codeunit 62003.ApplyAdjustment"),
])
def test_full_body_fts_recovers_independent_procedure_without_symbol_index(
        tmp_path, query, expected):
    archive, destination, blocks = _create_source(tmp_path)
    manifest = build_source_body_index(archive, destination)
    assert manifest["unit_count"] == len(blocks)
    assert manifest["source_sha256"] == hashlib.sha256(archive.read_bytes()).hexdigest()
    assert not (tmp_path / "search" / "example" / "search.db").exists()
    result = retrieve_nav_source_body_evidence(
        "example", query, str(tmp_path), max_objects=1, limit=10)
    assert result["status"] in {"found", "partial"}
    assert result["index_coverage"]["status"] == "source_body_fts_ready"
    assert result["index_coverage"]["index_source_sha256_verified"] is True
    identities = [r["identity"] for r in result["matches"]]
    assert expected in identities, identities
    row = next(r for r in result["matches"] if r["identity"] == expected)
    assert row["source_sha256"] and row["source_line_independently_attested"] is True
    assert row["body_evidence"]
    assert all(c["source_citation"].startswith("example.zip!/AllObjects.txt:")
               for c in row["body_evidence"])
    assert row["cfg_path_verified"] is False
    assert row["causal_answer_verified"] is False
    assert result["question_answer_verified"] is False


def test_fts_uses_body_statement_when_procedure_identity_is_opaque(tmp_path):
    archive, dest, blocks = _create_source(tmp_path)
    build_source_body_index(archive, dest)
    with sqlite3.connect(dest) as db:
        rows = db.execute("SELECT name_terms,body_terms FROM body_fts").fetchall()
        assert len(rows) == 3
        assert "allocat" in rows[1][1] or "allocate" in rows[1][1]
    out = retrieve_nav_source_body_evidence(
        "example", "validate outstanding charge", str(tmp_path), limit=10)
    assert out["matches"] and out["matches"][0]["body_evidence"]


def test_stale_index_rejects_changed_source_without_fallback(tmp_path):
    archive, dest, _ = _create_source(tmp_path)
    build_source_body_index(archive, dest)
    with zipfile.ZipFile(archive, "a") as zf:
        zf.writestr("tamper.txt", "ALTERED")
    result = retrieve_nav_source_body_evidence(
        "example", "outstanding charge", str(tmp_path))
    assert result["status"] == "stale_or_unverified_body_index"
    assert result["matches"] == []
    assert result["question_answer_verified"] is False


def test_language_hints_are_model_owned_and_not_object_mapping(tmp_path):
    archive, dest, _ = _create_source(tmp_path)
    build_source_body_index(archive, dest)
    result = retrieve_nav_source_body_evidence(
        "example", "bagaimana jumlah yang dialokasikan berubah?",
        str(tmp_path), search_terms=["transfer reservation allocated quantity"])
    assert result["index_coverage"]["status"] == "source_body_fts_ready"
    assert any(x["identity"] == "Codeunit 62002.HandleReservation"
               for x in result["matches"])
    with pytest.raises(ValueError):
        retrieve_nav_source_body_evidence(
            "example", "amount", str(tmp_path), search_terms=["x"] * 13)


def test_missing_fts_index_keeps_legacy_explicitly_degraded(tmp_path):
    assert retrieve_nav_source_body_evidence(
        "example", "change transfer quantity", str(tmp_path))["status"] == "index_missing"



def test_crlf_and_cp1252_original_source_have_identical_attested_identity(tmp_path):
    folder = tmp_path / "input" / "example"
    folder.mkdir(parents=True)
    text = (
        "OBJECT Codeunit 62088 Credit Procedure\n"
        "{\n"
        "  CODE\n  {\n"
        "    PROCEDURE ValidateSettlement()\n"
        "    BEGIN\n"
        "      IF Entry.\"Settlement Status\" <> '' THEN\n"
        "        ERROR('Crédit requires settlement');\n"
        "    END;\n"
        "  }\n}\n"
    )
    archive = folder / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("codeunit/Codeunit62088.txt",
                    text.replace("\n", "\r\n").encode("cp1252"))
    index = tmp_path / "search" / "example" / "source_body.db"
    out = build_source_body_index(archive, index)
    assert out["unit_count"] == 1
    result = retrieve_nav_source_body_evidence(
        "example", "when is settlement status validated", str(tmp_path), limit=10)
    assert result["index_coverage"]["status"] == "source_body_fts_ready"
    assert any(v["identity"] == "Codeunit 62088.ValidateSettlement"
               for v in result["matches"])
    assert not result["source_scan"]["failed_objects"]
    assert all(v["source_line_independently_attested"] is True
               for v in result["matches"])



def test_rare_source_terms_survive_large_common_term_posting_lists(tmp_path):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    snippets = []
    for i in range(180):
        token = (
            'IF Entry."Reconciliation Tolerance" <> 0 THEN'
            if i == 179 else 'IF Entry."Invoice Amount" <> 0 THEN'
        )
        operation = (
            'Entry.VALIDATE("Reconciliation Tolerance",0);'
            if i == 179 else 'Entry.MODIFY;'
        )
        snippets.append(
            f"OBJECT Codeunit {64000+i} Ledger Handler\n"
            "{\n  CODE\n  {\n"
            "    PROCEDURE OpaqueCheck()\n    BEGIN\n"
            f"      {token}\n        {operation}\n"
            "    END;\n  }\n}\n"
        )
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", "".join(snippets))
    output = tmp_path / "search" / "example" / "source_body.db"
    built = build_source_body_index(archive, output)
    assert built["unit_count"] == 180
    result = retrieve_nav_source_body_evidence(
        "example", "invoice reconciliation tolerance", str(tmp_path), limit=10)
    assert result["index_coverage"]["term_posting_selection"] == (
        "independent_bounded_lists_with_source_idf")
    assert result["matches"]
    assert result["matches"][0]["identity"] == "Codeunit 64179.OpaqueCheck"
    assert result["matches"][0]["causal_answer_verified"] is False
    assert result["source_scan"]["complete_corpus_coverage"] is False



def test_query_budget_uses_source_rarity_not_lexical_word_length(tmp_path):
    """Long irrelevant query tokens cannot displace short source evidence."""
    archive, output, _ = _create_source(tmp_path)
    build_source_body_index(archive, output)
    unrelated = " ".join(
        f"unknownxx{i:02d}" for i in range(19))
    query = f"{unrelated} validate charge"
    result = retrieve_nav_source_body_evidence(
        "example", query, str(tmp_path), limit=10)
    assert result["index_coverage"]["status"] == "source_body_fts_ready"
    assert result["index_coverage"]["term_selection"] == (
        "corpus_rarity_with_balanced_original_and_expansion")
    assert any(row["identity"] == "Codeunit 62001.EvaluateCharge"
               for row in result["matches"])


def test_query_budget_preserves_model_source_language_expansion(tmp_path):
    archive, output, _ = _create_source(tmp_path)
    build_source_body_index(archive, output)
    question = " ".join(f"unknownxx{i:02d}" for i in range(20))
    result = retrieve_nav_source_body_evidence(
        "example", question, str(tmp_path), limit=10,
        search_terms=["transfer reservation allocated quantity"])
    assert result["index_coverage"]["status"] == "source_body_fts_ready"
    assert any(row["identity"] == "Codeunit 62002.HandleReservation"
               for row in result["matches"])
    assert result["question_answer_verified"] is False



def test_ftsv2_proximity_prefers_local_condition_effect_over_scattered_terms(
        tmp_path):
    """C/AL words separated by unrelated statements are weaker evidence."""
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    unrelated = "".join(
        f'      Temp."Unrelated Sequence {i:02d}" := {i};\n'
        for i in range(35))
    def unit(oid, source):
        return (
            f"OBJECT Codeunit {oid} Opaque Logic\n"
            "{\n  CODE\n  {\n"
            "    PROCEDURE ProcessData()\n    BEGIN\n"
            f"{source}"
            "    END;\n  }\n}\n")
    far = unit(62011, (
        '      IF Ledger."Reconciliation Token" <> 0 THEN\n'
        + unrelated +
        '        Ledger.VALIDATE("Conditional Signal",TRUE);\n'))
    near = unit(62012, (
        '      IF Ledger."Reconciliation Token" <> 0 THEN\n'
        '        Ledger.VALIDATE("Conditional Signal",TRUE);\n'))
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", far + near)
    dest = tmp_path / "search" / "example" / "source_body.db"
    build_source_body_index(archive, dest)
    with sqlite3.connect(dest) as db:
        matched = db.execute(
            "SELECT u.object_id FROM body_fts JOIN units u "
            "ON u.id=body_fts.rowid WHERE body_fts MATCH "
            "'body_terms:NEAR(\"reconcili\" \"signal\", 24)'"
        ).fetchall()
    assert [row[0] for row in matched] == [62012]
    result = retrieve_nav_source_body_evidence(
        "example", "reconciliation conditional signal",
        str(tmp_path), limit=10)
    assert result["index_coverage"]["source_proximity_pairs"] > 0
    assert result["index_coverage"]["source_proximity_is_causal_proof"] is False
    assert result["matches"][0]["identity"] == "Codeunit 62012.ProcessData"
    assert result["matches"][0]["causal_answer_verified"] is False

def test_attested_source_body_exposes_only_direct_syntactic_guards(tmp_path):
    archive, destination, blocks = _create_source(tmp_path)
    build_source_body_index(archive, destination)
    result = retrieve_nav_source_body_evidence(
        "example", "outstanding invoice charge validated",
        str(tmp_path), limit=10)
    match = next(r for r in result["matches"]
                 if r["identity"] == "Codeunit 62001.EvaluateCharge")
    edges = match["direct_guarded_effects"]
    assert edges
    edge = next(e for e in edges if "Outstanding Charge" in e["condition"])
    assert "VALIDATE" in edge["effect"]
    assert edge["effect_line"] > edge["condition_line"]
    assert edge["condition_citation"].startswith("example.zip!/AllObjects.txt:")
    assert edge["source_sha256"] == match["source_sha256"]
    assert edge["source_guard_verified"] is True
    assert edge["enclosing_path_verified"] is False
    assert edge["runtime_branch_verified"] is False
    assert match["direct_guarded_effects_are_runtime_proof"] is False
    assert match["causal_answer_verified"] is False

def test_v3_source_window_index_distinguishes_distant_statement_terms(tmp_path):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    unrelated = "".join(
        f'      Rec."Unrelated Field {i}" := {i};\n'
        for i in range(25))
    def unit(oid, body):
        return (f"OBJECT Codeunit {oid} Generic Source\n"
                "{\n  CODE\n  {\n"
                "    PROCEDURE ProcessData()\n    BEGIN\n"
                + body + "    END;\n  }\n}\n")
    far = unit(62021, (
        '      IF Ledger."Reconciliation Token" <> 0 THEN\n'
        + unrelated
        + '        Ledger.VALIDATE("Conditional Signal",TRUE);\n'))
    near = unit(62022, (
        '      IF Ledger."Reconciliation Token" <> 0 THEN\n'
        '        Ledger.VALIDATE("Conditional Signal",TRUE);\n'))
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", far + near)
    dest = tmp_path / "search" / "example" / "source_body.db"
    manifest = build_source_body_index(archive, dest)
    assert manifest["source_window_count"] > 0
    assert manifest["schema"] == "nav-source-body-fts-v4"
    with sqlite3.connect(dest) as db:
        rows = db.execute(
            "SELECT DISTINCT u.object_id FROM source_window_fts "
            "JOIN source_windows w ON source_window_fts.rowid=w.id "
            "JOIN units u ON u.id=w.unit_id "
            "WHERE source_window_fts MATCH "
            "'context_terms:\"reconcili\" AND context_terms:\"signal\"'"
        ).fetchall()
    assert [row[0] for row in rows] == [62022]
    result = retrieve_nav_source_body_evidence(
        "example", "reconciliation conditional signal",
        str(tmp_path), limit=10)
    assert result["index_coverage"]["source_window_count"] > 0
    assert result["index_coverage"]["source_window_pair_hits"] > 0
    assert result["index_coverage"]["source_window_is_causal_proof"] is False
    assert isinstance(result["index_coverage"]["source_window_posting_budget_reached"], bool)
    assert result["question_answer_verified"] is False

def test_bounded_window_postings_disclose_partial_coverage(tmp_path):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    entries = []
    for oid in range(63001, 63047):
        entries.append(
            f"OBJECT Codeunit {oid} Opaque Source\n"
            "{\n  CODE\n  {\n"
            "    PROCEDURE ProcessData()\n    BEGIN\n"
            '      IF Ledger."Reconciliation Token" <> 0 THEN\n'
            '        Ledger.VALIDATE("Conditional Signal",TRUE);\n'
            "    END;\n  }\n}\n")
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", "".join(entries))
    destination = tmp_path / "search" / "example" / "source_body.db"
    build_source_body_index(archive, destination)
    result = retrieve_nav_source_body_evidence(
        "example", "reconciliation conditional signal", str(tmp_path), limit=10)
    assert result["index_coverage"]["source_window_posting_budget_reached"] is True
    assert result["status"] == "partial"
    assert result["question_answer_verified"] is False


def test_identity_source_roots_distinguish_same_body_across_objects(tmp_path):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    body = ('      IF Doc."Inventory Reference" <> \'\' THEN\n'
            '        Doc.VALIDATE("Transfer Quantity",5);\n')
    def unit(oid, title):
        return (f"OBJECT Codeunit {oid} {title}\n"
                "{\n  CODE\n  {\n"
                "    PROCEDURE Reconcile()\n    BEGIN\n"
                + body + "    END;\n  }\n}\n")
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt",
                    unit(65001, "Opaque Logic") +
                    unit(65002, "Inventory Transfer"))
    output = tmp_path / "search" / "example" / "source_body.db"
    build_source_body_index(archive, output)
    result = retrieve_nav_source_body_evidence(
        "example", "inventory transfer reconciliation", str(tmp_path), limit=10)
    assert result["index_coverage"]["identity_relevance_signal"] == (
        "source_indexed_object_procedure_signature_roots")
    assert result["matches"][0]["identity"] == "Codeunit 65002.Reconcile"
    assert all(row["causal_answer_verified"] is False for row in result["matches"])


def test_name_index_postings_not_evicted_by_generic_body_prefix(tmp_path):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    def unit(oid, title):
        return (f"OBJECT Codeunit {oid} {title}\n"
                "{\n  CODE\n  {\n"
                "    PROCEDURE RunProcess()\n    BEGIN\n"
                "      IF Ledger.\"Tracking Reference\" <> '' THEN\n"
                "        Ledger.VALIDATE(\"Quantity\",1);\n"
                "    END;\n  }\n}\n")
    # Every source body repeats the same keywords. The unique object name
    # is a source attested retrieval signal, not a business expected answer.
    objects = "".join(unit(62000 + i, "Generic Processing") for i in range(80))
    objects += unit(62999, "Unique Tracking Reference")
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", objects)
    destination = tmp_path / "search" / "example" / "source_body.db"
    build_source_body_index(archive, destination)
    result = retrieve_nav_source_body_evidence(
        "example", "unique tracking reference quantity",
        str(tmp_path), limit=10)
    assert result["index_coverage"]["identity_posting_hits"] > 0
    assert result["index_coverage"]["identity_combined_posting_hits"] > 0
    assert result["index_coverage"]["identity_candidate_selection"] == (
        "independent_name_fts_postings_before_source_attestation")
    assert any(row["identity"] == "Codeunit 62999.RunProcess"
               for row in result["matches"])
    selected = next(row for row in result["matches"]
                    if row["identity"] == "Codeunit 62999.RunProcess")
    assert "unique" in selected["observed_identity_terms"]
    assert selected["identity_evidence_scope"] == (
        "sha_attested_original_object_procedure_signature")
    assert all(not row["causal_answer_verified"] for row in result["matches"])


def test_candidate_attestation_budget_reserves_independent_source_channels():
    from nav_ai.source_body_index import select_diverse_source_candidates
    def entry(index, *, identity=False, local=False):
        return {
            "posting": ("Codeunit", index, "Procedure", "procedure",
                        "AllObjects.txt", 1, index, "hash", 0.0),
            "matched": {"common", "signal"},
            "name_matched": {"rare"} if identity else set(),
            "local_window_pairs": {("rare", "signal")} if local else set(),
        }
    # The first 200 are high-frequency body matches that would previously
    # fill the entire 120-unit attestation pool.
    body = [entry(i) for i in range(200)]
    identity = [entry(1000 + i, identity=True) for i in range(8)]
    local = [entry(2000 + i, local=True) for i in range(8)]
    records = select_diverse_source_candidates(
        body + identity + local,
        {"common": 100, "signal": 30, "rare": 2}, 220, limit=120)
    ids = {row["posting"][1] for row in records}
    assert len(records) == len(ids) == 120
    assert {row["posting"][1] for row in identity}.issubset(ids)
    assert {row["posting"][1] for row in local}.issubset(ids)


def test_candidate_attestation_budget_rejects_invalid_configuration():
    from nav_ai.source_body_index import select_diverse_source_candidates
    import pytest
    with pytest.raises(ValueError):
        select_diverse_source_candidates([], {}, 10, limit=0)


def test_candidate_pagination_expands_original_source_beyond_initial_audit(tmp_path):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    def unit(oid):
        return (f"OBJECT Codeunit {oid} Generic Executor\n"
                "{\n  CODE\n  {\n"
                "    PROCEDURE Apply()\n    BEGIN\n"
                '      IF Ledger."Common Tracking" <> 0 THEN\n'
                '        Ledger.VALIDATE("Quantity",1);\n'
                "    END;\n  }\n}\n")
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", "".join(unit(62000+i) for i in range(145)))
    destination = tmp_path / "search" / "example" / "source_body.db"
    build_source_body_index(archive, destination)
    first = retrieve_nav_source_body_evidence(
        "example", "common tracking quantity", str(tmp_path), limit=10)
    cursor = first["source_scan"]["next_candidate_offset"]
    assert cursor == 120
    assert first["source_scan"]["retrieval_candidate_limit_reached"] is True
    second = retrieve_nav_source_body_evidence(
        "example", "common tracking quantity", str(tmp_path),
        limit=10, candidate_offset=cursor)
    assert second["source_scan"]["candidate_offset"] == 120
    assert second["source_scan"]["next_candidate_offset"] is None
    assert second["matches"]
    first_ids = {item["identity"] for item in first["matches"]}
    assert not first_ids.intersection(item["identity"] for item in second["matches"])
    assert all(item["source_line_independently_attested"] for item in second["matches"])
    assert all(not item["causal_answer_verified"] for item in second["matches"])


def test_candidate_pagination_rejects_unbounded_or_noninteger_offset(tmp_path):
    import pytest
    archive, destination, _ = _create_source(tmp_path)
    build_source_body_index(archive, destination)
    for invalid in (-1, 4097, 1.5, True):
        with pytest.raises(ValueError):
            retrieve_nav_source_body_evidence(
                "example", "outstanding invoice charge validated",
                str(tmp_path), candidate_offset=invalid)


def test_corpus_attested_three_letter_source_terms_are_not_discarded(tmp_path):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    source = (
        "OBJECT Codeunit 62031 Generic Abbreviation\n"
        "{\n  CODE\n  {\n"
        "    PROCEDURE CheckValue()\n    BEGIN\n"
        '      IF Rec.ABC <> 0 THEN\n'
        '        Rec.VALIDATE("Quantity",2);\n'
        "    END;\n  }\n}\n"
    )
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", source)
    destination = tmp_path / "search" / "example" / "source_body.db"
    build_source_body_index(archive, destination)
    result = retrieve_nav_source_body_evidence(
        "example", "abc quantity check", str(tmp_path), limit=5)
    assert result["matches"]
    assert "abc" in result["matches"][0]["observed_body_terms"]
    assert "abc" not in result["index_coverage"]["query_terms_not_in_index"]
    assert result["matches"][0]["source_line_independently_attested"] is True
    assert result["question_answer_verified"] is False


def test_model_concept_groups_preserve_joint_source_retrieval(tmp_path):
    archive, output, _ = _create_source(tmp_path)
    build_source_body_index(archive, output)
    result = retrieve_nav_source_body_evidence(
        "example", "bagaimana ketentuan tersebut", str(tmp_path), limit=10,
        search_terms=["outstanding invoice charge", "transfer reservation quantity"])
    coverage = result["index_coverage"]
    assert coverage["concept_group_count"] == 2
    assert coverage["concept_group_posting_hits"] >= 2
    assert coverage["concept_group_posting_budget_reached"] is False
    assert coverage["cross_language_semantic_equivalence_verified"] is False
    assert all(row["source_line_independently_attested"] for row in result["matches"])
    assert not result["question_answer_verified"]


def test_identity_only_delegate_is_discoverable_without_invented_statement(tmp_path):
    archive, output, _ = _create_source(tmp_path)
    source = (
        "OBJECT Codeunit 62091 Opaque Executor\n"
        "{\n  CODE\n  {\n"
        "    PROCEDURE ReconcileSettlement()\n    BEGIN\n"
        "      ExecuteWork;\n"
        "    END;\n  }\n}\n"
    )
    with zipfile.ZipFile(archive, "a") as zf:
        zf.writestr("codeunit/Codeunit62091.txt", source)
    build_source_body_index(archive, output)
    result = retrieve_nav_source_body_evidence(
        "example", "rekonsiliasi", str(tmp_path),
        search_terms=["reconcile settlement"])
    match = next(row for row in result["matches"]
                 if row["identity"] == "Codeunit 62091.ReconcileSettlement")
    assert match["match_scope"] == "identity_only"
    assert match["body_evidence"] == []
    assert match["statement_overlap_verified"] is False
    assert match["source_line_independently_attested"] is True
    assert match["causal_answer_verified"] is False
    assert not result["question_answer_verified"]


@pytest.mark.parametrize("operator,kind", [
    ("+=", "effect"), ("-=", "effect"),
    ("*=", "effect"), ("/=", "effect"),
])
def test_compound_assignment_is_indexed_as_original_source_effect(tmp_path, operator, kind):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    source = (
        "OBJECT Codeunit 62931 Source Math\n"
        "{\n  CODE\n  {\n"
        "    PROCEDURE ApplyMovement()\n"
        "    BEGIN\n"
        f'      Rec."Accumulated Balance" {operator} Rec."Movement Delta";\n'
        "    END;\n  }\n}\n"
    )
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("codeunit/Codeunit62931.txt", source)
    index = tmp_path / "search" / "example" / "source_body.db"
    metadata = build_source_body_index(archive, index)
    assert metadata["source_window_count"] > 0
    result = retrieve_nav_source_body_evidence(
        "example", "accumulated balance movement delta", str(tmp_path))
    match = next(r for r in result["matches"]
                 if r["identity"] == "Codeunit 62931.ApplyMovement")
    assert match["match_scope"] == "statement"
    assert any(operator in h["statement"] and h["kind"] == kind
               for h in match["body_evidence"])
    assert match["source_line_independently_attested"] is True
    assert match["causal_answer_verified"] is False
    assert result["question_answer_verified"] is False

def test_source_index_handoff_arguments_resolve_to_exact_original_source(tmp_path):
    from nav_ai.source_audit import read_nav_procedure_cal_source, read_nav_object_cal_source

    archive, index, _ = _create_source(tmp_path)
    build_source_body_index(archive, index)
    questions = [
        "when is outstanding invoice charge validated",
        "when is transfer reservation allocated",
        "when is resource cost adjustment modified",
    ]
    for question in questions:
        out = retrieve_nav_source_body_evidence("example", question, str(tmp_path), limit=10)
        assert out["matches"]
        for hit in out["matches"]:
            args = hit["next_tool_arguments"]
            assert args["inspect_nav_object_structure"] == {
                "company": "example", "target": hit["object_identity"]}
            assert args["read_nav_procedure_cal_source"] == {
                "company": "example", "target": hit["identity"]}
            assert args["analyze_nav_procedure_conditions"]["target"] == hit["identity"]
            assert args["find_nav_direct_callers"]["target"] == hit["identity"]
            assert args["find_nav_direct_callees"]["target"] == hit["identity"]
            raw = read_nav_procedure_cal_source(
                data_dir=tmp_path, **args["read_nav_procedure_cal_source"])
            assert raw["source_sha256"] == hit["source_sha256"]
            excerpt = read_nav_object_cal_source(
                data_dir=tmp_path, **args["read_nav_object_cal_source"])
            assert excerpt["source_sha256"] == hit["source_sha256"]
            assert excerpt["line_start"] == raw["line_start"]
            assert excerpt["line_end"] == raw["line_end"]
            assert hit["causal_answer_verified"] is False



def test_retrieval_handoff_exposes_unverified_causal_gaps_across_domains(tmp_path):
    archive, dest, examples = _create_source(tmp_path)
    build_source_body_index(archive, dest)
    for _typ, _oid, object_name, procedure, _condition, _effect in examples:
        query = f"{object_name} {procedure}"
        out = retrieve_nav_source_body_evidence("example", query, str(tmp_path), limit=10)
        assert out["matches"]
        matched = next(row for row in out["matches"]
                       if row["procedure_name"] == procedure)
        assert matched["source_line_independently_attested"] is True
        assert matched["context_coherence"]["causal_claim_verified"] is False
        assert matched["claim_status"] == "Unknown"
        assert "interprocedural_effects_not_verified" in matched["evidence_gaps"]
        assert "data_origin_not_verified" in matched["evidence_gaps"]
        assert not matched["causal_answer_verified"]
        assert not out["question_answer_verified"]


def test_identity_only_match_must_request_executable_statement_proof(tmp_path):
    archive, dest, _ = _create_source(tmp_path)
    build_source_body_index(archive, dest)
    out = retrieve_nav_source_body_evidence(
        "example", "EvaluateCharge", str(tmp_path), limit=10)
    matches = [row for row in out["matches"] if row["procedure_name"] == "EvaluateCharge"]
    assert matches
    for row in matches:
        assert row["claim_status"] == "Unknown"
        if row["match_scope"] == "identity_only":
            assert "executable_statement_not_established" in row["evidence_gaps"]
