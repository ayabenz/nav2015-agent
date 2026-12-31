"""Conservative dispatch adjacency overlay for the existing incremental tracer."""
from __future__ import annotations

import sqlite3
import hashlib
import json
import re
import os
import tempfile
from pathlib import Path
from typing import Any

from .source_audit import _resolve_object
from .analysis.entrypoint_bodies import discover_entrypoint_bodies
from .analysis.entrypoint_call_mapping import map_entrypoint_calls


def build_dispatch_overlay(graph: sqlite3.Connection, company: str, data_dir: Path):
    """Resolve indexed Codeunit dispatches via unique source OnRun bodies.

    Keep original object edges for diagnostics. Added edges represent entrypoint
    reachability, not direct procedure calls or proven parameter bindings.
    """
    adjacency: dict[str, list[str]] = {}
    for src, dst in graph.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
        adjacency.setdefault(src, []).append(dst)
    procedures = {row[0] for row in graph.execute("SELECT node FROM procedures")}
    objects = {row[0] for row in graph.execute("SELECT node FROM objects")}
    evidence: list[dict[str, Any]] = []
    unresolved: list[dict[str, Any]] = []
    cache = {}
    for caller, targets in list(adjacency.items()):
        for target in list(targets):
            if target not in objects:
                continue
            if not target.casefold().startswith("codeunit "):
                unresolved.append({"src": caller, "dst": target, "reason": "unsupported dispatch lifecycle"})
                continue
            if target not in cache:
                try:
                    source = _resolve_object(data_dir, company, target)
                    entries = discover_entrypoint_bodies(source_items=[
                        (source["source_file"], source["source_file"], source["object_text"])
                    ])["entries"]
                    runs = [e for e in entries if e["trigger"].casefold() == "onrun"]
                    if len(runs) != 1:
                        raise ValueError("OnRun is missing or ambiguous")
                    entry = runs[0]
                    mapped = map_entrypoint_calls(graph, {"entries": [entry]}, max_depth=0, max_nodes=1)["entries"][0]
                    offset = source["object_line_start"] - 1
                    cache[target] = (entry, mapped, source["source_sha256"], offset)
                except (ValueError, OSError) as exc:
                    cache[target] = str(exc)
            item = cache[target]
            if isinstance(item, str):
                unresolved.append({"src": caller, "dst": target, "reason": item})
                continue
            entry, mapped, digest, offset = item
            for call in mapped["direct_targets"]:
                dst = call["target"]
                if dst not in procedures:
                    unresolved.append({"src": caller, "dst": dst, "via": target,
                                       "reason": "nested entrypoint dispatch not yet expanded"})
                    continue
                if dst not in adjacency[caller]:
                    adjacency[caller].append(dst)
                evidence.append({"src": caller, "dst": dst, "via": target,
                                 "kind": "static_dispatch_entrypoint_reachability",
                                 "source_file": entry["source"], "source_sha256": digest,
                                 "line_start": entry["line_start"] + offset,
                                 "line_end": entry["line_end"] + offset,
                                 "runtime_executed": False})
            for call in mapped["unresolved_calls"]:
                unresolved.append({"src": caller, "dst": target, **call})
    return (adjacency, procedures), evidence, unresolved


def recursive_checkpoint_identity(source_fingerprint: str, candidate_fingerprint: str,
                                  graph_digest: str, policy: dict[str, Any]) -> str:
    """Bind recursive checkpoints to semantic inputs, never traversal budgets."""
    if not all((source_fingerprint, candidate_fingerprint, graph_digest)):
        raise ValueError("Missing recursive checkpoint provenance")
    semantic_policy = {k: v for k, v in policy.items()
                       if k not in {"max_depth", "max_nodes", "reuse_checkpoint"}}
    root = Path(__file__).parent
    dependencies = [Path(__file__), root / "source_audit.py", root / "deep_analysis.py"]
    dependencies.extend(sorted((root / "analysis").rglob("*.py")))
    engine_digest = hashlib.sha256(json.dumps([
        (str(path.relative_to(root)), hashlib.sha256(path.read_bytes()).hexdigest())
        for path in dependencies], separators=(",", ":")).encode()).hexdigest()
    payload = ["recursive-dispatch-v1", engine_digest, source_fingerprint, candidate_fingerprint,
               graph_digest, semantic_policy]
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()



