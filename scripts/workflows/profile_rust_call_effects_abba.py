#!/usr/bin/env python3
"""Same-runner ABBA CPU/wall profiler of real Codeunit 80 CALL effect map inputs."""
from __future__ import annotations

import cProfile
import hashlib
import io
import json
import os
import pstats
import statistics
import time
import zipfile
from pathlib import Path

import orjson

from nav_ai import _nav_call_effects
from nav_ai.analysis.interprocedural import build_caller_var_effect_map as python_map
from nav_ai.analysis.rust_call_effects import build_caller_var_effect_map as dispatch_map


def read_bindings(root: Path):
    outer = list(root.rglob("*.zip"))
    if not outer:
        raise RuntimeError("Missing verified Codeunit 80 source candidate ZIP")
    found = []
    for candidate in outer:
        with zipfile.ZipFile(candidate) as archive:
            for name in archive.namelist():
                if name.endswith("objects/Codeunit_80.json"):
                    obj = orjson.loads(archive.read(name))
                    analysis = obj.get("interprocedural_analysis", {})
                    for edge in analysis.get("edges", []):
                        binding = edge.get("call_binding")
                        if isinstance(binding, dict) and binding.get("call_sites"):
                            found.append(binding)
    if not found:
        raise RuntimeError("No real call_binding inputs found in Codeunit 80 artifact")
    return found


def digest(obj):
    return hashlib.sha256(orjson.dumps(obj, option=orjson.OPT_SORT_KEYS | orjson.OPT_NON_STR_KEYS)).hexdigest()


def timed(fn, bindings):
    start_cpu = time.process_time_ns()
    start_wall = time.perf_counter_ns()
    output = [fn(binding) for binding in bindings]
    return {
        "wall_ms": (time.perf_counter_ns()-start_wall)/1e6,
        "cpu_ms": (time.process_time_ns()-start_cpu)/1e6,
        "digest": digest(output),
        "effect_count": sum(sum(len(items) for items in mp.values()) for mp in output),
    }


def main():
    bindings = read_bindings(Path("candidate-input"))
    print("Real Codeunit 80 call bindings:", len(bindings), flush=True)
    # Validate exact maps for every actual binding before performance testing.
    baseline = [python_map(binding) for binding in bindings]
    rust = [_nav_call_effects.map_call_effects(orjson.dumps(binding).decode("utf-8")) for binding in bindings]
    rust_maps = [{int(k): v for k, v in orjson.loads(raw).items()} for raw in rust]
    if baseline != rust_maps:
        bad = next(i for i, (a, b) in enumerate(zip(baseline, rust_maps)) if a != b)
        raise RuntimeError(f"Real CALL effect map mismatch at binding {bad}; refusing performance acceptance")
    print("All mapped CALL effects equivalent", flush=True)

    runs = []
    for backend in ("python", "rust", "rust", "python"):
        os.environ["NAV_CALL_EFFECTS_BACKEND"] = backend
        measurement = timed(dispatch_map, bindings)
        measurement["backend"] = backend
        runs.append(measurement)
        print("ABBA", json.dumps(measurement,sort_keys=True),flush=True)
    if len({m["digest"] for m in runs}) != 1:
        raise RuntimeError("ABBA output digest mismatch")
    totals = {}
    for backend in ("python", "rust"):
        selection = [run for run in runs if run["backend"] == backend]
        totals[backend] = {
            key: round(statistics.mean(run[key] for run in selection),4)
            for key in ("wall_ms","cpu_ms")
        }
    totals["rust_over_python_wall_ratio"] = round(totals["rust"]["wall_ms"]/totals["python"]["wall_ms"],4)
    totals["rust_over_python_cpu_ratio"] = round(totals["rust"]["cpu_ms"]/totals["python"]["cpu_ms"],4)

    # Independent stage decomposition of the native adapter boundary.
    # Run each stage on the very same real input batch.
    phases = {}
    start = time.perf_counter_ns()
    encodings = [orjson.dumps(item).decode("utf-8") for item in bindings]
    phases["json_encode_ms"] = (time.perf_counter_ns()-start)/1e6
    start = time.perf_counter_ns()
    mapped_json = [_nav_call_effects.map_call_effects(item) for item in encodings]
    phases["rust_native_parse_compute_json_ms"] = (time.perf_counter_ns()-start)/1e6
    start = time.perf_counter_ns()
    parsed = [{int(k):v for k,v in orjson.loads(raw).items()} for raw in mapped_json]
    phases["json_decode_int_keys_ms"] = (time.perf_counter_ns()-start)/1e6
    if parsed != baseline:
        raise RuntimeError("Phase decomposition output mismatch")
    phases["payload_megabytes"] = round(sum(len(v) for v in encodings)/1e6,4)
    phases["native_output_megabytes"] = round(sum(len(v) for v in mapped_json)/1e6,4)

    profiler = cProfile.Profile()
    profiler.enable()
    _ = [python_map(item) for item in bindings]
    profiler.disable()
    import io as _io
    buf = _io.StringIO()
    pstats.Stats(profiler,stream=buf).strip_dirs().sort_stats("cumtime").print_stats(35)
    Path("python-call-effects-cprofile.txt").write_text(buf.getvalue())

    report = {
        "analysis": "real_codeunit80_call_effects_same_runner_abba",
        "source_candidate_run_id": 49789048496,
        "real_binding_count": len(bindings),
        "real_call_site_count": sum(len(b.get("call_sites", [])) for b in bindings),
        "real_var_effect_group_count": sum(len(s.get("var_parameter_effects",[])) for b in bindings for s in b.get("call_sites",[])),
        "effect_count": runs[0]["effect_count"],
        "strict_mapping_equivalence": True,
        "abba_order": [r["backend"] for r in runs],
        "runs": runs,
        "means": totals,
        "native_boundary_phases": phases,
        "cprofile_file":"python-call-effects-cprofile.txt",
        "scope": "Mapping only; full interprocedural phase also includes parsing, binding, VAR-summary and multi-hop recomposition. Do not infer full-tracing speedup.",
    }
    Path("call-effects-abba.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    print("FINAL_ABBA_REPORT",json.dumps(report,sort_keys=True),flush=True)
    markdown = [
      "### CALL effects ABBA — real Codeunit 80 bindings / one runner",
      f"Bindings: {len(bindings)}; call sites: {report['real_call_site_count']}; mapped effects: {report['effect_count']}. Exact output parity: PASS.",
      "| Backend | Mean wall (ms) | Mean CPU (ms) |",
      "|---|---:|---:|",
      f"| Python | {totals['python']['wall_ms']:.2f} | {totals['python']['cpu_ms']:.2f} |",
      f"| Rust | {totals['rust']['wall_ms']:.2f} | {totals['rust']['cpu_ms']:.2f} |",
      f"Rust/Python wall ratio: {totals['rust_over_python_wall_ratio']:.3f}x; CPU ratio: {totals['rust_over_python_cpu_ratio']:.3f}x.",
      "Native adapter stage times (single batch): "+json.dumps(phases,sort_keys=True),
      "Scope: direct mapping kernel only, not full candidate generation.",
    ]
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a") as out:
        out.write("\n".join(markdown)+"\n")


if __name__ == "__main__":
    main()
