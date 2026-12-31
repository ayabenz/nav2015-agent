"""Optional model-agnostic NAV evidence coverage audit.

The model supplies its own requirements and proposed source references. We
check exact original-source locations and hashes; we NEVER infer that the
model's business-language claim follows from a statement merely because a
line was found. No question-specific plans or required tool order.
"""
from __future__ import annotations

import re
from pathlib import Path
from collections.abc import Mapping

from .object_resolver import canonical_nav_identity
from .source_audit import (inspect_nav_object_structure, read_nav_object_cal_source,
                           read_nav_procedure_cal_source)

_SHA = re.compile(r"^[0-9a-f]{64}$")
_KINDS = frozenset({
    "source_statement", "branch_condition", "call_relation", "data_lineage",
    "mutation", "enumeration", "configuration", "runtime",
})
_RECOVERY = {
    "source_statement": ["read_nav_procedure_cal_source", "read_nav_object_cal_source"],
    "branch_condition": ["analyze_nav_procedure_conditions", "read_nav_procedure_cal_source"],
    "call_relation": ["find_nav_direct_callers", "find_nav_direct_callees", "trace_nav_recursive_call_graph"],
    "data_lineage": ["read_nav_procedure_cal_source", "trace_nav_recursive_call_graph"],
    "mutation": ["read_nav_procedure_cal_source", "analyze_nav_procedure_conditions"],
    "enumeration": ["search_nav_source_symbols", "inspect_nav_object_structure"],
    "configuration": ["inspect_nav_object_structure", "read_nav_object_cal_source"],
    "runtime": [],
}


def _verify_static_guarded_call(company: str, target: str, line: int,
                                sha: str, claim: Mapping, root: Path) -> dict:
    """Verify a lexical IF guard on one exact qualified CALL statement.

    This is deliberately narrower than proving an executable causal effect.
    Unknown scope, multiple paths or source mismatch fail closed.
    """
    from .source_audit import _resolve_object
    from .analysis.interprocedural import _calls, _annotate_callsite_cfg_guards

    unknown = {"status": "Unknown", "runtime_verified": False,
               "joint_path_feasibility_verified": False}
    if (claim.get("kind") != "guarded_call"
            or type(claim.get("outcome")) is not bool
            or not all(isinstance(claim.get(key), str) and claim[key].strip()
                       for key in ("condition", "receiver", "procedure"))):
        return {**unknown, "reason": "unsupported_or_incomplete_relation"}
    canonical = canonical_nav_identity(target)
    if not canonical or "." not in canonical:
        return {**unknown, "reason": "qualified_procedure_required"}
    identity, procedure = canonical.split(".", 1)
    if procedure.startswith("@"):
        return {**unknown, "reason": "trigger_body_not_resolved"}
    try:
        source = _resolve_object(root, company, identity)
        if source["source_sha256"] != sha:
            return {**unknown, "reason": "source_sha_mismatch"}
        candidates = [row for row in source["parsed"]["procedures"]
                      if row["name"].casefold() == procedure.casefold()]
        if len(candidates) != 1:
            return {**unknown, "reason": "procedure_scope_ambiguous"}
        proc = candidates[0]
        relative_line = line - int(source["object_line_start"]) + 1
        if not int(proc["line_start"]) <= relative_line <= int(proc["line_end"]):
            return {**unknown, "reason": "line_outside_procedure"}
        calls = []
        for match, _args in _calls(proc["raw"]):
            current = int(proc["line_start"]) + proc["raw"].count(
                "\n", 0, match.start())
            if (current == relative_line
                    and match.group("receiver").strip('"').casefold()
                    == claim["receiver"].strip('"').casefold()
                    and match.group("procedure").strip('"').casefold()
                    == claim["procedure"].strip('"').casefold()):
                calls.append({"line": current})
        if len(calls) != 1:
            return {**unknown, "reason": "callsite_not_unique_or_absent"}
        _annotate_callsite_cfg_guards(proc, calls)
        site = calls[0]
        if site.get("caller_cfg_guard_status") != "static_guard_paths":
            return {**unknown, "reason": "cfg_scope_unresolved"}
        paths = site.get("caller_cfg_guards") or []
        if len(paths) != 1 or site.get("caller_guard_paths_truncated"):
            return {**unknown, "reason": "guard_paths_ambiguous"}
        norm = lambda x: re.sub(r"\s+", "", str(x)).casefold()
        condition = norm(claim["condition"])
        guards = [guard for guard in paths[0]
                  if "if" in guard and norm(guard["if"]) == condition]
        if len(guards) != 1:
            return {**unknown, "reason": "requested_guard_not_established"}
        observed = guards[0]["outcome"]
        return {"status": "Verified" if observed is claim["outcome"] else "Contradicted",
                "reason": "source_cfg_guard_at_exact_callsite",
                "source_sha256": sha, "target": canonical, "line": line,
                "runtime_verified": False, "joint_path_feasibility_verified": False,
                "verification_scope": "static_lexical_guard_only"}
    except (ValueError, KeyError, OSError, FileNotFoundError, TypeError):
        return {**unknown, "reason": "original_source_or_cfg_unavailable"}


