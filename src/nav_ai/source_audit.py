"""Memory-bounded, source-backed NAV object and procedure retrieval for MCP."""
from __future__ import annotations

import hashlib
import json
import re
import zipfile
from functools import lru_cache
from pathlib import Path
from typing import Any, BinaryIO

from .analysis.parser import parse_nav_text
from .analysis.entrypoint_bodies import discover_entrypoint_bodies

_MAX_SOURCE_CHARS = 16000
_OBJECT_HEADER = re.compile(r"^\s*OBJECT\s+([A-Za-z][A-Za-z0-9]*)\s+(\d+)\b", re.IGNORECASE)


def _decode_line(raw_line: bytes, line_number: int, encoding: str | None) -> tuple[str, str | None]:
    if encoding == "cp1252":
        return raw_line.decode("cp1252", errors="replace"), encoding
    codec = "utf-8-sig" if line_number == 1 else "utf-8"
    try:
        decoded = raw_line.decode(codec)
        if encoding is None and not raw_line.isascii():
            encoding = "utf-8-sig" if codec == "utf-8-sig" else "utf-8"
        return decoded, encoding
    except UnicodeDecodeError:
        return raw_line.decode("cp1252", errors="replace"), "cp1252"


def _scan_stream(stream: BinaryIO, source_name: str, target_kind: str, target_id: int):
    """Stream one export, retaining only matching object blocks, never the full file."""
    digest = hashlib.sha256()
    line_number = 0
    encoding: str | None = None
    current_lines: list[str] | None = None
    current_start = 0
    found: list[dict[str, Any]] = []

    for raw_line in stream:
        digest.update(raw_line)
        line_number += 1
        line, encoding = _decode_line(raw_line, line_number, encoding)
        header = _OBJECT_HEADER.match(line)
        if header:
            if current_lines is not None:
                found.append({
                    "object_text": "".join(current_lines),
                    "object_line_start": current_start,
                    "object_line_end": line_number - 1,
                })
                current_lines = None
            if header.group(1).casefold() == target_kind and int(header.group(2)) == target_id:
                current_lines = [line]
                current_start = line_number
        elif current_lines is not None:
            current_lines.append(line)

    if current_lines is not None:
        found.append({
            "object_text": "".join(current_lines),
            "object_line_start": current_start,
            "object_line_end": line_number,
        })

    file_hash = digest.hexdigest()
    for item in found:
        item.update({
            "source_file": source_name,
            "source_sha256": file_hash,
            "source_encoding": encoding or "ascii",
            "source_line_count": line_number,
        })
        item["parsed"] = parse_nav_text(item["object_text"], source_name)
    return found


def _tree_stamp(root: Path) -> tuple[tuple[str, int, int], ...]:
    stamp = []
    for path in sorted([*root.rglob("*.txt"), *root.rglob("*.zip")]):
        try:
            stat = path.stat()
            stamp.append((str(path), stat.st_mtime_ns, stat.st_size))
        except OSError:
            continue
    return tuple(stamp)


def _find_source_root(data_dir: Path, company: str) -> Path:
    for root in (data_dir / "input" / company, data_dir / company):
        if root.is_dir() and any(root.rglob("*.txt")) or root.is_dir() and any(root.rglob("*.zip")):
            return root
    raise FileNotFoundError(f"No NAV source exports found for company '{company}'.")


def _identity(target: str) -> tuple[str, int, str | None]:
    object_part, dot, procedure = target.partition(".")
    kind, number = object_part.split(" ", 1)
    return kind.casefold(), int(number), procedure.casefold() if dot else None


@lru_cache(maxsize=8)
def _load_bundle_index(bundle_path_text: str, mtime_ns: int, size_bytes: int):
    """Load and index a bundle manifest once per deployed bundle revision."""
    bundle_path = Path(bundle_path_text)
    with zipfile.ZipFile(bundle_path) as archive:
        manifest = json.loads(archive.read("indexes/manifest.json"))
    if manifest.get("cache_kind") != "nav-source-object-snapshot" or manifest.get("complete") is not True:
        raise ValueError(f"Invalid NAV source bundle manifest: {bundle_path}")
    records_by_identity = {}
    for record in manifest.get("objects", []):
        identity = (str(record.get("type", "")).casefold(), int(record.get("id", -1)))
        if identity in records_by_identity:
            raise ValueError(f"Duplicate object identity in bundle manifest: {identity}")
        records_by_identity[identity] = record
    if len(records_by_identity) != manifest.get("object_count"):
        raise ValueError(f"NAV source bundle manifest count mismatch: {bundle_path}")
    return manifest, records_by_identity


