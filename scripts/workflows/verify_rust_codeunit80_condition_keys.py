#!/usr/bin/env python3
"""Independent pinned Python-vs-native condition_cache KEY diagnostics.

Never copies canonical keys into native output. Rebuilds key inputs from
immutable NAV source bytes, source-bound Rust phase evidence, and Python's
published source/metadata parsing rules. Mismatches remain diagnostic and
do not authorize publishing a canonical candidate checkpoint.
"""
import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

IDENTITY = "e173e585fa60975a291ade70471ef998f1285b013040352ae9537ac15ed9c321"
COMPANY_SHA = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"

def checksum(file):
    h = hashlib.sha256()
    with open(file, "rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def source_for(row, catalog):
    object_kind, object_id = row["object_node"].rsplit(" ", 1)
    candidates = catalog.get((object_kind.casefold(), int(object_id)), [])
    public = row["source_public"]
    matched = [item for item in candidates
               if Path(item["source_label"]).name.casefold() == Path(public["source_label"]).name.casefold()
               and item["object_name"] == public["object_name"]
               and item["object_line_offset"] == public["object_line_offset"]
               and hashlib.sha256(item["raw_block"].encode("utf-8")).hexdigest() == row["source_sha256"]]
    if len(matched) != 1:
        details = [{
            "label": item["source_label"], "name": item["object_name"],
            "offset": item["object_line_offset"],
            "raw_sha": hashlib.sha256(item["raw_block"].encode("utf-8")).hexdigest()
        } for item in candidates[:3]]
        raise ValueError(
            f"Cannot independently identify exact source for {row['node']}: "
            f"{len(matched)} matches; expected={{'label':{public['source_label']!r}, "
            f"'name':{public['object_name']!r}, 'offset':{public['object_line_offset']}, "
            f"'sha':{row['source_sha256']!r}}}; candidates={details}"
        )
    raw = matched[0]["raw_block"]
    procedures = {name: {
        "name": value["name"], "line_start": value["line_start"],
        "line_end": value["line_end"]
    } for name, value in sorted(public["procedures"].items(),
                                key=lambda item: item[1]["line_start"])}
    return {
        "status": public["status"], "source_path": public["source_path"],
        "source_label": public["source_label"], "object_name": public["object_name"],
        "object_line_offset": public["object_line_offset"],
        "raw_block": raw, "procedures": procedures,
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--canonical", type=Path, required=True)
    ap.add_argument("--phase", type=Path, required=True)
    ap.add_argument("--company", type=Path, required=True)
    ap.add_argument("--baseline", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--native-condition", type=Path)
    ap.add_argument("--native-generation-manifest", type=Path)
    ap.add_argument("--output-condition-cache", type=Path)
    ap.add_argument("--output-rust-input", type=Path)
    args = ap.parse_args()
    if checksum(args.company) != COMPANY_SHA:
        raise SystemExit("Pinned company source changed; refuse key comparison")
    with zipfile.ZipFile(args.canonical) as source_zip:
        meta = json.loads(source_zip.read("candidate_metadata.json"))
        canonical = json.loads(source_zip.read("checkpoints/Codeunit_80.json"))
    native = json.loads(args.phase.read_text())
    if (meta.get("semantic_fingerprint") != IDENTITY or
            canonical.get("identity") != IDENTITY or
            native.get("semantic_fingerprint") != IDENTITY or
            native.get("canonical_equivalent") is not False):
        raise SystemExit("Native/Python provenance or identity mismatch")
    from nav_ai.analysis.source_discovery import build_source_catalog
    from nav_ai.analysis.semantic_conditions import parse_table_metadata
    rows = native["procedures"]["procedures"]
    expected = canonical["condition_cache"]
    context = native["procedures"]["table_context_evidence"]
    if len(rows) != 998 or len(expected) != 998 or len(context["tables"]) != 475:
        raise SystemExit("Pinned 998-procedure / 475-Table contract mismatch")
    wanted = set()
    for row in rows:
        kind, number = row["object_node"].rsplit(" ", 1)
        wanted.add((kind, int(number)))
    wanted.update(("Table", int(key)) for key in context["tables"])
    catalog = build_source_catalog([str(args.company), str(args.baseline)], wanted, None)
    selected = {}
    metadata_differences = []
    for (kind, number), candidates in catalog.items():
        if kind != "table" or str(number) not in context["tables"]:
            continue
        saved = context["tables"][str(number)]
        matched = [item for item in candidates if
                   Path(item["source_label"]).name == Path(saved["source_file"]).name]
        if len(matched) != 1:
            metadata_differences.append(f"Table {number}: source candidates={len(matched)}")
            continue
        item = matched[0]
        meta_value = parse_table_metadata(item["raw_block"], saved["source_file"])
        for field in meta_value["fields"].values():
            field["line"] += item["object_line_offset"]
        selected[number] = meta_value
        if meta_value != saved:
            metadata_differences.append(f"Table {number}: Python/native metadata differs")
    if len(selected) != 475:
        metadata_differences.append(f"Only {len(selected)}/475 native Tables reproduced")
    # Dictionary insertion order follows Python's source-catalog traversal.
    # Native tables are independently checked above; no Python checkpoint
    # cache key is used as an input to SHA-256.
    statuses = context["table_source_status"]
    computed = {}
    sources = {}
    node_objects = {}
    errors = []
    for row in rows:
        node = row["node"]
        if node not in expected:
            errors.append(f"Unexpected node: {node}")
            continue
        try:
            source = source_for(row, catalog)
            object_name = row["object_node"]
            if object_name in sources and sources[object_name] != source:
                raise ValueError(f"Conflicting source provenance for {object_name}")
            sources[object_name] = source
            node_objects[node] = object_name
            descriptor = [
                IDENTITY, node, source, selected, statuses,
                native["call_maps"].get(node, {}), native["filter_maps"].get(node, {}),
            ]
            key = hashlib.sha256(json.dumps(descriptor, ensure_ascii=False,
                                            default=str).encode("utf-8")).hexdigest()
            computed[node] = key
        except (KeyError, ValueError) as exc:
            errors.append(f"{node}: {exc}")
    if args.output_rust_input:
        if errors or len(sources) < 1 or len(node_objects) != 998:
            raise SystemExit("Refusing Rust publisher descriptor with unresolved source evidence")
        if not args.native_condition or not args.native_generation_manifest:
            raise SystemExit("Native evidence paths required to seed Rust descriptor")
        contract=[sources,selected,statuses,native["call_maps"],native["filter_maps"],node_objects]
        contract_sha=hashlib.sha256(json.dumps(
            contract,ensure_ascii=False,default=str).encode("utf-8")).hexdigest()
        rust_input={
            "schema_version":1,"candidate":"Codeunit 80",
            "semantic_fingerprint":IDENTITY,"canonical_equivalent":False,
            "company_source_sha256":checksum(args.company),
            "upstream_phase_sha256":checksum(args.phase),
            "native_diagnostic_sha256":checksum(args.native_condition),
            "source_descriptor_sha256":contract_sha,
            "sources":sources,"tables":selected,"table_source_status":statuses,
            "call_maps":native["call_maps"],"filter_maps":native["filter_maps"],
            "node_objects":node_objects,
        }
        if args.output_rust_input.exists():
            raise SystemExit("Refusing overwrite of immutable Rust publisher input")
        args.output_rust_input.write_text(json.dumps(
            rust_input,ensure_ascii=False,default=str,separators=(",",":"))+"\n")
    exact = [node for node, key in computed.items() if key == expected[node]["key"]]
    different = [node for node in computed if node not in exact]
    receipt = {
        "candidate": "Codeunit 80", "semantic_fingerprint": IDENTITY,
        "canonical_equivalent": False,
        "canonical_key_count": len(expected), "computed_key_count": len(computed),
        "exact_key_count": len(exact), "mismatch_count": len(different),
        "metadata_differences": metadata_differences[:30],
        "metadata_difference_count": len(metadata_differences),
        "source_resolution_errors": errors[:30], "source_resolution_error_count": len(errors),
        "first_mismatches": [{
            "node": node, "python": expected[node]["key"], "independently_computed": computed[node]
        } for node in different[:15]],
        "all_keys_verified": len(exact) == 998 and not errors and not metadata_differences,
    }
    # A source-backed bridge artifact may be created only when independently
    # reconstructed keys and full Rust values each match the pinned reference.
    # This is a domain-specific condition_cache sidecar, NOT a complete
    # canonical candidate checkpoint or a Rust-native key emitter.
    if args.output_condition_cache:
        if not args.native_condition or not args.native_generation_manifest:
            raise SystemExit("Source-bound native diagnostic and manifest required")
        from nav_ai.analysis.source_discovery import _json_cache_safe
        native_result = json.loads(args.native_condition.read_text())
        gen_manifest = json.loads(args.native_generation_manifest.read_text())
        if (not receipt["all_keys_verified"]
                or native_result.get("candidate") != "Codeunit 80"
                or native_result.get("semantic_fingerprint") != IDENTITY
                or native_result.get("canonical_equivalent") is not False
                or native_result.get("condition_analysis", {}).get("canonical_equivalent") is not False):
            raise SystemExit("Refusing condition cache bridge without exact key provenance")
        if (gen_manifest.get("schema_version") != 1
                or gen_manifest.get("candidate") != "Codeunit 80"
                or gen_manifest.get("semantic_fingerprint") != IDENTITY
                or gen_manifest.get("canonical_equivalent") is not False
                or gen_manifest.get("diagnostic_nodes") != 998
                or gen_manifest.get("inputs_sha256", {}).get("company") != COMPANY_SHA
                or gen_manifest.get("output_sha256", {}).get("condition") != checksum(args.native_condition)):
            raise SystemExit("Native generation manifest checksum or provenance mismatch")
        computed_values = native_result["condition_analysis"]["computed"]
        if len(computed_values) != 998 or set(computed_values) != set(expected):
            raise SystemExit("Native condition results incomplete")
        mismatched_values = [node for node in computed_values
                             if computed_values[node] != expected[node]["result"]]
        if mismatched_values:
            raise SystemExit("Refusing condition cache bridge: Rust result values differ")
        if not all(_json_cache_safe(value) for value in computed_values.values()):
            raise SystemExit("Condition result contains unsafe JSON cache value")
        output_entries = {
            node: {"key": computed[node], "result": computed_values[node]}
            for node in sorted(computed)
        }
        if output_entries != expected:
            raise SystemExit("Independently assembled condition cache is not identical")
        manifest_path = args.native_generation_manifest
        bridge = {
            "schema_version": 1,
            "candidate": "Codeunit 80",
            "semantic_fingerprint": IDENTITY,
            "canonical_equivalent": False,
            "domain": "condition_cache",
            "domain_exact_key_and_result": True,
            "full_candidate_canonical_accepted": False,
            "native_diagnostic_sha256": checksum(args.native_condition),
            "native_generation_manifest_sha256": checksum(manifest_path),
            "upstream_phase_sha256": checksum(args.phase),
            "python_comparison_used_only_as_oracle": True,
            "condition_cache": output_entries,
        }
        destination = args.output_condition_cache
        if destination.exists():
            raise SystemExit("Refusing immutable condition-cache sidecar overwrite")
        destination.write_text(json.dumps(bridge, ensure_ascii=False, sort_keys=True,
                                          separators=(",", ":")) + "\n")
        receipt["rust_derived_condition_cache_sha256"] = checksum(destination)
        receipt["rust_derived_condition_cache_entries"] = len(output_entries)
    args.output.write_text(json.dumps(receipt, sort_keys=True, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))
    # Diagnostics do not fail on genuine key mismatches: save the evidence.
    # Unsafe inputs, missing source, and incompatible provenance always fail.
    if errors:
        raise SystemExit("Source-backed key reconstruction incomplete")
    if metadata_differences:
        print("WARN: Python-vs-native Table metadata differences block canonical acceptance")
    print("Condition CACHE KEY PARITY ACCEPTED" if receipt["all_keys_verified"]
          else "Condition cache key parity remains unverified; no canonical promotion")

if __name__ == "__main__":
    main()
