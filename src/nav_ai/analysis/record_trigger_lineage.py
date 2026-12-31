"""Source-attested potential C/AL Table trigger lineage, never runtime evidence."""
from __future__ import annotations

from typing import Any

from .entrypoint_bodies import discover_entrypoint_bodies


def _possible_trigger_body_effects(
    source: dict[str, str], entry: dict[str, Any],
    *, max_effects: int = 6,
) -> dict[str, Any]:
    """Bounded CFG of an exact original Table trigger body, not executed code."""
    from .assignment_flow import analyze_assignment_flow
    from .control_flow import analyze_control_flow
    from .static_causal_evidence import summarize_static_causal_evidence

    body = str(entry.get("body", ""))
    original = source["object_text"]
    # Different declarations can have identical bodies. In that case no
    # exact source-line claim is made from an ambiguous body substring.
    unique = bool(body.strip()) and original.count(body) == 1
    if not unique:
        return {
            "status": "body_source_offset_unresolved",
            "source_line_attested": False,
            "possible_effect_count": 0, "effects": [],
            "runtime_evaluated": False,
        }
    start = original.index(body)
    absolute_line = (int(source.get("object_line_start", 1))
                     + original.count("\n", 0, start))
    cfg = analyze_control_flow(
        body, source_file=source["source_file"],
        line_offset=absolute_line - 1,
    )
    flow = analyze_assignment_flow(cfg["nodes"], source["source_file"])
    causal = summarize_static_causal_evidence(
        flow, source_file=source["source_file"],
        source_sha256=source["source_sha256"],
        cfg_diagnostics=cfg.get("diagnostics", []),
        max_chains=max_effects,
    )
    return {
        "status": ("source_attested_static_body"
                   if not cfg.get("diagnostics") else "partial_cfg_parse"),
        "source_line_attested": True,
        "source_file": source["source_file"],
        "source_sha256": source["source_sha256"],
        "source_body_start_line": absolute_line,
        "possible_effect_count": causal["total_effect_candidates"],
        "effects": [{
            "line": item["source_line"],
            "possible_effect": item["possible_effect"],
            "cause": item["cause"],
            "claim_status": item["claim_status"],
            "evidence_gaps": item["evidence_gaps"],
        } for item in causal["chains"]],
        "truncated": causal["truncated"],
        "runtime_evaluated": False,
        "trigger_code_execution_verified": False,
    }