def _resolve_from_bundle(root: Path, target_kind: str, target_id: int):
    """Resolve one object directly from the generated object bundle index."""
    matches: list[dict[str, Any]] = []
    for bundle_path in sorted(root.rglob("nav2015-source-bundle.zip")):
        try:
            stat = bundle_path.stat()
            manifest, records_by_identity = _load_bundle_index(
                str(bundle_path), stat.st_mtime_ns, stat.st_size
            )
            record = records_by_identity.get((target_kind, target_id))
            if record is None:
                continue
            with zipfile.ZipFile(bundle_path) as archive:
                records = [record]
                for record in records:
                    relative = Path(str(record.get("path", "")))
                    if relative.is_absolute() or ".." in relative.parts or not relative.parts or relative.parts[0] != "objects":
                        continue
                    payload = archive.read(relative.as_posix())
                    if len(payload) != record.get("size_bytes"):
                        raise ValueError(f"Bundled source size mismatch for {relative}")
                    if hashlib.sha256(payload).hexdigest() != record.get("sha256"):
                        raise ValueError(f"Bundled source checksum mismatch for {relative}")
                    object_text = payload.decode("utf-8-sig", errors="replace")
                    source_member = str(record.get("source_member") or relative.name)
                    source_file = f"{bundle_path.name}!/{source_member}"
                    parsed = parse_nav_text(object_text, source_file)
                    object_line_start = int(record.get("source_line", 1))
                    object_line_count = len(object_text.splitlines())
                    matches.append({
                        "object_text": object_text,
                        "object_line_start": object_line_start,
                        "object_line_end": object_line_start + max(0, object_line_count - 1),
                        "source_file": source_file,
                        "source_sha256": str(manifest.get("source_sha256") or record["sha256"]),
                        "source_encoding": str(record.get("source_encoding") or "utf-8"),
                        "source_line_count": record.get("source_line_count"),
                        "parsed": parsed,
                    })
        except (OSError, KeyError, ValueError, zipfile.BadZipFile, json.JSONDecodeError):
            raise
    if not matches:
        return None
    unique_objects = {item["object_text"] for item in matches}
    if len(unique_objects) > 1:
        raise ValueError(
            f"Source definition for {target_kind.title()} {target_id} is ambiguous across object bundles."
        )
    return matches[0]


@lru_cache(maxsize=8)
def _load_directory_cache_index(manifest_path_text: str, mtime_ns: int, size_bytes: int):
    """Load and validate the index for a locally generated object-directory cache."""
    manifest_path = Path(manifest_path_text)
    cache_root = manifest_path.parent.resolve()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if (manifest.get("cache_kind") != "nav-source-object-snapshot"
            or manifest.get("complete") is not True):
        raise ValueError(f"Invalid NAV source-object cache manifest: {manifest_path}")
    records_by_identity = {}
    objects = manifest.get("objects")
    if not isinstance(objects, list) or len(objects) != manifest.get("object_count"):
        raise ValueError(f"NAV source-object cache count mismatch: {manifest_path}")
    for record in objects:
        identity = (str(record.get("type", "")).casefold(), int(record.get("id", -1)))
        if identity in records_by_identity:
            raise ValueError(f"Duplicate object identity in cache manifest: {identity}")
        relative = Path(str(record.get("path", "")))
        if relative.is_absolute() or ".." in relative.parts or not relative.parts:
            raise ValueError(f"Unsafe object path in cache manifest: {relative}")
        resolved = (cache_root / relative).resolve()
        if not resolved.is_relative_to(cache_root):
            raise ValueError(f"Object path escapes cache directory: {relative}")
        records_by_identity[identity] = record
    return manifest, records_by_identity


