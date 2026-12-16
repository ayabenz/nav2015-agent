#!/usr/bin/env python3
"""Verify standalone Rust source catalog against canonical Python NAV source parsing."""
import argparse
import hashlib
import json
import re
import time
import zipfile
from pathlib import Path

from nav_ai.analysis.parser import split_objects
PROC = re.compile(r'(?mi)^\\s*(?:(LOCAL)\\s+)?PROCEDURE\\s+(\"(?:[^\"]|\"\")+\"|[A-Za-z_@][\\w.]*)\\s*(?:@\\d+)?\\s*\\(')


def reference(source: Path):
    items = []
    def consume(name, data):
        decoded = data.decode("utf-8-sig", errors="replace")
        for match, block in split_objects(decoded):
            items.append({
                "object_type": match.group(1).title(),
                "object_id": int(match.group(2)),
                "object_name": match.group(3).strip(),
                "source_member": name,
                "source_sha256": hashlib.sha256(block.encode("utf-8")).hexdigest(),
                "procedures": [
                    {"name": m.group(2).strip('"').replace('""', '"'), "local": bool(m.group(1))}
                    for m in PROC.finditer(block)
                ]
            })
    if source.is_dir():
        for file in sorted(source.rglob("*.txt")):
            consume(str(file), file.read_bytes())
    elif source.suffix.lower() == ".zip":
        with zipfile.ZipFile(source) as archive:
            for name in sorted(archive.namelist()):
                if name.lower().endswith(".txt"):
                    consume(name, archive.read(name))
    else:
        consume(str(source), source.read_bytes())
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--rust-catalog", type=Path, required=True)
    ap.add_argument("--report", type=Path, required=True)
    args = ap.parse_args()
    begin = time.perf_counter()
    baseline = reference(args.source)
    seconds = time.perf_counter() - begin
    actual = json.loads(args.rust_catalog.read_text())["objects"]
    match = actual == baseline
    mismatches = []
    for i, (a,b) in enumerate(zip(actual, baseline)):
        if a != b:
            mismatches.append({"index":i,"rust":a,"python":b})
            if len(mismatches)>=5: break
    result = {
        "match": match,
        "source": str(args.source),
        "rust_count":len(actual),
        "python_count":len(baseline),
        "python_reference_seconds":round(seconds,3),
        "mismatches":mismatches,
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2)[:6000])
    if not match:
        raise SystemExit("Rust catalog differs from Python reference")


if __name__=="__main__":
    main()
