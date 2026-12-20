"""Source-header catalog for finding previously unknown NAV object names.

No predefined object IDs, business terms or process-specific aliases.
"""
from __future__ import annotations

from functools import lru_cache
import hashlib
from pathlib import Path
import re
from zipfile import ZipFile

from .universal_retrieval import _OBJECT, _words

_HEADER = re.compile(
    r"(?i)^OBJECT\s+(Table|Page|Codeunit|Report|Query|XMLport|Form|Dataport|MenuSuite)\s+(\d+)\s+(.+?)\s*$"
)
_KINDS = {"table", "page", "codeunit", "report", "query", "xmlport",
          "form", "dataport", "menusuite"}


@lru_cache(maxsize=4)
def _header_catalog(path: str, size: int, mtime_ns: int):
    entries = []
    with ZipFile(path) as source:
        for member in sorted(source.namelist()):
            if not _OBJECT.fullmatch(member):
                continue
            if source.getinfo(member).file_size > 20 * 1024 * 1024:
                continue
            with source.open(member) as stream:
                first = stream.readline(2048).decode("utf-8-sig", "replace").strip()
            parsed = _HEADER.fullmatch(first)
            if parsed:
                entries.append((member, parsed.group(1), parsed.group(2),
                                parsed.group(3), first))
    return tuple(entries)


def find_source_header_objects(query: str, *, data_dir: str = "data",
                               limit: int = 30, object_type: str | None = None,
                               search_variants: list[str] | None = None) -> list[dict]:
    if (not isinstance(query, str) or not query.strip()
            or type(limit) is not int or not 1 <= limit <= 30):
        return []
    kind = object_type.casefold() if isinstance(object_type, str) else None
    if kind is not None and kind not in _KINDS:
        return []
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    if not archive.is_file():
        return []
    variants = [query] + (search_variants or [])
    terms = [term for variant in variants for term in _words(variant)]
    terms = list(dict.fromkeys(terms))[:32]
    if not terms:
        return []
    identity = query.casefold().strip()
    stat = archive.stat()
    selected = []
    for path, typ, number, name, header in _header_catalog(
        str(archive.resolve()), stat.st_size, stat.st_mtime_ns
    ):
        if kind and typ.casefold() != kind:
            continue
        normalized = name.casefold()
        score = (200 if normalized == identity else
                 95 if normalized.startswith(identity) else
                 sum(18 for word in terms if re.search(
                     rf"(?i)(?<!\w){re.escape(word)}(?!\w)", name
                 )))
        if score <= 0:
            continue
        selected.append((score, path, typ, number, name, header))
    selected.sort(key=lambda item: (-item[0], item[1]))
    results = []
    with ZipFile(archive) as source:
        for score, path, typ, number, name, header in selected[:limit]:
            with source.open(path) as stream:
                sha = hashlib.sha256()
                for block in iter(lambda: stream.read(1 << 20), b""):
                    sha.update(block)
            results.append({
                "path": path, "object_type": typ, "object_id": int(number),
                "object_name": name, "source_member_sha256": sha.hexdigest(),
                "score": score,
                "evidence": [{
                    "line": 1, "procedure": None,
                    "source_citation": f"datascrip.zip!/{path}:1",
                    "statement_preview": header, "relevance": score,
                    "kind": "exact_original_source_header",
                }],
            })
    return results