def explicit_run_targets(body: str, graph: sqlite3.Connection) -> list[dict[str, Any]]:
    """Resolve literal object RUN calls; dynamic targets remain unresolved."""
    masked = re.sub(r"'(?:[^']|'')*'|//[^\n]*|\{[^{}]*\}",
                    lambda m: re.sub(r"[^\n]", " ", m.group()), body)
    pattern = re.compile(
        r'(?<![\w.])(?P<kind>CODEUNIT|REPORT|PAGE|XMLPORT)\s*\.\s*RUN(?:MODAL)?\s*\(\s*'
        r'(?:(?P<typed_kind>CODEUNIT|REPORT|PAGE|XMLPORT)\s*::\s*'
        r'(?P<symbol>"[^"]+"|[A-Za-z_][A-Za-z0-9_]*|\d+)|(?P<numeric>\d+))\s*(?=[,)])',
        re.I,
    )
    type_names = {"CODEUNIT": "Codeunit", "REPORT": "Report",
                  "PAGE": "Page", "XMLPORT": "XMLport"}
    results = []
    for match in pattern.finditer(masked):
        kind_key = match.group("kind").upper()
        if match.group("typed_kind") and match.group("typed_kind").upper() != kind_key:
            continue
        object_type = type_names[kind_key]
        symbol, numeric = match.group("symbol"), match.group("numeric")
        if numeric is not None or (symbol is not None and symbol.isdigit()):
            target = f"{object_type} {int(numeric if numeric is not None else symbol)}"
            if not graph.execute("SELECT 1 FROM objects WHERE node=? COLLATE NOCASE",
                                 (target,)).fetchone():
                continue
        else:
            name = symbol.strip('"')
            rows = graph.execute(
                "SELECT node FROM objects WHERE type=? COLLATE NOCASE "
                "AND name=? COLLATE NOCASE ORDER BY node LIMIT 2",
                (object_type, name)).fetchall()
            if len(rows) != 1:
                continue
            target = rows[0][0]
        results.append({"target": target,
            "line": masked.count("\n", 0, match.start()) + 1,
            "span_start": match.start(), "expression": body[match.start():match.end()],
            "kind": f"{'literal' if numeric is not None or (symbol and symbol.isdigit()) else 'named'}_{kind_key.casefold()}_run"})
    return results


def build_explicit_dispatch_index(graph: sqlite3.Connection, company: str, data_dir: Path):
    """Build a typed adjacency index with distinct OnRun hops.

    Only literal source-confirmed dispatch is promoted. Indexed object edges
    remain unresolved diagnostics, not executable procedure edges.
    """
    adjacency = {}
    procedures = {row[0] for row in graph.execute("SELECT node FROM procedures")}
    for src, dst in graph.execute("SELECT src,dst FROM edges WHERE kind='CALL' ORDER BY src,dst"):
        adjacency.setdefault(src, []).append(dst)
    evidence, unresolved = [], []
    sources = {}
    def resolve(owner):
        if owner not in sources:
            sources[owner] = _resolve_object(data_dir, company, owner)
        return sources[owner]

    def add(src, dst, kind, source, start, end):
        targets = adjacency.setdefault(src, [])
        if dst not in targets:
            targets.append(dst)
        evidence.append({"src": src, "dst": dst, "kind": kind,
                         "source_file": source["source_file"],
                         "source_sha256": source["source_sha256"],
                         "line_start": start, "line_end": end,
                         "runtime_executed": False})

    pending = []
    for node in sorted(procedures):
        owner, name = node.split(".", 1)
        try:
            source = resolve(owner)
            matches = [p for p in source["parsed"]["procedures"]
                       if p["name"].casefold() == name.casefold()]
            if len(matches) != 1:
                raise ValueError("Procedure source missing or ambiguous")
            proc = matches[0]
            offset = source["object_line_start"] + proc["line_start"] - 2
            for call in explicit_run_targets(proc["raw"], graph):
                pending.append((node, call["target"], source, offset + call["line"]))
        except (ValueError, OSError) as exc:
            unresolved.append({"src": node, "reason": str(exc)})
    expanded = set()
    entrypoints = set()
    for caller, target, caller_source, line in pending:
        try:
            source = resolve(target)
            entries = discover_entrypoint_bodies(source_items=[
                (source["source_file"], source["source_file"], source["object_text"])
            ])["entries"]
            runs = [e for e in entries if e["trigger"].casefold() == "onrun"]
            if len(runs) != 1:
                raise ValueError("OnRun missing or ambiguous")
            entry = runs[0]
            hop = target + ".@OnRun"
            entrypoints.add(hop)
            add(caller, hop, "dispatch", caller_source, line, line)
            if hop in expanded:
                continue
            expanded.add(hop)
            offset = source["object_line_start"] - 1
            mapped = map_entrypoint_calls(graph, {"entries": [entry]}, max_depth=0, max_nodes=1)["entries"][0]
            for call in mapped["direct_targets"]:
                if call["target"] in procedures:
                    add(hop, call["target"], "entrypoint_call", source,
                        offset + entry["line_start"], offset + entry["line_end"])
            for call in explicit_run_targets(entry["body"], graph):
                pending.append((hop, call["target"], source,
                                offset + entry["line_start"] + call["line"] - 1))
        except (ValueError, OSError) as exc:
            unresolved.append({"src": caller, "dst": target, "reason": str(exc)})
    return (adjacency, procedures | entrypoints), evidence, unresolved


