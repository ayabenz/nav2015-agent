#!/usr/bin/env python3
"""Focused offline tests for fail-closed upstream condition phase caching."""
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

import nav_rust_condition_phase_cache as phase


def run():
    with tempfile.TemporaryDirectory() as directory:
        base = Path(directory)
        with patch.object(phase, "CACHE", base), patch.object(phase, "DATA", base / "phase.json"), patch.object(phase, "MANIFEST", base / "manifest.json"):
            digest = "a" * 64
            spec = {"policy": phase.POLICY, "upstream_sources": {"src/canonical_filter.rs": "x"}, "inputs": {"source": "y"}}
            data = {
                "schema_version": 1, "phase_key": digest, "candidate": "Codeunit 80",
                "semantic_fingerprint": phase.POLICY["semantic_fingerprint"],
                "canonical_equivalent": False,
                "procedures": {"candidate": "Codeunit 80", "procedures": [{"node": "Codeunit 80.Post"}]},
                "call_maps": {}, "filter_maps": {},
            }
            with patch.object(phase, "signature", return_value=(digest, spec)):
                phase.DATA.write_text(json.dumps(data))
                phase.seal()
                phase.verify()
                # Corruption is rejected, not accepted via a broad cache prefix.
                phase.DATA.write_text(phase.DATA.read_text() + " ")
                try:
                    phase.verify()
                except ValueError:
                    pass
                else:
                    raise AssertionError("Tampered upstream phase was accepted")
                phase.DATA.write_text(json.dumps(data))
                phase.verify()
                with patch.object(phase, "signature", return_value=("b" * 64, spec)):
                    try:
                        phase.verify()
                    except ValueError:
                        pass
                    else:
                        raise AssertionError("Changed upstream digest was accepted")
                data["canonical_equivalent"] = True
                phase.DATA.write_text(json.dumps(data))
                try:
                    phase.verify()
                except ValueError:
                    pass
                else:
                    raise AssertionError("Canonical promotion was accepted")
    print("Upstream condition phase cache seal/reuse/tamper/invalidation tests PASS")


if __name__ == "__main__":
    run()
