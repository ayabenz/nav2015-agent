"""Fail-closed cross-candidate evidence merging for static NAV analysis.

Only structured, digest-verified candidate evidence is eligible. Markdown
summaries and runtime execution assumptions are never treated as graph proof.
"""
from __future__ import annotations

from collections import defaultdict
from copy import deepcopy
from hashlib import sha256
import json
from typing import Any


class EvidenceMergeError(ValueError):
    """Candidate evidence cannot be safely combined."""


def _digest(payload: Any) -> str:
    return sha256(json.dumps(payload, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=False).encode("utf-8")).hexdigest()


def merge_candidate_evidence(
    candidates: list[dict[str, Any]],
    *,
    expected_source_sha: str,
    expected_analysis_fingerprint: str,
    expected_global_fingerprint: str,
    required_candidate_ids: list[str],
) -> dict[str, Any]:
    """Merge fully covered, compatible structured candidate evidence.

    Input candidates contain an 'evidence' list and 'evidence_sha256' digest
    computed from that list. Every edge retains its own candidate provenance.
    """
    if not all(isinstance(x, str) and x for x in (
        expected_source_sha, expected_analysis_fingerprint, expected_global_fingerprint
    )):
        raise EvidenceMergeError("Expected provenance identities must be nonempty")
    if not isinstance(required_candidate_ids, list) or not required_candidate_ids or (
        len(set(required_candidate_ids)) != len(required_candidate_ids)
    ) or any(not isinstance(x, str) or not x for x in required_candidate_ids):
        raise EvidenceMergeError("Invalid required candidate coverage")
    if not isinstance(candidates, list):
        raise EvidenceMergeError("Candidates must be a list")

    by_id = {}
    for candidate in candidates:
        if not isinstance(candidate, dict):
            raise EvidenceMergeError("Invalid candidate payload")
        cid = candidate.get("candidate_id")
        if not isinstance(cid, str) or not cid or cid in by_id:
            raise EvidenceMergeError("Missing or duplicate candidate identity")
        by_id[cid] = candidate
    if set(by_id) != set(required_candidate_ids):
        raise EvidenceMergeError("Incomplete or unexpected candidate coverage")

    merged = defaultdict(list)
    for cid in sorted(by_id):
        candidate = by_id[cid]
        if candidate.get("status") not in ("completed", "completed_with_gaps"):
            raise EvidenceMergeError(f"Candidate not completed: {cid}")
        for key, expected in (
            ("source_sha", expected_source_sha),
            ("analysis_fingerprint", expected_analysis_fingerprint),
            ("global_analysis_fingerprint", expected_global_fingerprint),
        ):
            if candidate.get(key) != expected:
                raise EvidenceMergeError(f"Candidate {cid} has incompatible {key}")
        evidence = candidate.get("evidence")
        if not isinstance(evidence, list) or candidate.get("evidence_sha256") != _digest(evidence):
            raise EvidenceMergeError(f"Missing or mismatched evidence digest: {cid}")
        for item in evidence:
            if not isinstance(item, dict):
                raise EvidenceMergeError(f"Invalid evidence item: {cid}")
            kind = item.get("kind")
            if kind not in ("CALL", "dispatch", "condition", "assignment",
                            "var_effect", "table_usage"):
                raise EvidenceMergeError(f"Unsupported evidence kind: {cid}")
            if not isinstance(item.get("source_file"), str) or not item["source_file"]:
                raise EvidenceMergeError(f"Missing source provenance: {cid}")
            if not isinstance(item.get("source_sha256"), str) or len(item["source_sha256"]) != 64:
                raise EvidenceMergeError(f"Missing source digest: {cid}")
            start, end = item.get("line_start"), item.get("line_end")
            if (type(start) is not int or type(end) is not int or
                    start < 1 or end < start):
                raise EvidenceMergeError(f"Invalid source span: {cid}")
            if item.get("runtime_executed") is not False:
                raise EvidenceMergeError(f"Runtime proof cannot be inferred: {cid}")
            if kind in ("CALL", "dispatch") and not all(
                isinstance(item.get(field), str) and item[field]
                for field in ("src", "dst")
            ):
                raise EvidenceMergeError(f"Missing edge endpoints: {cid}")
            record = deepcopy(item)
            record["candidate_id"] = cid
            record["analysis_fingerprint"] = expected_analysis_fingerprint
            record["runtime_executed"] = False
            merged[kind].append(record)

    return {
        "schema_version": 1,
        "source_sha": expected_source_sha,
        "analysis_fingerprint": expected_analysis_fingerprint,
        "global_analysis_fingerprint": expected_global_fingerprint,
        "candidate_count": len(by_id),
        "coverage_complete": True,
        "runtime_executed": False,
        "evidence": {kind: sorted(records, key=lambda x: (
            x["candidate_id"], x["source_file"], x["line_start"],
            x.get("src", ""), x.get("dst", "")
        )) for kind, records in sorted(merged.items())},
    }

