"""Read-only container memory diagnostics; does not access NAV evidence content."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import time


def number(path: Path):
    try:
        value = path.read_text().strip()
        return None if value == "max" else int(value)
    except (OSError, ValueError):
        return None


def kv(path: Path):
    try:
        return {key: int(value) for line in path.read_text().splitlines()
                if len(parts := line.split()) == 2
                for key, value in [parts] if value.isdigit()}
    except OSError:
        return {}


def processes(limit: int = 12):
    items = []
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        try:
            status = (entry / "status").read_text()
            fields = {}
            for line in status.splitlines():
                if line.startswith(("Name:", "VmRSS:", "RssAnon:", "RssFile:", "RssShmem:")):
                    key, value = line.split(":", 1)
                    fields[key] = value.strip()
            items.append({"pid": int(entry.name), **fields})
        except (OSError, PermissionError, ProcessLookupError):
            continue
    def rss(item):
        try:
            return int(item.get("VmRSS", "0").split()[0])
        except ValueError:
            return 0
    return sorted(items, key=rss, reverse=True)[:limit]


def snapshot():
    cg = Path("/sys/fs/cgroup")
    stat = kv(cg / "memory.stat")
    return {
        "timestamp": time.time(),
        "cgroup_bytes": {
            "current": number(cg / "memory.current"),
            "max": number(cg / "memory.max"),
            "peak": number(cg / "memory.peak"),
            "anon": stat.get("anon"),
            "file": stat.get("file"),
            "inactive_file": stat.get("inactive_file"),
            "active_file": stat.get("active_file"),
            "shmem": stat.get("shmem"),
            "slab": stat.get("slab"),
            "kernel": stat.get("kernel"),
        },
        "memory_events": kv(cg / "memory.events"),
        "top_processes": processes(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=1)
    parser.add_argument("--interval", type=float, default=5)
    args = parser.parse_args()
    if not 1 <= args.samples <= 120 or not 0 <= args.interval <= 3600:
        parser.error("samples must be 1..120 and interval 0..3600")
    for i in range(args.samples):
        print(json.dumps(snapshot(), sort_keys=True), flush=True)
        if i + 1 < args.samples:
            time.sleep(args.interval)


if __name__ == "__main__":
    main()
