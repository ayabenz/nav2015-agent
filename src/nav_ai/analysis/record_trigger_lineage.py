"""Source-attested potential C/AL Table trigger lineage, never runtime evidence."""
from __future__ import annotations

from typing import Any

from .entrypoint_bodies import discover_entrypoint_bodies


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