class LazyDispatchIndex:
    """Resolve only requested nodes; retain typed edges and source provenance."""

    def __init__(self, graph: sqlite3.Connection, company: str, data_dir: Path):
        self.graph, self.company, self.data_dir = graph, company, data_dir
        self.procedures = {row[0] for row in graph.execute("SELECT node FROM procedures")}
        self.objects = {row[0] for row in graph.execute("SELECT node FROM objects")}
        self.sources = {}
        self.onrun_entries = {}
        self.expanded = {}
        self.evidence = []
        self.unresolved = []

    def source(self, owner):
        if owner not in self.sources:
            self.sources[owner] = _resolve_object(self.data_dir, self.company, owner)
        return self.sources[owner]

    def scoped_codeunit_runs(self, owner, procedure, source):
        """Resolve only unique local Codeunit declarations inside a procedure."""
        raw = procedure["raw"]
        lines = raw.splitlines()
        begin = next((i for i, line in enumerate(lines) if line.strip().upper() == "BEGIN"), None)
        if begin is None:
            return []
        var_positions = [i for i, line in enumerate(lines[:begin])
                         if line.strip().upper() in {"VAR", "LOCAL VAR"}]
        if len(var_positions) != 1:
            return []
        declaration = "\n".join(lines[var_positions[0] + 1:begin])
        signature = lines[0] if lines else ""
        parameters = signature.split("(", 1)[1].split(")", 1)[0] if "(" in signature and ")" in signature else ""
        parameter_names = {match.group(1).casefold() for match in re.finditer(
            r"(?i)([A-Za-z_][A-Za-z0-9_]*)(?:@\d+)?\s*:", parameters)}
        bindings = {}
        for match in re.finditer(
            r"(?im)^\s*([A-Za-z_][A-Za-z0-9_]*)(?:@\d+)?\s*:\s*Codeunit\s+(\d+)\s*;",
            declaration,
        ):
            bindings.setdefault(match.group(1).casefold(), set()).add(int(match.group(2)))
        # A global declaration or parameter with the same name makes binding
        # ambiguous; fail closed rather than inventing a dispatch edge.
        prefix = source["object_text"].splitlines()
        code_start = source["parsed"]["sections"].get("CODE", {}).get("line_start", 0)
        global_lines = prefix[code_start:procedure["line_start"] - 1] if code_start else []
        # Only declarations preceding the first procedure can be global.
        # Previous procedures may contain locals with the same name.
        first_procedure = next((i for i, line in enumerate(global_lines)
                                if re.match(r"\s*(?:LOCAL\s+)?PROCEDURE\s+", line, re.I)), None)
        if first_procedure is not None:
            global_lines = global_lines[:first_procedure]
        global_text = "\n".join(global_lines)
        results = []
        masked = re.sub(r"'(?:[^']|'')*'|//[^\n]*|\{[^{}]*\}",
                        lambda m: re.sub(r"[^\n]", " ", m.group()), raw)
        for match in re.finditer(
            r"(?<![\w.])([A-Za-z_][A-Za-z0-9_]*)\s*\.\s*RUN\s*(?:\(|;)", masked, re.I
        ):
            name = match.group(1).casefold()
            if name == "codeunit" or name not in bindings or name in parameter_names:
                continue
            if len(bindings[name]) != 1 or re.search(
                rf"(?im)^\s*{re.escape(name)}(?:@\d+)?\s*:", global_text
            ):
                continue
            target = f"Codeunit {next(iter(bindings[name]))}"
            if target not in self.objects:
                continue
            results.append({"target": target,
                            "line": masked.count("\n", 0, match.start()) + 1,
                            "kind": "scoped_codeunit_variable_run"})
        return results

    def onrun(self, owner):
        if owner in self.onrun_entries:
            return self.onrun_entries[owner]
        source = self.source(owner)
        entries = discover_entrypoint_bodies(source_items=[
            (source["source_file"], source["source_file"], source["object_text"])
        ])["entries"]
        runs = [e for e in entries if e["trigger"].casefold() == "onrun"]
        if len(runs) != 1:
            raise ValueError("OnRun missing or ambiguous")
        self.onrun_entries[owner] = runs[0]
        return runs[0]

    def entrypoint(self, owner, name):
        if name.casefold() == "@onrun":
            return self.onrun(owner)
        source = self.source(owner)
        if not source:
            raise ValueError("Entrypoint source unavailable")
        entries = discover_entrypoint_bodies(source_items=[
            (source["source_file"], source["source_file"], source["object_text"])
        ])["entries"]
        key = name[1:]
        if key.casefold().startswith("action:"):
            action_id = key.split(":", 1)[1]
            matches = [e for e in entries if e.get("entry_kind") == "page_action_body"
                       and str(e.get("action_id")) == action_id]
        else:
            trigger_name, separator, selector = key.partition(":")
            matches = [e for e in entries
                       if e.get("trigger", "").casefold() == trigger_name.casefold()]
            if separator:
                matches = [e for e in matches
                           if str(e.get("field_id", "")).casefold() == selector.casefold()
                           or str(e.get("field_name", "")).casefold() == selector.casefold()]
        if len(matches) != 1:
            raise ValueError(f"Entrypoint {name} missing or ambiguous")
        return matches[0]

    def neighbors(self, node):
        if node in self.expanded:
            return self.expanded[node]
        targets = []
        self.expanded[node] = targets
        try:
            owner, name = node.split(".", 1)
            if node in self.procedures:
                targets.extend(dst for (dst,) in self.graph.execute(
                    "SELECT dst FROM edges WHERE src=? AND kind='CALL' ORDER BY dst", (node,))
                    if dst in self.procedures)
            source = self.source(owner)
            offset = source["object_line_start"] - 1
            if name.startswith("@"):
                entry = self.entrypoint(owner, name)
                mapped = map_entrypoint_calls(self.graph, {"entries": [entry]}, max_depth=0, max_nodes=1)["entries"][0]
                body, start = entry["body"], offset + entry["line_start"]
                scoped_calls = []
                for call in mapped["direct_targets"]:
                    if call["target"] in self.procedures:
                        targets.append(call["target"])
                        self.evidence.append({"src": node, "dst": call["target"], "kind": "entrypoint_call",
                            "source_file": source["source_file"], "source_sha256": source["source_sha256"],
                            "line_start": start, "line_end": offset + entry["line_end"],
                            "entry_kind": entry.get("entry_kind"), "trigger": entry.get("trigger"),
                            "action_id": entry.get("action_id")})
            elif node in self.procedures:
                matches = [p for p in source["parsed"]["procedures"] if p["name"].casefold() == name.casefold()]
                if len(matches) != 1:
                    raise ValueError("Procedure source missing or ambiguous")
                body, start = matches[0]["raw"], offset + matches[0]["line_start"]
                scoped_calls = self.scoped_codeunit_runs(owner, matches[0], source)
                for (dst,) in self.graph.execute("SELECT dst FROM edges WHERE src=? AND kind='CALL' ORDER BY dst", (node,)):
                    if dst in self.procedures:
                        targets.append(dst)
                    else:
                        self.unresolved.append({"src": node, "dst": dst, "reason": "indexed object edge requires source proof"})
            else:
                raise ValueError("Unknown procedure")
            calls = explicit_run_targets(body, self.graph) + (scoped_calls if node in self.procedures else [])
            masked = re.sub(r"'(?:[^']|'')*'|//[^\n]*|\{[^{}]*\}",
                            lambda m: re.sub(r"[^\n]", " ", m.group()), body)
            proven_static_runs = {
                call["span_start"] for call in calls
                if call.get("span_start") is not None
            }
            for match in re.finditer(r"(?<![\w.])CODEUNIT\s*\.\s*RUN\s*\(", masked, re.I):
                if match.start() not in proven_static_runs:
                    line = masked.count("\n", 0, match.start()) + 1
                    self.unresolved.append({"src": node, "reason": "unresolved Codeunit.RUN target",
                        "source_file": source["source_file"], "line_start": start + line - 1})
            # A variable-style RUN without a provable local Codeunit binding
            # is diagnostic-only. Never promote it to an executable edge.
            proven_lines = {call["line"] for call in scoped_calls} if node in self.procedures else set()
            for match in re.finditer(
                r"(?<![\w.])([A-Za-z_][A-Za-z0-9_]*)\s*\.\s*RUN\s*(?:\(|;)",
                masked, re.I
            ):
                if match.group(1).casefold() == "codeunit":
                    continue
                line = masked.count("\n", 0, match.start()) + 1
                if line not in proven_lines:
                    self.unresolved.append({"src": node, "reason": "unresolved variable RUN",
                        "source_file": source["source_file"], "line_start": start + line - 1})
            entrypoint_by_type = {"codeunit": "OnRun", "page": "OnOpenPage",
                                  "report": "OnPreReport", "xmlport": "OnPreXMLport"}
            for call in calls:
                row = self.graph.execute(
                    "SELECT type FROM objects WHERE node=? COLLATE NOCASE",
                    (call["target"],)).fetchone()
                trigger = entrypoint_by_type.get(str(row[0]).casefold()) if row else None
                if not trigger:
                    self.unresolved.append({"src": node, "dst": call["target"],
                        "reason": "RUN target has no supported source entrypoint"})
                    continue
                try:
                    self.entrypoint(call["target"], "@" + trigger)
                except (ValueError, OSError) as exc:
                    self.unresolved.append({"src": node, "dst": call["target"],
                        "reason": str(exc), "source_file": source["source_file"],
                        "line_start": start + call["line"] - 1})
                    continue
                hop = call["target"] + ".@" + trigger
                targets.append(hop)
                self.evidence.append({"src": node, "dst": hop, "kind": call.get("kind", "dispatch"),
                    "source_file": source["source_file"], "source_sha256": source["source_sha256"],
                    "line_start": start + call["line"] - 1, "line_end": start + call["line"] - 1,
                    "entrypoint": trigger})
        except (ValueError, OSError) as exc:
            self.unresolved.append({"src": node, "reason": str(exc)})
        targets[:] = sorted(set(targets))
        return targets