def assess_nav_evidence_sufficiency(
    company: str,
    requirements: list[dict],
    observations: list[dict],
    unresolved: list[dict] | None = None,
    data_dir: str = "data",
) -> dict:
    """Audit source reference coverage without certifying business meaning.

    Every source observation is re-read from original C/AL, never accepted
    solely on the client's declared status, citation or text. Source-location
    attestation is strictly weaker than static causal/semantic verification.
    """
    if not isinstance(company, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", company):
        raise ValueError("invalid company")
    if not isinstance(requirements, list) or not 1 <= len(requirements) <= 24:
        raise ValueError("requirements must contain 1..24 entries")
    if not isinstance(observations, list) or len(observations) > 48:
        raise ValueError("too many observations")
    if unresolved is None:
        unresolved = []
    if not isinstance(unresolved, list) or len(unresolved) > 48:
        raise ValueError("invalid unresolved observations")
    if not isinstance(data_dir, str) or not data_dir:
        raise ValueError("invalid data_dir")
    reqs = {}
    for row in requirements:
        if not isinstance(row, Mapping):
            raise ValueError("invalid requirement")
        key = row.get("id")
        kind = row.get("evidence_kind")
        if not isinstance(key, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", key) or key in reqs:
            raise ValueError("requirement ids must be unique and short")
        if kind not in _KINDS:
            raise ValueError("invalid evidence_kind")
        reqs[key] = {"id": key, "evidence_kind": kind, "source_attested": False,
                     "semantic_verified": False, "observation_indexes": [],
                     "unresolved_reasons": [], "suggested_tools": _RECOVERY[kind]}
    records = []
    source_metadata = {}
    root = Path(data_dir)
    for index, row in enumerate(observations):
        if not isinstance(row, Mapping):
            raise ValueError("invalid observation")
        key = row.get("requirement_id")
        if key not in reqs:
            raise ValueError("observation refers to unknown requirement")
        target = row.get("target")
        sha = row.get("source_sha256")
        line = row.get("line")
        statement = row.get("statement")
        status, reason = "not_attested", "invalid_or_missing_source_reference"
        citation = None
        if (isinstance(target, str) and isinstance(sha, str)
                and _SHA.fullmatch(sha) and type(line) is int and line >= 1
                and isinstance(statement, str) and 1 <= len(statement) <= 300):
            canonical = canonical_nav_identity(target)
            if canonical:
                object_target, separator, procedure_name = canonical.partition(".")
                try:
                    if object_target not in source_metadata:
                        source_metadata[object_target] = inspect_nav_object_structure(
                            company, object_target, root)
                    structure = source_metadata[object_target]
                    meta = structure["source"]
                    scope_ok = True
                    if separator:
                        # A qualified procedure must really exist AND contain
                        # the proposed line. Object-only matching would attest
                        # a statement belonging to another procedure.
                        if procedure_name.startswith("@"):
                            # NAV trigger/action bodies require source-backed
                            # entrypoint resolution, not guessed line ranges.
                            entry = read_nav_procedure_cal_source(
                                company, canonical, root, max_chars=32000)
                            scope_ok = (entry["line_start"] <= line <= entry["line_end"]
                                        and entry["source_sha256"] == sha)
                        else:
                            procedure_rows = [
                                item for item in structure.get("procedures", [])
                                if item["name"].casefold() == procedure_name.casefold()]
                            scope_ok = (
                                len(procedure_rows) == 1
                                and procedure_rows[0]["line_start"] <= line
                                <= procedure_rows[0]["line_end"]
                            )
                        if not scope_ok:
                            reason = "line_outside_qualified_procedure_or_target_unresolved"
                    offset = line - meta["object_line_start"] + 1
                    if scope_ok and 1 <= offset <= meta["object_line_end"] - meta["object_line_start"] + 1:
                        excerpt = read_nav_object_cal_source(
                            company, object_target, root, start_line=offset,
                            end_line=offset, max_chars=1000)
                        body = excerpt["source"].partition(": ")[2]
                        if excerpt["source_sha256"] != sha:
                            reason = "source_hash_mismatch"
                        elif statement not in body:
                            reason = "statement_not_on_original_source_line"
                        else:
                            status, reason = "source_location_attested", "exact_original_source_line_and_hash"
                            citation = excerpt["source_citation"]
                    elif scope_ok:
                        reason = "line_outside_object"
                except (OSError, ValueError, KeyError, TypeError):
                    reason = "source_unavailable_or_unresolvable"
            else:
                reason = "canonical_object_or_procedure_target_required"
        structural = None
        if row.get("structural_claim") is not None:
            structural = (
                _verify_static_guarded_call(company, target, line, sha,
                                            row["structural_claim"], root)
                if status == "source_location_attested"
                   and isinstance(row["structural_claim"], Mapping)
                else {"status": "Unknown", "reason": "source_not_attested_or_invalid_claim",
                      "runtime_verified": False}
            )
        records.append({"index": index, "requirement_id": key,
                        "status": status, "reason": reason, "source_citation": citation,
                        "runtime_verified": False, "claim_semantically_verified": False,
                        **({"structural_relation": structural} if structural else {})})
        reqs[key]["observation_indexes"].append(index)
        if status == "source_location_attested":
            reqs[key]["source_attested"] = True
    for row in unresolved:
        if not isinstance(row, Mapping) or row.get("requirement_id") not in reqs:
            raise ValueError("unresolved observation refers to unknown requirement")
        reason = row.get("reason")
        if not isinstance(reason, str) or not 1 <= len(reason) <= 160:
            raise ValueError("invalid unresolved reason")
        reqs[row["requirement_id"]]["unresolved_reasons"].append(reason)
    requirements_out = []
    for req in reqs.values():
        if not req["source_attested"]:
            req["unresolved_reasons"].append("no_independently_attested_original_source_line")
        if req["evidence_kind"] in ("call_relation", "data_lineage", "mutation",
                                    "branch_condition", "enumeration", "configuration"):
            req["unresolved_reasons"].append("causal_or_membership_semantics_not_proven_by_source_line")
        if req["evidence_kind"] == "runtime":
            req["unresolved_reasons"].append("runtime_execution_not_observed")
        req["coverage_status"] = (
            "source_reference_attested" if req["source_attested"]
            else "missing_source_attestation")
        requirements_out.append(req)
    gaps = [{"requirement_id": r["id"], "evidence_kind": r["evidence_kind"],
             "reasons": r["unresolved_reasons"], "suggested_tools": r["suggested_tools"]}
            for r in requirements_out if r["unresolved_reasons"]]
    return {
        "schema_version": "nav-evidence-sufficiency-v1",
        "status": "partial" if gaps else "source_references_attested",
        "requirements": requirements_out,
        "observations": records,
        "unresolved": gaps,
        "source_reference_coverage": sum(r["source_attested"] for r in requirements_out) / len(reqs),
        "requirement_set_is_client_supplied": True,
        "independent_semantic_answer_verified": False,
        "runtime_verified": False,
        "stop_decision": "model_owned",
        "interpretation": ("This audit validates exact source references and exposes gaps; "
                           "it does not establish causal applicability, exhaustive enumeration, "
                           "active configuration, or full answer correctness."),
    }
