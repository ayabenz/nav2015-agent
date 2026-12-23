"""Provenance-bound hybrid evidence fusion and retrieval gap classification.

Combines symbol identities, original-source responses, indexed CALL evidence,
and static CFG observations without equating co-occurrence with causal proof.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

_SHA = re.compile(r"^[0-9a-f]{64}$")


def _body(value: object) -> Mapping:
    if not isinstance(value, Mapping):
        return {}
    result = value.get("result")
    return result if isinstance(result, Mapping) else value


def fuse_evidence(*, ranked: Mapping, source_reads: list[Mapping],
                  dependency: Mapping, cfg: list[Mapping],
                  max_items: int = 30) -> dict:
    if type(max_items) is not int or not 0 <= max_items <= 100:
        raise ValueError("invalid evidence cap")
    objects, diagnostics, seen = {}, [], set()
    for candidate in ranked.get("candidates", []):
        if not isinstance(candidate, Mapping) or not isinstance(candidate.get("target"), str):
            continue
        identity = candidate["target"]
        source_sha = candidate.get("source_sha256")
        if source_sha is not None and not (
                isinstance(source_sha, str) and _SHA.fullmatch(source_sha)):
            diagnostics.append({"target": identity, "reason": "invalid_symbol_source_hash"})
            continue
        objects[identity] = {
            "identity": identity, "symbol_sha256": source_sha,
            "source_sha256": None, "source_read_status": "not_read",
            "symbol_names": [str(candidate.get("symbol", ""))],
            "evidence_kinds": ["indexed_symbol"],
            "source_provenance_consistent": None,
            "semantically_verified": False,
        }
    for read in source_reads:
        candidate = read.get("candidate") or {}
        identity = candidate.get("target")
        if identity not in objects:
            continue
        result = _body(read.get("reader"))
        source_file = result.get("source_file")
        sha = result.get("source_sha256")
        match = isinstance(sha, str) and bool(_SHA.fullmatch(sha))
        expected = objects[identity]["symbol_sha256"]
        consistent = bool(match and (not expected or sha == expected))
        item = objects[identity]
        item["source_sha256"] = sha if match else None
        item["source_read_status"] = (
            "source_identity_consistent" if consistent
            else "mismatch_or_missing_provenance")
        item["source_provenance_consistent"] = consistent
        item["source_file"] = source_file
        if not consistent:
            diagnostics.append({"target": identity,
                                "reason": "source_sha_mismatch_or_missing"})
        else:
            item["evidence_kinds"].append("original_source")
    effects = []
    for record in cfg:
        if not isinstance(record, Mapping):
            continue
        target = record.get("target")
        if target is None:
            continue
        for event in record.get("events", []):
            if not isinstance(event, Mapping):
                continue
            key = (target, event.get("line"), event.get("operation"),
                   tuple((p.get("condition"), p.get("required_branch"))
                         for p in event.get("path_predicates", [])))
            if key in seen:
                continue
            seen.add(key)
            effects.append({
                "target": target, "event": event,
                "static": True, "runtime_verified": False,
                "causal_path_verified": False,
                "semantic_claim_verified": False,
            })
            if len(effects) >= max_items:
                break
        if len(effects) >= max_items:
            break
    blocked = dependency.get("blocked", []) if isinstance(dependency, Mapping) else []
    for entry in blocked:
        if isinstance(entry, Mapping):
            diagnostics.append({"tool": entry.get("tool"),
                                "reason": entry.get("reason", "unresolved")})
    missing = list(dict.fromkeys(
        d["reason"] for d in diagnostics if d.get("reason")
    ))
    return {
        "status": "partial_evidence" if objects or effects else "unresolved",
        "objects": list(objects.values())[:max_items],
        "cfg_effects": effects,
        "unresolved_proof_gaps": missing,
        "candidate_count": ranked.get("total_ranked", 0),
        "original_source_provenance_checked": sum(
            o["source_provenance_consistent"] is True for o in objects.values()),
        "full_retrieval_coverage_verified": False,
        "cfg_path_feasibility_verified": False,
        "semantic_answer_verified": False,
        "runtime_verified": False,
    }


def resolve_cfg_source_identity(procedure_target: str, condition_response: Mapping,
                                source_reads: list[Mapping]) -> dict:
    """Correlate condition CFG to source reader only by exact object and SHA.

    No inferred object IDs, no hash substitution across source generations.
    A match supports static identity, NOT claim line verification.
    """
    if not isinstance(procedure_target, str) or "." not in procedure_target:
        return {"status": "unresolved", "source_sha256": None}
    object_target = procedure_target.split(".", 1)[0]
    normalized_target = "".join(object_target.casefold().split())
    payload = _body(condition_response)
    cond_evidence = payload.get("evidence")
    if not isinstance(cond_evidence, Mapping):
        return {"status": "unresolved", "source_sha256": None}
    condition_file = cond_evidence.get("source_file")
    for item in source_reads:
        if not isinstance(item, Mapping):
            continue
        candidate = item.get("candidate")
        if not isinstance(candidate, Mapping) or "".join(
                str(candidate.get("target") or "").casefold().split()
        ) != normalized_target:
            continue
        reader = _body(item.get("reader"))
        reader_file = reader.get("source_file")
        indexed_file = candidate.get("source_file")
        digest = reader.get("source_sha256")
        indexed_digest = candidate.get("source_sha256")
        if (isinstance(digest, str) and _SHA.fullmatch(digest)
                and indexed_digest == digest
                and isinstance(condition_file, str)
                and condition_file == reader_file == indexed_file):
            return {"status": "source_identity_consistent",
                    "source_sha256": digest, "source_file": condition_file,
                    "claim_line_verified": False, "runtime_verified": False}
    return {"status": "unresolved", "source_sha256": None,
            "reason": "no_exact_source_reader_and_CFG_identity_match",
            "claim_line_verified": False, "runtime_verified": False}
