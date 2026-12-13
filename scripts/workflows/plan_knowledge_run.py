"""Produce a pinned lifecycle decision without dispatching production workflows."""
import argparse
import json
import subprocess
from pathlib import Path
from knowledge_lifecycle import current_identities
from knowledge_trigger import decide_trigger
from knowledge_generation import atomic_json, GenerationStore

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--policy", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    active = parser.add_mutually_exclusive_group()
    active.add_argument("--active-snapshot", type=Path)
    active.add_argument("--generation-store", type=Path)
    parser.add_argument("--active-runs", type=Path)
    parser.add_argument("--discovery", type=Path)
    parser.add_argument("--acceptance", type=Path)
    args = parser.parse_args()
    baseline = json.loads(args.baseline.read_text())
    policy = json.loads(args.policy.read_text())
    current = {
        'current_identities': current_identities(),
        'commit_sha': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
    }
    previous = json.loads(args.active_snapshot.read_text()) if args.active_snapshot else baseline
    if args.generation_store:
        store = GenerationStore(args.generation_store)
        _, manifest = store.pin()
        snapshot = manifest["snapshot"]
        # Historical migration snapshots do not attest current analyzer compatibility.
        if not isinstance(snapshot.get("current_identities"), dict):
            raise ValueError("active generation lacks verified lifecycle identities")
        if snapshot.get("lifecycle_compatibility") != "verified":
            raise ValueError("active generation lifecycle compatibility unproved")
        if set(snapshot["current_identities"]) != set(current["current_identities"]):
            raise ValueError("active generation lifecycle identities incomplete")
        if any(not isinstance(v, str) or len(v) != 64 or any(ch not in "0123456789abcdef" for ch in v)
               for v in snapshot["current_identities"].values()):
            raise ValueError("invalid active generation fingerprint")
        previous = snapshot
    if args.active_runs and args.discovery:
        parser.error("--active-runs and --discovery are mutually exclusive")
    active_runs = json.loads(args.active_runs.read_text()) if args.active_runs else []
    if args.discovery:
        evidence = json.loads(args.discovery.read_text())
        if (evidence.get("schema_version") != 2 or
            evidence.get("production_dispatched") is not False or
            not isinstance(evidence.get("validation_matches"), list) or
            not isinstance(evidence.get("active_runs"), list)):
            raise ValueError("invalid workflow discovery evidence")
        if evidence["active_runs"]:
            # Discovery currently proves validation only, never production.
            raise ValueError("unverified production run in validation discovery")
        active_runs = []
    acceptance = json.loads(args.acceptance.read_text()) if args.acceptance else None
    decision = decide_trigger(previous["current_identities"], current["current_identities"],
                              policy=policy, active_runs=active_runs, acceptance=acceptance)
    atomic_json(args.output, {"schema_version": 1, "commit_sha": current["commit_sha"],
        "current_identities": current["current_identities"], "decision": decision,
        "production_dispatched": False})
    print(json.dumps(decision, sort_keys=True))

if __name__ == "__main__":
    main()
