"""Source-backed NAV object and procedure retrieval for MCP clients."""
from __future__ import annotations

import hashlib
import zipfile
from functools import lru_cache
from pathlib import Path
from typing import Any

from .analysis.parser import parse_nav_text, split_objects

_MAX_SOURCE_CHARS = 16000


def _decode(raw: bytes) -> tuple[str, str]:
    try:
        return raw.decode("utf-8-sig"), "utf-8-sig"
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="replace"), "cp1252"


@lru_cache(maxsize=8)
def _source_candidates(root_text: str, stamp: tuple[tuple[str, int, int], ...]):
    """Read source exports once per unchanged input tree."""
    root = Path(root_text)
    items: list[tuple[str, str, str, str]] = []
    for path in sorted(root.rglob("*.txt")):
        try:
            raw = path.read_bytes()
            text, encoding = _decode(raw)
            items.append((path.relative_to(root).as_posix(), text,
                          hashlib.sha256(raw).hexdigest(), encoding))
        except (OSError, UnicodeError):
            continue
    for archive in sorted(root.rglob("*.zip")):
        try:
            with zipfile.ZipFile(archive) as zf:
                for member in zf.namelist():
                    if not member.casefold().endswith(".txt"):
                        continue
                    try:
                        raw = zf.read(member)
                        text, encoding = _decode(raw)
                        items.append((archive.name + "!/" + member, text,
                                      hashlib.sha256(raw).hexdigest(), encoding))
                    except (KeyError, OSError, UnicodeError):
                        continue
        except (OSError, zipfile.BadZipFile):
            continue
    return tuple(items)


def _tree_stamp(root: Path) -> tuple[tuple[str, int, int], ...]:
    stamp = []
    for path in sorted([*root.rglob("*.txt"), *root.rglob("*.zip")]):
        try:
            stat = path.stat()
            stamp.append((str(path), stat.st_mtime_ns, stat.st_size))
        except OSError:
            continue
    return tuple(stamp)


def _load_source_tree(data_dir: Path, company: str):
    for root in (data_dir / "input" / company, data_dir / company):
        if root.is_dir():
            items = _source_candidates(str(root.resolve()), _tree_stamp(root))
            if items:
                return root, items
    raise FileNotFoundError(f"No NAV source exports found for company '{company}'.")


def _identity(target: str) -> tuple[str, int, str | None]:
    object_part, dot, procedure = target.partition(".")
    kind, number = object_part.split(" ", 1)
    return kind.casefold(), int(number), procedure.casefold() if dot else None


def _resolve_object(data_dir: Path, company: str, target: str):
    kind, number, _ = _identity(target)
    _, sources = _load_source_tree(data_dir, company)
    matches = []
    for source_name, text, digest, encoding in sources:
        normalized = text.replace("\r\n", "\n").replace("\r", "\n")
        for match, block in split_objects(normalized):
            header = match.group(0).strip().split()
            if len(header) < 4 or header[1].casefold() != kind or int(header[2]) != number:
                continue
            parsed = parse_nav_text(block, source_name)
            object_line = normalized.count("\n", 0, match.start()) + 1
            matches.append({
                "source_file": source_name, "source_sha256": digest,
                "source_encoding": encoding, "source_line_count": len(normalized.splitlines()),
                "source_text": normalized, "object_text": block,
                "object_line_start": object_line,
                "object_line_end": object_line + len(block.splitlines()) - 1,
                "parsed": parsed,
            })
    if not matches:
        raise FileNotFoundError(f"Source definition for {target.split('.')[0]} was not found.")
    if len(matches) > 1:
        unique = {(item["source_sha256"], item["object_text"]) for item in matches}
        if len(unique) == 1:
            matches = matches[:1]
        else:
            raise ValueError(f"Source definition for {target.split('.')[0]} is ambiguous across {len(matches)} exports.")
    return matches[0]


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
        rendered = lines[0][:max_chars]
        next_line = actual_start
        truncated = True
    return {
        "source": rendered, "line_start": actual_start,
        "line_end": actual_start + len(rendered_lines) - 1 if rendered_lines else actual_start,
        "returned_chars": len(rendered), "truncated": truncated,
        "next_line": next_line if truncated else None,
    }


def get_object_source(company: str, target: str, data_dir: Path,
                      start_line: int = 1, end_line: int | None = None,
                      max_chars: int = _MAX_SOURCE_CHARS) -> dict[str, Any]:
    if _identity(target)[2] is not None:
        raise ValueError("get_object_source requires an object identity without a procedure.")
    resolved = _resolve_object(data_dir, company, target)
    object_start = resolved["object_line_start"]
    object_end = resolved["object_line_end"]
    if start_line < 1 or (end_line is not None and end_line < start_line):
        raise ValueError("Source line range must be positive and end_line >= start_line.")
    actual_start = object_start + start_line - 1
    actual_end = object_end if end_line is None else min(object_end, object_start + end_line - 1)
    source_lines = resolved["source_text"].splitlines()
    excerpt = "\n".join(source_lines[actual_start - 1:actual_end])
    result = _bounded_lines(excerpt, actual_start, actual_end, min(max_chars, _MAX_SOURCE_CHARS))
    result.update({
        "target": target.split(".")[0], "object": resolved["parsed"]["object"],
        "source_file": resolved["source_file"], "source_sha256": resolved["source_sha256"],
        "source_encoding": resolved["source_encoding"],
        "source_line_count": resolved["source_line_count"],
        "object_line_start": object_start, "object_line_end": object_end,
        "object_relative_line_start": start_line,
        "object_relative_line_end": end_line if end_line is not None else object_end - object_start + 1,
        "source_citation": f"{resolved['source_file']}:{result['line_start']}-{result['line_end']}",
        "runtime_executed": False,
    })
    return result


def get_procedure_source(company: str, target: str, data_dir: Path,
                         max_chars: int = _MAX_SOURCE_CHARS) -> dict[str, Any]:
    _, _, procedure_name = _identity(target)
    if not procedure_name:
        raise ValueError("get_procedure_source requires an object.procedure target.")
    resolved = _resolve_object(data_dir, company, target)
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


def audit_object(company: str, target: str, data_dir: Path) -> dict[str, Any]:
    if _identity(target)[2] is not None:
        raise ValueError("audit_object requires an object identity without a procedure.")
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
