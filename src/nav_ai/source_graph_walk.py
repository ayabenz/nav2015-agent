"""Bounded typed NAV object graph traversal directly over original ZIP.

Not a question-to-object lookup. Every edge is parsed from original source and
tagged with exact object-member SHA. Reachability is *static* only; C/AL CFG,
indirect dispatch, parameter/value propagation and runtime feasibility remain
unproven.
"""
from __future__ import annotations

import hashlib
import re
from collections import deque
from pathlib import Path
from zipfile import ZipFile

from .source_navigation import source_edges
from .interprocedural_bindings import analyze_var_bindings
from .local_control_flow import local_guarded_effects
from .transitive_var_lineage import trace_transitive_var_writes

_OBJECT_PATH = re.compile(
    r"(?i)^(?:codeunit|page|table|report|query|xmlport|form|dataport|menusuite)/"
    r"[a-z]+\d+\.txt$"
)
_ID = re.compile(r"(?i)^(codeunit|table|page|report|query|xmlport|form)(\d+)$")
_PROCEDURE = re.compile(r"(?i)^\s*(?:LOCAL\s+)?PROCEDURE\s+([A-Za-z_]\w*)(?:@\d+)?\s*\(")



def walk_original_source_graph(
    seed_paths: list[str], *, data_dir: str = "data",
    source_archive_sha256: str | None = None,
    max_depth: int = 2, max_objects: int = 12,
    max_edges: int = 120, ranking_query: str | None = None,
) -> dict:
    if not (0 <= max_depth <= 5 and 1 <= max_objects <= 100
            and 1 <= max_edges <= 1000):
        return {"status": "invalid_budget", "edges": [], "visited_objects": []}
    archive_path = Path(data_dir) / "input/datascrip/datascrip.zip"
    if not archive_path.is_file():
        return {"status": "source_unavailable", "edges": [], "visited_objects": []}
    # Reserve traversal capacity for discovered targets rather than filling
    # the entire node budget with initial source-retrieval hits.
    seed_budget = max(1, max_objects // 3)
    queue = deque((path, 0) for path in list(dict.fromkeys(seed_paths))[:seed_budget]
                  if isinstance(path, str) and _OBJECT_PATH.fullmatch(path))
    if not queue:
        return {"status": "no_verified_seed", "edges": [], "visited_objects": []}
    visited, edges, local_rules = set(), [], []
    target_symbol_cache = {}

    with ZipFile(archive_path) as source:
        available = set(source.namelist())
        while queue and len(visited) < max_objects and len(edges) < max_edges:
            path, depth = queue.popleft()
            if path in visited or path not in available:
                continue
            info = source.getinfo(path)
            if info.file_size > 15 * 1024 * 1024:
                continue
            with source.open(path) as stream:
                member = stream.read()
            member_sha = hashlib.sha256(member).hexdigest()
            lines = member.decode("utf-8-sig", "replace").splitlines()
            if len(local_rules) < 120:
                local = local_guarded_effects(
                    path, lines, source_sha256=member_sha,
                    max_rules=min(40, 120 - len(local_rules)),
                    ranking_query=ranking_query,
                )
                local_rules.extend(local.get("rules", []))
            resolved = source_edges(
                path, lines, member_sha,
                max_edges=min(3000, max(400, max_edges * 12)),
            )
            visited.add(path)
            # A large object may have thousands of Record accesses. Prioritize
            # interprocedural Codeunit/explicit RUN links and cap contributions
            # per object so a single large Codeunit cannot swallow graph budget.
            per_object_budget = max(8, (max_edges + max_objects - 1) // max_objects)
            chosen = set()
            edges_this_object = 0
            candidates = sorted(resolved["edges"], key=lambda edge: (
                0 if (edge.get("target_object") or "").lower().startswith("codeunit") else 1,
                0 if edge["kind"] == "explicit_run" else 1,
                0 if (edge.get("method") or "").upper() in
                    {"INSERT", "MODIFY", "DELETE", "VALIDATE", "TESTFIELD"} else 1,
                edge["source_line"],
            ))
            for edge in candidates:
                if len(edges) >= max_edges or edges_this_object >= per_object_budget:
                    break
                identity = (edge.get("target_object"), edge.get("method"), edge["kind"])
                if identity in chosen:
                    continue
                chosen.add(identity)
                if edge["kind"] not in (
                    "typed_member_access", "explicit_run", "explicit_object_ref"
                ):
                    continue
                target = edge.get("target_object")
                match = _ID.fullmatch(target or "")
                if not match:
                    continue
                typ, number = match.group(1).lower(), match.group(2)
                target_path = f"{typ}/{typ.title()}{number}.txt"
                if target_path not in available:
                    continue
                method_status = "not_applicable"
                method_citation = None
                method = edge.get("method") or ""
                if edge["kind"] == "typed_member_access" and typ == "codeunit" and method:
                    # Verify *symbol existence* in the actual target member.
                    # This does not prove that the receiver is correctly scoped,
                    # the CALL executes, or the branch is feasible.
                    if target_path not in target_symbol_cache:
                        target_info = source.getinfo(target_path)
                        if target_info.file_size <= 15 * 1024 * 1024:
                            with source.open(target_path) as target_stream:
                                target_content = target_stream.read().decode(
                                    "utf-8-sig", "replace").splitlines()
                            target_symbol_cache[target_path] = {
                                "symbols": {
                                    found.group(1).lower(): line_no
                                    for line_no, text in enumerate(target_content, 1)
                                    if (found := _PROCEDURE.search(text))
                                },
                                "lines": target_content,
                            }
                        else:
                            target_symbol_cache[target_path] = None
                    symbols = target_symbol_cache[target_path]
                    if symbols is None:
                        method_status = "target_too_large_unresolved"
                    elif method.lower() in symbols["symbols"]:
                        method_status = "declared_in_target_source"
                        method_citation = (f"datascrip.zip!/{target_path}:"
                                           f"{symbols['symbols'][method.lower()]}")
                    else:
                        method_status = "not_declared_in_target_source"
                elif edge["kind"] == "typed_member_access":
                    method_status = "not_checked_intrinsic_or_non_codeunit"
                var_evidence = {"status": "not_applicable", "bindings": []}
                if (method_status == "declared_in_target_source"
                        and edge["kind"] == "typed_member_access"):
                    var_evidence = analyze_var_bindings(
                        lines[edge["source_line"] - 1],
                        target_symbol_cache[target_path]["lines"],
                        method,
                        caller_citation=edge["citation"],
                        callee_source_path=target_path,
                    )
                edges_this_object += 1
                edges.append({**edge, "target_path": target_path, "hop": depth,
                              "VAR_parameter_evidence": var_evidence,
                              "source_generation_sha256": source_archive_sha256,
                              "target_method_resolution": method_status,
                              "target_method_citation": method_citation,
                              "runtime_verified": False,
                              "call_path_verified": False})
                if depth < max_depth and target_path not in visited:
                    queue.append((target_path, depth + 1))
    lineage = trace_transitive_var_writes(
        edges, max_depth=min(5, max_depth + 2),
        max_paths=min(80, max_edges),
    )
    return {
        "status": "partial_static_traversal" if queue else "static_traversal_finished",
        "edges": edges,
        "VAR_transitive_lineage": lineage,
        "VAR_transitive_possible_path_count": lineage["transitive_path_count"],
        "local_guarded_effects": local_rules,
        "local_guarded_effect_count": len(local_rules),
        "visited_objects": sorted(visited),
        "source_archive_sha256": source_archive_sha256,
        "truncated": bool(queue or len(edges) >= max_edges),
        "max_depth": max_depth,
        "max_objects": max_objects,
        "seed_budget": seed_budget,
        "per_object_edge_cap": max(8, (max_edges + max_objects - 1) // max_objects),
        "max_edges": max_edges,
        "source_provenance": "original_zip_member_sha256",
        "source_archive_hash_independently_verified": False,
        "typed_target_method_proven": sum(
            e.get("target_method_resolution") == "declared_in_target_source"
            for e in edges),
        "VAR_bindings_observed": sum(
            len(e.get("VAR_parameter_evidence", {}).get("bindings", []))
            for e in edges),
        "VAR_possible_write_witnesses": sum(
            len(binding.get("callee_write_witnesses", []))
            for e in edges
            for binding in e.get("VAR_parameter_evidence", {}).get("bindings", [])
        ),
        "cfg_branch_feasibility_verified": False,
        "transitive_var_propagation_verified": False,
        "runtime_verified": False,
    }
