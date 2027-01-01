"""P11 independent full-vs-incremental semantic rows on unseen NAV codeunits."""
from __future__ import annotations

import hashlib
import sqlite3
import zipfile
from pathlib import Path

import pytest

from nav_ai.source_body_index import build_source_body_index
from nav_ai.source_semantic_index import (
    build_semantic_index, build_incremental_semantic_index,
)

REVISION = "a" * 40


class IndependentDeterministicEncoder:
    """Deterministic dimensions, not a substitute for multilingual model quality."""
    def __init__(self):
        self.inputs = []

    def encode(self, texts, **kwargs):
        self.inputs.extend(texts)
        vectors = []
        for text in texts:
            sha = hashlib.sha256(text.encode("utf-8")).digest()
            values = [1.0 + sha[index % len(sha)] / 255.0
                      for index in range(384)]
            vectors.append(values)
        return vectors


def nav_object(object_id, name, value):
    return (
        f"OBJECT Codeunit {object_id} {name}\n"
        "{\n  CODE\n  {\n"
        "    PROCEDURE Process()\n    BEGIN\n"
        f"      IF Rec.\"Status\" <> 0 THEN Rec.VALIDATE(\"Quantity\",{value});\n"
        "    END;\n  }\n}\n"
    )


def prepare(root: Path, objects: list[str]):
    archive = root / "input/example/example.zip"
    archive.parent.mkdir(parents=True)
    with zipfile.ZipFile(archive, "w") as output:
        output.writestr("AllObjects.txt", "".join(objects))
    body = root / "search/example/source_body.db"
    build_source_body_index(archive, body)
    return body


def vectors(path):
    with sqlite3.connect(path) as conn:
        rows = conn.execute(
            "SELECT unit_id,chunk_index,embedding FROM vectors "
            "ORDER BY unit_id,chunk_index"
        ).fetchall()
        metadata = dict(conn.execute("SELECT key,value FROM metadata"))
    return rows, metadata


@pytest.mark.parametrize("scenario", ("changed", "added", "removed", "unchanged", "comment"))
def test_incremental_source_semantics_equal_independent_full_generation(tmp_path, scenario):
    first = [
        nav_object(60001, "Posting", 11),
        nav_object(60002, "Transfer", 13),
        nav_object(60003, "Adjust", 17),
    ]
    updated = {
        "changed": [first[0], nav_object(60002, "Transfer", 99), first[2]],
        "added": [first[0], first[1], first[2],
                  nav_object(60004, "Approval", 21)],
        "removed": [first[0], first[2]],
        "unchanged": first,
        "comment": [first[0],
                    first[1].replace('Rec.VALIDATE("Quantity",13);',
                                     'Rec.VALIDATE("Quantity",13); // source comment'),
                    first[2]],
    }[scenario]
    old_body = prepare(tmp_path / "prior", first)
    new_body = prepare(tmp_path / "current", updated)
    old_semantic = old_body.with_name("semantic.db")
    old_encoder = IndependentDeterministicEncoder()
    build_semantic_index(
        old_body, old_semantic, encoder=old_encoder, model_revision=REVISION
    )
    new_semantic = new_body.with_name("semantic-incremental.db")
    encoder = IndependentDeterministicEncoder()
    receipt = build_incremental_semantic_index(
        old_body, old_semantic, new_body, new_semantic,
        encoder=encoder, model_revision=REVISION,
    )
    full_semantic = new_body.with_name("semantic-full.db")
    independent_encoder = IndependentDeterministicEncoder()
    full = build_semantic_index(
        new_body, full_semantic,
        encoder=independent_encoder, model_revision=REVISION,
    )
    assert vectors(new_semantic) == vectors(full_semantic)
    assert receipt["indexed_units"] == full["indexed_units"]
    assert receipt["indexed_vectors"] == full["indexed_vectors"]
    assert receipt["reencoded_units"] == len(encoder.inputs)
    assert len(encoder.inputs) <= len(independent_encoder.inputs)
    assert receipt["reused_units"] > 0
    if scenario in ("unchanged", "comment"):
        assert receipt["reencoded_units"] == 0
        assert len(encoder.inputs) == 0
    else:
        if scenario != "removed":
            assert receipt["reencoded_units"] == 1
    assert receipt["activation_authorized"] is False


def test_previous_semantic_source_and_model_mismatch_never_reuses(tmp_path):
    old_body = prepare(tmp_path / "prior", [nav_object(60111, "A", 10)])
    new_body = prepare(tmp_path / "current", [nav_object(60111, "A", 11)])
    old_semantic = old_body.with_name("semantic.db")
    build_semantic_index(
        old_body, old_semantic,
        encoder=IndependentDeterministicEncoder(), model_revision=REVISION,
    )
    with sqlite3.connect(old_semantic) as db:
        db.execute("UPDATE metadata SET value='wrong' WHERE key='source_sha256'")
    with pytest.raises(ValueError, match="Unverified source/model"):
        build_incremental_semantic_index(
            old_body, old_semantic, new_body,
            new_body.with_name("reject.db"),
            encoder=IndependentDeterministicEncoder(),
            model_revision=REVISION,
        )


def test_encoder_failure_keeps_previous_and_next_generation_unchanged(tmp_path):
    old_body = prepare(tmp_path / "prior", [nav_object(60111, "A", 10)])
    new_body = prepare(tmp_path / "current", [nav_object(60111, "A", 11)])
    old_semantic = old_body.with_name("semantic.db")
    build_semantic_index(
        old_body, old_semantic,
        encoder=IndependentDeterministicEncoder(), model_revision=REVISION,
    )
    before = old_semantic.read_bytes()
    target = new_body.with_name("semantic-new.db")
    class FailingEncoder:
        def encode(self, texts, **kwargs):
            raise RuntimeError("encoder unavailable")
    with pytest.raises(RuntimeError, match="encoder unavailable"):
        build_incremental_semantic_index(
            old_body, old_semantic, new_body, target,
            encoder=FailingEncoder(), model_revision=REVISION,
        )
    assert not target.exists()
    assert old_semantic.read_bytes() == before
