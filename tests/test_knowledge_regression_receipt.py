import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/workflows"))
import regression_receipt as rr

def test_exact_receipt(tmp_path, monkeypatch):
    report = tmp_path / "report.xml"
    report.write_text('<testsuites><testsuite tests="10" errors="0" failures="0"/></testsuites>')
    monkeypatch.setattr(rr, "fingerprint", lambda: "exact")
    receipt = rr.receipt(report)
    assert rr.reusable(receipt, report, "exact")
    assert not rr.reusable(receipt, report, "changed")
    assert not rr.reusable({**receipt, "scope": "focused"}, report, "exact")
    report.write_text('<testsuite tests="11" errors="0" failures="0"/>')
    assert not rr.reusable(receipt, report, "exact")

@pytest.mark.parametrize("xml", [
    '<testsuite tests="0" errors="0" failures="0"/>',
    '<testsuite tests="1" errors="1" failures="0"/>',
    '<testsuite tests="1" errors="0" failures="1"/>',
    '<testsuites/>',
])
def test_reject_invalid_report(tmp_path, xml):
    report = tmp_path / "report.xml"
    report.write_text(xml)
    with pytest.raises(ValueError):
        rr.verify_report(report)