def _resolve_from_directory_cache(root: Path, target_kind: str, target_id: int):
    """Read one object directly from a local manifest-backed object cache."""
    matches: list[dict[str, Any]] = []
    for manifest_path in sorted(root.rglob("manifest.json")):
        try:
            # Other components may keep their own manifest files under data/input.
            preview = json.loads(manifest_path.read_text(encoding="utf-8"))
            if preview.get("cache_kind") != "nav-source-object-snapshot":
                continue
            stat = manifest_path.stat()
            manifest, records_by_identity = _load_directory_cache_index(
                str(manifest_path.resolve()), stat.st_mtime_ns, stat.st_size
            )
            record = records_by_identity.get((target_kind, target_id))
            if record is None:
                continue
            relative = Path(str(record["path"]))
            payload_path = (manifest_path.parent / relative).resolve()
            payload = payload_path.read_bytes()
            if len(payload) != record.get("size_bytes"):
                raise ValueError(f"Cached source size mismatch for {relative}")
            if hashlib.sha256(payload).hexdigest() != record.get("sha256"):
                raise ValueError(f"Cached source checksum mismatch for {relative}")
            object_text = payload.decode("utf-8")
            parsed = parse_nav_text(object_text, str(relative))
            object_line_start = int(record.get("source_line", 1))
            object_line_count = len(object_text.splitlines())
            matches.append({
                "object_text": object_text,
                "object_line_start": object_line_start,
                "object_line_end": object_line_start + max(0, object_line_count - 1),
                "source_file": f"{manifest_path.parent.name}/{relative.as_posix()}",
                "source_sha256": str(manifest.get("source_sha256") or record["sha256"]),
                "source_encoding": str(record.get("source_encoding") or "utf-8"),
                "source_line_count": record.get("source_line_count"),
                "parsed": parsed,
            })
        except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError):
            raise
    if not matches:
        return None
    unique_objects = {item["object_text"] for item in matches}
    if len(unique_objects) > 1:
        raise ValueError(
            f"Source definition for {target_kind.title()} {target_id} is ambiguous across local object caches."
        )
    return matches[0]


@lru_cache(maxsize=8)
def _export_header_index(root_text: str, stamp: tuple[tuple[str, int, int], ...]):
    """Index every object header once per source revision, including multi-object exports."""
    root = Path(root_text)
    index = {}
    def register(stream, location):
        # Search ASCII header candidates in bulk, preserving multi-object exports.
        raw = stream.read().removeprefix(b'\xef\xbb\xbf')
        for match in re.finditer(rb'(?im)^[ \t\r\f\v]*OBJECT[ \t]+[A-Za-z][A-Za-z0-9]*[ \t]+[0-9]+\b', raw):
            header = _OBJECT_HEADER.match(match.group().decode("ascii"))
            if header:
                key = (header.group(1).casefold(), int(header.group(2)))
                locations = index.setdefault(key, [])
                if location not in locations:
                    locations.append(location)
    for path in sorted(root.rglob("*.txt")):
        try:
            with path.open("rb") as stream:
                register(stream, (str(path), None))
        except OSError:
            continue
    for archive in sorted(root.rglob("*.zip")):
        try:
            with zipfile.ZipFile(archive) as zf:
                for member in zf.namelist():
                    if not member.casefold().endswith(".txt"):
                        continue
                    try:
                        with zf.open(member) as stream:
                            register(stream, (str(archive), member))
                    except (KeyError, OSError, RuntimeError):
                        continue
        except (OSError, zipfile.BadZipFile):
            continue
    return index


@lru_cache(maxsize=32)
def _resolve_cached(root_text: str, target_kind: str, target_id: int,
                    stamp: tuple[tuple[str, int, int], ...]):
    root = Path(root_text)
    bundled = _resolve_from_bundle(root, target_kind, target_id)
    if bundled is not None:
        return bundled
    directory_cached = _resolve_from_directory_cache(root, target_kind, target_id)
    if directory_cached is not None:
        return directory_cached
    matches: list[dict[str, Any]] = []
    locations = _export_header_index(root_text, stamp).get((target_kind, target_id), ())
    for path_text, member in locations:
        path = Path(path_text)
        try:
            if member is None:
                with path.open("rb") as stream:
                    matches.extend(_scan_stream(
                        stream, path.relative_to(root).as_posix(), target_kind, target_id
                    ))
            else:
                with zipfile.ZipFile(path) as zf, zf.open(member) as stream:
                    matches.extend(_scan_stream(
                        stream, path.name + "!/" + member, target_kind, target_id
                    ))
        except (KeyError, OSError, RuntimeError, zipfile.BadZipFile):
            continue

    if not matches:
        raise FileNotFoundError(f"Source definition for {target_kind.title()} {target_id} was not found.")
    unique_objects = {item["object_text"] for item in matches}
    if len(unique_objects) > 1:
        sources = ", ".join(item["source_file"] for item in matches)
        raise ValueError(
            f"Source definition for {target_kind.title()} {target_id} is ambiguous across exports: {sources}."
        )
    return matches[0]