def candidate_from_recursive_trace(trace: dict[str, Any], *, candidate_id: str,
        source_sha: str, analysis_fingerprint: str,
        global_analysis_fingerprint: str, source_resolver) -> dict[str, Any]:
    """Adapt actual recursive trace edges using source-resolved provenance."""
    if not isinstance(trace, dict) or trace.get("recursive_runtime_executed") is not False:
        raise EvidenceMergeError("Missing static-only recursive trace")
    if trace.get("truncated") or trace.get("dispatch_unresolved"):
        raise EvidenceMergeError("Incomplete recursive trace coverage")
    if not isinstance(trace.get("call_edges"), list) or not isinstance(trace.get("dispatch_evidence"), list):
        raise EvidenceMergeError("Missing structured edge evidence")
    if not all(isinstance(value, str) and value for value in (
        candidate_id, source_sha, analysis_fingerprint, global_analysis_fingerprint
    )):
        raise EvidenceMergeError("Missing candidate or provenance identity")
    evidence = []
    for edge in trace["call_edges"]:
        src, dst = edge.get("src"), edge.get("dst")
        if not isinstance(src, str) or "." not in src or not isinstance(dst, str) or not dst:
            raise EvidenceMergeError("Invalid CALL edge")
        owner, name = src.split(".", 1)
        source = source_resolver(owner)
        matches = [p for p in source.get("parsed", {}).get("procedures", [])
                   if p.get("name", "").casefold() == name.casefold()]
        if len(matches) != 1:
            raise EvidenceMergeError(f"Ambiguous procedure source: {src}")
        proc = matches[0]
        start = source["object_line_start"] + proc["line_start"] - 1
        end = source["object_line_start"] + proc.get("line_end", proc["line_start"]) - 1
        evidence.append({
            "kind": "CALL", "src": src, "dst": dst,
            "source_file": source["source_file"], "source_sha256": source["source_sha256"],
            "line_start": start, "line_end": end, "runtime_executed": False,
        })
    for edge in trace["dispatch_evidence"]:
        if edge.get("runtime_executed") is not False:
            raise EvidenceMergeError("Dispatch missing static-only proof")
        evidence.append({**deepcopy(edge), "kind": "dispatch", "runtime_executed": False})
    return {
        "candidate_id": candidate_id, "status": "completed",
        "source_sha": source_sha, "analysis_fingerprint": analysis_fingerprint,
        "global_analysis_fingerprint": global_analysis_fingerprint,
        "evidence": evidence, "evidence_sha256": _digest(evidence),
    }