class _TraversalNodes(set):
    def __init__(self, provider):
        super().__init__(provider.procedures)
        self.provider = provider

    def __contains__(self, node):
        return super().__contains__(node) or (
            isinstance(node, str) and "." in node
            and node.rsplit(".", 1)[-1].startswith("@")
            and node.rsplit(".", 1)[0] in self.provider.objects
        )


class _TraversalAdjacency(dict):
    """Expose lazy traversal edges, but only real CALL edges to effect analysis."""
    def __init__(self, provider):
        super().__init__()
        self.provider = provider

    def get(self, node, default=None):
        if node not in self:
            if node in self.provider.procedures or (isinstance(node, str) and "." in node and node.rsplit(".", 1)[-1].startswith("@")):
                self[node] = self.provider.neighbors(node)
            elif node in self.provider.objects:
                self[node] = [row[0] for row in self.provider.graph.execute(
                    "SELECT dst FROM edges WHERE src=? AND kind='CALL' ORDER BY dst", (node,))]
                type_row = self.provider.graph.execute(
                    "SELECT type FROM objects WHERE node=? COLLATE NOCASE", (node,)).fetchone()
                entrypoint_by_type = {"codeunit": "OnRun", "page": "OnOpenPage",
                                      "report": "OnPreReport", "xmlport": "OnPreXMLport"}
                trigger = entrypoint_by_type.get(str(type_row[0]).casefold()) if type_row else None
                if trigger:
                    try:
                        entry = self.provider.entrypoint(node, "@" + trigger)
                        hop = node + ".@" + trigger
                        self[node].append(hop)
                        source = self.provider.source(node)
                        self.provider.evidence.append({"src": node, "dst": hop, "kind": "root_entrypoint",
                            "source_file": source["source_file"], "source_sha256": source["source_sha256"],
                            "line_start": source["object_line_start"] + entry["line_start"] - 1,
                            "line_end": source["object_line_start"] + entry["line_end"] - 1,
                            "entrypoint": trigger})
                    except (ValueError, OSError) as exc:
                        self.provider.unresolved.append({"src": node, "reason": str(exc)})
            else:
                self[node] = [row[0] for row in self.provider.graph.execute(
                    "SELECT dst FROM edges WHERE src=? AND kind='CALL' ORDER BY dst", (node,))]
        return super().get(node, default)

    def items(self):
        for src, targets in super().items():
            if "." in src and src.rsplit(".", 1)[-1].startswith("@"):
                continue
            yield src, [dst for dst in targets if not ("." in dst and dst.rsplit(".", 1)[-1].startswith("@"))]


