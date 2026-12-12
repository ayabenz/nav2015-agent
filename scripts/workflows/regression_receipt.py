"""Conservative regression receipt: exact tracked inputs and installed environment."""
import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

def sha(data):
    return hashlib.sha256(data).hexdigest()

def fingerprint():
    # Include every tracked path except explicitly non-executable project notes.
    excluded = {"README.md", "MASTER_PLAN.md", "EXECUTION_PLAN.md",
                "EXECUTION_STATE.json", "EXECUTION_STATUS.md", "EXECUTION_LOG.md"}
    entries = subprocess.check_output(["git", "ls-tree", "-r", "-z", "HEAD"]).split(b"\0")
    tracked = [entry.decode() for entry in entries if entry and entry.split(b"\t", 1)[1].decode() not in excluded]
    environment = subprocess.check_output([sys.executable, "-m", "pip", "freeze", "--all"], text=True)
    return sha(json.dumps({"tracked": tracked, "python": sys.version,
        "platform": platform.platform(), "packages": sorted(environment.splitlines())},
        sort_keys=True).encode())

def verify_report(path):
    root = ET.parse(path).getroot()
    suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))
    if not suites or sum(int(s.get("tests", 0)) for s in suites) <= 0:
        raise ValueError("empty regression report")
    if any(int(s.get(k, 0)) for s in suites for k in ("errors", "failures")):
        raise ValueError("regression failed")
    return sha(Path(path).read_bytes())

def receipt(path):
    return {"schema_version": 1, "scope": "full_regression", "status": "passed",
            "fingerprint": fingerprint(), "report_sha256": verify_report(path)}

def reusable(previous, report, current):
    try:
        return (previous.get("schema_version") == 1 and previous.get("scope") == "full_regression"
                and previous.get("status") == "passed" and previous.get("fingerprint") == current
                and previous.get("report_sha256") == verify_report(report))
    except (OSError, ValueError, ET.ParseError, TypeError):
        return False

if __name__ == "__main__":
    Path(sys.argv[2]).write_text(json.dumps(receipt(sys.argv[1]), sort_keys=True))