def candidate_from_process_evidence(process: dict[str, Any], *,
        candidate_id: str, source_sha: str, analysis_fingerprint: str,
        global_analysis_fingerprint: str, source_resolver) -> dict[str, Any]:
    """Adapt process condition/effect/table evidence with exact source spans."""
    if not isinstance(process, dict) or process.get("runtime_evaluated") is not False:
        raise EvidenceMergeError("Process evidence must explicitly be static")
    if process.get("scope", {}).get("truncated") or process.get("summary", {}).get("unresolved_procedures"):
        raise EvidenceMergeError("Process evidence is incomplete")
    ledger = process.get("procedure_ledger")
    if not isinstance(ledger, list):
        raise EvidenceMergeError("Missing process evidence ledger")
    evidence = []
    for item in ledger:
        if not isinstance(item, dict) or item.get("runtime_executed") is not False:
            raise EvidenceMergeError("Unverified procedure ledger")
        node = item.get("procedure")
        if not isinstance(node, str) or "." not in node:
            raise EvidenceMergeError("Invalid procedure node")
        owner, name = node.split(".", 1)
        source = source_resolver(owner)
        matches = [p for p in source.get("parsed", {}).get("procedures", [])
                   if p.get("name", "").casefold() == name.casefold()]
        if len(matches) != 1:
            raise EvidenceMergeError(f"Ambiguous source procedure: {node}")
        proc = matches[0]
        offset = source["object_line_start"] - 1
        proc_start = offset + proc["line_start"]
        proc_end = offset + proc.get("line_end", proc["line_start"])
        if item.get("status") not in ("static_only", "snapshot_evaluated"):
            raise EvidenceMergeError(f"Unverified process evidence: {node}")
        def add(kind, payload, line_start, line_end):
            if type(line_start) is not int or type(line_end) is not int:
                raise EvidenceMergeError(f"Missing source span: {node}")
            if not proc_start <= line_start <= line_end <= proc_end:
                raise EvidenceMergeError(f"Evidence span outside procedure: {node}")
            evidence.append({
                "kind": kind, "procedure": node,
                "source_file": source["source_file"],
                "source_sha256": source["source_sha256"],
                "line_start": line_start, "line_end": line_end,
                "details": deepcopy(payload), "runtime_executed": False,
            })
        for condition in item.get("conditions", []):
            if condition.get("runtime_executed") is not False:
                raise EvidenceMergeError("Unverified condition")
            line = condition.get("line")
            add("condition", condition, line, line)
        for effect in item.get("effects", []):
            if effect.get("runtime_executed") is not False:
                raise EvidenceMergeError("Unverified effect")
            action = effect.get("action")
            kind = "assignment" if action == "assignment" else "var_effect"
            add(kind, effect, effect.get("line_start"), effect.get("line_end"))
        for table in item.get("table_usage", []):
            if not isinstance(table, dict):
                raise EvidenceMergeError("Invalid table metadata")
            start = table.get("line_start")
            end = table.get("line_end", start)
            add("table_usage", table, start, end)
    return {
        "candidate_id": candidate_id, "status": "completed",
        "source_sha": source_sha, "analysis_fingerprint": analysis_fingerprint,
        "global_analysis_fingerprint": global_analysis_fingerprint,
        "evidence": evidence, "evidence_sha256": _digest(evidence),
    }


def merge_persisted_candidate_evidence(results_dir, *, candidate_ids: list[str]) -> dict[str, Any]:
    """Load candidate_manifest.json and digest-verified JSON evidence sidecars.

    Legacy Markdown-only reports are not accepted as structured evidence.
    """
    from pathlib import Path
    from .candidate_results import _load_manifest, _report_path
    root, manifest = _load_manifest(Path(results_dir))
    records = manifest["candidates"]
    if not candidate_ids or len(set(candidate_ids)) != len(candidate_ids):
        raise EvidenceMergeError("Invalid requested coverage")
    candidates = []
    for cid in candidate_ids:
        record = records.get(cid)
        if not isinstance(record, dict) or record.get("status") not in ("completed", "completed_with_gaps"):
            raise EvidenceMergeError(f"Candidate missing or incomplete: {cid}")
        path = _report_path(root, record.get("evidence_file"))
        if path is None or path.suffix.lower() != ".json":
            raise EvidenceMergeError(f"Structured evidence sidecar unavailable: {cid}")
        try:
            raw = path.read_bytes()
            if len(raw) > 20_000_000 or sha256(raw).hexdigest() != record.get("evidence_file_sha256"):
                raise EvidenceMergeError(f"Evidence sidecar digest mismatch: {cid}")
            payload = json.loads(raw)
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            raise EvidenceMergeError(f"Invalid evidence sidecar: {cid}") from exc
        if not isinstance(payload, dict) or payload.get("candidate_id") != cid:
            raise EvidenceMergeError(f"Evidence candidate identity mismatch: {cid}")
        for field in ("source_sha", "analysis_fingerprint", "global_analysis_fingerprint"):
            if payload.get(field) != record.get(field, manifest.get(field)):
                raise EvidenceMergeError(f"Sidecar {field} mismatch: {cid}")
        candidates.append(payload)
    return merge_candidate_evidence(candidates,
        expected_source_sha=manifest["source_sha"],
        expected_analysis_fingerprint=manifest["analysis_fingerprint"],
        expected_global_fingerprint=manifest["global_analysis_fingerprint"],
        required_candidate_ids=candidate_ids)
