"""Fail closed on changes outside the approved implementation scope."""
import subprocess

def validate_paths(paths):
    for path in paths:
        if (path.startswith((".github/", "scripts/autonomous/", "tests/", ".git"))
            or path in {"AGENTS.md", "EXECUTION_PLAN.md", "EXECUTION_STATE.json",
                        "EXECUTION_LOG.md", "MASTER_PLAN.md"}
            or path.startswith("docs/AUTONOMOUS_")):
            raise ValueError(f"Protected path: {path}")

if __name__ == "__main__":
    paths = subprocess.check_output(
        ["git", "diff", "--name-only", "-z", "HEAD"], text=True
    ).split("\0")
    validate_paths(filter(None, paths))
