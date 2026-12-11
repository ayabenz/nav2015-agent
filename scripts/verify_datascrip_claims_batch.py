"""Audit canonical RBP evidence citations against the actual Datascrip ZIP.

Source-static integrity only; does not assert semantic branch reachability or NAV runtime.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from nav_ai.evidence_provenance import verify_source_citations, verify_source_claim


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="reports/datascrip/business_process")
    parser.add_argument("--output", default="artifacts/datascrip-graph-validation/citation_coverage.json")
    args = parser.parse_args()
    root = Path(args.root)
    manifest = json.loads((root / "canonical_evidence_manifest.json").read_text(encoding="utf-8"))
    coverage = {}
    for family in sorted(manifest["artifacts"]):
        artifact_id = f"datascrip:bpr:{family}"
        result = verify_source_citations(artifact_id, str(root), max_citations=1000)
        checks = result.get("citations", [])
        coverage[family] = {
            "status": result["status"],
            "checked": result.get("checked", 0),
            "total_citations": result.get("total_citations", 0),
            "truncated": result.get("truncated", False),
            "missing_or_invalid": [
                {"path": x.get("path"), "start": x.get("start"),
                 "end": x.get("end"), "status": x.get("status")}
                for x in checks if x.get("status") != "line_span_exists"
            ],
            "runtime_verified": False,
        }
    # One independently source-cited transaction-boundary observation:
    # a COMMIT token is not proof that the surrounding branch is reachable.
    commit_claim = verify_source_claim(
        "datascrip:bpr:sales_order", "codeunit/Codeunit82.txt", 81, 81,
        "COMMIT", str(root))
    report = {
        "source_sha": manifest["source_sha"],
        "source_zip_sha256": manifest["source_zip_sha256"],
        "families": coverage,
        "sales_order_commit_token": {
            "status": commit_claim["status"],
            "claim_verified": commit_claim.get("claim_verified", False),
            "source_path": "codeunit/Codeunit82.txt",
            "line": 81,
            "runtime_verified": False,
        },
        "all_citation_spans_verified": all(
            x["status"] == "success" and x["checked"] == x["total_citations"]
            and x["checked"] > 0 and not x["missing_or_invalid"]
            for x in coverage.values()),
        "semantic_claims_verified": False,
        "runtime_verified": False,
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True), flush=True)
    if not report["all_citation_spans_verified"]:
        print("WARNING: canonical source citation spans incomplete; see artifact coverage report", flush=True)


if __name__ == "__main__":
    main()
