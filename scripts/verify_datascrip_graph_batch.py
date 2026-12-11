"""Produce source-bound Datascrip depgraph and static dynamic-call census.

Read-only with respect to source, candidate inventory, and semantic fingerprint.
"""
from __future__ import annotations

import argparse
import hashlib
import json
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
    changed, added, modified = depgraph.parse_diff(args.diff)
    original = depgraph.n.load_original(args.baseline)
    company = depgraph.n.load_company(source)
    if not company:
        raise RuntimeError("source ZIP contained no parsed NAV objects")
    graph = depgraph.analyze(original, company, changed, added, modified)
    db = out / "depgraph.db"
    depgraph.write_db(str(db), graph)
    manifest = depgraph.write_graph_manifest(db, source, out / "depgraph_manifest.json")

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
               "graph_objects": len(graph["objects"]),
               "graph_procedures": len(graph["procs"]),
               "graph_edges": len(graph["edges"]),
               "dynamic_calls": dynamic,
               "runtime_verified": False,
               "graph_source_verified": False}
    # Graph identity must be checked by the same read-only consumer used by MCP.
    # Pick an existing graph node, never fabricate an entry point.
    seeds = sorted({row[0] for row in graph["objects"]})
    if not seeds:
        raise RuntimeError("no object nodes in generated graph")
    result = graph_reachability_coverage(
        [seeds[0]], str(db), source_zip_sha256=manifest["source_zip_sha256"],
        graph_manifest_path=str(out / "depgraph_manifest.json"),
        source_zip_path=str(source))
    if result["status"] not in ("success", "partial") or not result["graph_source_verified"]:
        raise RuntimeError(f"generated graph provenance invalid: {result}")
    summary["graph_source_verified"] = True
    summary["graph_probe"] = result
    (out / "coverage_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
