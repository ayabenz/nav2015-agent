"""Verify real Datascrip graph resume/cold parity without candidate retracing."""
from __future__ import annotations

import json
import cProfile
import pstats
import io
import sqlite3
import tempfile
import time
from pathlib import Path

from nav_ai.mcp_recursive import trace_nav_recursive_call_graph

SOURCE = Path("data/input/datascrip/datascrip.zip").resolve()
GRAPH = Path("artifacts/datascrip-graph-validation/depgraph.db").resolve()
OUTPUT = Path("artifacts/datascrip-graph-validation/trace_resume_coverage.json")


def main() -> None:
    if not SOURCE.is_file() or not GRAPH.is_file():
        raise RuntimeError("real source ZIP or verified graph artifact unavailable")
    # Select a real procedure with CALL edges. A zero-edge target cannot prove
    # incremental graph traversal equivalence. Prefer Codeunit 80 when possible.
    with sqlite3.connect(f"file:{GRAPH}?mode=ro", uri=True) as conn:
        row = conn.execute(
            "SELECT p.node, COUNT(*) AS calls FROM procedures p "
            "JOIN edges e ON e.src = p.node AND e.kind = 'CALL' "
            "GROUP BY p.node "
            "HAVING calls >= 1 "
            "ORDER BY CASE WHEN p.object_node = 'Codeunit 80' THEN 0 ELSE 1 END, "
            "calls DESC, p.node LIMIT 1"
        ).fetchone()
    if row is None:
        raise RuntimeError("no graph-backed procedure has a CALL edge")
    target = row[0]
    with sqlite3.connect(f"file:{GRAPH}?mode=ro", uri=True) as conn:
        edge_indexes = [row[1] for row in conn.execute("PRAGMA index_list(edges)")]
        edge_plan = [str(row[3]) for row in conn.execute(
            "EXPLAIN QUERY PLAN SELECT dst FROM edges WHERE src = ? AND kind = 'CALL'",
            (target,))]
        if not any("INDEX" in detail.upper() for detail in edge_plan):
            raise RuntimeError(f"graph CALL traversal missing indexed src lookup: {edge_plan}")
    with tempfile.TemporaryDirectory(prefix="datascrip-trace-") as tmp:
        root = Path(tmp)
        def prepare(name: str) -> Path:
            data = root / name
            source_dir = data / "input" / "datascrip"
            graph_dir = data / "depgraph" / "datascrip"
            source_dir.mkdir(parents=True)
            graph_dir.mkdir(parents=True)
            (source_dir / "datascrip.zip").symlink_to(SOURCE)
            (graph_dir / "depgraph.db").symlink_to(GRAPH)
            return data

        warm_data = prepare("warm")
        cold_data = prepare("cold")
        measurements = {}
        def run(name: str, data: Path, depth: int) -> dict:
            started = time.monotonic()
            result = trace_nav_recursive_call_graph(
                "datascrip", target, data,
                max_depth=depth, max_nodes=150,
                timeout_seconds=90, max_chars=12000)
            measurements[name] = round(time.monotonic() - started, 6)
            if result.get("status") == "partial_timeout":
                raise RuntimeError(f"{name}: real trace timed out: {result}")
            return result

        initial = run("initial_depth_1", warm_data, 1)
        resumed = run("resumed_depth_2", warm_data, 2)
        repeated = run("repeated_depth_2", warm_data, 2)
        cold = run("cold_depth_2", cold_data, 2)
        assert not initial["recursive_checkpoint_reused"]
        assert resumed["recursive_checkpoint_reused"]
        assert repeated["recursive_checkpoint_reused"]
        assert repeated["recursive_traversal_zero_work"]
        assert repeated["recursive_newly_expanded_nodes"] == 0
        assert not cold["recursive_checkpoint_reused"]
        assert resumed["visited_count"] > 1, "target has no reachable CALL edges"
        assert resumed["completed_depth"] >= 1, "graph expansion did not reach CALL target"
        for key in ("visited_count", "completed_depth", "call_edges_count",
                    "dispatch_evidence_count", "dispatch_unresolved_count"):
            assert resumed[key] == cold[key], (key, resumed[key], cold[key])
        assert resumed.get("call_edges") == cold.get("call_edges")
        # Separate profiling pass: never include profiler overhead in benchmark timings.
        profile_data = prepare("profile")
        profiler = cProfile.Profile()
        profiler.enable()
        try:
            run("profile_only", profile_data, 2)
        finally:
            profiler.disable()
        measurements.pop("profile_only", None)
        for sort_key in ("cumulative", "tottime"):
            stream = io.StringIO()
            pstats.Stats(profiler, stream=stream).strip_dirs().sort_stats(sort_key).print_stats(35)
            print("FUNCTION PROFILE", sort_key, stream.getvalue(), flush=True)
        report = {
            "target": target, "source": "real_datascrip_zip",
            "graph": "source_digest_bound_artifact",
            "depth_1": initial["completed_depth"],
            "depth_2": resumed["completed_depth"],
            "visited_count": resumed["visited_count"],
            "graph_call_edges_for_target": row[1],
            "graph_edge_indexes": edge_indexes,
            "graph_call_query_plan": edge_plan,
            "graph_indexed_src_lookup_verified": True,
            "resume_equals_cold": True,
            "repeat_zero_work": True,
            "timing_seconds": measurements,
            "phase_seconds": {
                "initial": initial.get("phase_seconds"),
                "resumed": resumed.get("phase_seconds"),
                "cold": cold.get("phase_seconds"),
            },
            "runtime_verified": False,
        }
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps(report, indent=2, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
