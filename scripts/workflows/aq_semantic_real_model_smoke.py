"""Opt-in real multilingual model smoke against an original NAV source subset.

Development/operational diagnostic only, NOT a blind semantic holdout score.
No business-specific object IDs, expected answers or mappings are embedded.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import tempfile
import time
from zipfile import ZipFile

from nav_ai.source_body_index import build_source_body_index, iter_objects
from nav_ai.source_semantic_index import (
    MODEL_ID, build_semantic_index, semantic_candidates, _load_encoder,
)
from nav_ai.source_body_retrieval import retrieve_nav_source_body_evidence

REVISION = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"


def _bounded_original_subset(archive: Path, destination: Path) -> int:
    """Keep intact original object text; choose across types, not business names."""
    sample = []
    by_type: dict[str, int] = {}
    per_type_limit, total_limit = 8, 32
    for member, first_line, block in iter_objects(archive):
        head = block.partition("\n")[0].split()
        if len(head) < 3 or head[0] != "OBJECT":
            continue
        kind = head[1]
        if by_type.get(kind, 0) >= per_type_limit:
            continue
        by_type[kind] = by_type.get(kind, 0) + 1
        sample.append((f"sample/{kind}-{head[2]}-{len(sample)}.txt", block + "\n"))
        if len(sample) >= total_limit:
            break
    if len(sample) < 2:
        raise RuntimeError("insufficient original NAV source objects for smoke")
    with ZipFile(destination, "w") as zf:
        for member, block in sample:
            zf.writestr(member, block)
    return len(sample)


def main() -> None:
    archive = Path("data/input/datascrip/datascrip.zip")
    if not archive.is_file():
        raise RuntimeError("required original NAV source missing")
    start = time.monotonic()
    original_sha = hashlib.sha256(archive.read_bytes()).hexdigest()
    encoder = _load_encoder(REVISION)
    probes = [
        "bagaimana nilai diperiksa sebelum disimpan",
        "how is a value validated before saving",
        "independent source discovery is not runtime execution",
    ]
    vectors = encoder.encode(probes, show_progress_bar=False)
    assert len(vectors) == len(probes) and all(
        len(v) == 384 and all(math.isfinite(float(x)) for x in v)
        for v in vectors
    ), "unexpected real-model vector output"
    with tempfile.TemporaryDirectory(prefix="nav-semantic-smoke-") as td:
        root = Path(td)
        input_dir = root / "input" / "smoke"
        input_dir.mkdir(parents=True)
        sample_zip = input_dir / "smoke.zip"
        sampled_objects = _bounded_original_subset(archive, sample_zip)
        body_db = root / "search" / "smoke" / "source_body.db"
        body_manifest = build_source_body_index(sample_zip, body_db)
        if body_manifest["unit_count"] < 2:
            raise RuntimeError("insufficient indexed NAV procedure units")
        semantic_db = body_db.with_name("source_semantic.db")
        semantic_manifest = build_semantic_index(
            body_db, semantic_db, encoder=encoder, model_revision=REVISION)
        semantic = semantic_candidates(
            "smoke", probes[0], str(root),
            source_sha256=body_manifest["source_sha256"],
            encoder=encoder)
        if semantic["status"] != "ready" or not semantic["candidates"]:
            raise RuntimeError(f"real-model semantic candidate retrieval failed: {semantic['status']}")
        # A source-matched lexical-only baseline, measured on identical source
        # bytes; this comparison is discovery diagnostics, NOT semantic gold.
        disabled = semantic_db.with_suffix(".db.disabled")
        semantic_db.rename(disabled)
        try:
            lexical_only = retrieve_nav_source_body_evidence(
                "smoke", probes[0], str(root), limit=10)
        finally:
            disabled.rename(semantic_db)
        hybrid_started = time.monotonic()
        hybrid = retrieve_nav_source_body_evidence(
            "smoke", probes[0], str(root), limit=10)
        hybrid_seconds = round(time.monotonic() - hybrid_started, 3)
        discovery_comparison = []
        # Compare separate source-attested hypothesis sets, rather than
        # declaring that a model's cosine scores are correct NAV answers.
        for question in probes:
            disabled = semantic_db.with_suffix(".db.disabled")
            semantic_db.rename(disabled)
            try:
                baseline = retrieve_nav_source_body_evidence(
                    "smoke", question, str(root), limit=10)
            finally:
                disabled.rename(semantic_db)
            combined = retrieve_nav_source_body_evidence(
                "smoke", question, str(root), limit=10)
            baseline_ids = {row["identity"] for row in baseline["matches"]}
            hybrid_ids = {row["identity"] for row in combined["matches"]}
            semantic_ids = {row["identity"] for row in
                            combined.get("semantic_hypotheses", [])}
            discovery_comparison.append({
                "query": question,
                "baseline_source_attested_count": len(baseline_ids),
                "hybrid_topk_source_attested_count": len(hybrid_ids),
                "additional_topk_identities": sorted(hybrid_ids - baseline_ids),
                "independent_semantic_source_attested_count": len(semantic_ids),
                "semantic_identities_not_in_baseline": sorted(semantic_ids - baseline_ids),
                "expected_business_answers_provided": False,
                "retrieval_correctness_verified": False,
            })
        if hybrid.get("index_coverage", {}).get("semantic_index_status") != "ready":
            raise RuntimeError("hybrid retrieval did not use the real embedding index")
        if not hybrid["matches"] or not all(
            row["source_line_independently_attested"]
            and not row["causal_answer_verified"]
            for row in hybrid["matches"]
        ):
            raise RuntimeError("semantic retrieval violated original-source evidence boundary")
        output = {
            "status": "operational_smoke_passed_not_answer_quality",
            "source_sha256": original_sha,
            "sample_sha256": body_manifest["source_sha256"],
            "body_index_sha256": semantic_manifest["body_index_sha256"],
            "model": MODEL_ID,
            "model_revision": REVISION,
            "sampled_original_objects": sampled_objects,
            "indexed_original_units": body_manifest["unit_count"],
            "indexed_semantic_vectors": semantic_manifest["indexed_vectors"],
            "semantic_truncated_source_units": semantic_manifest["truncated_units"],
            "lexical_only_attested_matches": len(lexical_only["matches"]),
            "hybrid_semantic_only_matches": sum(
                m["match_scope"] == "semantic_candidate_only"
                for m in hybrid["matches"]),
            "hybrid_query_seconds": hybrid_seconds,
            "development_discovery_comparison": discovery_comparison,
            "embedding_dimension": 384,
            "semantic_candidate_count": len(semantic["candidates"]),
            "attested_hybrid_match_count": len(hybrid["matches"]),
            "hybrid_status": hybrid["status"],
            "elapsed_seconds": round(time.monotonic() - start, 2),
            "blind_holdout_evaluated": False,
            "semantic_correctness_verified": False,
        }
        print(json.dumps(output, indent=2, sort_keys=True))
        report = os.environ.get("AQ_SEMANTIC_SMOKE_REPORT")
        if report:
            Path(report).write_text(json.dumps(output, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
