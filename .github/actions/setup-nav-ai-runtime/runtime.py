"""Validate a cached runtime without importing mutable cached NAV source."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path.cwd()
VENV = ROOT / ".venv"
RECEIPT = VENV / ".nav-runtime.json"
PYTHON = VENV / "bin/python"

def evidence():
    code = """
import importlib.metadata as md, importlib.util, json, pathlib, sys
import pandas, openpyxl, pytest, ruff, mcp, jwt, yaml, orjson
from pathlib import Path
root = Path.cwd()
spec = importlib.util.find_spec('nav_ai')
locations = list(spec.submodule_search_locations or []) if spec else []
assert any(Path(p).resolve() == (root / 'src/nav_ai').resolve() for p in locations), locations
assert pathlib.Path(sys.prefix).resolve() == (root / '.venv').resolve()
assert orjson.__version__ == '3.11.5'
print(json.dumps(sorted((d.metadata['Name'].lower(), d.version) for d in md.distributions()), separators=(',', ':')))
"""
    packages = subprocess.check_output([str(PYTHON), "-c", code], text=True)
    for command in ("nav-ai", "nav-intel", "nav-search", "nav-depgraph", "nav-diff", "nav-audit"):
        path = VENV / "bin" / command
        if not path.is_file() or not os.access(path, os.X_OK):
            raise ValueError("Missing entry point: " + command)
        if path.read_bytes().splitlines()[0] != ("#!" + str(PYTHON)).encode():
            raise ValueError("Entry point interpreter mismatch: " + command)
    return {"schema": 1, "key": os.environ["RUNTIME_KEY"], "packages_sha256": hashlib.sha256(packages.encode()).hexdigest()}

def main():
    try:
        actual = evidence()
        if sys.argv[1] == "record":
            RECEIPT.write_text(json.dumps(actual, sort_keys=True) + "\n")
        elif json.loads(RECEIPT.read_text()) != actual:
            raise ValueError("Runtime receipt differs")
    except (OSError, ValueError, subprocess.CalledProcessError, KeyError, IndexError) as exc:
        print(f"[shared-python-runtime] invalid: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
