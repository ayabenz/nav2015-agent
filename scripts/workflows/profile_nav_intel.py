#!/usr/bin/env python3
"""Opt-in thread-aware CPU profiling of one NAV Intel process.

Benchmark-only: do not enable when measuring ordinary wall-clock latency.
"""
from __future__ import annotations

import argparse
import json
import runpy
import sys
from pathlib import Path

import yappi


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not command:
        parser.error("missing NAV Intel executable")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    yappi.set_clock_type("cpu")
    yappi.start(builtins=False, profile_threads=True)
    sys.argv = command
    failure = None
    try:
        runpy.run_path(command[0], run_name="__main__")
    except SystemExit as exc:
        if exc.code not in (None, 0):
            failure = exc
    except BaseException as exc:
        failure = exc
    finally:
        yappi.stop()
        functions = yappi.get_func_stats()
        functions.sort("ttot", "desc")
        rows = [{
            "name": entry.name,
            "module": entry.module,
            "line": entry.lineno,
            "calls": entry.ncall,
            "cpu_cumulative_seconds": round(entry.ttot, 6),
            "cpu_self_seconds": round(entry.tsub, 6),
        } for entry in functions]
        by_self = sorted(rows, key=lambda entry: entry["cpu_self_seconds"], reverse=True)
        thread_rows = [{
            "name": t.name, "id": t.id,
            "cpu_seconds": round(t.ttot, 6),
            "scheduling_count": t.sched_count,
        } for t in yappi.get_thread_stats()]
        report = {
            "schema_version": 1,
            "clock": "cpu",
            "thread_aware": True,
            "note": "CPU cumulative time is inclusive; do not sum nested functions. Profiling adds runtime overhead.",
            "function_count": len(rows),
            "threads": thread_rows,
            "top_cumulative": rows[:100],
            "top_self": by_self[:100],
            "all_functions": rows,
            "completed": failure is None,
        }
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print("CPU PROFILE FINISHED; top cumulative functions:", flush=True)
        for row in rows[:15]:
            print(f"CPU PROFILE {row['cpu_cumulative_seconds']:.3f}s cumulative; "
                  f"{row['cpu_self_seconds']:.3f}s self; {row['calls']} calls; "
                  f"{row['module']}:{row['line']} {row['name']}", flush=True)
    if failure is not None:
        raise failure


if __name__ == "__main__":
    main()
