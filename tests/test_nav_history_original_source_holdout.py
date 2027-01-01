"""P1 untouched original-source retrieval acceptance; no simulated source here.

Independent expected object identity is extracted directly from the pinned NAV
archive using a separate raw ZIP/regex reader, not from the search/index result.
The evaluator neither prompts an LLM nor trusts citation counts as semantics.
Do not change this selection or threshold in response to a failing evaluation.
"""
import collections
import hashlib
import io
import os
import re
import sqlite3
import tempfile
import zipfile
from pathlib import Path
from unittest import mock

from src.nav_history.zip_history import init_db, ingest_snapshot
from src.nav_history.mcp_readonly import search_history

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data/input/datascrip/datascrip.zip"
SOURCE_SHA = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
MIN_CASES = 24
MIN_DISTINCT_OBJECT_TYPES = 4
MIN_TOP10_RECALL = 0.90
NAME = re.compile(r"(?im)^[ \t]*(?:LOCAL[ \t]+)?PROCEDURE[ \t]+([A-Za-z_][A-Za-z0-9_]{11,})[ \t]*(?:@[0-9]+)?[ \t]*\(")
OBJECT = re.compile(r"(?m)^OBJECT\s+(Table|Page|Codeunit|Report|Query|XMLport|Form|Dataport|MenuSuite)\s+([0-9]+)\b")


def _independent_expectations(raw):
    # Independent of our source indexing parser and FTS ranking.
    entries = []
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        for filename in archive.namelist():
            if not filename.lower().endswith((".txt", ".cal")):
                continue
            contents = archive.read(filename).decode("utf-8", errors="replace")
            heading = OBJECT.search(contents)
            if heading is None:
                continue
            object_key = heading.group(1) + str(int(heading.group(2)))
            for match in NAME.finditer(contents):
                entries.append((match.group(1), object_key, heading.group(1)))
    counts = collections.Counter(name.casefold() for name, _, _ in entries)
    uniques = [row for row in entries if counts[row[0].casefold()] == 1]
    types = sorted({t for _, _, t in uniques})
    # Seal independently selected names across object types; no retrieved
    # candidate controls the expected answer or the selection of questions.
    selected = []
    for object_type in types:
        group = [row for row in uniques if row[2] == object_type]
        group.sort(key=lambda row: hashlib.sha256(
            ("nav-history-unseen-p1-20270101:" + row[0] + row[1]).encode()
        ).digest())
        selected.extend(group[:8])
    selected.sort(key=lambda row: hashlib.sha256(
        ("holdout-question:" + row[0] + row[1]).encode()
    ).digest())
    return selected[:40]


def test_original_datascrip_untouched_named_procedure_retrieval():
    raw = ARCHIVE.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SOURCE_SHA, "Not pinned original Datascrip ZIP"
    oracle = _independent_expectations(raw)
    assert len(oracle) >= MIN_CASES, "Insufficient real-source holdout questions"
    assert len({type_name for _, _, type_name in oracle}) >= MIN_DISTINCT_OBJECT_TYPES
    with tempfile.TemporaryDirectory() as temp:
        db_path = Path(temp) / "history.sqlite"
        with sqlite3.connect(db_path) as conn:
            init_db(conn)
            ingestion = ingest_snapshot(conn, "a" * 40, None, "pinned-original-zip",
                                        raw, "2026-12-31", "source", "original baseline")
            assert ingestion["objects"] >= 4000
        ok = 0
        bad_provenance = []
        missing = []
        with mock.patch.dict(os.environ, {"NAV_HISTORY_DATABASE": str(db_path)}):
            for name, expected, _type in oracle:
                result = search_history(query=name, limit=10)
                assert result["status"] == "success"
                hits = result["source_hits"]
                if expected in [hit["object_key"] for hit in hits]:
                    ok += 1
                else:
                    missing.append((name, expected))
                for hit in hits:
                    if (hit.get("source_sha256_verified") is not True
                            or hit["evidence_status"] != "fulltext_candidate_not_semantic_proof"
                            or not hit["snapshot_commits"]):
                        bad_provenance.append(hit["object_key"])
        recall = ok / len(oracle)
        print("P1_ORIGINAL_SOURCE_HOLDOUT", {
            "case_count": len(oracle),
            "object_types": sorted({t for _, _, t in oracle}),
            "correct_top10": ok,
            "top10_recall": round(recall, 4),
            "bad_provenance_count": len(bad_provenance),
            "unresolved_count": len(missing),
            "runtime_claims_made": False,
        })
        assert not bad_provenance, "Source provenance is incomplete or unverified"
        assert recall >= MIN_TOP10_RECALL, "Source discovery generalization acceptance failed"