def trace_recursive_structural(graph, start, company, data_dir, *,
                               max_depth=5, max_nodes=5000, checkpoint=None,
                               checkpoint_identity=None, **_unused):
    """Budgeted CALL traversal without expensive global source/effect analysis.

    Inspect source on demand through LazyDispatchIndex. Graph edges remain
    possible static calls, never observed runtime executions. The returned
    checkpoint is separate from rich interprocedural analysis checkpoints.
    """
    from collections import deque
    if max_depth < 0 or max_nodes < 1:
        raise ValueError("Invalid recursive traversal budget")
    provider = LazyDispatchIndex(graph, company, data_dir)
    proc = graph.execute("SELECT node FROM procedures WHERE node=? COLLATE NOCASE", (start,)).fetchone()
    obj = graph.execute("SELECT node FROM objects WHERE node=? COLLATE NOCASE", (start,)).fetchone()
    if not proc and not obj and start.rsplit(".", 1)[-1].startswith("@"):
        owner = start.rsplit(".", 1)[0]
        owner_row = graph.execute(
            "SELECT node FROM objects WHERE node=? COLLATE NOCASE", (owner,)
        ).fetchone()
        if owner_row:
            start = owner_row[0] + "." + start.rsplit(".", 1)[-1]
            proc = (start,)
    if not proc and not obj:
        raise ValueError(f"Target not present in source-indexed call graph: {start}")
    start = proc[0] if proc else obj[0]
    # Do not flood tiny budgets with all procedures of a whole object.
    # The object is an entrypoint whose indexed CALLs are explored on demand.
    if checkpoint is not None:
        if checkpoint.get("identity") != checkpoint_identity or checkpoint.get("start") != start:
            raise ValueError("Incompatible structural CALL checkpoint")
        if (len(checkpoint.get("depth_by_node", {})) > max_nodes
                or max(checkpoint.get("depth_by_node", {}).values(), default=0) > max_depth):
            checkpoint = None
    depth_by_node = dict(checkpoint.get("depth_by_node", {})) if checkpoint else {start: 0}
    parent_by_node = dict(checkpoint.get("parent_by_node", {})) if checkpoint else {}
    expanded = set(checkpoint.get("expanded_nodes", [])) if checkpoint else set()
    frontier = deque(checkpoint.get("frontier", [])) if checkpoint else deque([start])
    if checkpoint and not frontier and max_depth > checkpoint.get("requested_max_depth", 0):
        frontier.extend(node for node, depth in sorted(depth_by_node.items())
                        if depth < max_depth and node not in expanded)
    truncated = False
    # Checkpoints store cumulative source evidence, not only the newly
    # expanded frontier. Otherwise resume silently drops earlier CALLs.
    edges = list(checkpoint.get("structural_call_edges", [])) if checkpoint else []
    unresolved = list(checkpoint.get("structural_unresolved", [])) if checkpoint else []
    dispatch_evidence = list(checkpoint.get("structural_dispatch_evidence", [])) if checkpoint else []
    boundary = deque()
    while frontier:
        node = frontier.popleft()
        depth = depth_by_node[node]
        if depth >= max_depth:
            boundary.append(node)
            continue
        if node in expanded:
            continue
        try:
            neighbors = provider.neighbors(node) if node in provider.procedures or node.endswith(".@OnRun") else (
                _TraversalAdjacency(provider).get(node, [])
            )
        except (OSError, ValueError, sqlite3.DatabaseError) as exc:
            unresolved.append({"src": node, "reason": type(exc).__name__})
            expanded.add(node)
            continue
        for dst in neighbors:
            # Dynamic and non-procedure CALL dispatches are diagnostics, not
            # automatically traversable executable procedures.
            if dst not in provider.procedures and not (
                isinstance(dst, str) and "." in dst
                and dst.rsplit(".", 1)[-1].startswith("@")
                and dst.rsplit(".", 1)[0] in provider.objects
            ):
                unresolved.append({"src": node, "dst": dst,
                                   "reason": "unresolved indexed CALL target"})
                continue
            edges.append({"src": node, "dst": dst, "depth": depth + 1,
                          "kind": "indexed_static_call", "runtime_executed": False})
            if dst in depth_by_node:
                continue
            if len(depth_by_node) >= max_nodes:
                truncated = True
                frontier.appendleft(node)
                break
            depth_by_node[dst] = depth + 1
            parent_by_node[dst] = node
            frontier.append(dst)
        if truncated:
            break
        expanded.add(node)
    # Cumulative edge and diagnostic evidence survive continuation and are
    # deduplicated when a node was partially expanded at a node-budget stop.
    def unique_records(items):
        by_identity = {}
        for item in items:
            key = json.dumps(item, sort_keys=True, separators=(",", ":"))
            by_identity.setdefault(key, item)
        return list(by_identity.values())
    edges = unique_records(edges)
    unresolved = unique_records(unresolved + provider.unresolved)
    dispatch_evidence = unique_records(dispatch_evidence + provider.evidence)
    # Distinguish depth boundary from an incomplete node budget.
    frontier = deque(dict.fromkeys([*boundary, *frontier]))
    completed_depth = -1
    for level in range(max_depth + 1):
        nodes = {node for node, depth in depth_by_node.items() if depth == level}
        if not nodes:
            break
        if not nodes.issubset(expanded):
            break
        completed_depth = level
    reason = "node_budget" if truncated else ("depth_budget" if frontier else None)
    checkpoint_result = {
        "schema_version": 1, "identity": checkpoint_identity,
        "start": start, "completed_depth": completed_depth,
        "depth_by_node": dict(sorted(depth_by_node.items())),
        "parent_by_node": dict(sorted(parent_by_node.items())),
        "expanded_nodes": sorted(expanded), "frontier": list(frontier),
        "visited_count": len(depth_by_node), "truncated": truncated,
        "requested_max_depth": max_depth, "node_budget": max_nodes,
        "partial_reason": reason,
        "structural_call_edges": edges,
        "structural_unresolved": unresolved,
        "structural_dispatch_evidence": dispatch_evidence,
    }
    # Graph CALLs and source-backed dispatch are distinguished in the result.
    return {
        "start": start, "traversal_checkpoint": checkpoint_result,
        "truncated": truncated, "call_edges": edges,
        "dispatch_evidence": dispatch_evidence,
        "dispatch_unresolved": unresolved,
        "recursive_runtime_executed": False,
        "analysis_mode": "structural_source_backed",
        "structural_only": True,
    }