@lru_cache(maxsize=8)
def _named_object_header_index(root_text: str, stamp: tuple[tuple[str, int, int], ...]):
    """Index original NAV object names without loading object bodies into memory.

    The result is only a discovery aid; _resolve_object must independently
    attest the exact original source and object name before a target is used.
    """
    root = Path(root_text)
    names: dict[tuple[str, str], set[int]] = {}
    header = re.compile(rb"^[ \t]*OBJECT[ \t]+([A-Za-z]+)[ \t]+([0-9]+)[ \t]+([^\r\n]+)")
    def scan(stream):
        for line in stream:
            match = header.match(line)
            if not match:
                continue
            kind = match.group(1).decode("ascii").casefold()
            number = int(match.group(2))
            try:
                label = match.group(3).decode("utf-8-sig")
            except UnicodeDecodeError:
                label = match.group(3).decode("cp1252")
            names.setdefault((kind, label.strip().casefold()), set()).add(number)

    for path in sorted(root.rglob("*.txt")):
        try:
            with path.open("rb") as source:
                scan(source)
        except OSError:
            continue
    for archive in sorted(root.rglob("*.zip")):
        try:
            with zipfile.ZipFile(archive) as bundle:
                for member in bundle.namelist():
                    if member.casefold().endswith(".txt"):
                        with bundle.open(member) as source:
                            scan(source)
        except (OSError, RuntimeError, KeyError, zipfile.BadZipFile):
            continue
    return {key: tuple(sorted(values)) for key, values in names.items()}


def _resolve_named_object(data_dir: Path, company: str, kind: str, name: str):
    """Return an exact, unique original object match, or an explicit gap."""
    if not re.fullmatch(r"[A-Za-z]+", kind) or not name.strip():
        return {"status": "invalid_named_reference", "candidate": None}
    root = _find_source_root(data_dir, company)
    matches = _named_object_header_index(
        str(root.resolve()), _tree_stamp(root),
    ).get((kind.casefold(), name.strip().casefold()), ())
    if len(matches) != 1:
        return {"status": "ambiguous_name" if matches else "name_not_found",
                "candidate": None, "matching_id_count": len(matches)}
    identity = f"{kind.title()} {matches[0]}"
    source = _resolve_object(data_dir, company, identity)
    parsed = source["parsed"]["object"]
    if (parsed["type"].casefold() != kind.casefold()
            or parsed["name"].strip().casefold() != name.strip().casefold()):
        return {"status": "original_name_mismatch", "candidate": None}
    return {"status": "unique_original_source_name", "candidate": identity,
            "source_sha256": source["source_sha256"],
            "source_file": source["source_file"]}


def _resolve_object(data_dir: Path, company: str, target: str):
    kind, number, _ = _identity(target)
    root = _find_source_root(data_dir, company)
    return _resolve_cached(
        str(root.resolve()), kind, number, _tree_stamp(root)
    )


def _bounded_lines(text: str, start: int, end: int, max_chars: int) -> dict[str, Any]:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").splitlines()
    actual_start = max(1, start)
    actual_end = min(actual_start + len(lines) - 1, max(actual_start, end))
    rendered_lines: list[str] = []
    next_line = None
    for number, line in enumerate(lines[:max(0, actual_end - actual_start + 1)], actual_start):
        candidate = f"{number}: {line}"
        proposed = "\n".join([*rendered_lines, candidate])
        if len(proposed) > max_chars:
            next_line = number
            break
        rendered_lines.append(candidate)
    rendered = "\n".join(rendered_lines)
    truncated = next_line is not None or actual_end < end
    if not rendered and lines:
        raise ValueError("A source line exceeds max_chars; increase the limit or inspect the original export.")
    return {
        "source": rendered, "line_start": actual_start,
        "line_end": actual_start + len(rendered_lines) - 1 if rendered_lines else actual_start,
        "returned_chars": len(rendered), "truncated": truncated,
        "next_line": next_line if truncated else None,
    }


