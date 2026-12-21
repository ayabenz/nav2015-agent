"""Generic original-source entrypoint discovery and bounded local CALL expansion.

NAV object OnRun/trigger bodies can have procedure_id=0 in the text index.
Search object *identity*, inspect actual source, and follow local procedure
symbols. This is discovery only: calls are potential static edges, not runtime.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path
from zipfile import ZipFile

from .source_header_catalog import _header_catalog
from .reasoning_evidence import split_identifiers
from .semantic_concepts import concepts, _GENERIC_WORDS, _OPERATION_WORDS
from .universal_retrieval import _DECL, _OBJECT
from .source_fact_extractor import _unquoted_code
from .causal_procedure_trace import _if_conditions
from .semantic_concepts import matched_concepts

_BARE_CALL = re.compile(r"^\s*([A-Za-z_]\w*)\s*;\s*$", re.I)
_CALL = re.compile(r'(?<![.\w"])' + r'([A-Za-z_]\w*)\s*\(', re.I)
_TRIGGER = re.compile(r'\b(OnRun|OnValidate|OnInsert|OnModify|OnDelete|OnAction|OnLookup|OnQueryClosePage)\s*=', re.I)
_STOP = {"if", "error", "testfield", "setrange", "setfilter", "findfirst", "findset",
         "get", "insert", "modify", "delete", "validate", "repeat", "until",
         "case", "copy", "exit", "commit", "fieldcaption", "strsubstno", "calcfields",
         "setcurrentkey", "message", "begin", "end", "with", "while", "evaluate"}


def _process_head_concepts(question: str) -> list[str]:
    """Find noun phrase adjacent to generic operation verb, before qualifiers."""
    text = question.casefold()
    match = re.search(r"\b(?:posting|diposting|post|posted)\s+([^,?]+)", text)
    if not match:
        return []
    phrase = re.split(r"\b(?:ketika|kapan|bagaimana|mengapa|kenapa|apakah|apa|dalam|yang|jika|dan|sebelum|setelah)\b",
                      match.group(1), maxsplit=1)[0]
    from .universal_retrieval import _words
    if not phrase.strip():
        return []
    return list(dict.fromkeys(_words(phrase)))[:5]


def _identity_score(question: str, object_name: str) -> tuple[int, int]:
    name_tokens = split_identifiers(object_name)
    groups = concepts(question)
    substantive = [group for group in groups
                   if group["concept"] not in _GENERIC_WORDS | _OPERATION_WORDS]
    substantial_hits = sum(bool(set(group["alternatives"]) & name_tokens)
                           for group in substantive)
    all_hits = sum(bool(set(group["alternatives"]) & name_tokens)
                   for group in groups)
    return substantial_hits, all_hits


def _read_object(zipfile: ZipFile, path: str) -> tuple[list[str], str] | None:
    if not _OBJECT.fullmatch(path):
        return None
    try:
        info = zipfile.getinfo(path)
    except KeyError:
        return None
    if info.file_size > 15 * 1024 * 1024:
        return None
    raw = zipfile.read(info)
    return raw.decode("utf-8-sig", "replace").splitlines(), hashlib.sha256(raw).hexdigest()


def discover_entrypoint_paths(question: str, *, data_dir: str = "data",
                              max_objects: int = 6, max_hops: int = 2,
                              max_lines: int = 520) -> dict:
    """Rank matching original-source objects; inspect OnRun and local callees.

    Source identity and local symbols are discovered dynamically, not encoded
    as business object/procedure special cases. The immutable archive must be
    present. No CFG feasibility or runtime claim is made.
    """
    if (not isinstance(question, str) or not question.strip() or len(question) > 2000
            or type(max_objects) is not int or not 1 <= max_objects <= 12
            or type(max_hops) is not int or not 0 <= max_hops <= 3
            or type(max_lines) is not int or not 40 <= max_lines <= 800):
        return {"status": "invalid_request", "paths": []}
    archive = Path(data_dir) / "input/datascrip/datascrip.zip"
    if not archive.is_file():
        return {"status": "source_unavailable", "paths": []}

    # Search ALL original object-header identities cheaply. The previous
    # independently capped top-30 shortlist was already polluted by document
    # names before an operation-role check could run. Only hash/read selected
    # objects after ranking; no whole-source rebuild or special IDs.
    source_stat = archive.stat()
    headers = _header_catalog(str(archive.resolve()),
                              source_stat.st_size, source_stat.st_mtime_ns)
    ranked = []
    process_head = _process_head_concepts(question)
    from .semantic_concepts import concepts as _concepts
    process_groups = _concepts(" ".join(process_head)) if process_head else []
    query_groups = _concepts(question)
    entity_anchor = next(
        (group for group in process_groups
         if group["concept"] not in _GENERIC_WORDS | _OPERATION_WORDS),
        None,
    )
    query_asks_posting = any(
        group["concept"] in ("posting", "diposting", "post", "posted")
        for group in query_groups
    )
    for path, typ, number, name, header in headers:
        distinctive, total = _identity_score(question, name)
        if not distinctive:
            continue
        type_bonus = int(typ.casefold() == "codeunit")
        object_tokens = split_identifiers(name)
        core_hits = sum(
            bool(set(group["alternatives"]) & object_tokens)
            for group in process_groups
        )
        entity_anchor_hit = bool(
            entity_anchor and set(entity_anchor["alternatives"]) & object_tokens
        )
        process_role = int(
            query_asks_posting and type_bonus and
            bool(object_tokens & {"post", "posting"})
        )
        # Operation role > noisy document-word count. A conversion, matching
        # or statistics object sharing business nouns is not necessarily
        # a posting executor. This only ranks exploration: source and causal
        # constraints remain required for an answer.
        role_bonus = (60 * process_role
                      + (12 if query_asks_posting and type_bonus else 0))
        score = (distinctive * 9 + total + role_bonus + core_hits * 12
                 + 95 * entity_anchor_hit)
        ranked.append((score, distinctive, total, type_bonus,
                       {"path": path, "object_name": name, "object_type": typ,
                        "header": header, "role_score": role_bonus,
                        "process_head_concepts": process_head,
                        "entity_anchor": entity_anchor["concept"] if entity_anchor else None,
                        "entity_anchor_hit": entity_anchor_hit}))
    ranked.sort(key=lambda entry: (-entry[0], -entry[1], -entry[2], -entry[3],
                                   entry[4]["path"]))
    investigated = []
    with ZipFile(archive) as zipfile:
        for _, distinct, total, _, candidate in ranked[:max_objects]:
            path = candidate["path"]
            loaded = _read_object(zipfile, path)
            if loaded is None:
                continue
            source, sha = loaded
            symbols = {}
            for idx, line in enumerate(source):
                m = _DECL.search(line)
                if m:
                    symbols[m.group(1).casefold()] = idx
            trigger_locations = [
                (idx, found.group(1))
                for idx, line in enumerate(source)
                if (found := _TRIGGER.search(line)) and not line.lstrip().startswith("//")
            ]
            if not trigger_locations:
                continue
            inspected = []
            todo = [(idx, name, 0, None) for idx, name in trigger_locations[:4]]
            seen = set()
            while todo and len(inspected) < 16:
                start, symbol, depth, caller = todo.pop(0)
                if (start, symbol) in seen:
                    continue
                seen.add((start, symbol))
                upper = len(source)
                if start in symbols.values():
                    upper = min((v for v in symbols.values() if v > start),
                                default=upper)
                # A trigger can end before the first declared procedure; a
                # smaller source window prevents jumping to unrelated bodies.
                if depth == 0:
                    upper = min(upper, min((v for v in symbols.values() if v > start),
                                           default=upper))
                    upper = min(upper, min((trigger_pos for trigger_pos, _
                                             in trigger_locations if trigger_pos > start),
                                           default=upper))
                end = min(upper, start + max_lines)
                lines = source[start:end]
                guards = _if_conditions(lines, start + 1)
                effects = []
                callees = []
                for relative, text in enumerate(lines):
                    ln = start + relative + 1
                    stripped = _unquoted_code(text)
                    if re.search(r'\b(ERROR|FIELDERROR|TESTFIELD)\s*\(', stripped, re.I):
                        # Multiline ERROR(...) and FIELDERROR(...) statements
                        # need complete original expressions for semantic review.
                        effect_rows = [text.strip()]
                        if ");" not in text:
                            for following in lines[relative+1:relative+12]:
                                effect_rows.append(following.strip())
                                if ");" in following:
                                    break
                        nearby_guards = [
                            guard for guard in guards
                            if guard["line_end"] < ln <= guard["line_end"] + 2
                        ]
                        nearest = nearby_guards[-1] if nearby_guards else None
                        effects.append({
                            "line": ln, "source": " ".join(effect_rows),
                            "citation": f"datascrip.zip!/{path}:{ln}-{ln+len(effect_rows)-1}",
                            "immediate_condition": nearest,
                            "conditional_static_only": nearest is not None,
                        })
                    calls = [m.group(1) for m in _CALL.finditer(stripped)]
                    # C/AL permits a parameterless local CALL written Code;
                    # or Verify; without parentheses. Resolve by symbol table,
                    # never by guessing a procedure name from a question.
                    bare = _BARE_CALL.match(stripped)
                    if bare:
                        calls.append(bare.group(1))
                    for name in list(dict.fromkeys(calls)):
                        target = symbols.get(name.casefold())
                        if name.casefold() in _STOP or target is None:
                            continue
                        edge = {
                            "caller": symbol, "callee": name, "line": ln,
                            "citation": f"datascrip.zip!/{path}:{ln}",
                            "resolved_local": True,
                        }
                        if edge not in callees:
                            callees.append(edge)
                        if depth < max_hops and (target, name) not in seen:
                            todo.append((target, name, depth + 1, edge))
                inspected.append({
                    "symbol": symbol, "kind": "trigger" if depth == 0 else "procedure",
                    "depth": depth, "start_line": start + 1, "end_line": end,
                    "citation": f"datascrip.zip!/{path}:{start+1}-{end}",
                    "caller_edge": caller, "callees": callees[:24],
                    "effects": effects[:16],
                    "source_snippet": [
                        {"line": start + k + 1, "text": line,
                         "citation": f"datascrip.zip!/{path}:{start+k+1}"}
                        for k, line in enumerate(lines[:min(65, len(lines))])
                    ],
                    "truncated": end < upper,
                })
            investigated.append({
                "path": path, "object_name": candidate["object_name"],
                "object_type": candidate["object_type"], "source_sha256": sha,
                "matched_distinctive_concepts": distinct,
                "matched_total_concepts": total,
                "process_role_score": candidate["role_score"],
                "entity_anchor_hit": candidate["entity_anchor_hit"],
                "entity_anchor": candidate["entity_anchor"],
                "investigated": inspected,
                "verified_original_source": True,
            })
    return {
        "status": "success" if investigated else "no_entrypoint_match",
        "paths": investigated, "candidates_considered": len(ranked),
        "proof_scope": "original_source_entrypoint_and_bounded_static_local_calls",
        "runtime_verified": False, "complete_cfg_verified": False,
        "no_question_object_mapping": True,
    }


def summarize_entrypoint_evidence(result: dict) -> dict:
    """Readable source facts and CALL chains from the best verified entrypoint.

    Only asserts syntactic source presence and typed local CALL resolution.
    Never infers runtime reachability, guard feasibility or missing conditions.
    """
    if result.get("status") != "success" or not result.get("paths"):
        return {"status": "insufficient_evidence", "text": "",
                "source_verified": False, "complete_answer_ready": False}
    # Preserve structural/process-head ranking from discovery. A later sort
    # by raw lexical matches would undo the evidence-role selection.
    best = next(
        (p for p in result["paths"]
         if any(n.get("effects") or n.get("callees")
                for n in p.get("investigated", []))),
        result["paths"][0],
    )
    paths = best.get("investigated") or []
    if not paths:
        return {"status": "insufficient_evidence", "text": "",
                "source_verified": False, "complete_answer_ready": False}
    primary = next((n for n in paths if n.get("symbol") == "OnRun"), paths[0])
    executable_support = (
        bool(primary.get("callees") or primary.get("effects"))
        or any(n.get("caller_edge") and (n.get("effects") or n.get("callees"))
               for n in paths)
    )
    if not executable_support:
        return {
            "status": "entrypoint_identity_only",
            "text": "", "source_verified": False,
            "selected_source_path": best["path"],
            "complete_answer_ready": False,
        }
    statements = [
        f"Original source entrypoint: {best['object_name']}.{primary['symbol']} "
        f"({primary['citation']})."
    ]
    refs = [primary["citation"]]
    # Distinguish field/required-data checks from unconditional error effects.
    for item in primary.get("effects", [])[:16]:
        condition = item.get("immediate_condition")
        if condition:
            statements.append(
                f"Source memuat IF {condition['predicate']} THEN "
                f"(datascrip.zip!/{best['path']}:{condition['line_start']}-"
                f"{condition['line_end']}) lalu {item['source']} "
                f"({item['citation']}); kondisi dan efek ini bersifat statis."
            )
        else:
            statements.append(
                f"Validasi atau penolakan tercantum pada source: {item['source']} "
                f"({item['citation']})."
            )
        refs.append(item["citation"])
    for edge in primary.get("callees", [])[:18]:
        statements.append(
            f"CALL lokal yang ditemukan: {edge['caller']} -> {edge['callee']} "
            f"({edge['citation']})."
        )
        refs.append(edge["citation"])
    for node in paths:
        if node is primary or not node.get("caller_edge"):
            continue
        statements.append(
            f"Procedure yang terhubung dari pemanggil: {node['symbol']} "
            f"({node['citation']})."
        )
        refs.append(node["citation"])
        ranked_effects = sorted(
            node.get("effects", []),
            key=lambda effect: (
                -len(matched_concepts(
                    best["object_name"] + " " +
                    " ".join(result.get("searched_concepts", [])),
                    effect["source"] + " " +
                    (effect.get("immediate_condition") or {}).get("predicate", "")
                )["matched"]),
                effect["line"],
            ),
        )
        for effect in ranked_effects[:12]:
            condition = effect.get("immediate_condition")
            if condition:
                statements.append(
                    f"Di {node['symbol']}, IF {condition['predicate']} THEN "
                    f"(datascrip.zip!/{best['path']}:{condition['line_start']}-"
                    f"{condition['line_end']}) diikuti {effect['source']} "
                    f"({effect['citation']})."
                )
            else:
                statements.append(
                    f"Validasi/penolakan di {node['symbol']}: {effect['source']} "
                    f"({effect['citation']})."
                )
            refs.append(effect["citation"])
    statements.append(
        "Bukti ini berasal dari source statis; kondisi kontrol lengkap, "
        "status konfigurasi aktif, dan eksekusi runtime belum terbukti."
    )
    return {
        "status": "entrypoint_static_source_explanation",
        "text": "\n".join(statements),
        "business_summary": "\n".join(statements),
        "selected_source_path": best["path"],
        "selected_procedure": primary["symbol"],
        "citations": list(dict.fromkeys(refs)),
        "source_verified": True, "complete_cfg_verified": False,
        "complete_answer_ready": False, "runtime_verified": False,
    }
