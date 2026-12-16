"""Native scanner parity, including source offsets and Python fallback."""
import re

from nav_ai.analysis import entrypoint_extended as ext


def test_receiver_scan_matches_python_regex():
    samples = [
        "CodeunitVar.RUN(); PageVar.RUNMODAL; QueryVar.Open();",
        "  A . B ( 1 ); // x\n C.D;",
        "A.B; A.B; X.Y()\n",
        '"Quoted.Name".Call(); Real.Call();',
        "Ä.Variable(); Obj.Method();",
    ]
    pattern = re.compile(r"\\b([A-Za-z_][\\w]*)\\s*\\.\\s*([A-Za-z_][\\w]*)\\s*(?:\\(|;)", re.I)
    for sample in samples:
        expected = [(m.group(1), m.group(2), m.start()) for m in pattern.finditer(sample)]
        assert ext._receiver_calls(sample) == expected


def test_native_scanner_available_in_native_ci():
    assert ext._native_receiver_calls is not None
