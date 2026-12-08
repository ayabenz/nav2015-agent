"""Fail closed on changes outside approved implementation scope."""
import subprocess

def validate_paths(paths):
    for path in paths:
        if not path.startswith(("src/", "scripts/")) or path.startswith("scripts/autonomous/"):
            raise ValueError(f"Protected path: {path}")
        if any(part.startswith(".") for part in path.split("/")):
            raise ValueError(f"Hidden path: {path}")

if __name__ == "__main__":
    paths = subprocess.check_output(
        ["git", "diff", "--no-renames", "--name-only", "-z", "HEAD"], text=True
    ).split("\0")
    validate_paths(filter(None, paths))
