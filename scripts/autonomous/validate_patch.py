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
    raw = subprocess.check_output(
        ["git", "diff", "--raw", "--no-renames", "--no-abbrev", "HEAD"], text=True
    )
    for line in raw.splitlines():
        if line.startswith(":"):
            old_mode, new_mode = line[1:].split()[:2]
            if old_mode not in {"000000", "100644", "100755"} or new_mode not in {"000000", "100644", "100755"}:
                raise ValueError("Unsafe file mode")

