#!/usr/bin/env python3
"""Compare two Hardened discovery receipts without claiming output equivalence."""
import argparse
import json
from pathlib import Path


def summarize(receipt: dict) -> dict:
    required = ("selected_manifest_count", "checked_manifest_count",
                "rejected_manifest_count", "validated_candidate_count",
                "requested_candidate_count", "download_requested_manifest_count",
                "avoided_historical_download_count", "discovery_elapsed_seconds")
    if any(k not in receipt for k in required):
        raise ValueError("Missing required discovery metric; use receipts from instrumented runs")
    for key in required[:-1]:
        if type(receipt[key]) is not int or receipt[key] < 0:
            raise ValueError(f"Invalid count: {key}")
    if receipt["validated_candidate_count"] > receipt["requested_candidate_count"]:
        raise ValueError("Validated candidate count exceeds requested candidates")
    history = receipt.get("manifest_history_per_candidate")
    if type(history) is not int or not 1 <= history <= 5:
        raise ValueError("Invalid manifest history limit; expected integer 1..5")
    elapsed = receipt["discovery_elapsed_seconds"]
    if type(elapsed) not in (int, float) or not 0 <= elapsed < float("inf"):
        raise ValueError("Invalid discovery elapsed seconds")
    if receipt["download_requested_manifest_count"] + receipt["avoided_historical_download_count"] != receipt["selected_manifest_count"]:
        raise ValueError("Discovery download accounting mismatch")
    if receipt["checked_manifest_count"] != receipt["rejected_manifest_count"] + receipt["validated_candidate_count"]:
        raise ValueError("Discovery validation accounting mismatch")
    return {key: receipt[key] for key in required}


def compare(baseline: dict, current: dict) -> dict:
    a, b = summarize(baseline), summarize(current)
    comparable = (a["requested_candidate_count"] == b["requested_candidate_count"]
                  and a["selected_manifest_count"] == b["selected_manifest_count"]
                  and baseline.get("manifest_history_per_candidate") is not None
                  and baseline.get("manifest_history_per_candidate") == current.get("manifest_history_per_candidate"))
    before, after = a["discovery_elapsed_seconds"], b["discovery_elapsed_seconds"]
    ids_a, ids_b = baseline.get("validated_candidates"), current.get("validated_candidates")
    if ids_a is not None and (not isinstance(ids_a, list) or any(not isinstance(x, str) or not x.strip() for x in ids_a) or len(ids_a) != len(set(ids_a)) or len(ids_a) != a["validated_candidate_count"]):
        raise ValueError("Invalid baseline validated candidate identities")
    if ids_b is not None and (not isinstance(ids_b, list) or any(not isinstance(x, str) or not x.strip() for x in ids_b) or len(ids_b) != len(set(ids_b)) or len(ids_b) != b["validated_candidate_count"]):
        raise ValueError("Invalid current validated candidate identities")
    identities_equal = sorted(ids_a) == sorted(ids_b) if ids_a is not None and ids_b is not None else None
    comparable = comparable and identities_equal is True

    return {
        "schema_version": 1,
        "scope": "manifest_discovery_only_not_end_to_end",
        "candidate_count_comparable": a["requested_candidate_count"] == b["requested_candidate_count"],
        "selected_manifest_count_comparable": a["selected_manifest_count"] == b["selected_manifest_count"],
        "history_limit_comparable": (baseline.get("manifest_history_per_candidate") is not None
                                     and baseline.get("manifest_history_per_candidate") == current.get("manifest_history_per_candidate")),
        "performance_comparable": comparable,
        "baseline": a,
        "current": b,
        "elapsed_speedup": round(before / after, 3) if comparable and after > 0 else None,
        "validated_candidate_counts_equal": a["validated_candidate_count"] == b["validated_candidate_count"],
        "validated_candidate_identities_equal": identities_equal,
        "output_equivalence_verified": False,
        "end_to_end_10x_verified": False,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("baseline", type=Path)
    parser.add_argument("current", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = compare(json.loads(args.baseline.read_text()), json.loads(args.current.read_text()))
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()