def read_nav_object_cal_source(company: str, target: str, data_dir: Path,
                      start_line: int = 1, end_line: int | None = None,
                      max_chars: int = _MAX_SOURCE_CHARS) -> dict[str, Any]:
    if _identity(target)[2] is not None:
        raise ValueError("read_nav_object_cal_source requires an object identity without a procedure.")
    resolved = _resolve_object(data_dir, company, target)
    object_start = resolved["object_line_start"]
    object_end = resolved["object_line_end"]
    object_lines = resolved["object_text"].splitlines()
    if start_line < 1 or (end_line is not None and end_line < start_line):
        raise ValueError("Source line range must be positive and end_line >= start_line.")
    if start_line > len(object_lines):
        raise ValueError(f"start_line {start_line} is beyond the {len(object_lines)}-line object.")
    relative_end = len(object_lines) if end_line is None else min(end_line, len(object_lines))
    actual_start = object_start + start_line - 1
    actual_end = object_start + relative_end - 1
    excerpt = "\n".join(object_lines[start_line - 1:relative_end])
    result = _bounded_lines(excerpt, actual_start, actual_end, min(max_chars, _MAX_SOURCE_CHARS))
    result.update({
        "target": target, "object": resolved["parsed"]["object"],
        "source_file": resolved["source_file"], "source_sha256": resolved["source_sha256"],
        "source_encoding": resolved["source_encoding"],
        "source_line_count": resolved["source_line_count"],
        "object_line_start": object_start, "object_line_end": object_end,
        "object_relative_line_start": start_line, "object_relative_line_end": relative_end,
        "source_citation": f"{resolved['source_file']}:{result['line_start']}-{result['line_end']}",
        "runtime_executed": False,
    })
    return result


def read_nav_procedure_cal_source(company: str, target: str, data_dir: Path,
                         max_chars: int = _MAX_SOURCE_CHARS) -> dict[str, Any]:
    _, _, procedure_name = _identity(target)
    if not procedure_name:
        raise ValueError("read_nav_procedure_cal_source requires an object.procedure target.")
    resolved = _resolve_object(data_dir, company, target)
    if procedure_name.startswith("@"):
        entry_name = procedure_name[1:]
        entries = discover_entrypoint_bodies(source_items=[(
            resolved["source_file"], resolved["source_file"], resolved["object_text"]
        )])["entries"]
        if entry_name.casefold().startswith("action:"):
            action_id = entry_name.split(":", 1)[1]
            matches = [item for item in entries
                       if item.get("entry_kind") == "page_action_body"
                       and str(item.get("action_id")) == action_id]
        else:
            trigger_name, separator, selector = entry_name.partition(":")
            matches = [item for item in entries
                       if item.get("trigger", "").casefold() == trigger_name.casefold()]
            if separator:
                matches = [item for item in matches
                           if str(item.get("field_id", "")).casefold() == selector.casefold()
                           or str(item.get("field_name", "")).casefold() == selector.casefold()]
        if len(matches) != 1:
            raise ValueError(
                f"Expected one source entrypoint for {target}; found {len(matches)}.")
        entry = matches[0]
        start_line = resolved["object_line_start"] + entry["line_start"] - 1
        end_line = resolved["object_line_start"] + entry["line_end"] - 1
        result = _bounded_lines(
            entry["body"], start_line, end_line, min(max_chars, _MAX_SOURCE_CHARS))
        result.update({
            "target": target, "object": resolved["parsed"]["object"],
            "procedure": {"name": ("@Action:" + str(entry.get("action_id"))) if entry.get("entry_kind") == "page_action_body" else ("@" + (entry.get("trigger") or entry_name)), "signature": entry_name + " trigger",
                          "local": False, "parameters": [], "return_type": None,
                          "entry_kind": entry.get("entry_kind")},
            "entrypoint": {key: entry.get(key) for key in
                           ("entry_kind", "trigger", "action_id", "action_name")},
            "source_file": resolved["source_file"],
            "source_sha256": resolved["source_sha256"],
            "source_encoding": resolved["source_encoding"],
            "source_citation": f"{resolved['source_file']}:{result['line_start']}-{result['line_end']}",
            "runtime_executed": False,
        })
        return result
    procedures = [item for item in resolved["parsed"].get("procedures", [])
                  if item["name"].casefold() == procedure_name]
    if len(procedures) != 1:
        raise ValueError(f"Expected one source procedure for {target}; found {len(procedures)}.")
    procedure = procedures[0]
    start = resolved["object_line_start"] + procedure["line_start"] - 1
    end = resolved["object_line_start"] + procedure["line_end"] - 1
    result = _bounded_lines(procedure["raw"], start, end, min(max_chars, _MAX_SOURCE_CHARS))
    result.update({
        "target": target, "object": resolved["parsed"]["object"],
        "procedure": {key: procedure[key] for key in
                      ("name", "signature", "local", "parameters", "return_type")},
        "source_file": resolved["source_file"], "source_sha256": resolved["source_sha256"],
        "source_encoding": resolved["source_encoding"],
        "source_citation": f"{resolved['source_file']}:{result['line_start']}-{result['line_end']}",
        "runtime_executed": False,
    })
    return result


