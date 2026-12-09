"""Exercise the production watchdog body with real POSIX subprocess groups."""
import ast
import os
from pathlib import Path
import signal
import subprocess
import sys
import threading
import time

import pytest

pytestmark = pytest.mark.skipif(os.name != "posix", reason="POSIX process groups")
RUNNER = Path(__file__).resolve().parents[1] / "scripts/run_candidate_inventory_shard.py"


@pytest.mark.parametrize("mode", ["idle", "hard", "orphan"])
def test_candidate_watchdog(mode):
    # Compile the actual nested watchdog, without executing the runner CLI.
    tree = ast.parse(RUNNER.read_text(encoding="utf-8"))
    body = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)
                and n.name == "heartbeat")
    module = ast.fix_missing_locations(ast.Module(body=[body], type_ignores=[]))
    code = {
        "idle": "import signal,time; signal.signal(signal.SIGTERM,signal.SIG_IGN); time.sleep(60)",
        "hard": "import time; time.sleep(60)",
        "orphan": "import subprocess,sys; subprocess.Popen([sys.executable,'-c','import signal,time; signal.signal(signal.SIGTERM,signal.SIG_IGN); time.sleep(60)'])",
    }[mode]
    proc = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, start_new_session=True)
    stop = threading.Event()
    reasons = []
    start = time.monotonic()
    ns = dict(time=time, os=os, signal=signal, process=proc,
              heartbeat_stop=stop, process_started=start, last_output=start,
              idle_timeout=20 if mode == "hard" else 1,
              hard_timeout=1 if mode == "hard" else 20,
              watchdog_reason=reasons, log=lambda *_: None,
              position=1, total=1, candidate_id="test")
    exec(compile(module, str(RUNNER), "exec"), ns)
    thread = threading.Thread(target=ns["heartbeat"], daemon=True)
    try:
        if mode == "orphan":
            assert proc.wait(timeout=5) == 0
        thread.start()
        thread.join(timeout=15)
        assert not thread.is_alive()
        assert reasons and "candidate watchdog:" in reasons[0]
        proc.communicate(timeout=3)
        if mode != "orphan":
            assert proc.returncode != 0
    finally:
        stop.set()
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.communicate(timeout=5)
        if thread.ident is not None:
            thread.join(timeout=10)
