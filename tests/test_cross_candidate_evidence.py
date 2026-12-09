import hashlib
import json

import pytest

from nav_ai.cross_candidate_evidence import EvidenceMergeError, merge_candidate_evidence


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                                     ensure_ascii=False).encode()).hexdigest()


def candidate(cid, kind="CALL"):
    evidence = [{
        "kind": kind, "src": "Codeunit 80.Start", "dst": "Codeunit 81.@OnRun",
        "source_file": "codeunit/Codeunit80.txt", "source_sha256": "a" * 64,
        "line_start": 10, "line_end": 10, "runtime_executed": False,
    }]
    return {
        "candidate_id": cid, "status": "completed", "source_sha": "source",
        "analysis_fingerprint": "analysis", "global_analysis_fingerprint": "global",
        "evidence": evidence, "evidence_sha256": digest(evidence),
    }


def merge(candidates, required=None):
    return merge_candidate_evidence(
        candidates, expected_source_sha="source",
        expected_analysis_fingerprint="analysis", expected_global_fingerprint="global",
        required_candidate_ids=required or ["a", "b"],
    )


def test_merges_all_supported_evidence_with_per_candidate_provenance():
    supported = ["CALL", "dispatch", "condition", "assignment", "var_effect", "table_usage"]
    candidates = [candidate(str(i), kind) for i, kind in enumerate(supported)]
    result = merge(candidates, [str(i) for i in range(len(supported))])
    assert result["coverage_complete"] is True
    assert result["candidate_count"] == 6
    assert result["runtime_executed"] is False
    assert set(result["evidence"]) == set(supported)
    assert all(entry["candidate_id"] == str(i)
               for i, kind in enumerate(supported)
               for entry in result["evidence"][kind])


@pytest.mark.parametrize("mutation", [
    lambda c: c.update(source_sha="changed"),
    lambda c: c.update(analysis_fingerprint="changed"),
    lambda c: c.update(global_analysis_fingerprint="changed"),
    lambda c: c.update(status="pending"),
    lambda c: c.update(evidence_sha256="0" * 64),
    lambda c: c["evidence"][0].update(runtime_executed=True),
    lambda c: c["evidence"][0].update(source_file=""),
    lambda c: c["evidence"][0].update(source_sha256="bad"),
    lambda c: c["evidence"][0].update(line_start=0),
    lambda c: c["evidence"][0].update(kind="unproven"),
])
def test_fail_closed_on_invalid_or_unverified_candidate(mutation):
    a, b = candidate("a"), candidate("b")
    mutation(b)
    with pytest.raises(EvidenceMergeError):
        merge([a, b])


def test_rejects_partial_duplicate_and_unexpected_coverage():
    a, b = candidate("a"), candidate("b")
    for payload in ([a], [a, a], [a, b, candidate("c")]):
        with pytest.raises(EvidenceMergeError):
            merge(payload)


def test_merger_does_not_mutate_source_evidence():
    a, b = candidate("a"), candidate("b")
    original = json.dumps([a, b], sort_keys=True)
    merge([a, b])
    assert json.dumps([a, b], sort_keys=True) == original


def test_actual_recursive_trace_adapter_merges_call_and_dispatch():
    from nav_ai.cross_candidate_evidence import candidate_from_recursive_trace
    source = {
        "object_line_start": 1, "source_file": "codeunit/Codeunit80.txt",
        "source_sha256": "a" * 64,
        "parsed": {"procedures": [{"name": "Start", "line_start": 4, "line_end": 8}]},
    }
    trace = {
        "recursive_runtime_executed": False, "truncated": False,
        "dispatch_unresolved": [],
        "call_edges": [{"src": "Codeunit 80.Start", "dst": "Codeunit 80.Next"}],
        "dispatch_evidence": [{
            "src": "Codeunit 80.Start", "dst": "Codeunit 81.@OnRun",
            "source_file": source["source_file"], "source_sha256": source["source_sha256"],
            "line_start": 6, "line_end": 6, "runtime_executed": False,
        }],
    }
    def resolver(owner):
        assert owner == "Codeunit 80"
        return source
    a = candidate_from_recursive_trace(trace, candidate_id="a", source_sha="source",
        analysis_fingerprint="analysis", global_analysis_fingerprint="global",
        source_resolver=resolver)
    b = candidate("b", "condition")
    merged = merge([a, b])
    assert len(merged["evidence"]["CALL"]) == 1
    assert len(merged["evidence"]["dispatch"]) == 1
    assert merged["evidence"]["CALL"][0]["line_start"] == 4
    assert merged["evidence"]["CALL"][0]["line_end"] == 8
    assert merged["evidence"]["dispatch"][0]["candidate_id"] == "a"


