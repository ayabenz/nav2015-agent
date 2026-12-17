#!/usr/bin/env python3
"""Inspect pinned Codeunit 80 Python candidate ZIP against native Rust schema.

The comparison is deliberately fail-closed: missing Python reports, progress,
fingerprint and checkpoint fields are not silently normalized away.
"""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

REQUIRED_CANONICAL = (
    "candidate_metadata.json",
    "candidate_progress.json",
    "process_inventory.json",
    "process_inventory.md",
)


def read_canonical(folder: Path) -> dict[str, bytes]:
    found: dict[str, bytes] = {}

    def expand(payload: bytes, name: str, depth: int) -> None:
        if depth < 3 and zipfile.is_zipfile(__import__("io").BytesIO(payload)):
            with zipfile.ZipFile(__import__("io").BytesIO(payload)) as archive:
                for item in archive.infolist():
                    if not item.is_dir():
                        expand(archive.read(item), item.filename, depth + 1)
            return
        found[name] = payload

    for file in sorted(folder.rglob("*")):
        if not file.is_file():
            continue
        if file.suffix.lower() == ".zip":
            expand(file.read_bytes(), file.name, 0)
        else:
            found[file.relative_to(folder).as_posix()] = file.read_bytes()
    return found


def first_difference(expected, actual, path="$"):
    """First strict Python/Rust JSON difference, bounded to a single path."""
    if type(expected) is not type(actual):
        return {"path": path, "reason": "type", "python_type": type(expected).__name__,
                "rust_type": type(actual).__name__}
    if isinstance(expected, dict):
        for key in sorted(set(expected) | set(actual)):
            if key not in expected:
                return {"path": f"{path}.{key}", "reason": "unexpected_rust_field"}
            if key not in actual:
                return {"path": f"{path}.{key}", "reason": "missing_rust_field"}
            found = first_difference(expected[key], actual[key], f"{path}.{key}")
            if found:
                return found
    elif isinstance(expected, list):
        if len(expected) != len(actual):
            return {"path": path, "reason": "list_length",
                    "python_length": len(expected), "rust_length": len(actual)}
        for index, (a, b) in enumerate(zip(expected, actual)):
            found = first_difference(a, b, f"{path}[{index}]")
            if found:
                return found
    elif expected != actual:
        return {"path": path, "reason": "value",
                "python_sample": str(expected)[:120], "rust_sample": str(actual)[:120]}
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--canonical", type=Path, required=True)
    parser.add_argument("--native", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--emit-policy", action="store_true")
    args = parser.parse_args()
    canonical = read_canonical(args.canonical)
    if not canonical:
        raise SystemExit("Canonical artifact absent or empty: cannot compare")
    missing = [name for name in REQUIRED_CANONICAL if name not in canonical]
    if missing:
        raise SystemExit(f"Pinned canonical candidate missing required files: {missing}")
    meta = json.loads(canonical["candidate_metadata.json"])
    process = json.loads(canonical["process_inventory.json"])
    if meta.get("candidate_id") != "Codeunit 80":
        raise SystemExit(f"Wrong reference identity: {meta.get('candidate_id')!r}")
    canonical_policy = json.loads(canonical["objects/Codeunit_80.json"])
    if args.emit_policy:
        depth, nodes = canonical_policy.get("max_depth"), canonical_policy.get("max_nodes")
        if type(depth) is not int or type(nodes) is not int or depth < 0 or depth > 32 or nodes < 1 or nodes > 10_000:
            raise SystemExit("Canonical tracing policy missing or exceeds safe limits")
        print(json.dumps({"max_depth": depth, "max_nodes": nodes}, sort_keys=True))
        return
    if args.native is None or args.output is None:
        parser.error("--native and --output are required for a full comparison")
    native_path = args.native / "candidates" / "Codeunit_80.json"
    manifest = json.loads((args.native / "manifest.json").read_text())
    native = json.loads(native_path.read_text())
    if native.get("object") != "Codeunit 80" or manifest.get("candidate_count") != 1:
        raise SystemExit("Wrong native candidate identity")
    if hashlib.sha256(native_path.read_bytes()).hexdigest() != manifest["candidate_files"]["candidates/Codeunit_80.json"]:
        raise SystemExit("Native candidate digest mismatch")
    canonical_files = sorted(canonical)
    native_files = sorted(p.relative_to(args.native).as_posix() for p in args.native.rglob("*") if p.is_file())
    native_candidate_keys = sorted(native.keys())
    canonical_object = json.loads(canonical["objects/Codeunit_80.json"])
    preview_root=args.native / "canonical-preview"
    preview_manifest_path=preview_root / "preview-manifest.json"
    preview_report={"present":False,"checkpoint":{},"object":{},"unsupported":[]}
    if preview_manifest_path.is_file():
        native_preview_manifest=json.loads(preview_manifest_path.read_text())
        if (native_preview_manifest.get("canonical_equivalent") is not False
            or native_preview_manifest.get("complete_hardened_analysis") is not False):
            raise SystemExit("Native preview illegally claims canonical acceptance")
        if native_preview_manifest.get("candidate")!="Codeunit 80":
            raise SystemExit("Preview candidate identity mismatch")
        for path,expected in native_preview_manifest["file_sha256"].items():
            target=(preview_root / path).resolve()
            if not target.is_relative_to(preview_root.resolve()):
                raise SystemExit("Unsafe preview file path")
            if hashlib.sha256(target.read_bytes()).hexdigest()!=expected:
                raise SystemExit("Native preview artifact checksum mismatch")
        preview_report["present"]=True
        preview_report["unsupported"]=native_preview_manifest["missing_analysis_domains"]
        preview_checkpoint=json.loads((preview_root / "checkpoints/Codeunit_80.json").read_text())
        preview_object=json.loads((preview_root / "objects/Codeunit_80.json").read_text())
        # Branch effects are calculated from native IF/CASE source ASTs,
        # independently of the Python business-flow aggregate. Their counts
        # are diagnostic until the full condition cache and procedures match.
        condition_evidence_path=preview_root / "evidence/Codeunit_80_conditions.json"
        if condition_evidence_path.is_file():
            condition_evidence=json.loads(condition_evidence_path.read_text())
            if condition_evidence.get("candidate")!="Codeunit 80" or (
                    condition_evidence.get("canonical_equivalent") is not False):
                raise SystemExit("Native branch-effect evidence identity mismatch")
            expected_effects=canonical_object.get("process_summary", {}).get(
                "branch_effect_counts", {})
            actual_effects=condition_evidence.get("branch_effect_counts", {})
            if not isinstance(actual_effects,dict):
                raise SystemExit("Native branch effect counts invalid")
            # Compare source-backed native condition diagnostics directly with
            # every pinned canonical analyzed condition result. The native
            # preview remains noncanonical; never promote a partial match.
            pinned_conditions = json.loads(canonical["checkpoints/Codeunit_80.json"])[
                "condition_cache"]
            native_conditions = condition_evidence.get("computed", {})
            if not isinstance(native_conditions, dict):
                raise SystemExit("Rust diagnostic condition map invalid")
            shared_conditions = sorted(set(pinned_conditions) & set(native_conditions))
            exact_conditions = sum(
                native_conditions[node] == pinned_conditions[node].get("result")
                for node in shared_conditions)
            mismatches = [
                {"node": node, "first_difference": first_difference(
                    pinned_conditions[node].get("result"), native_conditions[node])}
                for node in shared_conditions[:30]
                if native_conditions[node] != pinned_conditions[node].get("result")
            ]
            preview_report["condition_result_diagnostics"] = {
                "python_cache_entries": len(pinned_conditions),
                "rust_diagnostic_entries": len(native_conditions),
                "common_nodes": len(shared_conditions),
                "exact_full_values": exact_conditions,
                "missing_python_nodes": len(set(pinned_conditions)-set(native_conditions)),
                "unexpected_rust_nodes": len(set(native_conditions)-set(pinned_conditions)),
                "first_differences": mismatches[:12],
                "canonical_equivalent": False,
            }
            preview_report["branch_effect_evidence"]={
                "native_computed_procedures":condition_evidence.get("computed_procedures"),
                "canonical_analyzed_procedures":canonical_object.get("condition_analysis_count"),
                "native_counts":actual_effects,
                "python_counts":expected_effects,
                "differing_actions":[
                    {"action":action,"python":expected_effects.get(action,0),
                     "rust":actual_effects.get(action,0)}
                    for action in sorted(set(actual_effects)|set(expected_effects))
                    if actual_effects.get(action,0)!=expected_effects.get(action,0)
                ],
                "counts_exact":actual_effects==expected_effects,
                "canonical_equivalent":False,
            }

        source_checkpoint=json.loads(canonical["checkpoints/Codeunit_80.json"])
        expected_procedures = canonical_object.get("procedures", [])
        observed_procedures = preview_object.get("procedures", [])
        source_fields = ("node","object_node","procedure","depth","call_path",
                         "source","is_local","source_line_start","source_line_end",
                         "table_usage")
        per_field = {}
        if isinstance(observed_procedures,list) and isinstance(expected_procedures,list):
            by_node = {row["node"]:row for row in observed_procedures
                       if isinstance(row,dict) and isinstance(row.get("node"),str)}
            expected_by_node = {row["node"]:row for row in expected_procedures
                                if isinstance(row,dict) and isinstance(row.get("node"),str)}
            for field in source_fields:
                same = [node for node in by_node.keys() & expected_by_node.keys()
                        if field in by_node[node] and by_node[node][field] == expected_by_node[node].get(field)]
                differing = [node for node in by_node.keys() & expected_by_node.keys()
                             if field in by_node[node] and by_node[node][field] != expected_by_node[node].get(field)]
                missing_field = sorted(
                    node for node in by_node.keys() & expected_by_node.keys()
                    if field not in by_node[node])
                per_field[field] = {"matching_procedures":len(same),
                                    "differing_procedures":len(differing),
                                    "missing_field_procedures":len(missing_field),
                                    "missing_examples":missing_field[:15],
                                    "difference_examples":sorted(differing)[:15]}
            preview_report["source_procedure_projection"] = {
                "present":True, "native_procedure_count":len(observed_procedures),
                "canonical_procedure_count":len(expected_procedures),
                "missing_procedure_nodes":sorted(set(expected_by_node)-set(by_node))[:25],
                "fields":per_field, "canonical_equivalent":False,
            }
        for kind,expected,actual in (
            ("checkpoint",source_checkpoint,preview_checkpoint),
            ("object",canonical_object,preview_object),
        ):
            matching=sorted(key for key in actual if key in expected and actual[key]==expected[key])
            differing=sorted(key for key in actual if key in expected and actual[key]!=expected[key])
            missing=sorted(set(expected)-set(actual))
            unexpected=sorted(set(actual)-set(expected))
            preview_report[kind]={
                "matching_fields":matching,
                "differing_fields":differing,
                "missing_fields":missing,
                "unexpected_fields":unexpected,
                "matching_field_count":len(matching),
                "canonical_field_count":len(expected),
                "exact":not differing and not missing and not unexpected,
            }
    
    # Independently verify source-derived Rust procedure and interprocedural
    # diagnostic receipts, rather than treating raw sidecars as parity proof.
    native_diagnostic_report = {
        "present": False,
        "source_procedure_count": 0,
        "canonical_procedure_count": len(canonical_object.get("procedures", [])),
        "matched_procedure_nodes": 0,
        "missing_procedure_nodes": [],
        "extra_procedure_nodes": [],
        "resolved_source_count": 0,
        "missing_source_count": 0,
        "analysis_error_count": 0,
        "canonical_equivalent": False,
    }
    evidence_root = args.native / "native-evidence"
    evidence_manifest = evidence_root / "manifest.json"
    if evidence_manifest.is_file():
        evidence_receipt = json.loads(evidence_manifest.read_text())
        if evidence_receipt.get("candidate") != "Codeunit 80":
            raise SystemExit("Native diagnostic candidate identity mismatch")
        if (evidence_receipt.get("canonical_equivalent") is not False or
                evidence_receipt.get("complete_hardened_analysis") is not False):
            raise SystemExit("Native diagnostic improperly claims canonical acceptance")
        hashes = evidence_receipt.get("file_sha256")
        if not isinstance(hashes, dict) or set(hashes) != {
            "Codeunit_80_procedures.json", "Codeunit_80_effects.json"
        }:
            raise SystemExit("Native diagnostic receipt must enumerate both sidecars")
        for filename, expected_hash in hashes.items():
            if hashlib.sha256((evidence_root / filename).read_bytes()).hexdigest() != expected_hash:
                raise SystemExit(f"Native diagnostic SHA256 mismatch: {filename}")
        details = json.loads((evidence_root / "Codeunit_80_procedures.json").read_text())
        effects = json.loads((evidence_root / "Codeunit_80_effects.json").read_text())
        if details.get("candidate") != "Codeunit 80" or effects.get("candidate") != "Codeunit 80":
            raise SystemExit("Native procedure/effects diagnostic identity mismatch")
        canonical_procedures = canonical_object.get("procedures", [])
        native_procedures = details.get("procedures", [])
        if not isinstance(native_procedures, list) or not isinstance(canonical_procedures, list):
            raise SystemExit("Invalid procedure evidence arrays")
        python_nodes = {row["node"] for row in canonical_procedures
                        if isinstance(row, dict) and isinstance(row.get("node"), str)}
        rust_nodes = {row["node"] for row in native_procedures
                      if isinstance(row, dict) and isinstance(row.get("node"), str)}
        if len(rust_nodes) != len(native_procedures):
            raise SystemExit("Duplicate/invalid native procedure node identity")
        py_by_node = {row["node"]: row for row in canonical_procedures
                      if isinstance(row, dict) and isinstance(row.get("node"), str)}
        rust_by_node = {row["node"]: row for row in native_procedures
                        if isinstance(row, dict) and isinstance(row.get("node"), str)}
        source_line_disagreements = [
            {"node": node, "field": field, "canonical": py_by_node[node].get(field),
             "rust": rust_by_node[node].get(field)}
            for node in sorted(python_nodes & rust_nodes)
            for field in ("source_line_start", "source_line_end")
            if py_by_node[node].get(field) != rust_by_node[node].get(field)
        ]
        source_local_disagreements = [
            {"node": node, "canonical": py_by_node[node].get("is_local"),
             "rust": rust_by_node[node].get("source_local")}
            for node in sorted(python_nodes & rust_nodes)
            if py_by_node[node].get("is_local") != rust_by_node[node].get("source_local")
        ]
        source_path_disagreements = [
            {"node": node, "canonical": py_by_node[node].get("source", {}).get("source_path"),
             "rust": rust_by_node[node].get("source_path")}
            for node in sorted(python_nodes & rust_nodes)
            if py_by_node[node].get("source", {}).get("source_path") !=
               rust_by_node[node].get("source_path")
        ]
        source_descriptor_disagreements = []
        for node in sorted(python_nodes & rust_nodes):
            expected_source = py_by_node[node].get("source", {})
            actual_source = rust_by_node[node].get("source_public") or {}
            if expected_source == actual_source:
                continue
            mismatched_keys = sorted(
                key for key in set(expected_source) | set(actual_source)
                if expected_source.get(key) != actual_source.get(key))
            difference = {"node":node, "different_fields":mismatched_keys}
            for key in ("source_label","object_line_offset","object_name","status"):
                if key in mismatched_keys:
                    difference[key] = {
                        "canonical":str(expected_source.get(key))[:120],
                        "rust":str(actual_source.get(key))[:120]}
            if "procedures" in mismatched_keys:
                expected_entries = expected_source.get("procedures", {})
                actual_entries = actual_source.get("procedures", {})
                if isinstance(expected_entries,dict) and isinstance(actual_entries,dict):
                    difference["procedure_count"] = {
                        "canonical":len(expected_entries),"rust":len(actual_entries)}
                    difference["procedure_difference_examples"] = sorted(
                        key for key in set(expected_entries) | set(actual_entries)
                        if expected_entries.get(key) != actual_entries.get(key))[:5]
            source_descriptor_disagreements.append(difference)
        verified_source_cache = details.get("source_parse_cache_evidence", {})
        python_local_cache = json.loads(canonical["checkpoints/Codeunit_80.json"]).get(
            "local_analysis_cache", {})
        if not isinstance(verified_source_cache, dict) or not isinstance(python_local_cache, dict):
            raise SystemExit("Invalid Python or Rust source_parse cache object")
        verified_var_local_cache = details.get("var_local_cache_evidence", {})
        if not isinstance(verified_var_local_cache, dict):
            raise SystemExit("Invalid Rust var_local evidence")
        verified_direct_cache = details.get("direct_binding_cache_evidence", {})
        if not isinstance(verified_direct_cache, dict):
            raise SystemExit("Invalid native direct_binding evidence")
        verified_filter_cache = details.get("filter_local_cache_evidence", {})
        if not isinstance(verified_filter_cache, dict):
            raise SystemExit("Invalid native filter_local evidence")
        # Diagnose whether the Rust filter_local key differences arise from
        # missing Table metadata scope rather than source/CFG/variable parsing.
        # Python's resolved table dependencies are the acceptance baseline;
        # Rust's reached Table context is independent, never copied from it.
        table_context = details.get("table_context_evidence")
        if table_context is not None and not isinstance(table_context, dict):
            raise SystemExit("Invalid native Table context diagnostic")
        table_context = table_context or {}
        python_dependencies = canonical_object.get("table_dependencies", [])
        expected_table_nodes = {
            row["object_node"] for row in python_dependencies
            if isinstance(row, dict) and isinstance(row.get("object_node"), str)
        }
        rust_loaded_tables = {
            f"Table {identifier}" for identifier in table_context.get("tables", {})
        }
        rust_required_tables = {
            f"Table {identifier}" for identifier in
            table_context.get("required_source_declaration_ids", [])
        }
        native_diagnostic_report["table_context_parity"] = {
            "expected_table_dependencies": len(expected_table_nodes),
            "rust_loaded_tables": len(rust_loaded_tables),
            "rust_required_table_declarations": len(rust_required_tables),
            "missing_dependency_examples": sorted(
                expected_table_nodes - rust_required_tables)[:30],
            "unexpected_declaration_examples": sorted(
                rust_required_tables - expected_table_nodes)[:30],
            "missing_table_metadata_examples": sorted(
                expected_table_nodes - rust_loaded_tables)[:30],
            "loaded_metadata_names_exact": rust_loaded_tables == expected_table_nodes,
            "required_declarations_cover_dependencies":
                expected_table_nodes <= rust_required_tables,
            "coverage_complete": table_context.get(
                "table_dependency_coverage_complete") is True,
            "canonical_equivalent": False,
        }
        filter_shared = set(verified_filter_cache) & set(python_local_cache)
        filter_equal = {key for key in filter_shared
                        if verified_filter_cache[key] == python_local_cache[key]}
        filter_extra = sorted(set(verified_filter_cache) - set(python_local_cache))
        filter_mismatch = sorted(filter_shared - filter_equal)
        direct_shared = set(verified_direct_cache) & set(python_local_cache)
        direct_equal = {key for key in direct_shared
                        if verified_direct_cache[key] == python_local_cache[key]}
        direct_extra = sorted(set(verified_direct_cache) - set(python_local_cache))
        direct_mismatch = sorted(direct_shared - direct_equal)
        def first_direct_difference(expected, observed, path="$"):
            if type(expected) is not type(observed):
                return {"path":path,"reason":"type","python":repr(expected)[:180],"rust":repr(observed)[:180]}
            if isinstance(expected,dict):
                for key in list(expected)+[key for key in observed if key not in expected]:
                    if key not in expected or key not in observed:
                        return {"path":f"{path}.{key}","reason":"missing_key",
                                "python_present":key in expected,"rust_present":key in observed}
                    diff=first_direct_difference(expected[key],observed[key],f"{path}.{key}")
                    if diff:return diff
            elif isinstance(expected,list):
                if len(expected)!=len(observed):
                    return {"path":path,"reason":"length","python":len(expected),"rust":len(observed)}
                for i,(a,b) in enumerate(zip(expected,observed)):
                    diff=first_direct_difference(a,b,f"{path}[{i}]")
                    if diff:return diff
            elif expected!=observed:
                return {"path":path,"reason":"value",
                        "python":str(expected)[:180],"rust":str(observed)[:180]}
            return None
        direct_mismatch_details=[
            {"cache_key":key,
             "callee":python_local_cache[key].get("callee"),
             "first_difference":first_direct_difference(python_local_cache[key],verified_direct_cache[key]),
             "python_calls":len(python_local_cache[key].get("call_sites",[])),
             "rust_calls":len(verified_direct_cache[key].get("call_sites",[])),
             # Surface the actual missing receiver/line/argument signatures.
             # A count-only difference cannot distinguish a missed C/AL call
             # from a receiver type lookup or an incorrectly masked call.
             "python_only_sites":[site for site in python_local_cache[key].get("call_sites",[])
                                  if site not in verified_direct_cache[key].get("call_sites",[])][:12],
             "rust_only_sites":[site for site in verified_direct_cache[key].get("call_sites",[])
                                if site not in python_local_cache[key].get("call_sites",[])][:12]}
            for key in direct_mismatch
        ]
        var_shared = set(verified_var_local_cache) & set(python_local_cache)
        var_equal = {key for key in var_shared
                     if verified_var_local_cache[key] == python_local_cache[key]}
        var_differing = sorted(var_shared - var_equal)
        var_extra = sorted(set(verified_var_local_cache) - set(python_local_cache))
        cache_shared = set(verified_source_cache) & set(python_local_cache)
        cache_equal = {key for key in cache_shared
                       if verified_source_cache[key] == python_local_cache[key]}
        cache_differing = sorted(cache_shared - cache_equal)
        cache_extra = sorted(set(verified_source_cache) - set(python_local_cache))
        if details.get("resolved_count") != sum(
            row.get("source_status") == "resolved" for row in native_procedures):
            raise SystemExit("Native resolved procedure count inconsistent")
        native_diagnostic_report.update({
            "present": True,
            "source_procedure_count": len(native_procedures),
            "matched_procedure_nodes": len(python_nodes & rust_nodes),
            "missing_procedure_nodes": sorted(python_nodes - rust_nodes)[:40],
            "extra_procedure_nodes": sorted(rust_nodes - python_nodes)[:40],
            "resolved_source_count": details["resolved_count"],
            "missing_source_count": details["missing_source_count"],
            "analysis_error_count": details["analysis_error_count"],
            "procedure_source_line_exact": not source_line_disagreements,
            "source_line_disagreement_count": len(source_line_disagreements),
            "source_line_disagreement_examples": source_line_disagreements[:25],
            "source_local_disagreement_count": len(source_local_disagreements),
            "source_local_disagreement_examples": source_local_disagreements[:25],
            "source_path_disagreement_count": len(source_path_disagreements),
            "source_path_disagreement_examples": source_path_disagreements[:25],
            "source_descriptor_disagreement_count": len(source_descriptor_disagreements),
            "source_descriptor_disagreement_examples": source_descriptor_disagreements[:25],
            "source_provenance_resolved_count": details.get("provenance_resolved_count"),
            "source_provenance_unresolved_objects": details.get("provenance_unresolved_objects"),
            "filter_local_entries":len(verified_filter_cache),
            "filter_local_shared_keys":len(filter_shared),
            "filter_local_exact_values":len(filter_equal),
            "filter_local_mismatched_values":len(filter_mismatch),
            "filter_local_mismatch_examples":filter_mismatch[:25],
            "filter_local_unexpected_keys":len(filter_extra),
            "filter_local_unexpected_examples":filter_extra[:25],
            "filter_local_incomplete_table_context":details.get("filter_local_incomplete_table_context"),
            "filter_local_missing_sources":details.get("filter_local_missing_sources"),
            "direct_binding_entries":len(verified_direct_cache),
            "direct_binding_shared_keys":len(direct_shared),
            "direct_binding_exact_values":len(direct_equal),
            "direct_binding_mismatched_values":len(direct_mismatch),
            "direct_binding_mismatch_examples":direct_mismatch[:25],
            "direct_binding_detailed_differences":direct_mismatch_details[:25],
            "direct_binding_unexpected_keys":len(direct_extra),
            "direct_binding_unexpected_examples":direct_extra[:25],
            "direct_binding_unresolved_count":details.get("direct_binding_unresolved_count"),
            "var_local_no_var_entries":len(verified_var_local_cache),
            "var_local_shared_keys":len(var_shared),
            "var_local_exact_values":len(var_equal),
            "var_local_differing_values":len(var_differing),
            "var_local_difference_examples":var_differing[:25],
            "var_local_unexpected_keys":len(var_extra),
            "var_local_unexpected_examples":var_extra[:25],
            "var_local_unsupported_var_formals":details.get("var_local_unsupported_var_formals"),
            "source_parse_cache_entries": len(verified_source_cache),
            "source_parse_cache_shared_keys": len(cache_shared),
            "source_parse_cache_exact_values": len(cache_equal),
            "source_parse_cache_mismatched_values": len(cache_differing),
            "source_parse_cache_mismatch_examples": cache_differing[:25],
            "source_parse_cache_unexpected_key_count": len(cache_extra),
            "source_parse_cache_unexpected_key_examples": cache_extra[:25],
            "native_procedures_with_cfg": sum(isinstance(row.get("cfg"), dict)
                                               for row in native_procedures),
            "native_procedures_with_lineage": sum(bool(row.get("field_lineage"))
                                                 for row in native_procedures),
            "native_procedures_with_call_effects": sum(bool(row.get("cross_object_call_effects"))
                                                      for row in native_procedures),
            "effect_sidecar_has_cross_object_data": isinstance(
                effects.get("cross_object_effects"), dict),
            "canonical_equivalent": False,
        })
    native_trace = native.get("procedure_trace")
    if not isinstance(native_trace, dict):
        raise SystemExit("Native Codeunit 80 procedure trace missing: graph parity not measurable")
    canonical_edges = canonical_object.get("call_edges", [])
    def canonical_edge_semantics(edges):
        from collections import Counter
        keys=("src","dst","src_depth","dst_depth","tree_edge")
        return Counter(tuple(edge.get(key) for key in keys)
                       for edge in edges if isinstance(edge,dict))

    native_edges = native_trace.get("edges", [])
    indexed_trace=native.get("indexed_trace")
    indexed_edges=[]
    if isinstance(indexed_trace,dict):
        indexed_edges=[{"src":src,"dst":dst} for src,dst in indexed_trace.get("edges",[]) if isinstance(src,str) and isinstance(dst,str)]
    if not isinstance(canonical_edges, list) or not isinstance(native_edges, list):
        raise SystemExit("Invalid call graph array contract")
    from collections import Counter
    def edge_counts(values):
        return Counter(
            (entry.get("src"), entry.get("dst"))
            for entry in values
            if isinstance(entry, dict)
            and isinstance(entry.get("src"), str)
            and isinstance(entry.get("dst"), str)
        )
    expected_edges = edge_counts(canonical_edges)
    observed_edges = edge_counts(native_edges)
    matched_edges = expected_edges & observed_edges
    matched_edge_count = sum(matched_edges.values())
    missing_edges = list((expected_edges - observed_edges).elements())
    additional_edges = list((observed_edges - expected_edges).elements())
    graph_edge_equal = not missing_edges and not additional_edges

    canonical_checkpoint = json.loads(canonical["checkpoints/Codeunit_80.json"])
    native_checkpoint = json.loads((args.native / "checkpoints" / "Codeunit_80.json").read_text())
    # Strict, full-value comparison of Python condition_cache keyed per node.
    # A missing Rust analyzed result is missing coverage, never a cache hit.
    reference_condition = canonical_checkpoint.get("condition_cache", {})
    native_condition = native_checkpoint.get("condition_cache", {})
    if not isinstance(reference_condition, dict) or not isinstance(native_condition, dict):
        raise SystemExit("Invalid condition_cache checkpoint schema")
    condition_nodes = set(reference_condition) | set(native_condition)
    matched_condition_nodes = {node for node in condition_nodes
                               if node in reference_condition and node in native_condition
                               and native_condition[node] == reference_condition[node]}
    differing_condition_nodes = sorted(
        node for node in condition_nodes
        if node in reference_condition and node in native_condition
        and native_condition[node] != reference_condition[node])
    condition_cache_comparison = {
        "canonical_entries":len(reference_condition),
        "rust_entries":len(native_condition),
        "exact_full_values":len(matched_condition_nodes),
        "missing_nodes":sorted(set(reference_condition)-set(native_condition))[:30],
        "missing_count":len(set(reference_condition)-set(native_condition)),
        "unexpected_nodes":sorted(set(native_condition)-set(reference_condition))[:30],
        "unexpected_count":len(set(native_condition)-set(reference_condition)),
        "differing_nodes":differing_condition_nodes[:30],
        "differing_count":len(differing_condition_nodes),
        "exact":len(reference_condition)==len(native_condition)==len(matched_condition_nodes),
    }
    def shape(value, depth=0):
        """Bounded structural schema, never serialize full canonical trace payload."""
        if depth >= 3:
            return type(value).__name__
        if isinstance(value, dict):
            return {key: shape(item, depth + 1) for key, item in list(sorted(value.items()))[:20]}
        if isinstance(value, list):
            return {"type": "list", "length": len(value), "element": shape(value[0], depth + 1) if value else None}
        return type(value).__name__

    canonical_semantic_shapes = {
        name: shape(canonical_object.get(name))
        for name in (
            "call_edges", "procedures", "business_flow",
            "interprocedural_analysis", "interprocedural_filter_analysis",
            "traversal_checkpoint", "semantics", "origin_transitions",
        )
        if name in canonical_object
    }
    canonical_checkpoint_shapes = {
        name: shape(canonical_checkpoint.get(name))
        for name in ("frontier", "parent_by_node", "depth_by_node", "condition_cache", "local_analysis_cache")
        if name in canonical_checkpoint
    }
    canonical_object_keys = sorted(canonical_object) if isinstance(canonical_object, dict) else []
    canonical_checkpoint_keys = sorted(canonical_checkpoint) if isinstance(canonical_checkpoint, dict) else []
    native_checkpoint_keys = sorted(native_checkpoint) if isinstance(native_checkpoint, dict) else []
    canonical_trace_keys = sorted(process.keys())
    # Canonical progress, inventory and checkpoints have no corresponding
    # native files. Structure is not equivalent merely because digests agree.
    missing_native = [name for name in REQUIRED_CANONICAL if name not in native_files]
    shared_files = sorted(set(canonical_files).intersection(native_files))
    shared_file_digests = {
        name: {
            "canonical_sha256": hashlib.sha256(canonical[name]).hexdigest(),
            "native_sha256": hashlib.sha256((args.native / name).read_bytes()).hexdigest(),
        }
        for name in shared_files
    }
    required_checkpoint_fields = ("identity", "start", "requested_max_depth", "node_budget")
    checkpoints_with_complete_contract = sum(
        all(field in json.loads(canonical[name]) for field in required_checkpoint_fields)
        for name in canonical_files
        if name.startswith("checkpoints/") and name.endswith(".json")
    )
    native_matches_canonical_paths = (
        not missing_native
        and set(canonical_files) == set(native_files)
        and all(d["canonical_sha256"] == d["native_sha256"] for d in shared_file_digests.values())
    )
    checkpoint_files = [name for name in canonical_files if name.startswith("checkpoints/")]
    missing_native_checkpoint_contract = any("identity" not in json.loads(canonical[name]) for name in checkpoint_files if name.endswith(".json"))
    report = {
        "comparison_performed": True,
        "python_canonical_run": 49839514020,
        "candidate": "Codeunit 80",
        "canonical_equivalent": native_matches_canonical_paths and manifest["canonical_equivalent"] is True,
        "native_canonical_preview":preview_report,
        "condition_cache_full_value_parity":condition_cache_comparison,
        "native_procedure_diagnostics":native_diagnostic_report,
        "contract_equivalent": native_matches_canonical_paths,
        "shared_file_digests": shared_file_digests,
        "canonical_complete_checkpoint_contracts": checkpoints_with_complete_contract,
        "canonical_fingerprints": {
            "global_analysis_fingerprint": meta.get("global_analysis_fingerprint"),
            "analysis_fingerprint": meta.get("analysis_fingerprint"),
            "semantic_fingerprint": meta.get("semantic_fingerprint"),
        },
        "native_source_sha256": manifest.get("source_sha256"),
        "canonical_source_files": canonical_files,
        "native_source_files": native_files,
        "missing_native_contract_files": missing_native,
        "canonical_checkpoint_count": len(checkpoint_files),
        "native_checkpoint_count": len([name for name in native_files if name.startswith("checkpoints/")]),
        "canonical_trace_top_level_keys": canonical_trace_keys,
        "native_candidate_top_level_keys": native_candidate_keys,
        "canonical_object_top_level_keys": canonical_object_keys,
        "canonical_trace_policy": {
            "max_depth": canonical_object.get("max_depth"),
            "max_nodes": canonical_object.get("max_nodes"),
            "completed_depth": canonical_object.get("completed_depth"),
            "visited_node_count": canonical_object.get("visited_node_count"),
            "edge_count": canonical_object.get("edge_count"),
        },
        "indexed_graph_parity": {
            "node_depth_equal": isinstance(indexed_trace,dict) and
                indexed_trace.get("depths",{})==canonical_checkpoint.get("depth_by_node",{}),
            "parent_by_node_equal": isinstance(indexed_trace,dict) and
                indexed_trace.get("parents",{})==canonical_checkpoint.get("parent_by_node",{}),
            "expanded_nodes_equal": isinstance(indexed_trace,dict) and
                indexed_trace.get("expanded",[])==canonical_checkpoint.get("expanded_nodes",[]),
            "frontier_equal": isinstance(indexed_trace,dict) and
                indexed_trace.get("frontier",[])==canonical_checkpoint.get("frontier",[]),
            "completed_depth_equal": isinstance(indexed_trace,dict) and
                indexed_trace.get("completed_depth")==canonical_checkpoint.get("completed_depth"),
            "truncated_equal": isinstance(indexed_trace,dict) and
                indexed_trace.get("truncated")==canonical_checkpoint.get("truncated"),
            "full_call_edge_semantics_equal": isinstance(indexed_trace,dict) and
                canonical_edge_semantics(indexed_trace.get("call_edges",[]))==
                canonical_edge_semantics(canonical_edges),
            "full_call_edge_semantics_missing": sum((
                canonical_edge_semantics(canonical_edges)-
                canonical_edge_semantics(indexed_trace.get("call_edges",[]) if isinstance(indexed_trace,dict) else [])
            ).values()),
            "full_call_edge_semantics_extra": sum((
                canonical_edge_semantics(indexed_trace.get("call_edges",[]) if isinstance(indexed_trace,dict) else [])-
                canonical_edge_semantics(canonical_edges)
            ).values()),
            "missing_edge_examples": list((edge_counts(canonical_edges) - edge_counts(indexed_edges)).elements())[:30],
            "extra_edge_examples": list((edge_counts(indexed_edges) - edge_counts(canonical_edges)).elements())[:100],
            "missing_node_examples": sorted(
                set(canonical_checkpoint.get("depth_by_node",{})) -
                set(indexed_trace.get("depths",{}))
            )[:40] if isinstance(indexed_trace,dict) else [],
            "extra_node_examples": sorted(
                set(indexed_trace.get("depths",{})) -
                set(canonical_checkpoint.get("depth_by_node",{}))
            )[:40] if isinstance(indexed_trace,dict) else [],
            "source_object_count":native.get("indexed_source_object_count"),
            "node_count":len(indexed_trace.get("depths",{})) if isinstance(indexed_trace,dict) else 0,
            "edge_count":len(indexed_edges),
            "matched_edges":sum((edge_counts(canonical_edges) & edge_counts(indexed_edges)).values()),
            "missing_edges":sum((edge_counts(canonical_edges) - edge_counts(indexed_edges)).values()),
            "extra_edges":sum((edge_counts(indexed_edges) - edge_counts(canonical_edges)).values()),
            "exact":edge_counts(canonical_edges)==edge_counts(indexed_edges),
            "completed_depth":indexed_trace.get("completed_depth") if isinstance(indexed_trace,dict) else None,
            "truncated":indexed_trace.get("truncated") if isinstance(indexed_trace,dict) else None,
        },
        "call_graph_parity": {
            "canonical_edge_count": len(canonical_edges),
            "native_edge_count": len(native_edges),
            "canonical_node_count": canonical_object.get("visited_node_count"),
            "native_node_count": len(native_trace.get("nodes", {})),
            "native_max_depth": native_trace.get("max_depth"),
            "native_max_nodes": native_trace.get("max_nodes"),
            "policy_equal": (native_trace.get("max_depth") == canonical_object.get("max_depth")
                             and native_trace.get("max_nodes") == canonical_object.get("max_nodes")),
            "matched_edges": matched_edge_count,
            "missing_edges": len(missing_edges),
            "additional_edges": len(additional_edges),
            "missing_edge_examples": missing_edges[:20],
            "additional_edge_examples": additional_edges[:20],
            "edge_identity_exact": graph_edge_equal,
            "native_truncated": native_trace.get("truncated"),
            "native_unresolved_calls": len(native_trace.get("unresolved", [])),
        },
        "canonical_semantic_shapes": canonical_semantic_shapes,
        "canonical_checkpoint_shapes": canonical_checkpoint_shapes,
        "canonical_checkpoint_top_level_keys": canonical_checkpoint_keys,
        "native_checkpoint_top_level_keys": native_checkpoint_keys,
        "missing_canonical_object_keys_in_native_candidate": sorted(set(canonical_object_keys) - set(native_candidate_keys)),
        "missing_canonical_checkpoint_keys_in_native": sorted(set(canonical_checkpoint_keys) - set(native_checkpoint_keys)),
        "canonical_has_global_fingerprint": isinstance(meta.get("global_analysis_fingerprint"), str),
        "canonical_checkpoint_identity_unavailable": missing_native_checkpoint_contract,
        "native_explicit_noncanonical": manifest["canonical_equivalent"] is False and native["canonical_equivalent"] is False,
        "source_identity_equal": None,
        "not_compared": [
            "Full Python call-graph nodes/edges versus Rust native receiver evidence",
            "Canonical checkpoint/provenance and Rust native checkpoint field-by-field",
            "Global analysis and remaining 784 candidate outputs",
        ],
    }
    # This gate is intentionally never promoted while canonical output
    # contract is absent. The result is a concrete incompatibility receipt.
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("Compared Python candidate artifact and native Rust candidate; canonical-equivalent:", report["canonical_equivalent"])
    print("Missing native canonical files:", missing_native)


if __name__ == "__main__":
    main()
