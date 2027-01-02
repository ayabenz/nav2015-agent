"""Expanded NAV C/AL synthetic history matrix, isolated from official sources.

Generate deterministic V1/V2/V3 archives from the pinned authentic Datascrip
baseline, with distinct automatically allocated object IDs. Never publish,
deploy or replace the original source. These are static-analysis fixtures;
they are NOT claimed to compile in NAV 2015 or represent real business changes.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import zipfile
from dataclasses import dataclass
from pathlib import Path

from scripts.nav_history.build_synthetic_datascrip import (
    EXPECTED_BASELINE_SHA, HEADING, sha,
)

DOMAINS = ("Sales", "Purchase", "Inventory", "Warehouse",
           "Transfer", "Finance", "Manufacturing", "Custom")
MAX_UNCOMPRESSED = 800_000_000


@dataclass(frozen=True)
class Scenario:
    key: str
    category: str
    phase1: str
    phase2: str | None
    phase3: str | None = None
    object_kind: str = "Codeunit"
    structural_expectation: str = "modified"
    expected_evidence: str = "source_only"


# All explicit strings below are TEST SOURCES, not production special cases.
# Four materially different scenarios in each capability group.
CASES = (
    Scenario("procedure_added", "procedure", "MESSAGE('before');",
             "MESSAGE('before');", structural_expectation="procedure_added"),
    Scenario("procedure_removed", "procedure", "MESSAGE('before');",
             "MESSAGE('before');", structural_expectation="procedure_removed"),
    Scenario("procedure_renamed", "procedure", "MESSAGE('before');",
             "MESSAGE('before');", structural_expectation="procedure_rename"),
    Scenario("procedure_var_parameter", "procedure", "Result := Value;",
             "Result := Value;", structural_expectation="var_signature"),
    Scenario("procedure_argument_type", "procedure", "Result := Value;",
             "Result := Value;", structural_expectation="signature_type"),
    Scenario("variable_origin", "variable", "Amount := Header.Amount;",
             "Amount := Line.Amount;", "Amount := Header.Amount;"),
    Scenario("variable_compound", "variable", "Quantity += Requested;",
             "Quantity -= Requested;", "Quantity := Requested;"),
    Scenario("variable_type", "variable", "Quantity := 1;",
             "Quantity := 1;", structural_expectation="variable_type"),
    Scenario("variable_scope", "variable", "Quantity := 1;",
             "Quantity := 1;", structural_expectation="variable_scope"),
    Scenario("variable_branch", "variable",
             "IF Ready THEN Quantity := A ELSE Quantity := B;",
             "IF Ready THEN Quantity := B ELSE Quantity := A;"),
    Scenario("call_target", "call", "Worker.Apply(Qty);",
             "Worker.ApplyAlternative(Qty);"),
    Scenario("call_argument", "call", "Worker.Apply(OldQty);",
             "Worker.Apply(NewQty);"),
    Scenario("call_recursive", "call", "IF Continue THEN Process();",
             "IF Continue AND Valid THEN Process();",
             expected_evidence="possible_static_recursion"),
    Scenario("call_with_scope", "call", "WITH Worker DO Apply(Qty);",
             "WITH Worker DO ApplyAlternative(Qty);",
             expected_evidence="unresolved_with_scope"),
    Scenario("call_same_line_multiple", "call",
             "IF Ready THEN Worker.Apply(A) ELSE Worker.Apply(B);",
             "IF Ready THEN Worker.Apply(B) ELSE Worker.Apply(A);",
             expected_evidence="ambiguous_multicall"),
    Scenario("cfg_nested_if", "cfg",
             "IF Ready THEN BEGIN IF HasValue THEN CommitTask(); END;",
             "IF Ready THEN BEGIN IF IsAuthorized THEN CommitTask(); END;"),
    Scenario("cfg_early_exit", "cfg", "CommitTask();",
             "EXIT; CommitTask();", "CommitTask();"),
    Scenario("cfg_error_branch", "cfg",
             "IF Valid THEN CommitTask();",
             "IF Valid THEN CommitTask() ELSE ERROR('blocked');"),
    Scenario("cfg_case_arm", "cfg",
             "CASE Status OF 1: CommitTask(); 2: EXIT; END;",
             "CASE Status OF 3: CommitTask(); 2: EXIT; END;"),
    Scenario("cfg_while", "cfg",
             "WHILE Ready DO Quantity += 1;",
             "WHILE Ready DO Quantity -= 1;",
             expected_evidence="unknown_iteration_count"),
    Scenario("cfg_repeat", "cfg",
             "REPEAT Quantity += 1; UNTIL Done;",
             "REPEAT Quantity -= 1; UNTIL Done;",
             expected_evidence="unknown_iteration_count"),
    Scenario("record_insert", "data",
             "Entry.INSERT(FALSE);", "Entry.INSERT(TRUE);",
             expected_evidence="possible_record_write"),
    Scenario("record_modify", "data",
             "Entry.MODIFY(FALSE);", "Entry.MODIFY(TRUE);",
             expected_evidence="possible_record_write"),
    Scenario("record_delete", "data",
             "Entry.DELETE(FALSE);", "Entry.DELETE(TRUE);",
             expected_evidence="possible_record_write"),
    Scenario("record_validate", "data",
             "Entry.VALIDATE(Amount);", "Entry.VALIDATE(Qty);",
             expected_evidence="possible_validation"),
    Scenario("record_testfield", "data",
             "Entry.TESTFIELD(Amount);", "Entry.TESTFIELD(Qty);",
             expected_evidence="source_validation_only"),
    Scenario("table_field_add", "table", "", "", object_kind="Table",
             structural_expectation="field_added"),
    Scenario("table_field_delete", "table", "", "", object_kind="Table",
             structural_expectation="field_removed"),
    Scenario("table_field_type", "table", "", "", object_kind="Table",
             structural_expectation="type_changed"),
    Scenario("table_option", "table", "", "", object_kind="Table",
             structural_expectation="option_changed"),
    Scenario("table_relation", "table", "", "", object_kind="Table",
             structural_expectation="relation_changed"),
    Scenario("nonexec_comment", "nonexec", "MESSAGE('unchanged');",
             "MESSAGE('unchanged');", structural_expectation="comment_only"),
    Scenario("nonexec_format", "nonexec", "Quantity := 1;",
             "Quantity := 1;", structural_expectation="format_only"),
    Scenario("nonexec_metadata", "nonexec", "Quantity := 1;",
             "Quantity := 1;", structural_expectation="metadata_only"),
    Scenario("nonexec_string", "nonexec", "MESSAGE('old');",
             "MESSAGE('new');", structural_expectation="literal_changed"),
    Scenario("history_rollback", "history", "Quantity := 1;",
             "Quantity := 2;", "Quantity := 1;",
             structural_expectation="rollback_to_v1"),
    Scenario("history_delete_recreate", "history", "Quantity := 1;",
             None, "Quantity := 3;",
             structural_expectation="removed_then_added"),
    Scenario("history_repeated_change", "history", "Quantity := 1;",
             "Quantity := 2;", "Quantity := 3;"),
    Scenario("history_unchanged", "history", "Quantity := 1;",
             "Quantity := 1;", "Quantity := 1;",
             structural_expectation="unchanged"),
    Scenario("history_procedure_rollback", "history", "Quantity := 1;",
             "Quantity := 2;", "Quantity := 1;",
             structural_expectation="rollback_to_v1"),
)


def _render_codeunit(number: int, label: str, scenario: Scenario, version: int) -> bytes | None:
    body = (scenario.phase1 if version == 1 else
            scenario.phase2 if version == 2 else
            scenario.phase3 if scenario.phase3 is not None else scenario.phase2)
    if body is None:
        return None
    signature = "PROCEDURE Process();"
    head = "    VAR\n      Worker@1000 : Codeunit 1;\n      Entry@1001 : Record 17;\n"
    declaration = ""
    if scenario.key == "procedure_var_parameter":
        signature = ("PROCEDURE Process(VAR Value@1 : Integer);" if version >= 2
                     else "PROCEDURE Process(Value@1 : Integer);")
    elif scenario.key == "procedure_argument_type":
        signature = ("PROCEDURE Process(Value@1 : Decimal);" if version >= 2
                     else "PROCEDURE Process(Value@1 : Integer);")
    elif scenario.key == "variable_type":
        declaration = ("      Quantity@1002 : Decimal;\n" if version >= 2
                       else "      Quantity@1002 : Integer;\n")
    elif scenario.key == "variable_scope":
        declaration = ("      Quantity@1002 : Integer;\n" if version == 1 else "")
        if version >= 2:
            head = head.replace("    VAR\n", "    VAR\n")  # local scope below
            signature += "\n    VAR\n      Quantity@1002 : Integer;"
    elif scenario.key == "procedure_renamed" and version >= 2:
        signature = "PROCEDURE ProcessRenamed();"
    if scenario.key == "procedure_added" and version >= 2:
        body += "\n      AddedHistoryProcedure();"
    if scenario.key == "procedure_removed" and version == 1:
        body += "\n      LegacyHistoryProcedure();"
    if scenario.key == "nonexec_comment" and version >= 2:
        body = "// QA annotation only\n      " + body
    if scenario.key == "nonexec_format" and version >= 2:
        body = "Quantity   :=   1;"
    proc_extra = ""
    if scenario.key == "procedure_added" and version >= 2:
        proc_extra = "    PROCEDURE AddedHistoryProcedure();\n    BEGIN\n      EXIT;\n    END;\n"
    if scenario.key == "procedure_removed" and version == 1:
        proc_extra = "    PROCEDURE LegacyHistoryProcedure();\n    BEGIN\n      EXIT;\n    END;\n"
    if scenario.key == "nonexec_metadata":
        date = "01/01/27" if version == 1 else "02/01/27"
    else:
        date = "01/01/27"
    return (f"OBJECT Codeunit {number} SyntheticQA{label}\n{{\n"
            f"  OBJECT-PROPERTIES\n  {{\n    Date={date};\n  }}\n"
            "  CODE\n  {\n"
            + head + declaration
            + f"    {signature}\n    BEGIN\n      {body}\n    END;\n"
            + proc_extra + "  }\n}\n").encode("utf-8")


def _render_table(number: int, label: str, scenario: Scenario, version: int) -> bytes:
    original = "    { 1; ; Amount; Decimal }\n    { 2; ; Status; Option; OptionString=Open,Closed; }\n"
    altered = original
    key = scenario.key
    if key == "table_field_add" and version >= 2:
        altered += "    { 3; ; HistoryFlag; Boolean }\n"
    elif key == "table_field_delete" and version >= 2:
        altered = altered.replace("    { 1; ; Amount; Decimal }\n", "")
    elif key == "table_field_type" and version >= 2:
        altered = altered.replace("Amount; Decimal", "Amount; Integer")
    elif key == "table_option" and version >= 2:
        altered = altered.replace("Open,Closed", "Open,Closed,Pending")
    elif key == "table_relation" and version >= 2:
        altered = altered.replace("Amount; Decimal", "Amount; Decimal; TableRelation=Customer")
    return (f"OBJECT Table {number} SyntheticQA{label}\n{{\n"
            "  OBJECT-PROPERTIES\n  {\n    Date=01/01/27;\n  }\n"
            "  FIELDS\n  {\n" + altered + "  }\n"
            "  CODE\n  {\n"
            "    PROCEDURE Process();\n    BEGIN\n      EXIT;\n    END;\n"
            "  }\n}\n").encode("utf-8")


def _original_members(original_zip: bytes, *, pin_source: bool):
    if pin_source and sha(original_zip) != EXPECTED_BASELINE_SHA:
        raise ValueError("Input does not match pinned Datascrip original SHA")
    members = {}
    identities: dict[str, set[int]] = {}
    total = 0
    with zipfile.ZipFile(io.BytesIO(original_zip)) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            if (info.filename.startswith("/") or ".." in info.filename.split("/")
                    or info.filename in members):
                raise ValueError("Unsafe or duplicate source archive member")
            raw = archive.read(info)
            total += len(raw)
            if total > MAX_UNCOMPRESSED:
                raise ValueError("Original source archive limit exceeded")
            members[info.filename] = raw
            if info.filename.lower().endswith((".txt", ".cal")):
                found = HEADING.findall(raw)
                if len(found) != 1:
                    raise ValueError("Expected one NAV object per source member")
                match = HEADING.search(raw)
                kind, ident = match.group("type").decode(), int(match.group("id"))
                identities.setdefault(kind, set()).add(ident)
    if not identities:
        raise ValueError("Missing real NAV source members")
    return members, identities


def _archive(members: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=6, allowZip64=True) as archive:
        for name in sorted(members):
            info = zipfile.ZipInfo(name, date_time=(2027, 1, 2, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, members[name], compress_type=zipfile.ZIP_DEFLATED)
    return buffer.getvalue()


def build_expanded_matrix(original_zip: bytes, *, pin_source: bool = True):
    """Return three immutable QA ZIP versions and an independently auditable map."""
    original, identities = _original_members(original_zip, pin_source=pin_source)
    seen = set()
    stages = [dict(original), dict(original), dict(original)]
    scenarios = {}
    for scenario in CASES:
        if scenario.key in seen:
            raise ValueError("Duplicate matrix scenario")
        seen.add(scenario.key)
        used = identities.setdefault(scenario.object_kind, set())
        # The authentic NAV corpus may already contain near-limit object IDs.
        # Locate an actually unused identity rather than assuming max+N fits.
        # This is fixture allocation only, never a production object mapping.
        candidate = max(used, default=0) + 100
        if candidate > 2_000_000_000:
            candidate = 1
        while candidate in used and candidate <= 2_000_000_000:
            candidate += 1
        if candidate > 2_000_000_000:
            raise ValueError("No safe synthetic NAV object ID")
        used.add(candidate)
        canonical = scenario.object_kind + str(candidate)
        filename = f"synthetic_history_expanded/{canonical}.txt"
        digests = []
        presence = []
        for index in (1, 2, 3):
            value = (_render_table(candidate, scenario.key, scenario, index)
                     if scenario.object_kind == "Table" else
                     _render_codeunit(candidate, scenario.key, scenario, index))
            if value is not None:
                stages[index - 1][filename] = value
                digests.append(sha(value))
                presence.append(True)
            else:
                digests.append(None)
                presence.append(False)
        scenarios[scenario.key] = {
            "object_key": canonical, "file": filename,
            "domain": DOMAINS[(len(scenarios) * 3) % len(DOMAINS)],
            "category": scenario.category,
            "expected_evidence": scenario.expected_evidence,
            "structural_expectation": scenario.structural_expectation,
            "v1_v2_v3_sha256": digests,
            "v1_v2_v3_present": presence,
            "simulation_only": True,
        }
    files = {
        f"datascrip-expanded-v{version}.zip": _archive(stages[version - 1])
        for version in (1, 2, 3)
    }
    return files, {
        "simulation_only": True,
        "never_deploy_or_publish": True,
        "source_zip_sha256": sha(original_zip),
        "source_object_count": sum(len(ids) for ids in _original_members(original_zip, pin_source=False)[1].values()),
        "case_count": len(scenarios),
        "categories": sorted({s.category for s in CASES}),
        "domains": list(DOMAINS),
        "scenarios": scenarios,
        "files": {name: {"sha256": sha(raw), "size_bytes": len(raw)}
                  for name, raw in files.items()},
        "warning": "Synthetic C/AL for static source analysis, not NAV runtime compilation.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    arguments = parser.parse_args()
    files, manifest = build_expanded_matrix(arguments.source.read_bytes())
    arguments.out.mkdir(parents=True, exist_ok=True)
    for name, raw in files.items():
        (arguments.out / name).write_bytes(raw)
    (arguments.out / "expanded-history-matrix.json").write_text(
        json.dumps(manifest, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print("NAV_EXTENDED_HISTORY_MATRIX_GENERATED", json.dumps({
        "cases": manifest["case_count"], "categories": manifest["categories"],
        "source_objects": manifest["source_object_count"],
        "files": manifest["files"],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