def inspect_nav_object_structure(company: str, target: str, data_dir: Path) -> dict[str, Any]:
    if _identity(target)[2] is not None:
        raise ValueError("inspect_nav_object_structure requires an object identity without a procedure.")
    resolved = _resolve_object(data_dir, company, target)
    parsed = resolved["parsed"]
    obj = parsed["object"]
    offset = resolved["object_line_start"] - 1

    def absolute_line(value: int) -> int:
        return offset + value

    return {
        "target": f"{obj['type']} {obj['id']}",
        "identity": obj,
        "source": {
            "file": resolved["source_file"], "sha256": resolved["source_sha256"],
            "encoding": resolved["source_encoding"], "line_count": resolved["source_line_count"],
            "object_line_start": resolved["object_line_start"],
            "object_line_end": resolved["object_line_end"],
            "citation": f"{resolved['source_file']}:{resolved['object_line_start']}-{resolved['object_line_end']}",
        },
        "sections": {
            name: {"line_start": absolute_line(value["line_start"]),
                   "line_end": absolute_line(value["line_end"])}
            for name, value in parsed.get("sections", {}).items()
        },
        "properties": {
            name: {**value, "line": absolute_line(value["line"])}
            for name, value in parsed.get("properties", {}).items()
        },
        "fields": [
            {**item, "line_start": absolute_line(item["line_start"]),
             "line_end": absolute_line(item["line_end"])}
            for item in parsed.get("fields", [])
        ],
        "keys": [{**item, "line": absolute_line(item["line"])} for item in parsed.get("keys", [])],
        "triggers": [{**item, "line": absolute_line(item["line"])} for item in parsed.get("triggers", [])],
        "variables": [{**item, "line": absolute_line(item["line"])} for item in parsed.get("variables", [])],
        "procedures": [
            {"name": item["name"], "signature": item["signature"], "local": item["local"],
             "parameters": item["parameters"], "return_type": item["return_type"],
             "line_start": absolute_line(item["line_start"]),
             "line_end": absolute_line(item["line_end"])}
            for item in parsed.get("procedures", [])
        ],
        "dependencies": [
            {**item, "evidence": [absolute_line(line) for line in item.get("evidence", [])]}
            for item in parsed.get("dependencies", [])
        ],
        "counts": {
            "procedures": len(parsed.get("procedures", [])),
            "fields": len(parsed.get("fields", [])), "keys": len(parsed.get("keys", [])),
            "triggers": len(parsed.get("triggers", [])),
            "variables": len(parsed.get("variables", [])),
            "dependencies": len(parsed.get("dependencies", [])),
        },
        "evidence_basis": "Parsed NAV object source; dependency declarations are syntactic references, not runtime call proof.",
        "runtime_executed": False,
        "limitations": [
            "The parser reports declarations and source structure; it does not prove runtime execution.",
            "Call relationships and table reads/writes must be corroborated with the dependency graph and procedure-level analysis.",
            "Implicit trigger behavior, dynamic dispatch, SQL state and external integrations are not inferred from declarations alone.",
        ],
    }
