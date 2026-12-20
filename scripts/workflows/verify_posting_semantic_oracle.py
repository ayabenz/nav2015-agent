#!/usr/bin/env python3
"""Read-only pinned source/graph static oracle, never publish proprietary code."""
import json
from pathlib import Path
from nav_ai.posting_semantic_oracle import build_static_oracle

def main():
    result = build_static_oracle(
        Path("data/input/datascrip/datascrip.zip"),
        Path("data/depgraph/datascrip/depgraph.db"),
        Path("data/depgraph/datascrip/depgraph_manifest.json"),
    )
    # Export only aggregate counts and precise locations, not source content.
    Path("mcp-staging-posting-semantic-oracle.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("POSTING_STATIC_SEMANTIC_ORACLE_PASS guards",
          len(result["object_witnesses"]["Codeunit80"]["guards"]),
          "typed_ledger_writes", result["ledger_write_witness_count"],
          "graph_hints", len(result["codeunit80_to_ledger_posting_graph_hints"]),
          "runtime_verified", result["runtime_verified"])
if __name__ == "__main__":
    main()
