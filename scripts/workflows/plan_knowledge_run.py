"""Produce a pinned lifecycle decision without dispatching production workflows."""
import argparse
import json
import subprocess
from pathlib import Path
from knowledge_lifecycle import current_identities
from knowledge_trigger import decide_trigger
from knowledge_generation import atomic_json

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--active-snapshot", type=Path)
    parser.add_argument("--active-runs", type=Path)
    parser.add_argument("--acceptance", type=Path)
    args = parser.parse_args()
    baseline = json.loads(args.baseline.read_text())
    policy = json.loads(args.policy.read_text())
    current = {
        'current_identities': current_identities(),
        'commit_sha': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
    }
    previous = json.loads(args.active_snapshot.read_text()) if args.active_snapshot else baseline
    active_runs = json.loads(args.active_runs.read_text()) if args.active_runs else []
    acceptance = json.loads(args.acceptance.read_text()) if args.acceptance else None
    decision = decide_trigger(previous["current_identities"], current["current_identities"],
                              policy=policy, active_runs=active_runs, acceptance=acceptance)
    atomic_json(args.output, {"schema_version": 1, "commit_sha": current["commit_sha"],
        "current_identities": current["current_identities"], "decision": decision,
        "production_dispatched": False})
    print(json.dumps(decision, sort_keys=True))

if __name__ == "__main__":
    main()
