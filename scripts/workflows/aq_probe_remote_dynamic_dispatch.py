#!/usr/bin/env python3
"""Read-only remote static-dispatch coverage diagnostic for authenticated MCP.

This intentionally retains a strict expectation for source-attested
Record-field-origin evidence; it prints only aggregate counters and statuses
(no proprietary source, procedure names, object IDs, tokens or response text).
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from aq_verify_remote_semantic import call
from aq_dynamic_dispatch_probe import probe_dynamic_dispatch


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--company", default="datascrip")
    parser.add_argument("--report", default="aq-dynamic-dispatch-diagnostics.json")
    args = parser.parse_args()
    token = os.environ.get("NAV_MCP_BEARER_TOKEN")
    if not token:
        raise ValueError("NAV_MCP_BEARER_TOKEN required")
    serial = 0
    def query(name, params):
        nonlocal serial
        serial += 1
        return call(args.url, token, name, params, serial)
    result = probe_dynamic_dispatch(query, args.company)
    receipt = {
        "status": result["status"],
        "counts": result["counts"],
        "distinct_objects_inspected": result["distinct_objects_inspected"],
        "budget_exhausted": result["budget_exhausted"],
        "record_field_source_attested": result["selected_dispatch"] is not None,
        "some_source_attested_dispatch": result["other_attested_dispatch"] is not None,
        "original_source_sent_external": False,
        "runtime_verified": False,
        "semantic_answer_accuracy": "NOT_SCORED",
    }
    Path(args.report).write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    print(json.dumps(receipt, sort_keys=True), flush=True)
    if result["selected_dispatch"] is None:
        raise SystemExit("P0 static-dispatch field-origin acceptance NOT VERIFIED")


if __name__ == "__main__":
    main()
