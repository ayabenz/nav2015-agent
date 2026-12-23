"""Real NAV archive line attestation smoke, without business-answer mapping.

This verifies source reader/CFG line agreement against repository original
bytes. It does NOT use an independently generated native CFG, and cannot be
counted as unseen semantic answer accuracy.
"""
import hashlib
import re
import zipfile
from pathlib import Path

from nav_ai.answer_quality_cfg_reasoning import analyze_static_cfg
from nav_ai.answer_quality_source_line_audit import match_original_source_lines


def test_original_archive_source_lines_match_independent_reader_contract():
    archive = Path("data/input/datascrip/datascrip.zip")
    assert archive.is_file(), "Original NAV source is required: no synthetic fallback"
    samples = {}
    with zipfile.ZipFile(archive) as nav:
        for item in sorted(nav.namelist()):
            path = item.replace("\\", "/")
            match = re.search(
                r"(?i)(?:^|/)(table|codeunit|report|page)/"
                r"(?:Table|Codeunit|Report|Page)\d+\.txt$", path)
            if not match or match.group(1).lower() in samples:
                continue
            raw = nav.read(item)
            try:
                lines = raw.decode("utf-8").splitlines()
            except UnicodeDecodeError:
                lines = raw.decode("cp1252").splitlines()
            for number, line in enumerate(lines, 1):
                if not re.match(r"(?i)^\s*ERROR\s*\(", line):
                    continue
                kind = match.group(1).capitalize()
                target = f"{kind} 1.ProcedureFromArchive"
                source_file = path
                cfg = analyze_static_cfg({
                    "result": {"target": target, "evidence": {
                        "source_file": source_file,
                        "control_flow": {"runtime_evaluated": False, "nodes": [{
                            "type": "statement", "line_start": number,
                            "source": line.strip()}]}}}})
                assert cfg["events"] and cfg["events"][0]["operation"] == "ERROR"
                reader = {"result": {
                    "target": target, "source_file": "datascrip.zip!/" + source_file,
                    "source_sha256": hashlib.sha256(raw).hexdigest(),
                    "source": f"{number}: {line}"}}
                observed = match_original_source_lines(
                    cfg, reader, expected_target=target)
                assert observed["status"] == "source_reader_matched"
                assert observed["audited_events"] == 1
                assert observed["cfg"]["events"][0]["source_line_verified"]
                samples[kind] = 1
                break
            if len(samples) >= 2:
                break
    assert len(samples) >= 2, "Need at least two original NAV object categories"
