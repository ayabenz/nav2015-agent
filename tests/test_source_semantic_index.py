"""Domain-neutral semantic retrieval contracts, not unseen-question acceptance."""
from __future__ import annotations

import sqlite3
import zipfile

import pytest

from nav_ai.source_body_index import build_source_body_index
from nav_ai.source_body_retrieval import retrieve_nav_source_body_evidence
from nav_ai.source_semantic_index import build_semantic_index, semantic_candidates

REVISION = "a" * 40


class DeterministicEncoder:
    """Fake encoder verifies index mechanics; not a multilingual quality test."""
    def encode(self, texts, **kwargs):
        vectors = []
        for text in texts:
            label = text.casefold()
            vectors.append([1.0, 0.0] if "invoice" in label or "tagihan" in label
                           else [0.0, 1.0])
        return vectors


def _index(tmp_path):
    root = tmp_path / "input" / "example"
    root.mkdir(parents=True)
    source = []
    for oid, title, proc, field in (
        (62001, "Invoice Ledger", "CheckInvoice", "Invoice Amount"),
        (62002, "Transfer Ledger", "CheckTransfer", "Transfer Quantity"),
    ):
        source.append(
            f"OBJECT Codeunit {oid} {title}\n"
            "{\n  CODE\n  {\n"
            f"    PROCEDURE {proc}()\n    BEGIN\n"
            f'      IF Rec."{field}" <> 0 THEN\n'
            f'        Rec.VALIDATE("{field}",1);\n'
            "    END;\n  }\n}\n"
        )
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("AllObjects.txt", "".join(source))
    body = tmp_path / "search" / "example" / "source_body.db"
    build_source_body_index(archive, body)
    return body


def test_semantic_channel_is_source_attested_and_not_a_causal_claim(tmp_path, monkeypatch):
    body = _index(tmp_path)
    model = DeterministicEncoder()
    semantic = body.with_name("source_semantic.db")
    built = build_semantic_index(body, semantic, encoder=model,
                                 model_revision=REVISION)
    assert built["indexed_units"] == 2
    from nav_ai import source_semantic_index
    monkeypatch.setattr(source_semantic_index, "_load_encoder", lambda revision: model)
    matches = semantic_candidates("example", "tagihan", str(tmp_path),
                                   source_sha256=built["source_sha256"])
    assert matches["status"] == "ready"
    assert matches["candidates"][0]["similarity"] == 1.0
    result = retrieve_nav_source_body_evidence(
        "example", "tagihan", str(tmp_path), limit=10)
    assert result["index_coverage"]["semantic_index_status"] == "ready"
    assert result["status"] == "semantic_candidates_only"
    target = next(x for x in result["matches"]
                  if x["identity"] == "Codeunit 62001.CheckInvoice")
    assert target["source_line_independently_attested"] is True
    assert target["match_scope"] == "semantic_candidate_only"
    assert target["body_evidence"] == []
    assert target["semantic_similarity_is_causal_proof"] is False
    assert target["causal_answer_verified"] is False


def test_semantic_sidecar_missing_or_source_changed_fails_closed(tmp_path, monkeypatch):
    body = _index(tmp_path)
    model = DeterministicEncoder()
    from nav_ai import source_semantic_index
    monkeypatch.setattr(source_semantic_index, "_load_encoder", lambda revision: model)
    missing = semantic_candidates("example", "tagihan", str(tmp_path),
                                   source_sha256="b" * 64)
    assert missing["status"] == "not_built"
    built = build_semantic_index(body, body.with_name("source_semantic.db"),
                                 encoder=model, model_revision=REVISION)
    mismatch = semantic_candidates("example", "tagihan", str(tmp_path),
                                    source_sha256="b" * 64)
    assert mismatch["status"] == "stale_or_unverified"
    with sqlite3.connect(body.with_name("source_semantic.db")) as db:
        db.execute("UPDATE metadata SET value='main' WHERE key='model_revision'")
    invalid = semantic_candidates("example", "tagihan", str(tmp_path),
                                   source_sha256=built["source_sha256"])
    assert invalid["status"] == "stale_or_unverified"


def test_unpinned_model_revision_rejected(tmp_path):
    body = _index(tmp_path)
    with pytest.raises(ValueError, match="pinned"):
        build_semantic_index(body, body.with_name("source_semantic.db"),
                             encoder=DeterministicEncoder(), model_revision="main")

