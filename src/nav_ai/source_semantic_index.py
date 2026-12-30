"""Optional multilingual semantic *discovery*, never a NAV execution proof.

Vectors belong to one immutable original-source FTS generation. Build them in a
controlled offline job; runtime queries never download models or rebuild data.
The ordinary lexical retrieval path remains functional when absent.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path
import hashlib
import heapq
import math
import os
import sqlite3
import struct
import re

MODEL_ID = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
SCHEMA = "nav-source-semantic-v3"
MAX_CHUNKS_PER_UNIT = 6
CHUNK_WORDS = 72
MAX_UNITS = 60000
MAX_DIMENSION = 2048
_SHA = re.compile(r"^[a-f0-9]{40}$")


@lru_cache(maxsize=1)
def _load_encoder(revision: str):
    """Use a source-independent pinned encoder without network or NAV data.

    The lightweight ONNX backend is opt-in and numerically compared against
    the original SentenceTransformer embeddings before activation.
    """
    backend = os.environ.get("NAV_SEMANTIC_ENCODER_BACKEND", "torch").lower()
    if backend == "onnx":
        from .onnx_encoder import PublicOnnxEncoder
        root = os.environ.get("NAV_SEMANTIC_ENCODER_DIR", "")
        if not root:
            raise ValueError("NAV_SEMANTIC_ENCODER_DIR is required for ONNX")
        return PublicOnnxEncoder(revision, root)
    if backend != "torch":
        raise ValueError("Unknown multilingual encoder backend")
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(MODEL_ID, revision=revision, local_files_only=True, trust_remote_code=False)


def _vector(values):
    numbers = tuple(float(x) for x in values)
    if not 1 <= len(numbers) <= MAX_DIMENSION or not all(
            math.isfinite(x) for x in numbers):
        raise ValueError("invalid semantic vector")
    norm = math.sqrt(sum(x*x for x in numbers))
    if norm <= 1e-12:
        raise ValueError("zero semantic vector")
    return tuple(x / norm for x in numbers)


def _encode(model, texts):
    vectors = model.encode(texts, batch_size=32, show_progress_bar=False)
    if len(vectors) != len(texts):
        raise ValueError("embedding count mismatch")
    return [_vector(v) for v in vectors]


def _model_terms(value: str) -> str:
    """Create source-derived readable terms, never a NAV business translation.

    Avoid source line numbers, C/AL punctuation and CamelCase concatenation
    polluting multilingual sentence embeddings. Source facts still come from
    original SHA-attested C/AL, not from these lossy retrieval terms.
    """
    expanded = re.sub(
        r"(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])",
        " ", value)
    # Record field names inside NAV quoted identifiers are retained.
    expanded = re.sub(r"<>", " not equal ", expanded)
    expanded = re.sub(r":=", " assigned ", expanded)
    expanded = re.sub(r">=", " greater than or equal ", expanded)
    expanded = re.sub(r"<=", " less than or equal ", expanded)
    words = re.findall(r"[^\W_]+", expanded, flags=re.UNICODE)
    return " ".join(
        word for word in words
        if word.casefold() not in {"begin", "end", "procedure", "local"}
    )


def _original_unit_texts(body_db: Path, metadata: dict, indexed_rows: list) -> dict:
    """Recover original, unstemmed C/AL units using immutable source identity."""
    from .analysis.parser import parse_nav_text
    from .source_body_index import iter_objects, _trigger_units
    from .semantic_relationships import _sanitized_lines

    archive = (body_db.parent.parent.parent / "input" / body_db.parent.name
               / metadata["source_name"])
    if not archive.is_file() or hashlib.sha256(archive.read_bytes()).hexdigest() != metadata["source_sha256"]:
        raise ValueError("original NAV archive missing or changed")
    lookup = {}
    for row in indexed_rows:
        uid, typ, oid, member, obj_line, proc_line, proc, kind = row
        key = (typ, oid, member, obj_line, proc_line, proc, kind)
        if key in lookup:
            raise ValueError("duplicate source unit identity")
        lookup[key] = uid
    texts = {}
    incomplete = 0
    for member, first_line, block in iter_objects(archive):
        try:
            parsed = parse_nav_text(block, member)
        except ValueError:
            continue
        obj = parsed["object"]
        triggers, _ = _trigger_units(parsed, block)
        units = [{**p, "kind": "procedure"} for p in parsed["procedures"]] + triggers
        for unit in units:
            key = (obj["type"], obj["id"], member, first_line,
                   unit["line_start"], unit["name"], unit["kind"])
            uid = lookup.get(key)
            if uid is None:
                continue
            source_lines = "\n".join(
                f'{unit["line_start"]+i}: {line}'
                for i, line in enumerate(unit["raw"].splitlines()))
            clean = " ".join(
                _model_terms(line) for _, line in _sanitized_lines(source_lines))
            # Model reads only a bounded number of tokens per embedding.
            # Index independent local slices instead of silently ignoring the
            # tail of long C/AL procedures. Bounded downsampling is disclosed.
            prefix = _model_terms(
                f'{obj["name"]} {unit["name"]} {unit.get("signature", "")}') + ". "
            words = clean.split()
            segments = [words[i:i + CHUNK_WORDS]
                        for i in range(0, len(words), CHUNK_WORDS)] or [[]]
            if len(segments) > MAX_CHUNKS_PER_UNIT:
                indices = sorted(set(round(i * (len(segments)-1) /
                                        (MAX_CHUNKS_PER_UNIT-1))
                                     for i in range(MAX_CHUNKS_PER_UNIT)))
                incomplete += 1
            else:
                indices = list(range(len(segments)))
            texts[uid] = [prefix + " ".join(segments[i]) for i in indices]
    if len(texts) != len(indexed_rows):
        raise ValueError("semantic corpus differs from indexed original-source units")
    return texts, incomplete


def build_semantic_index(body_db: Path, output: Path, *, encoder=None,
                         max_units: int = MAX_UNITS, model_revision: str | None = None) -> dict:
    """Create an atomic, source-bound vector index from existing FTS units.

    A bounded all-or-nothing build prevents silent top-of-corpus coverage.
    Rows are derived from indexed C/AL names and bodies, never query answers.
    """
    if not isinstance(model_revision, str) or not _SHA.fullmatch(model_revision):
        raise ValueError("model revision must be a pinned commit SHA")
    if type(max_units) is not int or not 1 <= max_units <= MAX_UNITS:
        raise ValueError("invalid unit budget")
    body_db, output = Path(body_db), Path(output)
    with sqlite3.connect(f"file:{body_db.resolve().as_posix()}?mode=ro", uri=True) as src:
        metadata = dict(src.execute("SELECT key,value FROM metadata"))
        if metadata.get("schema") != "nav-source-body-fts-v4":
            raise ValueError("source-body index schema mismatch")
        if not metadata.get("source_sha256"):
            raise ValueError("missing source identity")
        rows = src.execute(
            "SELECT u.id,u.object_type,u.object_id,u.original_member,"
            "u.object_source_start,u.procedure_start,u.procedure,u.unit_kind "
            "FROM units u ORDER BY u.id LIMIT ?",
            (max_units + 1,)).fetchall()
        if len(rows) > max_units or len(rows) != int(metadata["unit_count"]):
            raise ValueError("semantic index would have partial unit coverage")
    original_texts, truncated_units = _original_unit_texts(body_db, metadata, rows)
    body_index_digest = hashlib.sha256(body_db.read_bytes()).hexdigest()
    if encoder is None:
        encoder = _load_encoder(model_revision)
    output.parent.mkdir(parents=True, exist_ok=True)
    tmp = output.with_suffix(output.suffix + ".building")
    tmp.unlink(missing_ok=True)
    dimension = None
    try:
        with sqlite3.connect(tmp) as db:
            db.execute("PRAGMA synchronous=FULL")
            db.execute("CREATE TABLE metadata(key TEXT PRIMARY KEY,value TEXT NOT NULL)")
            db.execute("CREATE TABLE vectors(unit_id INTEGER NOT NULL,chunk_index INTEGER NOT NULL,embedding BLOB NOT NULL,PRIMARY KEY(unit_id,chunk_index))")
            vector_count = 0
            for offset in range(0, len(rows), 32):
                batch = rows[offset:offset + 32]
                expanded = [(row[0], j, value) for row in batch
                            for j, value in enumerate(original_texts[row[0]])]
                for start in range(0, len(expanded), 32):
                    chunk_batch = expanded[start:start + 32]
                    vectors = _encode(encoder, [v[2] for v in chunk_batch])
                    for (unit_id, chunk_idx, _), vector in zip(chunk_batch, vectors):
                        if dimension is None:
                            dimension = len(vector)
                        if len(vector) != dimension:
                            raise ValueError("embedding dimension changed")
                        db.execute("INSERT INTO vectors VALUES (?,?,?)",
                                   (unit_id, chunk_idx,
                                    struct.pack(f"<{dimension}f", *vector)))
                        vector_count += 1
            db.executemany("INSERT INTO metadata VALUES (?,?)", [
                ("schema", SCHEMA), ("model", MODEL_ID),
                ("model_revision", model_revision),
                ("source_sha256", metadata["source_sha256"]),
                ("body_index_sha256", body_index_digest),
                ("source_body_schema", metadata["schema"]),
                ("unit_count", str(len(rows))),
                ("vector_count", str(vector_count)),
                ("truncated_units", str(truncated_units)),
                ("dimension", str(dimension or 0)),
            ])
            db.commit()
        os.replace(tmp, output)
    finally:
        tmp.unlink(missing_ok=True)
    return {"schema": SCHEMA, "model": MODEL_ID,
            "source_sha256": metadata["source_sha256"],
            "body_index_sha256": body_index_digest,
            "model_revision": model_revision,
            "indexed_units": len(rows), "indexed_vectors": vector_count,
            "truncated_units": truncated_units, "dimension": dimension}


def semantic_candidates(company: str, query: str, data_dir: str, *,
                        source_sha256: str, search_terms=None, encoder=None,
                        limit: int = 80) -> dict:
    """Return bounded unit-ID hypotheses with explicit availability/coverage.

    Every returned unit must still be joined to original source and SHA-audited
    by the caller. Never interpret cosine similarity as a business fact.
    """
    if type(limit) is not int or not 1 <= limit <= 120:
        raise ValueError("invalid semantic result budget")
    db_path = Path(data_dir) / "search" / company / "source_semantic.db"
    if not db_path.is_file():
        return {"status": "not_built", "candidates": [], "semantic_proof": False}
    try:
        with sqlite3.connect(f"file:{db_path.resolve().as_posix()}?mode=ro", uri=True) as db:
            meta = dict(db.execute("SELECT key,value FROM metadata"))
            dimension = int(meta.get("dimension", "0"))
            count = int(meta.get("unit_count", "0"))
            expected_vectors = int(meta.get("vector_count", "0"))
            truncated_units = int(meta.get("truncated_units", "-1"))
            if (meta.get("schema") != SCHEMA or meta.get("model") != MODEL_ID
                    or not _SHA.fullmatch(meta.get("model_revision", ""))
                    or meta.get("source_sha256") != source_sha256
                    or meta.get("source_body_schema") != "nav-source-body-fts-v4"
                    or meta.get("body_index_sha256") != hashlib.sha256(
                        (Path(data_dir) / "search" / company / "source_body.db").read_bytes()).hexdigest()
                    or not 1 <= dimension <= MAX_DIMENSION
                    or not 1 <= count <= MAX_UNITS
                    or not count <= expected_vectors <= count * MAX_CHUNKS_PER_UNIT
                    or not 0 <= truncated_units <= count):
                return {"status": "stale_or_unverified", "candidates": [],
                        "semantic_proof": False}
            actual_count, units_count = db.execute(
                "SELECT count(*),count(DISTINCT unit_id) FROM vectors").fetchone()
            if actual_count != expected_vectors or units_count != count:
                return {"status": "incomplete_index", "candidates": [],
                        "semantic_proof": False}
            if encoder is None:
                try:
                    encoder = _load_encoder(meta['model_revision'])
                except (ImportError, OSError, RuntimeError, ValueError):
                    return {"status": "model_unavailable", "candidates": [],
                            "semantic_proof": False}
            expressions = [query]
            if search_terms:
                expressions.extend(search_terms)
            vectors = _encode(encoder, expressions)
            if any(len(v) != dimension for v in vectors):
                return {"status": "model_dimension_mismatch", "candidates": [],
                        "semantic_proof": False}
            scores = {}
            try:
                import numpy as np
            except ImportError:
                np = None  # Lightweight contract tests and FTS-only installs.
            cursor = db.execute(
                "SELECT unit_id,embedding FROM vectors ORDER BY unit_id,chunk_index")
            if np is not None:
                # Bounded matrix multiplication prevents Python-level 384D
                # loops becoming a latency bottleneck on large NAV corpora.
                query_matrix = np.asarray(vectors, dtype=np.float32)
                while batch := cursor.fetchmany(256):
                    if any(len(blob) != 4 * dimension for _, blob in batch):
                        return {"status": "corrupt_vector", "candidates": [],
                                "semantic_proof": False}
                    matrix = np.frombuffer(
                        b"".join(blob for _, blob in batch),
                        dtype="<f4").reshape(len(batch), dimension)
                    if not np.isfinite(matrix).all():
                        return {"status": "corrupt_vector", "candidates": [],
                                "semantic_proof": False}
                    similarities = (matrix @ query_matrix.T).max(axis=1)
                    for (unit_id, _), value in zip(batch, similarities):
                        score = float(value)
                        scores[unit_id] = max(score, scores.get(unit_id, float("-inf")))
            else:
                for unit_id, blob in cursor:
                    if len(blob) != 4 * dimension:
                        return {"status": "corrupt_vector", "candidates": [],
                                "semantic_proof": False}
                    target = struct.unpack(f"<{dimension}f", blob)
                    if not all(math.isfinite(x) for x in target):
                        return {"status": "corrupt_vector", "candidates": [],
                                "semantic_proof": False}
                    score = max(sum(x*y for x, y in zip(v, target)) for v in vectors)
                    scores[unit_id] = max(score, scores.get(unit_id, float("-inf")))
            ordered = heapq.nlargest(
                limit, ((score, -unit_id) for unit_id, score in scores.items()))
            return {"status": "ready", "candidates": [
                {"unit_id": -negative_id, "similarity": round(score, 6)}
                for score, negative_id in ordered],
                "indexed_units": count, "indexed_vectors": expected_vectors,
                "truncated_units": truncated_units,
                "complete_text_coverage": truncated_units == 0,
                "model": MODEL_ID,
                "model_revision": meta["model_revision"],
                "semantic_proof": False, "source_sha256_verified": True}
    except (sqlite3.Error, OSError, ValueError, TypeError):
        return {"status": "index_unavailable", "candidates": [],
                "semantic_proof": False}


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--body-index", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model-revision", required=True)
    args = parser.parse_args()
    print(build_semantic_index(args.body_index, args.output,
                               model_revision=args.model_revision))


if __name__ == "__main__":
    main()