def attach_record_trigger_lineage(
    events: list[dict[str, Any]],
    declared_records: dict[str, int],
    table_sources: dict[int, dict[str, str]],
    *,
    source_table_id: int | None = None,
    max_attestations: int = 24,
) -> dict[str, Any]:
    """Attach a Table trigger *candidate* only with its original source identity.

    The source may prove a trigger declaration exists. Runtime execution,
    committed writes, field validation outcomes, permissions, and rollback are
    not inferred. Absent/unresolved source is explicitly an evidence gap.
    """
    if not 1 <= max_attestations <= 128:
        raise ValueError("invalid bounded trigger evidence budget")
    trigger_events = [e for e in events
                      if e.get("kind") == "record_mutation_candidate"]
    attested = 0
    unresolved = 0
    truncated = False
    cache: dict[int, list[dict[str, Any]]] = {}

    for event in trigger_events:
        receiver = str(event.get("receiver", "")).strip().strip('"')
        table_id = declared_records.get(receiver.casefold())
        if table_id is None and receiver.casefold() == "rec":
            table_id = source_table_id
        trigger = event.get("trigger")
        event["record_trigger_lineage"] = {
            "receiver": receiver,
            "table_id": table_id,
            "trigger": trigger,
            "trigger_request": event.get("trigger_request"),
            "trigger_may_run": event.get("trigger_may_run"),
            "table_trigger_source_verified": False,
            "trigger_code_execution_verified": False,
            "runtime_executed": False,
            "database_write_verified": False,
            "candidate": None,
            "status": "unresolved",
        }
        item = event["record_trigger_lineage"]
        if event.get("trigger_may_run") is False:
            item["status"] = "disabled_by_static_runtrigger_flag"
            continue
        if not isinstance(table_id, int) or table_id not in table_sources:
            item["status"] = "record_type_or_original_table_source_unavailable"
            unresolved += 1
            continue
        if not trigger:
            item["status"] = "trigger_identity_unresolved"
            unresolved += 1
            continue
        if attested >= max_attestations:
            item["status"] = "trigger_attestation_budget_exhausted"
            truncated = True
            continue

        source = table_sources[table_id]
        if trigger == "OnValidate":
            from .assignment_flow import _split_record_args
            from .semantic_conditions import parse_table_metadata
            args = _split_record_args(str(event.get("arguments", "")))
            if not args:
                item["status"] = "validation_field_unresolved"
                unresolved += 1
                continue
            field_name = args[0].strip().strip('"')
            try:
                metadata = parse_table_metadata(
                    source["object_text"], source["source_file"])
            except (KeyError, ValueError):
                item["status"] = "validation_table_metadata_unresolved"
                unresolved += 1
                continue
            field = metadata["fields"].get(field_name.casefold())
            if field is None:
                item["status"] = "validation_field_not_in_original_table"
                unresolved += 1
                continue
            item["field"] = {
                "id": field["id"], "name": field["name"],
                "type": field["data_type"],
                "source_file": source["source_file"],
            }
            if not field["on_validate_declared"]:
                item["status"] = "field_onvalidate_declaration_not_attested"
                unresolved += 1
                continue
            line = int(source.get("object_line_start", 1)) + int(
                field["on_validate_line"]) - 1
            item["candidate"] = {
                "object": f"Table {table_id}",
                "entry_id": f"Table {table_id}.Field[{field['id']}].OnValidate",
                "source_file": source["source_file"],
                "source_sha256": source["source_sha256"],
                "line_start": line,
                "line_end": None,
                "body_extracted": False,
                "runtime_invoked": False,
            }
            item["table_trigger_source_verified"] = True
            item["status"] = "source_attested_potential_field_validation"
            attested += 1
            continue
        if table_id not in cache:
            try:
                found = discover_entrypoint_bodies(source_items=[(
                    source["source_file"], source["source_file"],
                    source["object_text"],
                )])
                cache[table_id] = [
                    x for x in found.get("entries", [])
                    if x.get("entry_kind") == "object_trigger_body"
                ]
            except (ValueError, KeyError):
                cache[table_id] = []
                item["status"] = "trigger_source_parse_unresolved"
                unresolved += 1
                continue

        declarations = [x for x in cache[table_id]
                        if str(x.get("trigger", "")).casefold() ==
                        str(trigger).casefold()]
        if len(declarations) != 1:
            # The Table may legitimately have no trigger body, or the parser
            # may not support this export form: do not turn absence into proof.
            item["status"] = ("trigger_declaration_not_attested"
                              if not declarations else
                              "ambiguous_trigger_declaration")
            unresolved += 1
            continue
        found = declarations[0]
        item["candidate"] = {
            "object": found["object"],
            "entry_id": found["entry_id"],
            "source_file": found["source"],
            "source_sha256": source["source_sha256"],
            "line_start": found["line_start"],
            "line_end": found["line_end"],
            "body_extracted": found["body_extracted"],
            "runtime_invoked": False,
        }
        item["table_trigger_source_verified"] = True
        item["trigger_body_possible_effects"] = _possible_trigger_body_effects(
            source, found,
        )
        item["status"] = ("source_attested_potential_trigger"
                          if event.get("trigger_may_run") is True else
                          "source_attested_conditional_on_runtrigger")
        attested += 1

    return {
        "analysis": "bounded_original_table_trigger_source_lineage",
        "record_operations": len(trigger_events),
        "source_attested_trigger_candidates": attested,
        "unresolved_trigger_candidates": unresolved,
        "truncated": truncated,
        "max_attestations": max_attestations,
        "runtime_executed": False,
        "database_write_verified": False,
        "trigger_effects_semantically_verified": False,
    }