def test_semantic_sidecar_rejects_rebuilt_lexical_index_even_same_archive(tmp_path, monkeypatch):
    body = _index(tmp_path)
    model = DeterministicEncoder()
    built = build_semantic_index(body, body.with_name("source_semantic.db"),
                                 encoder=model, model_revision=REVISION)
    from nav_ai import source_semantic_index
    monkeypatch.setattr(source_semantic_index, "_load_encoder", lambda revision: model)
    with sqlite3.connect(body) as db:
        db.execute("INSERT INTO metadata VALUES ('new_index_field', 'changed')")
    response = semantic_candidates("example", "tagihan", str(tmp_path),
                                    source_sha256=built["source_sha256"])
    assert response["status"] == "stale_or_unverified"
    assert response["candidates"] == []


def test_long_original_procedure_tail_is_a_semantic_candidate(tmp_path, monkeypatch):
    """Model-sized chunks expose late statements; truncated coverage is explicit."""
    from nav_ai import source_semantic_index
    body = _index(tmp_path)
    archive = tmp_path / "input" / "example" / "example.zip"
    filler = "".join(
        f'      Temp."Neutral Field {i:03d}" := {i};\n'
        for i in range(160))
    long_source = (
        "OBJECT Codeunit 62003 Generic Processor\n"
        "{\n  CODE\n  {\n"
        "    PROCEDURE Process()\n    BEGIN\n"
        + filler
        + '      IF Rec."SuffixSignal" <> 0 THEN\n'
        + '        Rec.VALIDATE("SuffixSignal",1);\n'
        + "    END;\n  }\n}\n"
    )
    with zipfile.ZipFile(archive, "a") as zf:
        zf.writestr("source/long.txt", long_source)
    build_source_body_index(archive, body)

    class TailEncoder:
        def encode(self, texts, **kwargs):
            return [[1.0, 0.0] if "suffixsignal" in "".join(
                    ch for ch in text.casefold() if ch.isalnum())
                    else [0.0, 1.0] for text in texts]

    model = TailEncoder()
    built = build_semantic_index(
        body, body.with_name("source_semantic.db"),
        encoder=model, model_revision=REVISION)
    assert built["indexed_vectors"] > built["indexed_units"]
    assert built["truncated_units"] >= 1
    monkeypatch.setattr(source_semantic_index, "_load_encoder", lambda revision: model)
    ranked = semantic_candidates("example", "suffixsignal", str(tmp_path),
                                  source_sha256=built["source_sha256"])
    assert ranked["status"] == "ready"
    assert ranked["complete_text_coverage"] is False
    with sqlite3.connect(body) as db:
        unit = db.execute("SELECT id FROM units WHERE object_id=62003").fetchone()[0]
    assert ranked["candidates"][0]["unit_id"] == unit
    result = retrieve_nav_source_body_evidence(
        "example", "suffixsignal", str(tmp_path), limit=10)
    assert result["index_coverage"]["semantic_index_status"] == "ready"
    assert any(row["source_line_independently_attested"]
               for row in result["matches"])


def test_independent_semantic_hypotheses_survive_lexical_top_one(tmp_path, monkeypatch):
    """Lexical top-k must not suppress SHA-attested multilingual-only leads."""
    body = _index(tmp_path)
    model = DeterministicEncoder()
    build_semantic_index(body, body.with_name("source_semantic.db"),
                         encoder=model, model_revision=REVISION)
    from nav_ai import source_semantic_index
    monkeypatch.setattr(source_semantic_index, "_load_encoder", lambda revision: model)
    result = retrieve_nav_source_body_evidence(
        "example", "transfer tagihan", str(tmp_path), limit=1)
    assert len(result["matches"]) == 1
    assert result["semantic_hypotheses"]
    invoice = next(
        row for row in result["semantic_hypotheses"]
        if row["identity"] == "Codeunit 62001.CheckInvoice")
    assert invoice["match_scope"] == "semantic_candidate_only"
    assert invoice["source_line_independently_attested"] is True
    assert invoice["body_evidence"] == []
    assert invoice["causal_answer_verified"] is False
    assert result["semantic_hypotheses_are_causal_proof"] is False
    assert result["index_coverage"]["semantic_hypotheses_returned"] >= 1
    assert result["question_answer_verified"] is False


def test_model_terms_split_compound_symbols_without_business_mappings():
    from nav_ai.source_semantic_index import _model_terms
    text = _model_terms(
        'IF Ledger."PostingDate" <> 0 THEN Rec.VALIDATE("AmountToHandle");')
    words = text.casefold()
    assert "posting date" in words
    assert "amount to handle" in words
    assert "not equal" in words
    assert "validate" in words
    assert "receipt" not in words  # No injected process/business aliases.
    assert "(" not in text and '"' not in text


def test_multilingual_semantic_model_index_schema_version_is_explicit():
    from nav_ai.source_semantic_index import SCHEMA
    assert SCHEMA == "nav-source-semantic-v3"
