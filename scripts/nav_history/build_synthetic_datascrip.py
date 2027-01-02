"""Build isolated synthetic NAV2015 source-history archives from the real ZIP.

Only for offline QA. Never writes official data/input/datascrip/datascrip.zip,
publishes S3, updates protected refs, or represents simulated changes as real.
Changes are selected by C/AL syntax/capability, NOT by business object IDs.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path

EXPECTED_BASELINE_SHA = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
HEADING = re.compile(rb"(?m)^OBJECT[ \t]+(?P<type>Table|Page|Codeunit|Report|Query|XMLport|Form|Dataport|MenuSuite)[ \t]+(?P<id>[0-9]+)\b")
DATE = re.compile(rb"(?im)^(?P<indent>[ \t]*)(?P<name>Date|Version List)[ \t]*=[ \t]*(?P<value>[^;\r\n]*);")
PROC = re.compile(rb"(?im)^(?P<indent>[ \t]*)(?:LOCAL[ \t]+)?PROCEDURE[ \t]+(?P<name>[A-Za-z_][\w@.]*)[ \t]*(?:@[0-9]+)?[ \t]*\(")
ASSIGN_NUM = re.compile(rb"(?m)(?P<prefix>:\=[ \t]*)(?P<n>[0-9]{1,7})(?P<suffix>[ \t]*;)")
IF = re.compile(rb"(?i)\bIF[ \t]+(?P<condition>[A-Za-z_][\w.]*)(?P<then>[ \t]+THEN\b)")
CASE_HEAD = re.compile(rb"(?i)\bCASE[ \t]+[A-Za-z_][\w.]*[ \t]+OF\b")
CASE_ARM = re.compile(rb"(?m)^(?P<indent>[ \t]+)(?P<n>[0-9]{1,7})[ \t]*:")
LITERAL = re.compile(rb"(?i)\b(?P<fn>ERROR|MESSAGE)[ \t]*\([ \t]*'(?P<text>[A-Za-z0-9 .,!?_-]{2,75})'")
CODE = re.compile(rb"(?m)^(?P<indent>[ \t]*)CODE[ \t]*\r?\n[ \t]*\{[ \t]*\r?\n")
FIELDS = re.compile(rb"(?m)^(?P<indent>[ \t]*)FIELDS[ \t]*\r?\n[ \t]*\{[ \t]*\r?\n")
FIELD_ID = re.compile(rb"(?m)^[ \t]*\{[ \t]*(\d+)[ \t]*;[ \t]*;")
FIELD_NUM = 900_000
TOKEN = b"NAV_HISTORY_SYNTHETIC_QA"
MAX_TOTAL_BYTES = 800_000_000


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _closing_section(body: bytes, section: re.Pattern) -> tuple[int, bytes] | None:
    m = section.search(body)
    if m is None:
        return None
    indent = m.group("indent")
    # NAV export section closes at its original indentation. Source objects
    # can contain nested field/controls braces; only a complete section line
    # at the exact indentation is eligible for insertion.
    close = re.compile(rb"(?m)^" + re.escape(indent) + rb"\}[ \t]*\r?$")
    last = close.search(body, m.end())
    return (last.start(), indent) if last is not None else None


def _metadata(body: bytes, revision: int) -> bytes | None:
    match = DATE.search(body)
    if match is None:
        return None
    old = match.group("value")
    if match.group("name").lower() == b"date":
        new = b"01/02/27" if revision == 1 else b"02/02/27"
    else:
        new = b"SYNTH-QA-1" if revision == 1 else b"SYNTH-QA-2"
    return body[:match.start("value")] + new + body[match.end("value"):] if new != old else None


def _comment(body: bytes, revision: int) -> bytes | None:
    match = PROC.search(body)
    if match is None:
        return None
    line = match.group("indent") + b"// " + TOKEN + b"_COMMENT_V" + str(revision).encode() + b"\r\n"
    return body[:match.start()] + line + body[match.start():]


def _literal(body: bytes, revision: int) -> bytes | None:
    match = LITERAL.search(body)
    if match is None:
        return None
    changed = b"Synthetic NAV QA v" + str(revision).encode()
    return body[:match.start("text")] + changed + body[match.end("text"):]


def _assignment(body: bytes, revision: int) -> bytes | None:
    match = ASSIGN_NUM.search(body)
    if match is None:
        return None
    number = int(match.group("n"))
    changed = number + revision + 1
    if changed > 9_999_999:
        return None
    return body[:match.start("n")] + str(changed).encode() + body[match.end("n"):]


def _if(body: bytes, revision: int) -> bytes | None:
    match = IF.search(body)
    if match is None:
        return None
    cond = match.group("condition")
    # Boolean expressions preserve syntactic validity; test asserts static
    # evidence, never semantic equivalence or NAV runtime compile success.
    changed = cond + (b" AND TRUE" if revision == 1 else b" AND FALSE")
    return body[:match.start("condition")] + changed + body[match.end("condition"):]


def _case(body: bytes, revision: int) -> bytes | None:
    head = CASE_HEAD.search(body)
    if head is None:
        return None
    arm = CASE_ARM.search(body, head.end())
    if arm is None:
        return None
    used = {int(value) for value in FIELD_ID.findall(body)}
    used.update(int(m.group("n")) for m in CASE_ARM.finditer(body[head.end():]))
    new_number = max(used, default=0) + revision + 1
    if new_number > 9_999_999:
        return None
    return body[:arm.start("n")] + str(new_number).encode() + body[arm.end("n"):]


def _procedure(body: bytes, revision: int) -> bytes | None:
    location = _closing_section(body, CODE)
    if location is None:
        return None
    pos, indent = location
    new_name = b"SyntheticHistoryProbe"
    existing = {m.group("name").lower() for m in PROC.finditer(body)}
    if new_name.lower() in existing:
        return None
    if revision == 1:
        proc = (
            indent + b"  PROCEDURE " + new_name + b"();\r\n"
            + indent + b"  BEGIN\r\n"
            + indent + b"    MESSAGE('history test only');\r\n"
            + indent + b"  END;\r\n"
        )
        return body[:pos] + proc + body[pos:]
    return None


def _field(body: bytes, revision: int) -> bytes | None:
    location = _closing_section(body, FIELDS)
    if location is None:
        return None
    pos, indent = location
    existing = {int(x) for x in FIELD_ID.findall(body)}
    number = FIELD_NUM
    while number in existing:
        number += 1
    # Only add a valid field at version 1; version 2 rolls back the addition.
    if revision == 2:
        return None
    entry = indent + b"  { " + str(number).encode() + b"; ; SyntheticHistoryField; Boolean }\r\n"
    return body[:pos] + entry + body[pos:]


def _procedure_rename(body: bytes, revision: int) -> bytes | None:
    match = PROC.search(body)
    if match is None:
        return None
    replacement = b"NavSyntheticRenamedProcedureV" + str(revision).encode()
    if replacement.lower() in {m.group("name").lower() for m in PROC.finditer(body)}:
        return None
    return body[:match.start("name")] + replacement + body[match.end("name"):]


def _object_caption(body: bytes, revision: int) -> bytes | None:
    match = HEADING.search(body)
    if match is None:
        return None
    line_end = body.find(b"\n", match.end())
    if line_end < 0:
        return None
    original_caption = body[match.end():line_end]
    if not original_caption.strip():
        return None
    caption = b" Synthetic History Display Name V" + str(revision).encode()
    return body[:match.end()] + caption + body[line_end:]


MUTATIONS = {
    "metadata_only": _metadata, "comment_only": _comment,
    "literal_change": _literal, "numeric_assignment": _assignment,
    "if_guard": _if, "case_branch": _case,
    "procedure_added": _procedure, "table_field_added": _field,
    "procedure_renamed": _procedure_rename, "object_display_name": _object_caption,
}


def _synthetic_codeunits(existing_keys: set[str]) -> dict[str, bytes]:
    existing_ids = {
        int(key[len("Codeunit"):]) for key in existing_keys
        if key.startswith("Codeunit") and key[len("Codeunit"):].isdigit()
    }
    base = max(existing_ids, default=0) + 1_000
    while base in existing_ids or base + 1 in existing_ids:
        base += 2
    if base > 2_000_000_000:
        raise ValueError("No safe synthetic object ID range")
    first = (
        f"OBJECT Codeunit {base} Synthetic History Callee\r\n{{\r\n"
        "  OBJECT-PROPERTIES\r\n  {\r\n   Date=01/02/27;\r\n  }\r\n"
        "  CODE\r\n  {\r\n"
        "    PROCEDURE Apply();\r\n    BEGIN\r\n      MESSAGE('v1');\r\n    END;\r\n"
        "    PROCEDURE ApplyAlternate();\r\n    BEGIN\r\n      MESSAGE('v2');\r\n    END;\r\n"
        "  }\r\n}\r\n"
    ).encode()
    second = (
        f"OBJECT Codeunit {base + 1} Synthetic History Caller\r\n{{\r\n"
        "  OBJECT-PROPERTIES\r\n  {\r\n   Date=01/02/27;\r\n  }\r\n"
        "  CODE\r\n  {\r\n"
        f"    VAR\r\n      Destination@1000 : Codeunit {base};\r\n"
        "    PROCEDURE RunHistory();\r\n    BEGIN\r\n"
        "      Destination.Apply();\r\n    END;\r\n"
        "  }\r\n}\r\n"
    ).encode()
    return {f"Codeunit{base}": first, f"Codeunit{base + 1}": second}


def build(original_zip: bytes, *, permit_unpinned: bool = False) -> tuple[dict[str, bytes], dict]:
    source_sha = sha(original_zip)
    if not permit_unpinned and source_sha != EXPECTED_BASELINE_SHA:
        raise ValueError("Input source must match immutable original Datascrip SHA")
    with zipfile.ZipFile(io.BytesIO(original_zip)) as zin:
        members = {}
        objects = {}
        total = 0
        for info in zin.infolist():
            if info.is_dir():
                continue
            if info.filename.startswith("/") or ".." in info.filename.split("/"):
                raise ValueError("Unsafe original ZIP member")
            data = zin.read(info)
            total += len(data)
            if total > MAX_TOTAL_BYTES:
                raise ValueError("Original source ZIP too large")
            if info.filename.lower().endswith((".txt", ".cal")):
                match = HEADING.search(data)
                if match is None or len(HEADING.findall(data)) != 1:
                    raise ValueError("Expected split-per-object NAV ZIP")
                key = match.group("type").decode() + str(int(match.group("id")))
                if key in objects:
                    raise ValueError("Duplicate source object")
                objects[key] = info.filename
            members[info.filename] = data
    if len(objects) < 20:
        raise ValueError("Not enough real NAV objects for cross-domain simulation")

    # Deterministic lexicographic choice of *capabilities*, not hardcoded NAV IDs.
    scenarios = {}
    unavailable = []
    for role, mutation in MUTATIONS.items():
        chosen = None
        for key in sorted(objects):
            if key in {x["object_key"] for x in scenarios.values()}:
                continue
            if role == "table_field_added" and not key.startswith("Table"):
                continue
            if role == "procedure_added" and not key.startswith("Codeunit"):
                continue
            body = members[objects[key]]
            if len(body) > 120_000:
                continue
            mutated = mutation(body, 1)
            if mutated is None or mutated == body:
                continue
            if sha(body) == sha(mutated):
                continue
            chosen = (key, mutated)
            break
        if chosen is None:
            unavailable.append(role)
            continue
        key, _ = chosen
        scenarios[role] = {"object_key": key, "member": objects[key]}
    if unavailable:
        raise ValueError("Original NAV source lacks required generic fixture capabilities: " + ", ".join(unavailable))

    generated = _synthetic_codeunits(set(objects))
    v1 = dict(members)
    v2 = dict(members)
    for role, selection in scenarios.items():
        filename = selection["member"]
        before = members[filename]
        after = MUTATIONS[role](before, 1)
        if after is None:
            raise AssertionError("Non-deterministic capability matcher: " + role)
        v1[filename] = after
        revision2 = MUTATIONS[role](before, 2)
        # Removal of an added procedure/field tests feature rollback.
        v2[filename] = revision2 if revision2 is not None else before
        selection.update({
            "original_source_sha256": sha(before),
            "version1_sha256": sha(v1[filename]),
            "version2_sha256": sha(v2[filename]),
        })

    # True object additions: two typed objects with CALL relationship; then
    # change the receiver target to a different existing callee procedure.
    newly_added = {}
    for key, data in generated.items():
        filename = f"synthetic_history_qa/{key}.txt"
        newly_added[key] = filename
        v1[filename] = data
        v2[filename] = data
    callee, caller = sorted(newly_added, key=lambda x: int(x.removeprefix("Codeunit")))
    v2[newly_added[caller]] = generated[caller].replace(
        b"Destination.Apply();", b"Destination.ApplyAlternate();"
    )
    # Removal of an existing original object occurs only in second simulated
    # snapshot; keep a non-mutated one for clear deletion provenance.
    removed_key = next(
        key for key in sorted(objects)
        if key not in {item["object_key"] for item in scenarios.values()}
        and key.startswith("Report")
    )
    del v2[objects[removed_key]]

    def encode(members_data: dict[str, bytes]) -> bytes:
        out = io.BytesIO()
        with zipfile.ZipFile(out, mode="w", compression=zipfile.ZIP_DEFLATED,
                             compresslevel=6, allowZip64=True) as archive:
            for filename in sorted(members_data):
                # Fixed timestamps make output byte-reproducible.
                info = zipfile.ZipInfo(filename, date_time=(2027, 1, 2, 0, 0, 0))
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, members_data[filename], compress_type=zipfile.ZIP_DEFLATED,
                                 compresslevel=6)
        return out.getvalue()

    archives = {"datascrip-history-v1.zip": encode(v1),
                "datascrip.zip": encode(v2)}
    changed_v1 = sorted(key for role, d in scenarios.items()
                        for key in [d["object_key"]])
    expected = {
        "simulation_only": True,
        "never_deploy_or_publish": True,
        "original_source_zip_sha256": source_sha,
        "original_object_count": len(objects),
        "snapshot1_object_count": len(objects) + 2,
        "snapshot2_object_count": len(objects) + 1,
        "scenarios": scenarios,
        "added_objects": sorted(newly_added),
        "removed_original_object": removed_key,
        "changed_objects_v1": sorted(set(changed_v1) | set(newly_added)),
        "changed_objects_v2": sorted(
            {d["object_key"] for role, d in scenarios.items()
             if d["version1_sha256"] != d["version2_sha256"]}
            | {caller, removed_key}),
        "synthetic_CALL_edge": {"caller": caller, "callee": callee,
                                "v1_procedure": "Apply",
                                "v2_procedure": "ApplyAlternate"},
        "artifacts": {name: {"sha256": sha(data), "bytes": len(data)}
                      for name, data in archives.items()},
        "notes": [
            "All changes are synthetic test data; they are not NAV production revisions.",
            "Some modified original object statements may not compile without further business constraints.",
            "Scenario selection derives from source syntax, not fixed object IDs.",
        ],
    }
    return archives, expected


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--allow-unpinned-test-source", action="store_true")
    args = parser.parse_args()
    archives, expected = build(
        args.source.read_bytes(), permit_unpinned=args.allow_unpinned_test_source)
    args.out.mkdir(parents=True, exist_ok=True)
    for name, data in archives.items():
        (args.out / name).write_bytes(data)
    (args.out / "expected-history-changes.json").write_text(
        json.dumps(expected, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("NAV_SYNTH_HISTORY_GENERATED", json.dumps({
        "original_objects": expected["original_object_count"],
        "scenario_count": len(expected["scenarios"]),
        "added_objects": expected["added_objects"],
        "removed_object": expected["removed_original_object"],
        "zip_sha256": expected["artifacts"]["datascrip.zip"]["sha256"],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