def trace_recursive(graph, start, source_roots, company, data_dir, *,
                    max_depth=5, max_nodes=5000, checkpoint=None,
                    checkpoint_identity=None, **analysis_options):
    """Reuse the existing traversal and analysis, isolating synthetic dispatch effects."""
    from .analysis.source_discovery import trace_call_graph
    if checkpoint is not None and (max_depth < checkpoint.get("requested_max_depth", 0)
                                   or max_nodes < checkpoint.get("node_budget", 0)):
        raise ValueError("Recursive checkpoint budgets cannot shrink; start a fresh trace")
    provider = LazyDispatchIndex(graph, company, data_dir)
    roots = graph.execute("SELECT COUNT(*) FROM procedures WHERE object_node=? COLLATE NOCASE", (start,)).fetchone()[0]
    is_object = graph.execute("SELECT 1 FROM objects WHERE node=? COLLATE NOCASE", (start,)).fetchone()
    # Existing traversal rejects objects without indexed procedures or CALL roots.
    # Supply a read-only SQL overlay for the root eligibility check only.
    traversal_graph = graph
    if is_object and not roots:
        canonical = graph.execute("SELECT node FROM objects WHERE node=? COLLATE NOCASE", (start,)).fetchone()[0]
        if canonical.casefold().startswith("codeunit ") and _TraversalAdjacency(provider).get(canonical):
            class RootEligibilityGraph:
                def execute(self, sql, parameters=()):
                    if "SELECT 1 FROM edges WHERE kind='CALL' AND src IN" in sql and parameters[0] == canonical:
                        return graph.execute("SELECT 1")
                    return graph.execute(sql, parameters)
                def __getattr__(self, name):
                    return getattr(graph, name)
            traversal_graph = RootEligibilityGraph()
    result = trace_call_graph(traversal_graph, start, source_roots, max_depth=max_depth,
        max_nodes=max_nodes, checkpoint=checkpoint, checkpoint_identity=checkpoint_identity,
        call_graph_index=(_TraversalAdjacency(provider), _TraversalNodes(provider)),
        **analysis_options)
    reached = result["traversal_checkpoint"]["depth_by_node"]
    result["dispatch_evidence"] = sorted(
        ({**edge, "runtime_executed": False} for edge in provider.evidence
         if edge["src"] in reached and edge["dst"] in reached),
        key=lambda edge: (reached[edge["src"]], edge["src"], edge["dst"], edge["line_start"]))
    result["dispatch_unresolved"] = sorted(provider.unresolved, key=lambda item: json.dumps(item, sort_keys=True))
    result["recursive_runtime_executed"] = False
    return result


