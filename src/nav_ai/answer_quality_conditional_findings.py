"""Produce conservative, source-audited conditional findings from NAV CFG.

A finding explains which *source branch* contains which observed operation.
It does not assert that NAV executed it, that the branch can be reached, or
that every upstream data dependency has been resolved.
"""
from __future__ import annotations

import re
from collections.abc import Mapping

_CAUSAL_EFFECTS = frozenset({
    "ERROR", "FIELDERROR", "TESTFIELD", "VALIDATE", "INSERT", "MODIFY",
    "DELETE", "DELETEALL", "COMMIT", "EXIT",
})


def _guards_compatible(a: list[Mapping], b: list[Mapping]) -> bool:
    seen = {}
    for entry in [*a, *b]:
        if not isinstance(entry, Mapping):
            continue
        key = entry.get("condition")
        val = entry.get("required_branch")
        if not isinstance(key, str) or type(val) is not bool:
            continue
        if key in seen and seen[key] != val:
            return False
        seen[key] = val
    return True


def synthesize_conditional_findings(cfg_results: list[Mapping],
                                    *, max_findings: int = 20) -> dict:
    if type(max_findings) is not int or not 0 <= max_findings <= 100:
        raise ValueError("invalid finding budget")
    findings, unresolved, truncated = [], [], False
    for cfg in cfg_results:
        if not isinstance(cfg, Mapping):
            continue
        target = cfg.get("target")
        if cfg.get("status") not in ("static_observations", "no_supported_events"):
            unresolved.append({"target": target, "reason": "incomplete_or_unavailable_CFG"})
            continue
        filters = cfg.get("record_filters") or []
        for effect in cfg.get("events", []):
            if not isinstance(effect, Mapping) or effect.get("operation") not in _CAUSAL_EFFECTS:
                continue
            if len(findings) >= max_findings:
                truncated = True
                break
            if not effect.get("source_line_verified"):
                unresolved.append({
                    "target": target, "line": effect.get("line"),
                    "reason": "operation_line_not_original_source_attested"})
                continue
            guards = [dict(g) for g in effect.get("path_predicates", [])
                      if isinstance(g, Mapping)]
            related_filters = []
            for item in filters:
                if not isinstance(item, Mapping) or not item.get("source_line_verified"):
                    continue
                if (type(item.get("line")) is not int
                        or type(effect.get("line")) is not int
                        or item["line"] >= effect["line"]
                        or not _guards_compatible(guards, item.get("path_predicates", []))):
                    continue
                record = item.get("record")
                if not isinstance(record, str) or not any(
                    re.search(r"(?i)(?<!\w)" + re.escape(record) + r"\s*\.",
                              str(guard.get("condition", "")))
                    for guard in guards):
                    continue
                related_filters.append({
                    "record": record, "operation": item.get("operation"),
                    "statement": item.get("statement"),
                    "line": item.get("line"),
                    "source_citation": item.get("source_citation"),
                    "relationship": "possible_preceding_filter_on_guard_record",
                    "data_flow_verified": False,
                })
            condition_text = " AND ".join(
                ("(" + str(g.get("condition")) + ")"
                 if g.get("required_branch") is True
                 else "NOT (" + str(g.get("condition")) + ")")
                for g in guards)
            finding = {
                "target": target,
                "status": "Conditional" if guards else "VerifiedStaticStatement",
                "condition": condition_text or None,
                "operation": effect["operation"],
                "statement": effect.get("statement"),
                "source_citation": effect.get("source_citation"),
                "source_sha256": effect.get("source_sha256"),
                "line": effect["line"],
                "related_record_filters": related_filters[-8:],
                "branch_feasibility_verified": False,
                "filter_to_guard_data_flow_verified": False,
                "runtime_verified": False,
                "business_semantics_verified": False,
            }
            findings.append(finding)
        if truncated:
            break
    return {
        "status": "source_attested_static_findings" if findings else "unresolved",
        "findings": findings,
        "unresolved": unresolved,
        "truncated": truncated,
        "full_reasoning_coverage_verified": False,
        "semantic_answer_verified": False,
        "runtime_verified": False,
    }


def render_provisional_source_explanation(
        findings: Mapping, *, max_items: int = 5) -> str | None:
    """Readable, explicitly provisional static source account (Indonesian).

    Operation names and original statements are preserved; we do not invent
    business values, active configurations or unobserved downstream effects.
    """
    if type(max_items) is not int or not 0 <= max_items <= 20:
        raise ValueError("invalid provisional answer budget")
    lines = []
    for item in findings.get("findings", [])[:max_items]:
        if not isinstance(item, Mapping) or not item.get("source_citation"):
            continue
        condition = item.get("condition")
        prefix = (f"Pada source {item.get('target')}, jika {condition}, "
                  if condition else f"Pada source {item.get('target')}, ")
        lines.append(
            prefix + f"terdapat perintah {item.get('operation')} "
            f"({item.get('statement')}). "
            f"Bukti: {item.get('source_citation')}.")
        filters = item.get("related_record_filters", [])
        for source_filter in filters[-3:]:
            lines.append(
                f"Filter sebelumnya pada record {source_filter.get('record')}: "
                f"{source_filter.get('statement')} "
                f"({source_filter.get('source_citation')}); keterkaitan "
                "data flow belum diverifikasi.")
    if not lines:
        return None
    lines.append(
        "Penjelasan ini hanya berdasarkan source statis; ketersampaian "
        "jalur, nilai konfigurasi aktif, dan eksekusi runtime belum terbukti.")
    return "\n".join(lines)
