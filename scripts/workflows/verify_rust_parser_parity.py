#!/usr/bin/env python3
"""Cross-language, exact JSON-value parity for Rust NAV parser 0.3.1.

This is a hard gate for local_analysis_cache: parser structural similarity or
matching procedure counts alone are not acceptable as cache equality.
"""
from __future__ import annotations
import argparse
import json
import subprocess
import tempfile
import zipfile
from pathlib import Path

from nav_ai.analysis.parser import OBJECT_RE, parse_nav_text, split_objects


def first_difference(expected, observed, path="$"):
    if type(expected) is not type(observed):
        return {"path": path, "reason": "type", "expected": type(expected).__name__,
                "observed": type(observed).__name__}
    if isinstance(expected, dict):
        for key in expected:
            if key not in observed:
                return {"path": f"{path}.{key}", "reason": "missing_key"}
            mismatch = first_difference(expected[key], observed[key], f"{path}.{key}")
            if mismatch:
                return mismatch
        for key in observed:
            if key not in expected:
                return {"path": f"{path}.{key}", "reason": "extra_key"}
    elif isinstance(expected, list):
        if len(expected) != len(observed):
            return {"path": path, "reason": "list_length",
                    "expected": len(expected), "observed": len(observed)}
        for index, (lhs, rhs) in enumerate(zip(expected, observed)):
            mismatch = first_difference(lhs, rhs, f"{path}[{index}]")
            if mismatch:
                return mismatch
    elif expected != observed:
        return {"path": path, "reason": "value",
                "expected": str(expected)[:120], "observed": str(observed)[:120]}
    return None


def load_targets(source_zip: Path, wanted):
    found = {}
    with zipfile.ZipFile(source_zip) as archive:
        for member in sorted(archive.namelist()):
            if not member.lower().endswith(".txt"):
                continue
            raw = archive.read(member).decode("utf-8-sig", errors="replace")
            normalized = raw.replace("\r\n", "\n").replace("\r", "\n")
            for match, source in split_objects(normalized):
                header = OBJECT_RE.match(match.group(0).strip())
                if not header:
                    continue
                key = (header.group(1).casefold(), int(header.group(2)))
                if key in wanted:
                    found.setdefault(key, []).append((source, f"{source_zip}!{member}"))
            if all(key in found for key in wanted):
                break
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, type=Path)
    ap.add_argument("--rust-bin", required=True, type=Path)
    ap.add_argument("--report", required=True, type=Path)
    args = ap.parse_args()
    targets = {("codeunit", 80), ("table", 36), ("table", 37)}
    found = load_targets(args.source, targets)
    rows = []
    with tempfile.TemporaryDirectory(prefix="nav-parser-parity-") as workdir:
        root = Path(workdir)
        for key in sorted(targets):
            matches = found.get(key, [])
            if not matches:
                rows.append({"object": f"{key[0]} {key[1]}",
                             "status": "source_not_available"})
                continue
            if len(matches) != 1:
                rows.append({"object": f"{key[0]} {key[1]}",
                             "status": "ambiguous_source", "count": len(matches)})
                continue
            source, label = matches[0]
            text = root / f"{key[0]}-{key[1]}.txt"
            output = root / f"{key[0]}-{key[1]}.json"
            text.write_text(source, encoding="utf-8")
            canonical = parse_nav_text(source, label)
            subprocess.run([str(args.rust_bin.resolve()), "parse-nav-source",
                            str(text), label, "--output", str(output)], check=True)
            rust = json.loads(output.read_text(encoding="utf-8"))
            difference = first_difference(canonical, rust)
            # Python cache fingerprints use insertion-preserving json.dumps,
            # not normalized JSON-value equality or sorted map fingerprints.
            serialized = root / f"{key[0]}-{key[1]}.python-dumps"
            subprocess.run([str(args.rust_bin.resolve()), "python-json-value",
                            str(output), "--output", str(serialized)], check=True)
            python_dump = json.dumps(canonical, ensure_ascii=False, default=str)
            rust_dump = serialized.read_text(encoding="utf-8")
            serialization_exact = python_dump == rust_dump
            if difference is None and not serialization_exact:
                mismatch_offset = next((i for i, (lhs, rhs) in enumerate(
                    zip(python_dump, rust_dump)) if lhs != rhs),
                    min(len(python_dump),len(rust_dump)))
                difference = {"path": "$", "reason": "python_json_insertion_order",
                              "character_offset": mismatch_offset,
                              "python_excerpt": python_dump[max(0,mismatch_offset-50):mismatch_offset+100],
                              "rust_excerpt": rust_dump[max(0,mismatch_offset-50):mismatch_offset+100]}
            rows.append({"object": f"{key[0]} {key[1]}",
                         "status": "exact" if difference is None else "mismatch",
                         "value_exact": first_difference(canonical,rust) is None,
                         "python_json_byte_exact": serialization_exact,
                         "first_difference": difference,
                         "canonical_procedure_count": len(canonical["procedures"]),
                         "rust_procedure_count": len(rust.get("procedures", []))})
    summary = {
        "schema_version": 1,
        "source": str(args.source),
        "parser_version": "0.3.1",
        "targets": rows,
        "exact_count": sum(row["status"] == "exact" for row in rows),
        "mismatch_count": sum(row["status"] == "mismatch" for row in rows),
        "source_unavailable_count": sum(row["status"] == "source_not_available" for row in rows),
        "canonical_equivalent": False,  # parser parity is not whole Hardened acceptance
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True))
    if summary["mismatch_count"]:
        raise SystemExit("Rust NAV parser diverges from Python 0.3.1")
    if not any(row["object"] == "codeunit 80" and row["status"] == "exact" for row in rows):
        raise SystemExit("No exact Codeunit 80 parser reference available")


if __name__ == "__main__":
    main()