def validate_recursive_checkpoint(checkpoint, *, target=None):
    """Reject malformed or internally inconsistent persisted traversal state."""
    if not isinstance(checkpoint, dict):
        raise ValueError("Invalid recursive checkpoint payload")
    if checkpoint.get("schema_version") != 1:
        raise ValueError("Unsupported recursive checkpoint schema")
    if not isinstance(checkpoint.get("identity"), str) or not checkpoint["identity"]:
        raise ValueError("Missing recursive checkpoint identity")
    if target is not None and checkpoint.get("start", "").casefold() != target.casefold():
        raise ValueError("Recursive checkpoint start mismatch")
    depths = checkpoint.get("depth_by_node")
    parents = checkpoint.get("parent_by_node")
    expanded = checkpoint.get("expanded_nodes")
    frontier = checkpoint.get("frontier")
    if not isinstance(depths, dict) or not depths or not isinstance(parents, dict):
        raise ValueError("Missing checkpoint traversal graph")
    if not isinstance(expanded, list) or not isinstance(frontier, list):
        raise ValueError("Missing checkpoint frontier or expanded nodes")
    if any(not isinstance(k, str) or not k or type(v) is not int or v < 0
           for k, v in depths.items()):
        raise ValueError("Invalid checkpoint node depths")
    if any(not isinstance(k, str) or not isinstance(v, str) or
           k not in depths or v not in depths or depths[v] + 1 != depths[k]
           for k, v in parents.items()):
        raise ValueError("Invalid checkpoint parent dependencies")
    if any(node not in depths for node in expanded + frontier):
        raise ValueError("Checkpoint frontier references unknown nodes")
    if len(set(expanded)) != len(expanded) or len(set(frontier)) != len(frontier):
        raise ValueError("Duplicate checkpoint frontier or expanded node")
    if set(expanded).intersection(frontier):
        raise ValueError("Expanded nodes must not remain on frontier")
    if checkpoint.get("visited_count") != len(depths):
        raise ValueError("Checkpoint visited count mismatch")
    if type(checkpoint.get("requested_max_depth")) is not int or checkpoint["requested_max_depth"] < 0:
        raise ValueError("Invalid checkpoint depth policy")
    if type(checkpoint.get("node_budget")) is not int or checkpoint["node_budget"] < len(depths):
        raise ValueError("Invalid checkpoint node budget")
    if type(checkpoint.get("completed_depth")) is not int:
        raise ValueError("Invalid checkpoint completed depth")
    return checkpoint