@pytest.mark.parametrize("field,value", [
    ("truncated", True),
    ("dispatch_unresolved", [{"reason": "dynamic"}]),
    ("recursive_runtime_executed", True),
])
def test_recursive_adapter_rejects_incomplete_traces(field, value):
    from nav_ai.cross_candidate_evidence import candidate_from_recursive_trace
    trace = {"recursive_runtime_executed": False, "truncated": False,
             "dispatch_unresolved": [], "call_edges": [], "dispatch_evidence": []}
    trace[field] = value
    with pytest.raises(EvidenceMergeError):
        candidate_from_recursive_trace(trace, candidate_id="a", source_sha="source",
            analysis_fingerprint="analysis", global_analysis_fingerprint="global",
            source_resolver=lambda _: {})


def test_process_evidence_condition_effect_table_and_assignment():
    from nav_ai.cross_candidate_evidence import candidate_from_process_evidence
    source = {"object_line_start": 1, "source_file": "codeunit/Codeunit80.txt",
              "source_sha256": "a" * 64,
              "parsed": {"procedures": [{"name": "Start", "line_start": 4, "line_end": 25}]}}
    process = {
        "runtime_evaluated": False, "scope": {"truncated": False},
        "summary": {"unresolved_procedures": []},
        "procedure_ledger": [{
            "procedure": "Codeunit 80.Start", "status": "static_only",
            "runtime_executed": False,
            "conditions": [{"line": 6, "expression": "TRUE", "runtime_executed": False}],
            "effects": [
                {"action": "assignment", "line_start": 7, "line_end": 7, "runtime_executed": False},
                {"action": "record_write", "line_start": 8, "line_end": 8, "runtime_executed": False},
            ],
            "table_usage": [{"table_id": 18, "line_start": 9, "line_end": 9}],
        }],
    }
    from nav_ai.cross_candidate_evidence import merge_candidate_evidence
    a = candidate_from_process_evidence(process, candidate_id="a", source_sha="source",
        analysis_fingerprint="analysis", global_analysis_fingerprint="global",
        source_resolver=lambda _: source)
    merged = merge_candidate_evidence([a], expected_source_sha="source",
        expected_analysis_fingerprint="analysis", expected_global_fingerprint="global",
        required_candidate_ids=["a"])
    assert set(merged["evidence"]) == {"condition", "assignment", "var_effect", "table_usage"}
    assert all(entry["candidate_id"] == "a" and entry["runtime_executed"] is False
               for entries in merged["evidence"].values() for entry in entries)


def test_persisted_manifest_sidecar_integration(tmp_path):
    from nav_ai.cross_candidate_evidence import merge_persisted_candidate_evidence
    import hashlib
    a = candidate("a")
    b = candidate("b", "condition")
    records = {}
    for payload in (a, b):
        cid = payload["candidate_id"]
        raw = json.dumps(payload).encode()
        (tmp_path / (cid + ".json")).write_bytes(raw)
        records[cid] = {
            "candidate_id": cid, "status": "completed",
            "source_sha": "source", "analysis_fingerprint": "analysis",
            "global_analysis_fingerprint": "global",
            "evidence_file": cid + ".json",
            "evidence_file_sha256": hashlib.sha256(raw).hexdigest(),
        }
    manifest = {
        "total_candidate_count": 2, "completed_candidate_count": 2,
        "remaining_candidate_count": 0, "candidates": records,
        "source_sha": "source", "analysis_fingerprint": "analysis",
        "global_analysis_fingerprint": "global",
    }
    (tmp_path / "candidate_manifest.json").write_text(json.dumps(manifest))
    merged = merge_persisted_candidate_evidence(tmp_path, candidate_ids=["a", "b"])
    assert merged["coverage_complete"] and merged["candidate_count"] == 2
    (tmp_path / "b.json").write_text("{}")
    with pytest.raises(EvidenceMergeError):
        merge_persisted_candidate_evidence(tmp_path, candidate_ids=["a", "b"])


def test_legacy_markdown_only_manifest_fails_closed(tmp_path):
    from nav_ai.cross_candidate_evidence import merge_persisted_candidate_evidence
    manifest = {
        "total_candidate_count": 1, "completed_candidate_count": 1,
        "remaining_candidate_count": 0,
        "source_sha": "source", "analysis_fingerprint": "analysis",
        "global_analysis_fingerprint": "global",
        "candidates": {"a": {
            "candidate_id": "a", "status": "completed", "report": "a.md",
            "source_sha": "source", "analysis_fingerprint": "analysis",
            "global_analysis_fingerprint": "global",
        }},
    }
    (tmp_path / "candidate_manifest.json").write_text(json.dumps(manifest))
    (tmp_path / "a.md").write_text("not structured proof")
    with pytest.raises(EvidenceMergeError, match="sidecar unavailable"):
        merge_persisted_candidate_evidence(tmp_path, candidate_ids=["a"])
