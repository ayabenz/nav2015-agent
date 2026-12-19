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
import importlib.metadata as md, importlib.util, json, pathlib, sys, sysconfig, re
import orjson
import ijson
profile = __import__('os').environ.get('RUNTIME_PROFILE', 'full')
assert profile in ('minimal', 'full')
required = ('ruff',) if profile == 'minimal' else ('pandas', 'openpyxl', 'pytest', 'ruff', 'mcp', 'jwt', 'yaml')
for name in required:
    assert importlib.util.find_spec(name) is not None, 'Missing runtime package: ' + name
from pathlib import Path
root = Path.cwd()
spec = importlib.util.find_spec('nav_ai')
locations = list(spec.submodule_search_locations or []) if spec else []
assert any(Path(p).resolve() == (root / 'src/nav_ai').resolve() for p in locations), locations
assert pathlib.Path(sys.prefix).resolve() == (root / '.venv').resolve()
assert orjson.__version__ == '3.11.5'
assert md.version('ijson') == '3.4.0.post0'
print(json.dumps(sorted({(re.sub(r'[-_.]+', '-', d.metadata['Name']).lower(), d.version) for d in md.distributions(path=[sysconfig.get_path('purelib')])}), separators=(',', ':')))
"""
    packages = subprocess.check_output([str(PYTHON), "-c", code], text=True, env={**os.environ, "PYTHONNOUSERSITE": "1", "PYTHONPATH": ""})
    for command in ("nav-ai", "nav-intel", "nav-search", "nav-depgraph", "nav-diff", "nav-audit"):
        path = VENV / "bin" / command
        if not path.is_file() or not os.access(path, os.X_OK):
            raise ValueError("Missing entry point: " + command)
        if path.read_bytes().splitlines()[0] != ("#!" + str(PYTHON)).encode():
            raise ValueError("Entry point interpreter mismatch: " + command)
    return {"schema": 3, "profile": os.environ.get("RUNTIME_PROFILE", "full"), "key": os.environ["RUNTIME_KEY"], "packages": json.loads(packages), "packages_sha256": hashlib.sha256(packages.encode()).hexdigest()}

def main():
    try:
        if sys.argv[1] != "record" and not RECEIPT.is_file():
            raise ValueError("Runtime receipt missing")
        actual = evidence()
        if sys.argv[1] == "record":
            RECEIPT.write_text(json.dumps(actual, sort_keys=True) + "\n")
        else:
            previous = json.loads(RECEIPT.read_text())
            if previous != actual:
                before = {tuple(row) for row in previous.get("packages", [])}
                after = {tuple(row) for row in actual["packages"]}
                print("[shared-python-runtime] package differences:", sorted(before - after), sorted(after - before))
                raise ValueError("Runtime receipt differs: " + ", ".join(k for k in actual if previous.get(k) != actual[k]))
    except (OSError, ValueError, subprocess.CalledProcessError, KeyError, IndexError) as exc:
        print(f"[shared-python-runtime] invalid: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