def load_recursive_checkpoint(directory: Path, identity: str, target: str):
    path = recursive_checkpoint_path(directory, identity, target)
    if not path.exists():
        return None
    envelope = json.loads(path.read_text(encoding="utf-8"))
    checkpoint = envelope["checkpoint"]
    digest = hashlib.sha256(json.dumps(checkpoint, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    if envelope.get("sha256") != digest or checkpoint.get("identity") != identity:
        raise ValueError("Recursive checkpoint integrity mismatch")
    return validate_recursive_checkpoint(checkpoint, target=target)


def recursive_checkpoint_path(directory: Path, identity: str, target: str):
    key = hashlib.sha256(json.dumps([identity, target.casefold()]).encode()).hexdigest()
    return Path(directory) / (key + ".json")


def save_recursive_checkpoint(directory: Path, identity: str, target: str, checkpoint):
    if checkpoint.get("identity") != identity:
        raise ValueError("Recursive checkpoint identity mismatch")
    path = recursive_checkpoint_path(directory, identity, target)
    path.parent.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(json.dumps(checkpoint, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    temp = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as stream:
            temp = Path(stream.name)
            stream.write(json.dumps({"sha256": digest, "checkpoint": checkpoint}, sort_keys=True, separators=(",", ":")))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)
    return path


def trace_recursive_persistent(graph, start, source_roots, company, data_dir, *,
                               checkpoint_dir, source_fingerprint, candidate_fingerprint,
                               graph_digest, max_depth=5, max_nodes=5000,
                               reuse_checkpoint=True, **analysis_options):
    structural_only = not analysis_options.get("analyze_conditions", False)
    checkpoint_options = {"company": company, **analysis_options}
    if structural_only:
        checkpoint_options["analysis_mode"] = "structural_source_backed_v2"
    identity = recursive_checkpoint_identity(source_fingerprint, candidate_fingerprint,
        graph_digest, checkpoint_options)
    import fcntl
    path = recursive_checkpoint_path(checkpoint_dir, identity, start)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.with_suffix(".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        previous = load_recursive_checkpoint(checkpoint_dir, identity, start)
        checkpoint = previous if reuse_checkpoint else None
        if checkpoint is not None and (max_depth < checkpoint["requested_max_depth"] or
                max_nodes < checkpoint["node_budget"]):
            checkpoint = None
        cache_path = path.with_name(path.stem + f".{max_depth}.{max_nodes}.result.json")
        result = None
        if checkpoint is not None and cache_path.is_file():
            try:
                envelope = json.loads(cache_path.read_text(encoding="utf-8"))
                cached = envelope["result"]
                digest = hashlib.sha256(json.dumps(cached, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
                if envelope["sha256"] == digest and cached["traversal_checkpoint"] == checkpoint:
                    result = cached
            except (OSError, ValueError, KeyError, TypeError):
                pass
        if result is None:
            tracer = trace_recursive_structural if structural_only else trace_recursive
            if structural_only:
                result = tracer(graph, start, company, data_dir,
                    max_depth=max_depth, max_nodes=max_nodes, checkpoint=checkpoint,
                    checkpoint_identity=identity)
            else:
                result = tracer(graph, start, source_roots, company, data_dir,
                    max_depth=max_depth, max_nodes=max_nodes, checkpoint=checkpoint,
                    checkpoint_identity=identity, **analysis_options)
            current = result["traversal_checkpoint"]
            if previous is None or (max_depth >= previous.get("requested_max_depth", 0)
                                    and max_nodes >= previous.get("node_budget", 0)):
                if current != previous:
                    save_recursive_checkpoint(checkpoint_dir, identity, start, current)
                try:
                    payload = json.dumps(result, sort_keys=True, separators=(",", ":"))
                    if json.loads(payload) != result:
                        raise ValueError("Result is not JSON roundtrip safe")
                    digest = hashlib.sha256(payload.encode()).hexdigest()
                    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as stream:
                        temp = Path(stream.name)
                        try:
                            stream.write('{"sha256":"' + digest + '","result":' + payload + '}')
                            stream.flush()
                            os.replace(temp, cache_path)
                        finally:
                            temp.unlink(missing_ok=True)
                except (OSError, TypeError, ValueError):
                    pass
    result["recursive_checkpoint_identity"] = identity
    result["recursive_budget_provenance"] = {"source_fingerprint": source_fingerprint,
        "graph_digest": graph_digest, "checkpoint_identity": identity,
        "max_depth": max_depth, "max_nodes": max_nodes,
        "partial_reason": result["traversal_checkpoint"].get("partial_reason"),
        "runtime_verified": False}
    result["recursive_checkpoint_reused"] = checkpoint is not None
    current = result["traversal_checkpoint"]
    previous_expanded = set(checkpoint.get("expanded_nodes", [])) if checkpoint else set()
    current_expanded = set(current.get("expanded_nodes", []))
    result["recursive_newly_expanded_nodes"] = len(current_expanded - previous_expanded)
    result["recursive_traversal_zero_work"] = bool(
        checkpoint is not None
        and current.get("depth_by_node") == checkpoint.get("depth_by_node")
        and not (current_expanded - previous_expanded)
    )
    return result
