"""Deterministic execution control; never infer acceptance from agent output."""
import json
import os
from pathlib import Path

BRANCH = "feature/incremental-source-depth-tracing"
LIMIT = 30
RETRIES = 5

def select(state):
    if state["branch"] != BRANCH:
        raise ValueError("unsafe branch")
    for key in "ABCDEF":
        if state["stages"][key]["status"] != "passed":
            return key
    return None

def transition(control, task, passed, run_id):
    if control.get("status") in ("blocked", "completed"):
        raise ValueError("terminal state")
    control["iterations"] = control.get("iterations", 0) + 1
    attempts = control.setdefault("attempts", {})
    attempts[task] = 0 if passed else attempts.get(task, 0) + 1
    control["run_id"] = run_id
    control["status"] = ("blocked" if attempts[task] >= RETRIES or
                         control["iterations"] >= LIMIT else "ready")
    return control

def save(path, data):
    path = Path(path)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2) + "\n")
    os.replace(tmp, path)

if __name__ == "__main__":
    state = json.loads(Path("EXECUTION_STATE.json").read_text())
    if os.environ.get("GITHUB_REF_NAME") != BRANCH:
        raise SystemExit("unsafe branch")
    task = select(state)
    print(task or "completed")
