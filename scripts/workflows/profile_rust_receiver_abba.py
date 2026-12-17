#!/usr/bin/env python3
"""ABBA whole-process receiver CALL scanning; one extracted real Codeunit 80 source."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import statistics
import subprocess
import sys
import tempfile
import time

from verify_rust_receiver_calls import CALL, source_block


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source", required=True, type=Path)
    p.add_argument("--rust", required=True, type=Path)
    p.add_argument("--output", required=True, type=Path)
    p.add_argument("--rounds", type=int, default=3)
    args = p.parse_args()
    if args.rounds < 1:
        raise ValueError("rounds must be positive")
    text = source_block(args.source, "Codeunit", 80)
    calls = [
        {"receiver": m.group(1), "method": m.group(2),
         "byte_offset": len(text[:m.start()].encode("utf-8"))}
        for m in CALL.finditer(text)
    ]
    expected = {"object_type": "Codeunit", "object_id": 80, "calls": calls}
    expected_digest = digest(expected)
    py = (
        "import json,re,sys;"
        "from pathlib import Path;"
        "pattern=re.compile(r'\\b([A-Za-z_][\\w]*)\\s*\\.\\s*([A-Za-z_][\\w]*)\\s*(?:\\(|;)',re.I);"
        "text=Path(sys.argv[1]).read_text(encoding='utf-8');"
        "result={'object_type':'Codeunit','object_id':80,'calls':["
        "{'receiver':m.group(1),'method':m.group(2),"
        "'byte_offset':len(text[:m.start()].encode('utf-8'))}"
        " for m in pattern.finditer(text)]};"
        "Path(sys.argv[2]).write_text(json.dumps(result,ensure_ascii=False))"
    )
    results = []
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="nav-rust-receiver-abba-") as tmpdir:
        tmp = Path(tmpdir)
        source_file = tmp / "Codeunit80.txt"
        source_file.write_text(text, encoding="utf-8")
        for round_num in range(1, args.rounds + 1):
            for backend in ("python", "rust", "rust", "python"):
                out = tmp / ("out_" + str(len(results)) + ".json")
                metric = out.with_suffix(".time")
                if backend == "python":
                    command = [sys.executable, "-c", py, str(source_file), str(out)]
                else:
                    command = [str(args.rust.resolve()), "scan-object", str(source_file),
                               "Codeunit", "80", "--output", str(out)]
                command = ["/usr/bin/time", "-f", "%U %S %M", "-o", str(metric), *command]
                start = time.perf_counter_ns()
                proc = subprocess.run(command, capture_output=True, text=True, check=False)
                elapsed_ms = (time.perf_counter_ns() - start) / 1e6
                if proc.returncode:
                    raise RuntimeError(f"{backend} failed: {proc.stderr[-1200:]}")
                usr, syscpu, rss = metric.read_text().split()
                artifact = json.loads(out.read_text())
                if artifact != expected:
                    raise RuntimeError(f"{backend} output is not equal to canonical Python")
                result = {
                    "backend": backend, "round": round_num,
                    "wall_ms": round(elapsed_ms, 4),
                    "cpu_ms": round((float(usr) + float(syscpu)) * 1000, 4),
                    "rss_kb": int(rss), "digest": digest(artifact)
                }
                results.append(result)
                print("ABBA", json.dumps(result, sort_keys=True), flush=True)
    means = {}
    for backend in ("python", "rust"):
        rows = [x for x in results if x["backend"] == backend]
        means[backend] = {
            "wall_ms": round(statistics.mean(x["wall_ms"] for x in rows), 4),
            "cpu_ms": round(statistics.mean(x["cpu_ms"] for x in rows), 4),
            "rss_median_kb": round(statistics.median(x["rss_kb"] for x in rows)),
            "rss_peak_kb": max(x["rss_kb"] for x in rows),
        }
    means["rust_python_wall_ratio"] = round(means["rust"]["wall_ms"] / means["python"]["wall_ms"], 4)
    means["rust_python_cpu_ratio"] = round(means["rust"]["cpu_ms"] / means["python"]["cpu_ms"], 4) if means["python"]["cpu_ms"] else None
    report = {
        "scope": "Single extracted Codeunit 80 TXT; source read, receiver CALL regex, byte offsets, JSON output, subprocess startup",
        "not_included": "ZIP extraction, dependency graph, CALL effect analysis, full candidate tracing",
        "source": str(args.source), "source_bytes": len(text.encode("utf-8")),
        "call_sites": len(calls), "rounds": args.rounds, "strict_parity": True,
        "canonical_digest": expected_digest, "results": results, "means": means,
    }
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("FINAL_ABBA_REPORT", json.dumps(report, sort_keys=True), flush=True)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as f:
            f.write("### Codeunit 80 receiver CALL scanner ABBA\n")
            f.write(f"Source {report['source_bytes']} bytes, {len(calls)} CALL sites. Strict parity PASS.\n\n")
            f.write("| Backend | Wall mean ms | CPU mean ms | Median RSS KB |\n|---|---:|---:|---:|\n")
            for b in ("python", "rust"):
                x = means[b]
                f.write(f"| {b} | {x['wall_ms']} | {x['cpu_ms']} | {x['rss_median_kb']} |\n")
            f.write(f"Rust/Python wall ratio: {means['rust_python_wall_ratio']}x (lower = faster). Includes process startup and JSON.\n")


if __name__ == "__main__":
    main()
