"""Original-source inter-object Codeunit CALL resolution.

Finds calls through typed Codeunit variables, including .RUN that executes
the target OnRun. This does not assume a particular object, procedure or
business domain. Scope ambiguities remain unresolved instead of guessing.
"""
from __future__ import annotations

import re
from pathlib import Path
from zipfile import ZipFile

from .universal_retrieval import _DECL
from .semantic_concepts import matched_concepts

_CODEUNIT_DECL = re.compile(
    r'^\s*(?:"(?P<quoted>[^"]+)"|(?P<name>[A-Za-z_]\w*))(?:@\d+)?'
    r'\s*:\s*Codeunit\s+(?P<object_id>\d+)\s*;', re.I
)
_DOT_CALL = re.compile(
    r'(?P<variable>[A-Za-z_]\w*)\s*\.\s*(?P<method>[A-Za-z_]\w*)\s*\(', re.I
)
_EFFECT = re.compile(r'\b(ERROR|FIELDERROR|TESTFIELD)\s*\(', re.I)
_CONDITION = re.compile(r'^\s*(?:IF|ELSE\s+IF)\b', re.I)


def expand_typed_codeunit_calls(
    question: str, *, data_dir: str = "data",
    entrypoint_paths: list[dict], max_targets: int = 10,
    max_lines: int = 250,
) -> dict:
    """Trace codeunit member calls from source-verified entrypoint nodes."""
    if not isinstance(question, str) or not isinstance(entrypoint_paths, list):
        return {"status": "invalid_request", "targets": []}
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    if not archive.is_file():
        return {"status": "source_unavailable", "targets": []}
    targets = []
    seen = set()
    with ZipFile(archive) as zipfile:
        for caller in entrypoint_paths[:4]:
            path = caller.get("path", "")
            if not isinstance(path, str):
                continue
            try:
                source = zipfile.read(path).decode("utf-8-sig", "replace").splitlines()
            except (KeyError, UnicodeError):
                continue
            variable_types: dict[str, set[int]] = {}
            for line in source:
                match = _CODEUNIT_DECL.match(line)
                if match:
                    variable = match.group("quoted") or match.group("name")
                    variable_types.setdefault(variable.casefold(), set()).add(
                        int(match.group("object_id"))
                    )
            for node in caller.get("investigated", [])[:14]:
                start, stop = node.get("start_line"), node.get("end_line")
                if not isinstance(start, int) or not isinstance(stop, int):
                    continue
                for lineno in range(start, min(stop, start + max_lines - 1,
                                              len(source)) + 1):
                    line = source[lineno - 1]
                    if line.lstrip().startswith("//"):
                        continue
                    for match in _DOT_CALL.finditer(line):
                        var = match.group("variable")
                        method = match.group("method")
                        ids = variable_types.get(var.casefold(), set())
                        if len(ids) != 1:
                            continue
                        objid = next(iter(ids))
                        procedure = "OnRun" if method.casefold() == "run" else method
                        target_path = f"codeunit/Codeunit{objid}.txt"
                        key = (target_path, procedure.casefold())
                        if key in seen or len(targets) >= max_targets:
                            continue
                        try:
                            target_source = zipfile.read(target_path).decode(
                                "utf-8-sig", "replace"
                            ).splitlines()
                        except (KeyError, UnicodeError):
                            continue
                        declarations = [
                            (idx + 1, m.group(1))
                            for idx, row in enumerate(target_source)
                            if (m := _DECL.search(row))
                        ]
                        if procedure.casefold() == "onrun":
                            spans = [idx + 1 for idx, row in enumerate(target_source)
                                     if re.search(r"\bOnRun\s*=", row, re.I)]
                            target_start = spans[0] if spans else None
                        else:
                            target_start = next(
                                (n for n, name in declarations
                                 if name.casefold() == procedure.casefold()), None
                            )
                        if target_start is None:
                            continue
                        seen.add(key)
                        next_proc = min((n for n, _ in declarations
                                         if n > target_start),
                                        default=len(target_source)+1)
                        target_stop = min(next_proc - 1, target_start + max_lines - 1,
                                          len(target_source))
                        observations = []
                        for n in range(target_start, target_stop + 1):
                            row = target_source[n-1]
                            if row.lstrip().startswith("//"):
                                continue
                            if _EFFECT.search(row) or _CONDITION.match(row):
                                semantic = matched_concepts(question, row)
                                observations.append({
                                    "line": n, "text": row.strip(),
                                    "role": ("terminal_effect" if _EFFECT.search(row)
                                             else "guard"),
                                    "match_count": len(semantic.get("matched", [])),
                                    "citation": f"datascrip.zip!/{target_path}:{n}",
                                })
                        observations.sort(key=lambda v: (
                            -v["match_count"], v["line"]
                        ))
                        targets.append({
                            "caller_path": path,
                            "caller_symbol": node.get("symbol"),
                            "typed_variable": var,
                            "call_method": method,
                            "call_line": lineno,
                            "call_citation": f"datascrip.zip!/{path}:{lineno}",
                            "target_path": target_path,
                            "target_procedure": procedure,
                            "target_citation": f"datascrip.zip!/{target_path}:{target_start}-{target_stop}",
                            "observations": observations[:24],
                            "original_source_verified": True,
                            "cfg_path_verified": False,
                            "runtime_verified": False,
                        })
                    if len(targets) >= max_targets:
                        break
    targets.sort(key=lambda item: (
        -max((v["match_count"] for v in item["observations"]), default=0),
        item["caller_path"], item["call_line"],
    ))
    return {
        "status": "success" if targets else "no_resolvable_crossobject_calls",
        "targets": targets,
        "proof_scope": "static_original_source_typed_codeunit_call",
        "no_domain_or_object_mapping": True,
        "complete_causal_path_verified": False,
    }
