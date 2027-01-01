"""P11 full ORIGINAL NAV ZIP differential structural E2E, no credentials/model.

Uses a reproducible deterministic 384-float *test encoder* strictly for
the pipeline correctness experiment, NOT a real semantic search quality claim.
Never publishes an artifact containing original C/AL source.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import struct
import tempfile
import zipfile

from nav_ai.source_body_index import build_source_body_index
from nav_ai.source_semantic_index import build_semantic_index
from build_nav_incremental_semantic import build as incremental, digest
from verify_prebuilt_semantic import REVISION, MODEL, verify

import re

OBJECT = re.compile(r"(?m)^OBJECT\s+Codeunit\s+\d+\b")
PROC = re.compile(r"(?mi)^\s*(?:LOCAL\s+)?PROCEDURE\s+")
BEGIN = re.compile(r"(?mi)^\s*BEGIN\s*$")


class DeterministicPipelineTestEncoder:
    """Source-independent reproducible geometry; not multilingual semantics."""

    def __init__(self):
        self.calls = 0

    def encode(self, texts, **kwargs):
        self.calls += len(texts)
        answer = []
        for text in texts:
            digest_bytes = hashlib.sha256(text.encode("utf-8")).digest()
            answer.append([float(1 + digest_bytes[index % 32] / 255.0)
                           for index in range(384)])
        return answer


def _add_synthetic_comment(original: Path, destination: Path):
    selected = False
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(original) as archive, zipfile.ZipFile(destination, "w") as output:
        for member in archive.infolist():
            data = archive.read(member.filename)
            if (not selected and not member.is_dir()
                    and member.filename.lower().endswith(".txt")):
                text = data.decode("cp1252", "replace")
                match = OBJECT.search(text)
                procedure = PROC.search(text, match.end()) if match else None
                start = BEGIN.search(text, procedure.end()) if procedure else None
                if start:
                    newline = "\r\n" if "\r\n" in text else "\n"
                    changed = text[:start.end()] + newline + "  // synthetic pipeline verification" + text[start.end():]
                    data = changed.encode("cp1252")
                    selected = True
            output.writestr(member, data)
    if not selected:
        raise ValueError("No original C/AL procedure to exercise incremental edit")


def _manifest(root: Path, old_body: Path, old_semantic: Path, index: dict):
    content = {
        "status": "FULL_DATASCRIP_SEMANTIC_INDEX_VERIFIED",
        "company": "datascrip", "model": MODEL, "model_revision": REVISION,
        "workflow_commit_sha": "f" * 40,
        "original_source_zip_sha256": digest(
            root / "data/input/datascrip/datascrip.zip"),
        "source_body_index_sha256": digest(old_body),
        "semantic_index_sha256": digest(old_semantic),
        "units_in_original_fts": index["indexed_units"],
        "units_in_semantic_index": index["indexed_units"],
        "vectors": index["indexed_vectors"],
        "truncated_source_units": index["truncated_units"],
        "embedding_dimensions": 384,
        "sqlite_integrity_check": "ok",
        "semantic_query_status": "ready",
    }
    old_body.with_name("source_semantic_manifest.json").write_text(
        json.dumps(content, sort_keys=True))


def _vectors(path: Path):
    with sqlite3.connect(f"file:{path}?immutable=1", uri=True) as db:
        return db.execute(
            "SELECT unit_id,chunk_index,embedding FROM vectors "
            "ORDER BY unit_id,chunk_index"
        ).fetchall()


def original_source_e2e(source: Path) -> dict:
    source = source.resolve(strict=True)
    original_sha = digest(source)
    with tempfile.TemporaryDirectory(prefix="nav-p11-original-structural-") as folder:
        root = Path(folder)
        previous = root / "previous"
        proposed = root / "proposed"
        original = previous / "data/input/datascrip/datascrip.zip"
        original.parent.mkdir(parents=True)
        shutil.copyfile(source, original)
        changed = proposed / "data/input/datascrip/datascrip.zip"
        _add_synthetic_comment(original, changed)
        if digest(changed) == original_sha:
            raise ValueError("Source update did not alter original source digest")
        before = previous / "data/search/datascrip/source_body.db"
        fts = build_source_body_index(original, before)
        test_model = DeterministicPipelineTestEncoder()
        old_semantic = before.with_name("source_semantic.db")
        old_index = build_semantic_index(
            before, old_semantic, encoder=test_model,
            model_revision=REVISION)
        if fts["unit_count"] != old_index["indexed_units"]:
            raise ValueError("Original source FTS and semantic coverage differ")
        _manifest(previous, before, old_semantic, old_index)
        verify(previous, expected_producer_commit="f" * 40)
        delta_encoder = DeterministicPipelineTestEncoder()
        delta = incremental(
            previous, proposed, producer_commit="e" * 40,
            encoder=delta_encoder, verify_query=True,
        )
        latest = proposed / "data/search/datascrip/source_body.db"
        independently_full = latest.with_name("independently-full.db")
        independent = DeterministicPipelineTestEncoder()
        full = build_semantic_index(
            latest, independently_full,
            encoder=independent, model_revision=REVISION,
        )
        current = latest.with_name("source_semantic.db")
        if _vectors(current) != _vectors(independently_full):
            raise ValueError("P11 incremental original-source vectors differ from full independent producer")
        if (delta["incremental"]["reencoded_units"]
                + delta["incremental"]["reused_units"]
                != delta["units_in_semantic_index"]):
            raise ValueError("Original-source incremental reuse coverage incomplete")
        if delta_encoder.calls >= independent.calls:
            raise ValueError("P11 source-only incremental generation did not reduce test encoder work")
        if digest(source) != original_sha:
            raise ValueError("Tracked original ZIP mutated during verification")
        return {
            "schema": "nav-p11-original-source-structural-e2e-v1",
            "source_object_count": fts.get("object_count"),
            "original_source_sha256": original_sha,
            "synthetic_source_sha256": delta["source_sha256"],
            "original_source_units": old_index["indexed_units"],
            "current_source_units": full["indexed_units"],
            "reused_units": delta["incremental"]["reused_units"],
            "reencoded_units": delta["incremental"]["reencoded_units"],
            "incremental_encoder_calls": delta_encoder.calls,
            "independent_full_encoder_calls": independent.calls,
            "full_vector_row_equality": True,
            "encoder": "deterministic-test-double-NOT-real-semantic-model",
            "semantic_answer_correctness_verified": False,
            "complete_native_symbol_graph_generation_verified": False,
            "authenticated_remote_staging_verified": False,
            "activation_authorized": False,
        }


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    args = parser.parse_args()
    result = original_source_e2e(args.source)
    print("P11_ORIGINAL_NAV_STRUCTURAL_E2E_VERIFIED",
          json.dumps(result, sort_keys=True))
