"""Produce source-bound Datascrip depgraph and static dynamic-call census.

Read-only with respect to source, candidate inventory, and semantic fingerprint.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3
import zipfile
from pathlib import Path

from nav_ai.analysis import depgraph
from nav_ai.evidence_provenance import classify_cal_dynamic_calls, graph_reachability_coverage


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-zip", default="data/input/datascrip/datascrip.zip")
    parser.add_argument("--baseline", default="data/input/original")
    parser.add_argument("--diff", default="reports/datascrip/NAV_Semantic_Source_Diff_Report_v3.xlsx")
    parser.add_argument("--output-dir", default="artifacts/datascrip-graph-validation")
    args = parser.parse_args()
    source = Path(args.source_zip)
    if not source.is_file() or not zipfile.is_zipfile(source):
        parser.error("real Datascrip source ZIP unavailable")
    canonical_path = Path("reports/datascrip/business_process/canonical_evidence_manifest.json")
    if not canonical_path.is_file():
        parser.error("canonical source identity manifest unavailable")
    canonical = json.loads(canonical_path.read_text(encoding="utf-8"))
    digest = hashlib.sha256()
    with source.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    if digest.hexdigest() != canonical.get("source_zip_sha256"):
        raise RuntimeError("source ZIP digest differs from canonical evidence manifest")
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    if not Path(args.baseline).exists() or not Path(args.diff).is_file():
        parser.error("original baseline or semantic diff unavailable")
    db = out / "depgraph.db"
    manifest_file = out / "depgraph_manifest.json"
    reuse = False
    if db.is_file() and manifest_file.is_file():
        try:
            prior = json.loads(manifest_file.read_text(encoding="utf-8"))
            graph_digest = hashlib.sha256()
            with db.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    graph_digest.update(chunk)
            reuse = (prior.get("schema_version") == 1
                     and prior.get("source_zip_sha256") == canonical["source_zip_sha256"]
                     and prior.get("graph_sha256") == graph_digest.hexdigest())
        except (OSError, ValueError, TypeError):
            reuse = False
    if reuse:
        manifest = prior
        print("Reusing SHA256-verified source-bound graph artifact", flush=True)
    else:
        print("Building source-bound graph from real Datascrip source", flush=True)
        changed, added, modified = depgraph.parse_diff(args.diff)
        original = depgraph.n.load_original(args.baseline)
        company = depgraph.n.load_company(source)
        if not company:
            raise RuntimeError("source ZIP contained no parsed NAV objects")
        graph = depgraph.analyze(original, company, changed, added, modified)
        depgraph.write_db(str(db), graph)
        manifest = depgraph.write_graph_manifest(db, source, manifest_file)
    with sqlite3.connect(f"file:{db.resolve().as_posix()}?mode=ro", uri=True) as conn:
        graph_counts = {
            "graph_objects": conn.execute("SELECT COUNT(*) FROM objects").fetchone()[0],
            "graph_procedures": conn.execute("SELECT COUNT(*) FROM procedures").fetchone()[0],
            "graph_edges": conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0],
        }
    dynamic = {"source_members": 0, "total_sites": 0, "literal_numeric_calls": 0,
               "unresolved_dynamic_calls": 0, "truncated_members": []}
    with zipfile.ZipFile(source) as archive:
        for member in sorted(archive.namelist()):
            if not member.lower().endswith(".txt"):
                continue
            result = classify_cal_dynamic_calls(
                archive.read(member).decode("utf-8-sig", errors="replace"),
                max_sites=10000)
            dynamic["source_members"] += 1
            dynamic["total_sites"] += result["total_sites"]
            dynamic["literal_numeric_calls"] += result["literal_numeric_calls"]
            if result["truncated"]:
                dynamic["truncated_members"].append(member)
            else:
                dynamic["unresolved_dynamic_calls"] += result["unresolved_dynamic_calls"]
    if dynamic["truncated_members"]:
        dynamic["unresolved_dynamic_calls"] = None

    summary = {"canonical_source_identity_verified": True,
               "source_zip_sha256": manifest["source_zip_sha256"],
               "graph_sha256": manifest["graph_sha256"],
               **graph_counts,
               "graph_reused": reuse,
               "dynamic_calls": dynamic,
               "runtime_verified": False,
               "graph_source_verified": False}
    # Canonical process registry is the authoritative set of named entry objects.
    registry_path = Path("reports/datascrip/business_process/PROCESS_REGISTRY.md")
    if not registry_path.is_file():
        raise RuntimeError("canonical process registry missing")
    groups = {}
    for line in registry_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| "):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 4 or cells[0] in ("Key", "---"):
            continue
        raw = cells[3]
        found = []
        for token in re.finditer(r"(?i)\b(Page|Table|CU)\s*(\d+(?:/\d+)*)", raw):
            kind = "Codeunit" if token.group(1).lower() == "cu" else token.group(1).title()
            found.extend(f"{kind} {number}" for number in token.group(2).split("/"))
        if found:
            groups[cells[0]] = sorted(set(found))
    if len(groups) != len(canonical.get("artifacts", {})):
        raise RuntimeError("canonical process registry does not cover all evidence families")
    coverage = {}
    for family, seeds in sorted(groups.items()):
        result = graph_reachability_coverage(
            seeds, str(db), source_zip_sha256=manifest["source_zip_sha256"],
            graph_manifest_path=str(out / "depgraph_manifest.json"),
            source_zip_path=str(source), max_nodes=5000)
        if result["status"] not in ("success", "partial") or not result["graph_source_verified"]:
            raise RuntimeError(f"canonical entry-point coverage invalid for {family}: {result}")
        coverage[family] = result
    summary["graph_source_verified"] = True
    summary["canonical_entry_point_coverage"] = coverage
    summary["registered_entry_point_count"] = sum(len(seeds) for seeds in groups.values())
    summary["registered_entry_point_missing"] = 0
    summary["coverage_scope"] = "canonical_registry_entry_objects_only_not_runtime_paths"
    evidence_root = canonical_path.parent
    missing_artifacts = []
    for family, entry in sorted(canonical.get("artifacts", {}).items()):
        for label, artifact in (("evidence", entry),
                                ("narrative", entry.get("narrative", {}))):
            if not artifact:
                continue
            relative = artifact.get("path")
            if not isinstance(relative, str) or not relative or not (evidence_root / relative).is_file():
                missing_artifacts.append({"family": family, "kind": label, "path": relative})
    summary["missing_canonical_artifacts"] = missing_artifacts
    summary["canonical_artifact_coverage_complete"] = not missing_artifacts
    summary["static_coverage_caveats"] = [
        "Registry entry objects existing in graph does not prove action/trigger reachability.",
        "Dynamic invocation census recognizes RUN/RUNMODAL syntax, not every indirect dispatch.",
        "P2B graph reachability and business semantics require separate source-level proof.",
        "No NAV runtime verification."
    ]
    (out / "coverage_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
