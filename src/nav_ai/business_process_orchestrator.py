"""Bounded canonical-first Datascrip business process orchestration.

Static evidence only. Source inspection uses the existing NAV tool contract; it
never triggers candidate traversal or a new tracing engine.
"""
from __future__ import annotations

import base64
import hashlib
import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from zipfile import ZipFile


from .reconstruction_retrieval import retrieve_business_evidence
from .reconstruction_index import indexed_sections

_SOURCE = re.compile(r"(?i)\b((?:codeunit|page|table|report|xmlport|query)/[A-Za-z]+(\d+)\.txt):(\d+)(?:-(\d+))?")
_BRANCH = re.compile(r"(?i)\b(IF|ELSE|CASE|WHEN|TESTFIELD|ERROR|VALIDATE)\b")
_COMMIT = re.compile(r"(?i)\bCOMMIT\b")
_MUTATION = re.compile(r"(?i)\b(?:INSERT|MODIFY|DELETE|RENAME|VALIDATE)\b|:=")
_LEDGER = re.compile(r"(?i)\b(?:ledger|value entry|G/L entry|item entry|customer entry|vendor entry)\b")

# Process-local bounded trace checkpoints. Only validated successful results are
# reused, scoped to the verified source and graph digests.
_TRACE_CHECKPOINTS: dict[tuple, dict] = {}
_TRACE_CHECKPOINT_LIMIT = 32
_TRACE_CACHE_METRICS = {"hits": 0, "misses": 0, "evictions": 0}

# Reuse read-only graph discovery between pages of one immutable generation.
# Stateless cursors still function after process restart; this is only an
# optimization, never the source of truth or an acceptance receipt.
_PAGE_GRAPH_CACHE: dict[str, tuple[float, dict, dict]] = {}
_PAGE_GRAPH_CACHE_LIMIT = 8
_PAGE_GRAPH_CACHE_TTL_SECONDS = 300


def _trace_checkpoint_get(key: tuple) -> dict | None:
    """Return a defensive copy; keys include verified source and graph hashes."""
    import copy
    cached = _TRACE_CHECKPOINTS.get(key)
    if cached is None:
        _TRACE_CACHE_METRICS["misses"] += 1
        return None
    _TRACE_CACHE_METRICS["hits"] += 1
    return copy.deepcopy(cached)


def _trace_checkpoint_put(key: tuple, response: dict) -> None:
    """Bound memory; never persist a trace across fingerprint changes."""
    import copy
    if key not in _TRACE_CHECKPOINTS and len(_TRACE_CHECKPOINTS) >= _TRACE_CHECKPOINT_LIMIT:
        _TRACE_CHECKPOINTS.pop(next(iter(_TRACE_CHECKPOINTS)))
        _TRACE_CACHE_METRICS["evictions"] += 1
    _TRACE_CHECKPOINTS[key] = copy.deepcopy(response)



def _classify_query_intent(query: str) -> str:
    """Route by requested task, not incidental requests for source evidence."""
    if re.search(r"\b(impact|dependency|dependensi|dampak|dipakai|references)\b", query, re.I):
        return "impact"
    if re.search(r"\b(alur|proses|workflow|business process|process flow|end.to.end|posting flow)\b", query, re.I) and not re.search(r"\b(alur data|data.flow|lineage)\b", query, re.I):
        return "business_process"
    if re.search(r"\b(rule|aturan|validasi|validation|data.flow|alur data|lineage)\b", query, re.I):
        return "impact"
    if re.search(r"\b(alur|proses|workflow|business process|process flow|end.to.end|posting flow|how does)\b", query, re.I):
        return "business_process"
    if re.search(r"\b(posting|post)\b", query, re.I) and not re.search(r"\b(?:codeunit|page|table|report|xmlport|query)\s*[-#:]?\s*\d{1,8}\b", query, re.I):
        return "business_process"
    if re.search(r"\b(source|kode|code|procedure|fungsi|function|object|objek)\b", query, re.I):
        return "object_or_source"
    if re.fullmatch(r"\s*(?:codeunit|page|table|report|xmlport|query)\s*[-#:]?\s*\d{1,8}\s*", query, re.I):
        return "object_or_source"
    return "business_process"


def _verify_selected_citation(pointer: dict, data_dir: str) -> dict | None:
    """Verify an explicitly report-cited source span, not claim semantics.

    Caller must first have validated the full canonical report digest and
    source archive digest with verify_source_citations(). Bounded to existing
    report pointers; no graph inference or untrusted arbitrary file reads.
    """
    member = pointer["source_path"]
    if not _SOURCE.fullmatch(f'{member}:{pointer["line_start"]}-{pointer["line_end"]}'):
        return None
    source = Path(data_dir) / "input/datascrip/datascrip.zip"
    with ZipFile(source) as archive:
        info = archive.getinfo(member)
        if info.file_size > 15 * 1024 * 1024:
            return None
        with archive.open(info) as stream:
            lines = stream.read().decode("utf-8-sig", errors="replace").splitlines()
    first, last = pointer["line_start"], pointer["line_end"]
    if first < 1 or last < first or last > len(lines) or last - first > 20:
        return None
    excerpt = "\n".join(lines[first-1:last])
    if not excerpt.strip():
        return None
    tokens = sorted(set(re.findall(
        r"(?i)\b(?:INSERT|MODIFY|DELETE|RENAME|VALIDATE|COMMIT|ERROR|TESTFIELD)\b",
        excerpt)), key=str.casefold)
    return {"path":member,"start":first,"end":last,
            "source_excerpt":excerpt[:2000],
            "source_excerpt_truncated":len(excerpt)>2000,
            "operation_tokens":tokens, "status":"line_span_exists",
            "source_statement_verified":False}



def _continuation_identity(query, company, results_dir, data_dir, inspect_source, evidence):
    """Bind a stateless cursor to canonical report and graph/source generations."""
    receipts = []
    for name in ("depgraph_manifest.json",):
        manifest = Path(data_dir) / "depgraph" / company / name
        receipts.append(hashlib.sha256(manifest.read_bytes()).hexdigest()
                        if manifest.is_file() else None)
    snapshot = {
        "query": query, "company": company,
        "ranking_policy": "sales_posting_family_v2",
        "results_dir": str(Path(results_dir).resolve()),
        "data_dir": str(Path(data_dir).resolve()),
        "inspect_source": inspect_source,
        "reports": [(entry["artifact_id"], entry["artifact_sha256"])
                    for entry in evidence],
        "graph_manifest_digests": receipts,
    }
    return hashlib.sha256(json.dumps(snapshot, sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def _decode_continuation(token, fingerprint, count):
    """Reject stale, malformed or out-of-range cursors before source reads."""
    if token is None:
        return [0] * count
    if not isinstance(token, str) or len(token) > 4096 or not token:
        raise ValueError("continuation_cursor_invalid")
    try:
        encoded = token + "=" * (-len(token) % 4)
        state = json.loads(base64.urlsafe_b64decode(encoded))
    except (ValueError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("continuation_cursor_invalid") from exc
    if not isinstance(state, dict) or state.get("v") != 1 or state.get("identity") != fingerprint:
        raise ValueError("continuation_cursor_stale")
    positions = state.get("positions")
    if not isinstance(positions, list) or len(positions) != count or any(
            type(value) is not int or value < 0 or value > 10000000 for value in positions):
        raise ValueError("continuation_cursor_invalid")
    return positions


def _encode_continuation(fingerprint, positions):
    payload = {"v": 1, "identity": fingerprint, "positions": positions}
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


def orchestrate_business_process(
    query: str,
    results_dir: str = "reports/datascrip/business_process",
    company: str | None = None,
    data_dir: str = "data",
    inspect_source: bool = True,
    max_steps: int = 8,
    max_source_reads: int = 2,
    continuation_cursor: str | None = None,
) -> dict:
    """Compose verified canonical reports and optional bounded source reads."""
    if type(max_steps) is not int or not 1 <= max_steps <= 20:
        return {"status": "invalid_limit", "parameter": "max_steps", "received": max_steps,
                "minimum": 1, "maximum": 20, "next_actions": ["set_max_steps_between_1_and_20"]}
    if type(max_source_reads) is not int or not 0 <= max_source_reads <= 8:
        return {"status": "invalid_limit", "parameter": "max_source_reads",
                "received": max_source_reads, "minimum": 0, "maximum": 8,
                "next_actions": ["set_max_source_reads_between_0_and_8"]}
    if company is None:
        company = "datascrip"
    if not isinstance(company, str) or not company.strip():
        return {"status": "company_required"}
    if company.casefold() != "datascrip":
        return {"status": "unresolved", "reason": "canonical_company_mismatch",
                "steps": [], "trace_executed": False, "runtime_verified": False}
    intent = _classify_query_intent(query)
    sales_posting_query = bool(re.search(r"(?i)\b(?:posting|post)\b", query) and
        re.search(r"(?i)\b(?:sales order|order|pesanan)\b", query) and
        not re.search(r"(?i)\b(?:purchase order|purchasing|pembelian)\b", query))
    orchestration_started = time.perf_counter()
    source_timings_ms = {}
    discovery_started = time.perf_counter()
    discovery = retrieve_business_evidence(query, results_dir, limit=8)
    # Correlate source/analysis-compatible native evidence without triggering
    # candidate tracing, or failing when optional catalog is not installed.
    from .bpr_native_evidence import correlate as correlate_native
    native_evidence = correlate_native(query, discovery.get("evidence", []))
    source_timings_ms["canonical_retrieval"] = round(
        (time.perf_counter() - discovery_started) * 1000, 3)
    if discovery["status"] not in ("success", "unresolved"):
        return discovery
    # A missing canonical process report must not suppress valid NAV source for
    # an unknown business question. Do this before stale-graph correlation; no
    # tracing, production write or unverified graph is needed for source facts.
    if inspect_source and not discovery.get("evidence") and max_source_reads > 0:
        from .source_process_fallback import recover_question_from_source
        fallback = recover_question_from_source(
            query, data_dir=data_dir, results_dir=results_dir,
            max_source_reads=max_source_reads,
        )
        if fallback is not None:
            fallback["canonical_catalog_status"] = discovery["status"]
            return fallback
    # The canonical router intentionally returns both Sales Order and Warehouse
    # for an explicit *relationship* question. That is a requested multi-path
    # analysis, not an ambiguous process name to suppress graph correlation.
    # Keep unrelated multi-process queries fail-closed.
    explicit_related_paths = bool(
        set(discovery.get("related_paths", [])) == {"sales_order", "warehouse"}
        and re.search(
            r"(?i)\b(?:hubungan|relasi|kaitan|terkait|integrasi|relationship|relation|between|linked)\b",
            query))
    evidence_entries = discovery.get("evidence", [])
    identity = _continuation_identity(query, company, results_dir, data_dir,
                                      inspect_source, evidence_entries)
    try:
        cursor_positions = _decode_continuation(continuation_cursor, identity,
                                                 len(evidence_entries))
    except ValueError as exc:
        return {"status": "invalid_continuation", "reason": str(exc),
                "answer_ready": False, "trace_executed": False}
    next_positions = list(cursor_positions)
    remaining_sections = False
    steps = []
    unresolved = []
    source_reads = 0
    source_discovery = None
    graph_analysis = None
    import copy
    page_cache_entry = _PAGE_GRAPH_CACHE.get(identity) if continuation_cursor else None
    cache_reused = bool(page_cache_entry and
                        time.monotonic() - page_cache_entry[0] < _PAGE_GRAPH_CACHE_TTL_SECONDS)
    if cache_reused:
        source_discovery = copy.deepcopy(page_cache_entry[1])
        graph_analysis = copy.deepcopy(page_cache_entry[2])
        source_timings_ms["indexed_graph_checkpoint_reused"] = True
    if inspect_source and not cache_reused:
        from .agent_contract import ToolContractError, call_tool

        def _retrieve_independent_tool(tool_name, arguments):
            started = time.perf_counter()
            try:
                result = call_tool(tool_name, arguments)
            except (ToolContractError, ValueError, OSError) as exc:
                result = {"status": "unavailable", "reason": type(exc).__name__}
            return result, round((time.perf_counter() - started) * 1000, 3)

        tool_requests = (
            ("discover_business_process",
             {"company": company, "query": query, "data_dir": data_dir}),
            ("analyze_business_process",
             {"company": company, "query": query, "data_dir": data_dir,
              "max_depth": 2, "max_nodes": 40, "limit": 3}),
        ) if intent != "object_or_source" else ()
        if len(tool_requests) == 2:
            # Both tools are read-only and have independent inputs. Do not share
            # a database connection across workers; call_tool owns each call.
            with ThreadPoolExecutor(max_workers=2) as pool:
                futures = [pool.submit(_retrieve_independent_tool, name, args)
                           for name, args in tool_requests]
                tool_results = [future.result() for future in futures]
        else:
            tool_results = [_retrieve_independent_tool(name, args)
                            for name, args in tool_requests]
        for (tool_name, _), (result, elapsed_ms) in zip(tool_requests, tool_results):
            source_timings_ms[tool_name] = elapsed_ms
            if tool_name == "discover_business_process":
                source_discovery = result
            else:
                graph_analysis = result
        if (continuation_cursor is None and source_discovery and graph_analysis
                and isinstance(source_discovery, dict) and isinstance(graph_analysis, dict)
                and source_discovery.get("status") not in ("unavailable", "error")
                and graph_analysis.get("status") not in ("unavailable", "error")):
            if len(_PAGE_GRAPH_CACHE) >= _PAGE_GRAPH_CACHE_LIMIT:
                _PAGE_GRAPH_CACHE.pop(next(iter(_PAGE_GRAPH_CACHE)))
            _PAGE_GRAPH_CACHE[identity] = (time.monotonic(),
                                           copy.deepcopy(source_discovery),
                                           copy.deepcopy(graph_analysis))
    direct_source = None
    explicit_impact = intent == "impact" and bool(re.search(r"(?i)\b(codeunit|page|table|report|xmlport|query)\s*[-#:]?\s*\d{1,8}\b", query))
    if intent in ("object_or_source", "impact") and inspect_source and max_source_reads > 0:
        explicit_object = re.search(
            r"(?i)\b(codeunit|page|table|report|xmlport|query)\s*[-#:]?\s*(\d{1,8})\b",
            query)
        if explicit_object:
            target = f"{explicit_object.group(1).capitalize()} {int(explicit_object.group(2))}"
            source_reads += 1
            try:
                direct_source = call_tool("get_object_source", {
                    "company": company, "target": target, "data_dir": data_dir,
                    "start_line": 1, "max_chars": 4000})
            except (ToolContractError, ValueError, OSError) as exc:
                direct_source = {"status": "unavailable", "reason": type(exc).__name__}
            direct_source = {
                "target": target, "reader": direct_source,
                "verification_scope": "source_reader_unverified",
                "runtime_verified": False,
            }
    inspected = {direct_source["target"]} if direct_source else set()
    citation_checks = {}
    consumed_citations = []
    process_budget = max(1, max_steps // max(1, len(discovery.get("evidence", []))))
    for entry_index, entry in enumerate(evidence_entries):
        artifact_id = entry["artifact_id"]
        indexed = indexed_sections(artifact_id, results_dir)
        if indexed["status"] != "success" or indexed["artifact_sha256"] != entry["artifact_sha256"]:
            unresolved.append({"artifact_id": artifact_id, "reason": "artifact_digest_changed"})
            continue
        if inspect_source and company.casefold() == "datascrip":
            from .evidence_provenance import verify_source_citations
            verification = verify_source_citations(artifact_id, results_dir, max_citations=40, data_dir=data_dir)
            citation_checks[artifact_id] = verification.get("status", "unavailable")
            if verification.get("status") == "artifact_stale":
                unresolved.append({"artifact_id": artifact_id, "reason": "artifact_stale"})
                continue
            verified_spans = {(c["path"].casefold(), c["start"], c["end"]): c
                              for c in verification.get("citations", [])
                              if c["status"] == "line_span_exists"}
        else:
            verified_spans = {}
        # Exact canonical source digest already checked above; selected report
        # pointers may lie beyond the first 40 global citations. Verify those
        # selected spans separately, with an eight-read bound per artifact.
        selected_source_budget = 8
        source_archive_verified = (inspect_source and
            citation_checks.get(artifact_id) in ("success", "partial")
            and bool(verification.get("checked")))
        # Index headings preserve order; avoid treating report prose as proven CFG.
        process_steps = 0
        # For specific queries put digest-verified matching report sections first.
        # Generic posting queries retain report order (no expensive re-indexing).
        from .reconstruction_search import ranked_sections_for_query
        ordered_sections = ranked_sections_for_query(query, indexed["sections"])
        if cursor_positions[entry_index] > len(ordered_sections):
            return {"status": "invalid_continuation",
                    "reason": "continuation_cursor_out_of_range",
                    "answer_ready": False, "trace_executed": False}
        for section_index, section in enumerate(ordered_sections):
            if section_index < cursor_positions[entry_index]:
                continue
            if len(steps) >= max_steps or process_steps >= process_budget:
                break
            next_positions[entry_index] = section_index + 1
            body = section["body"]
            references = []
            for match in _SOURCE.finditer(body):
                obj_type = match.group(1).split("/")[0].capitalize()
                obj_id = int(match.group(2))
                start = int(match.group(3))
                end = int(match.group(4) or start)
                if end < start:
                    continue
                pointer = {"object": f"{obj_type} {obj_id}",
                           "source_path": match.group(1), "line_start": start,
                           "line_end": end, "source_line_verified": False}
                if pointer not in references:
                    references.append(pointer)
                if len(references) >= 8:
                    break
            if not references and not any(t.casefold() in body.casefold() for t in
                                       ("posting", "warehouse", "journal", "ledger", "approval", "commit")):
                continue
            observations = []
            for line in body.splitlines():
                if _BRANCH.search(line) or _COMMIT.search(line) or _LEDGER.search(line) or _MUTATION.search(line):
                    observations.append(line.strip()[:300])
                    if len(observations) == 6:
                        break
            step = {"process": entry["process"], "phase": section["heading"],
                    "section_kind": section.get("section_kind", "unclassified"),
                    "counts_as_process_phase": section.get("counts_as_process_phase", True),
                    "section_classification_reason": section.get("section_classification_reason", "legacy_section"),
                    "static_observations": observations,
                    "artifact_id": artifact_id, "artifact_sha256": entry["artifact_sha256"],
                    "report_line_start": section["line_start"],
                    "report_line_end": section["line_end"],
                    "object_references": section["object_references"][:12],
                    "procedure_references": section["procedure_references"][:12],
                    "source_pointers": references,
                    "conditional_branch_mentioned": bool(_BRANCH.search(body)),
                    "transaction_boundary_mentioned": bool(_COMMIT.search(body)),
                    "ledger_effect_mentioned": bool(_LEDGER.search(body)),
                    "data_mutation_mentioned": bool(_MUTATION.search(body)),
                    "ledger_effect_verified": False,
                    "source_inspection": [],
                    "evidence_class": "canonical_static_report",
                    "unresolved": ["call-path reachability", "runtime execution"]}
            if inspect_source:
                from .agent_contract import ToolContractError, call_tool
                for pointer in references:
                    citation = verified_spans.get((pointer["source_path"].casefold(),
                                                   pointer["line_start"], pointer["line_end"]))
                    if citation is None and source_archive_verified and selected_source_budget:
                        selected_source_budget -= 1
                        try:
                            citation = _verify_selected_citation(pointer, data_dir)
                            if citation is not None:
                                pointer["verified_via_selected_span"] = True
                        except (OSError, KeyError, ValueError, UnicodeError):
                            citation = None
                    if citation is not None:
                        pointer["source_line_verified"] = True
                        consumed_citations.append({"artifact_id": artifact_id, "path": citation["path"],
                                                   "start": citation["start"], "end": citation["end"]})
                        step["source_inspection"].append({
                            "target": pointer["object"], "source_line_verified": True,
                            "source_excerpt": citation["source_excerpt"],
                            "source_statement_verified": False,
                            "operation_tokens": citation["operation_tokens"],
                            "source_path": citation["path"], "start": citation["start"],
                            "end": citation["end"],
                            "source_excerpt_truncated": citation["source_excerpt_truncated"]})
                        continue
                    target = pointer["object"]
                    if target in inspected or source_reads >= max_source_reads:
                        continue
                    inspected.add(target)
                    source_reads += 1
                    try:
                        source = call_tool("get_object_source", {
                            "company": company, "target": target, "data_dir": data_dir,
                            "start_line": 1, "max_chars": 4000})
                        step["source_inspection"].append({
                            "target": target, "report_source_pointer_lines": [pointer["line_start"], pointer["line_end"]],
                            "source_reader_object_relative_start": 1,
                            "result": source, "source_line_verified": False})
                    except (ToolContractError, ValueError, OSError) as exc:
                        step["source_inspection"].append({
                            "target": target, "status": "source_unavailable",
                            "reason": type(exc).__name__, "source_line_verified": False})
            steps.append(step)
            process_steps += 1
        # Only remaining eligible report sections count as a continuation.
        for pending in ordered_sections[next_positions[entry_index]:]:
            body = pending["body"]
            if _SOURCE.search(body) or any(t.casefold() in body.casefold() for t in
                    ("posting", "warehouse", "journal", "ledger", "approval", "commit")):
                remaining_sections = True
                break
        if len(steps) >= max_steps:
            # The entries not reached on this page retain their cursor.
            if entry_index + 1 < len(evidence_entries):
                remaining_sections = True
            break
    next_cursor = (_encode_continuation(identity, next_positions)
                   if remaining_sections else None)
    # Contract success is transport success, not evidence availability.
    graph_payload = (graph_analysis or {}).get("result", graph_analysis) or {}
    graph_processes = graph_payload.get("processes", [])
    # Fall back to explicit report references, never invent an entrypoint.
    graph_fallback = None
    canonical_graph_objects = {
        str(obj).casefold() for step in steps
        for obj in ([p.get("object") for p in step["source_pointers"]]
                    + list(step["object_references"])) if obj
    }
    initial_graph_correlated = any(
        str(node.get("node", "")).split(".", 1)[0].casefold() in canonical_graph_objects
        for process in graph_processes for node in process.get("steps", [])
    )
    # Only apply the Sales Posting seed to a nonambiguous canonical Sales Order,
    # not a requested Sales/Warehouse relationship.
    sales_primary = (sales_posting_query and not discovery.get("ambiguous")
                     and any(e.get("process") == "sales_order"
                             for e in discovery.get("evidence", [])))
    # Object-only matches (e.g. purchase Codeunit90 in a Sales BPR) are
    # not evidence that the chosen root belongs to the requested posting flow.
    if sales_primary:
        graph_processes = [p for p in graph_processes if
            re.fullmatch(r"(?i)(?:Page\s*42|Codeunit\s*(?:80|82|50081))",
                         str(p.get("root", "")).split(".", 1)[0])]
        # A coincidental static root is insufficient for the full Sales chain.
        # Re-seed exact indexed procedure identities, including the custom wrapper.
        initial_graph_correlated = False
    retained_sales_graph_hints = list(graph_processes) if sales_primary else []
    # Generic query roots (e.g. Codeunit 100) are not Sales Order evidence.
    # Re-seed bounded indexed lookup from verified canonical source pointers.
    if (inspect_source and intent != "object_or_source" and not initial_graph_correlated
            and steps and (not discovery.get("ambiguous") or explicit_related_paths)):
        from .business_process_analysis import analyze_indexed_roots, resolve_indexed_procedure_roots
        import sqlite3
        roots = list(dict.fromkeys(p["object"] for step in steps
                                   for p in step["source_pointers"]
                                   if p["source_line_verified"]))[:3]
        if roots or sales_primary:
            try:
                if sales_primary:
                    roots = []
                    for obj, proc in (("Codeunit 50081", "Code"),
                                      ("Codeunit 80", "PostItemJnlLine"),
                                      ("Codeunit 82", "Code")):
                        roots.extend(resolve_indexed_procedure_roots(
                            company, data_dir, [obj], [proc], limit=1))
                procedure_roots = []
                for step in steps:
                    objects = list(dict.fromkeys(p["object"] for p in step["source_pointers"]
                                                 if p["source_line_verified"]))
                    procedure_roots.extend(resolve_indexed_procedure_roots(
                        company, data_dir, objects, step["procedure_references"]))
                    # The canonical report's verified phase heading can name
                    # an exact procedure even when its separate procedure
                    # reference list is empty. Never use an object-only root
                    # as reachability proof; resolve it against SQLite first.
                    phase = re.fullmatch(
                        r"\s*#{1,6}\s*(codeunit|page|table|report|xmlport|query)"
                        r"\s*(\d{1,8})\s*/\s*([A-Za-z][A-Za-z0-9_']*)\s*",
                        str(step.get("phase","")), flags=re.IGNORECASE)
                    if phase:
                        phase_object = f"{phase.group(1).capitalize()} {int(phase.group(2))}"
                        def canonical_object(value):
                            match = re.fullmatch(
                                r"\s*(codeunit|page|table|report|xmlport|query)"
                                r"\s*(\d{1,8})\s*", str(value), re.I)
                            return ((match.group(1).casefold(),int(match.group(2)))
                                    if match else None)
                        if canonical_object(phase_object) in {
                                canonical_object(obj) for obj in objects}:
                            procedure_roots.extend(resolve_indexed_procedure_roots(
                                company, data_dir, [phase_object], [phase.group(3)]))
                roots = list(dict.fromkeys(roots if sales_primary else procedure_roots + roots))[:3]
                graph_fallback = analyze_indexed_roots(
                    company, [{"identity": root, "source_evidence": []} for root in roots],
                    data_dir, max_depth=2, max_nodes=40)
                graph_processes = graph_fallback.get("processes", [])
                # A seeded object alone is not evidence of indexed reachability.
                graph_processes = [p for p in graph_processes
                                   if p.get("visited_count", 0) > 1 or p.get("table_usage")]
                if not graph_processes and retained_sales_graph_hints:
                    # Preserve matching graph results only as unverified hints.
                    graph_processes = retained_sales_graph_hints
            except (OSError, sqlite3.Error, ValueError) as exc:
                graph_fallback = {"status": "unavailable", "reason": type(exc).__name__}
    # Existing graphs without a manifest remain useful hints, not source-bound proof.
    from pathlib import Path
    import json
    from .reconstruction_registry import _archive_digest, _archive_identity
    graph_identity = {"status": "not_requested", "graph_source_verified": False}
    if inspect_source and intent != "object_or_source":
        graph_path = Path(data_dir) / "depgraph" / company / "depgraph.db"
        manifest_path = graph_path.with_name("depgraph_manifest.json")
        expected = {e["source_zip_sha256"] for e in discovery.get("evidence", [])}
        graph_identity["status"] = "unbound" if graph_path.is_file() else "missing"
        if manifest_path.is_file():
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                archive = Path(data_dir) / "input" / company / "datascrip.zip"
                if explicit_impact and not expected:
                    expected = {_archive_digest(archive, _archive_identity(archive))}
                verified = (len(expected) == 1 and manifest.get("schema_version") == 1
                            and manifest.get("source_zip_sha256") in expected
                            and _archive_digest(archive, _archive_identity(archive)) in expected
                            and manifest.get("graph_sha256") ==
                            _archive_digest(graph_path, _archive_identity(graph_path)))
                graph_identity = {"status": "verified" if verified else "stale",
                                  "graph_source_verified": verified}
            except (OSError, ValueError, TypeError, AttributeError):
                graph_identity["status"] = "invalid"
        if graph_identity["status"] in ("stale", "invalid"):
            graph_processes = []
        if not graph_identity["graph_source_verified"]:
            unresolved.append({"reason": "graph_provenance_" + graph_identity["status"]})
    explicit_impact_correlations = []
    # Explicit impact requires indexed relationships, not a root label.
    if explicit_impact and direct_source and graph_identity["graph_source_verified"]:
        from .business_process_analysis import analyze_indexed_roots
        import sqlite3
        target = direct_source["target"]
        try:
            with sqlite3.connect(f"file:{graph_path.resolve().as_posix()}?mode=ro", uri=True) as db:
                roots = [row[0] for row in db.execute(
                    "SELECT node FROM procedures WHERE object_node = ? COLLATE NOCASE ORDER BY node LIMIT 9", (target,))]
                callers = [dict(source=row[0], destination=row[1]) for row in db.execute(
                    "SELECT DISTINCT src,dst FROM edges WHERE kind='CALL' AND (dst = ? COLLATE NOCASE OR substr(dst,1,length(?)+1) = (? || '.') COLLATE NOCASE) ORDER BY src,dst LIMIT 41", (target,target,target))]
            impact_graph = analyze_indexed_roots(company, [{"identity": root, "source_evidence": []} for root in roots[:8]], data_dir, max_depth=2, max_nodes=40)
            impact_graph["upstream_callers"] = callers[:40]
            impact_graph["upstream_truncated"] = len(callers) > 40
            impact_graph["procedure_root_limit"] = 8
            impact_graph["procedure_roots_truncated"] = len(roots) > 8
            impact_graph["runtime_executed"] = False
            graph_processes = impact_graph["processes"]
            graph_analysis = impact_graph
            if callers or any(p.get("visited_count", 0) > 1 or p.get("table_usage") for p in graph_processes):
                explicit_impact_correlations.append({"target": target, "evidence_class": "bounded_static_object_impact", "upstream_callers": callers[:40]})
        except (sqlite3.Error, OSError, ValueError) as exc:
            unresolved.append({"reason": "explicit_impact_graph_unavailable", "detail": type(exc).__name__})
    # Report why retrieved graph evidence cannot satisfy a canonical step.
    # Diagnostics are hints only; they never count as graph consumption.
    # Compare complete identity sets; truncation is only for presentation.
    # Comparing already-truncated lists can falsely report missing graph nodes.
    canonical_object_set = {
        str(obj) for step in steps
        for obj in ([p.get("object") for p in step["source_pointers"]]
                    + list(step["object_references"]))
        if obj
    }
    indexed_node_object_set = {
        str(n.get("node", "")).split(".", 1)[0]
        for process in graph_processes for n in process.get("steps", [])
        if n.get("node")
    }
    indexed_root_object_set = {
        str(process.get("root", "")).split(".", 1)[0]
        for process in graph_processes if process.get("root")
    }
    # NAV object identity is type + numeric ID; optional whitespace is not semantic.
    # This normalization is only a correlation hint, never reachability proof.
    def _correlation_identity(value: str) -> str:
        match = re.fullmatch(
            r"\s*(codeunit|page|table|report|xmlport|query)\s*[-#:]?\s*(\d{1,8})\s*",
            value, flags=re.IGNORECASE)
        if match:
            return f"{match.group(1).casefold()}:{int(match.group(2))}"
        return value.strip().casefold()

    root_identities = {_correlation_identity(root) for root in indexed_root_object_set}
    matched_root_objects = sorted(obj for obj in canonical_object_set
                                  if _correlation_identity(obj) in root_identities)
    indexed_identity_set = {_correlation_identity(obj) for obj in indexed_node_object_set}
    matching_canonical = {obj for obj in canonical_object_set
                          if _correlation_identity(obj) in indexed_identity_set}
    unmatched_canonical = canonical_object_set - matching_canonical
    graph_correlation_diagnostics = {
        "indexed_process_count": len(graph_processes),
        "indexed_roots": [p.get("root") for p in graph_processes][:12],
        "canonical_objects": sorted(canonical_object_set)[:30],
        "indexed_node_objects": sorted(indexed_node_object_set)[:30],
        "canonical_object_total": len(canonical_object_set),
        "indexed_node_object_total": len(indexed_node_object_set),
        "indexed_root_objects": sorted(indexed_root_object_set)[:30],
        "matching_root_objects": matched_root_objects[:30],
        "matching_root_object_count": len(matched_root_objects),
        "root_identity_is_reachability_proof": False,
        "provenance_status": graph_identity["status"],
        "correlation_method": "nav_type_numeric_id_or_casefolded_object_identity",
        "hint_only": True,
        "unmatched_canonical_objects": sorted(unmatched_canonical)[:30],
        "matching_object_count": len(matching_canonical),
        "canonical_graph_relevant": bool(matching_canonical),
        "explicit_object_graph_relevant": bool(explicit_impact_correlations),
        "unrelated_indexed_roots": sorted(root for root in indexed_root_object_set
                                         if _correlation_identity(root) not in
                                         {_correlation_identity(x) for x in canonical_object_set})[:12],
        "unrelated_root_is_process_evidence": False,
    }
    graph_consumed = list(explicit_impact_correlations)
    for step in steps:
        objects = {_correlation_identity(p["object"]) for p in step["source_pointers"]}
        objects.update(_correlation_identity(str(x)) for x in step["object_references"])
        matches = []
        for process in graph_processes:
            nodes = [n for n in process.get("steps", [])
                     if _correlation_identity(n["node"].split(".", 1)[0]) in objects]
            if nodes:
                matches.append({"root": process["root"], "matched_nodes": nodes,
                                "truncated": process.get("truncated", False),
                                "evidence_class": "indexed_static_reachability"})
                graph_consumed.append({"artifact_id": step["artifact_id"],
                                       "report_line_start": step["report_line_start"],
                                       "root": process["root"],
                                       "nodes": [n["node"] for n in nodes]})
        step["graph_evidence"] = matches
        # Coverage is per phase, not a global count of consulted sources.
        procedures = {p.casefold() for p in step["procedure_references"]}
        procedure_matches = sorted({n["node"] for m in matches for n in m["matched_nodes"]
                                    if "." in n["node"] and
                                    n["node"].rsplit(".", 1)[1].casefold() in procedures})
        verified_count = sum(p["source_line_verified"] for p in step["source_pointers"])
        gaps = []
        if not verified_count:
            gaps.append("source_span_missing")
        elif verified_count < len(step["source_pointers"]):
            gaps.append("source_span_partial")
        if not matches:
            gaps.append("graph_object_correlation_missing")
        if procedures and not procedure_matches:
            gaps.append("procedure_correlation_missing")
        report_context_gaps = []
        if not step["counts_as_process_phase"]:
            report_context_gaps, gaps = gaps, []
        # Token presence is a retrieval signal, not semantic verification.
        claim_patterns = {
            "branch": re.compile(r"(?i)\b(IF|CASE|ELSE|WHEN)\b"),
            "validation": re.compile(r"(?i)\b(TESTFIELD|VALIDATE)\b"),
            "exception": re.compile(r"(?i)\b(ERROR|FIELDERROR)\b"),
            "transaction": _COMMIT,
            "mutation": _MUTATION,
            "ledger": _LEDGER,
        }
        from .evidence_provenance import _cal_executable_code
        claims = []
        for observation in (step["static_observations"] if step["counts_as_process_phase"] else []):
            for kind, pattern in claim_patterns.items():
                if not pattern.search(observation):
                    continue
                supporting = [{"object": p["target"], "path": p["source_path"],
                               "start": p["start"], "end": p["end"]}
                              for p in step["source_inspection"]
                              if p.get("source_line_verified") and
                              not p.get("source_excerpt_truncated", True) and
                              pattern.search(_cal_executable_code(p.get("source_excerpt", "")))]
                claims.append({"kind": kind, "report_observation": observation,
                               "source_token_matches": sorted({p["object"] for p in supporting}),
                               "source_token_spans": supporting,
                               "verification_scope": "excerpt_token_only",
                               "status": "token_correlated" if supporting else "unresolved",
                               "semantic_verified": False})
        step["claims"] = claims
        step["evidence_coverage"] = {
            "source_spans_verified": verified_count,
            "source_spans_requested": len(step["source_pointers"]),
            "procedure_matches": procedure_matches,
            "gaps": gaps,
            "report_context_diagnostics": report_context_gaps,
            "counts_as_process_phase": step["counts_as_process_phase"],
            "claim_semantics_verified": False,
            "runtime_verified": False,
        }

    trace_plan = {"status": "not_needed", "targets": [], "attempts": [],
                  "reused_verified_graph_evidence": sum(
                      bool(step["graph_evidence"]) and
                      "procedure_correlation_missing" not in step["evidence_coverage"]["gaps"]
                      for step in steps) if graph_identity["graph_source_verified"] else 0}
    if not inspect_source:
        trace_plan["status"] = "report_only"
    elif intent == "object_or_source":
        trace_plan["status"] = "source_only_no_recursive_trace"
    elif continuation_cursor is not None:
        # Continuing a bounded report reader must not start another recursive
        # trace. Previously verified static graph evidence remains authoritative.
        trace_plan["status"] = "continuation_static_only"
    elif discovery.get("ambiguous"):
        trace_plan["status"] = "ambiguous"
    elif not graph_identity["graph_source_verified"]:
        trace_plan["status"] = "graph_identity_unverified"
    else:
        from .business_process_analysis import resolve_indexed_procedure_roots
        import sqlite3
        for step in steps:
            if "procedure_correlation_missing" not in step["evidence_coverage"]["gaps"]:
                continue
            objects = list(dict.fromkeys(p["object"] for p in step["source_pointers"]
                                         if p["source_line_verified"]))
            try:
                targets = resolve_indexed_procedure_roots(company, data_dir, objects,
                                                          step["procedure_references"], limit=1)
            except (sqlite3.Error, OSError, ValueError):
                continue
            if not targets:
                trace_plan.setdefault("unresolved_eligible_gaps", []).append({
                    "artifact_id": step["artifact_id"],
                    "report_line_start": step["report_line_start"],
                    "reason": "no_indexed_procedure_target",
                    "procedure_references": step["procedure_references"][:12],
                })
            if targets:
                trace_plan["targets"] = targets
                trace_plan["status"] = "attempted"
                try:
                    checkpoint_key = (
                        company.casefold(), str(Path(data_dir).resolve()),
                        manifest["source_zip_sha256"], manifest["graph_sha256"],
                        targets[0], 2, 40,
                    )
                    cached = _trace_checkpoint_get(checkpoint_key)
                    if cached is not None:
                        response = cached
                        trace_plan["checkpoint_hits"] = trace_plan.get("checkpoint_hits", 0) + 1
                    else:
                        response = call_tool("trace_process_recursive", {
                            "company": company, "target": targets[0], "data_dir": data_dir,
                            "max_depth": 2, "max_nodes": 40, "timeout_seconds": 10,
                            "max_chars": 4000})
                    payload = response.get("result") or {}
                    valid = (response.get("status") == "success" and isinstance(payload, dict)
                             and payload.get("target") == targets[0]
                             and type(payload.get("visited_count")) is int
                             and 0 < payload["visited_count"] <= 40
                             and payload.get("status") != "partial_timeout")
                    raw_edges = payload.get("call_edges", []) if valid else []
                    edges = []
                    reachable = {targets[0]: 0}
                    if isinstance(raw_edges, list):
                        pending = [e for e in raw_edges[:24] if isinstance(e, dict)
                                   and isinstance(e.get("src"), str)
                                   and isinstance(e.get("dst"), str)
                                   and type(e.get("src_depth")) is int
                                   and type(e.get("dst_depth")) is int
                                   and 0 <= e["src_depth"] <= 2
                                   and 0 <= e["dst_depth"] <= 2]
                        for depth in range(2):
                            for edge in pending:
                                if reachable.get(edge["src"]) == depth:
                                    reachable.setdefault(edge["dst"], depth + 1)
                        edges = [edge for edge in pending
                                 if reachable.get(edge["src"]) == edge["src_depth"]
                                 and reachable.get(edge["dst"]) == edge["dst_depth"]]
                        edges = list({(e["src"], e["dst"]): e for e in edges}.values())
                    if cached is None and valid and edges:
                        _trace_checkpoint_put(checkpoint_key, response)
                    trace_plan["status"] = "consumed" if edges else "unresolved"
                    step["trace_evidence"] = {"target": targets[0],
                                              "call_edges": edges[:24],
                                              "status": "consumed" if edges else "unresolved",
                                              "evidence_class": "bounded_static_call_graph",
                                              "procedure_gap_resolved": False,
                                              "semantic_verified": False,
                                              "runtime_verified": False}
                    if edges:
                        step["evidence_coverage"]["trace_call_edges_correlated"] = len(edges)
                        step["evidence_coverage"]["trace_evidence_class"] = "inferred_call_edges"
                        # A call edge does not prove procedure semantics or close
                        # a source-correlation gap without independent evidence.
                        step["evidence_coverage"]["claim_semantics_verified"] = False
                    trace_plan["attempts"].append({"target": targets[0], "result": response,
                                                   "payload_validated": valid,
                                                   "artifact_id": step["artifact_id"],
                                                   "report_line_start": step["report_line_start"]})
                except (ToolContractError, OSError, ValueError, TimeoutError) as exc:
                    trace_plan["attempts"].append({"target": targets[0], "status": "failed",
                                                   "reason": type(exc).__name__})
                break
    if trace_plan["status"] == "not_needed" and trace_plan.get("unresolved_eligible_gaps"):
        trace_plan["status"] = "unresolved_no_indexed_procedure_target"
    trace_plan["policy"] = {
        "requires_inspect_source": True,
        "requires_unambiguous_canonical_process": True,
        "requires_verified_graph_identity": True,
        "requires_actionable_procedure_gap": True,
        "max_targets": 1, "max_depth": 2, "max_nodes": 40,
        "timeout_seconds": 10,
        "eligible_phase_count": sum(
            "procedure_correlation_missing" in step["evidence_coverage"]["gaps"]
            and any(p["source_line_verified"] for p in step["source_pointers"])
            for step in steps),
        "attempt_count": len(trace_plan["attempts"]),
        "checkpoint_reuse": "verified_fingerprint_scoped_process_cache",
        "checkpoint_hits": trace_plan.get("checkpoint_hits", 0),
        "checkpoint_persistence": "process_local_only",
        "verified_graph_evidence_reused": trace_plan["reused_verified_graph_evidence"],
        "verified_graph_evidence_reuse_is_trace_checkpoint": False,
        "reason": trace_plan["status"],
        "runtime_verified": False,
    }
    if inspect_source and intent != "object_or_source" and not graph_consumed:
        unresolved.append({"reason": "no_correlated_dependency_graph_evidence"})
    if inspect_source and not consumed_citations and not direct_source:
        unresolved.append({"reason": "no_verified_source_spans"})
    if not inspect_source:
        unresolved.append({"reason": "report_only_requested"})
    if remaining_sections:
        unresolved.append({"reason": "step_budget_reached"})
    if inspect_source and source_reads >= max_source_reads:
        unresolved.append({"reason": "source_read_budget_reached"})
    if not steps and intent == "business_process":
        unresolved.append({"reason": "no_verified_canonical_steps"})
    # Exhausted reader budgets require bounded continuation, not automatic
    # recursive tracing. A graph procedure gap is a separate eligibility test.
    budget_reasons = {"step_budget_reached", "source_read_budget_reached"}
    budget_exhausted = sorted({item["reason"] for item in unresolved
                               if isinstance(item, dict)
                               and item.get("reason") in budget_reasons})
    trace_plan["coverage_continuation"] = {
        "required": bool(budget_exhausted),
        "reasons": budget_exhausted,
        "action": ("increase_bounded_reader_budget_or_narrow_query"
                   if budget_exhausted else "none"),
        "recursive_trace_for_budget_only": False,
        "process_coverage_complete": False,
    }
    # Source-consumption accounting distinguishes retrieval from corroboration.
    # These states are evidence facts, not a claim that runtime paths were executed.
    # Declare the evidence obligations for the selected question, independent of
    # what the retrieval happened to return. This is a policy manifest, not proof.
    mandatory_evidence = {
        "business_process": ("canonical_catalog", "rbp", "dependency_graph", "source_objects"),
        "impact": (("dependency_graph", "source_objects") if explicit_impact else
                   ("canonical_catalog", "dependency_graph", "source_objects")),
        "object_or_source": ("source_objects",),
    }[intent]
    evidence_requirements = {
        "intent": intent,
        "mandatory": list(mandatory_evidence),
        "policy": "canonical_first_for_business_process",
        "evidence_is_static": True,
        "runtime_verified": False,
    }
    # A reader attempt is not evidence retrieval, and reader output is not
    # independently verified source-span consumption.
    direct_reader = direct_source["reader"] if direct_source else None
    direct_reader_status = (
        direct_reader.get("status") if isinstance(direct_reader, dict) else None)
    direct_payload = (
        direct_reader.get("result") if isinstance(direct_reader, dict)
        and isinstance(direct_reader.get("result"), dict) else direct_reader)
    direct_reader_retrieved = bool(
        isinstance(direct_reader, dict)
        and direct_reader_status in ("success", "ok")
        and isinstance(direct_payload, dict)
        and any(direct_payload.get(field) for field in
                ("source", "content", "lines", "text")))
    # A source excerpt is consumed only when the source reader supplies
    # independently checkable file, hash and absolute line-range provenance.
    def _numbered_excerpt_matches_span(payload: dict) -> bool:
        excerpt = payload.get("source")
        start, end = payload.get("line_start"), payload.get("line_end")
        if not isinstance(excerpt, str) or not excerpt.strip():
            return False
        if type(start) is not int or type(end) is not int or start < 1 or end < start:
            return False
        lines = excerpt.splitlines()
        if len(lines) != end - start + 1:
            return False
        return all(line.startswith(f"{number}: ") for number, line in
                   zip(range(start, end + 1), lines))

    direct_reader_verified = bool(
        direct_reader_retrieved
        and direct_reader.get("tool_name") == "get_object_source"
        and isinstance(direct_payload.get("source"), str)
        and _numbered_excerpt_matches_span(direct_payload)
        and isinstance(direct_payload.get("source_sha256"), str)
        and re.fullmatch(r"[0-9a-fA-F]{64}", direct_payload["source_sha256"])
        and isinstance(direct_payload.get("source_file"), str)
        and direct_payload["source_file"]
        and re.search(
            rf"(?i)(?:^|/){direct_source['target'].split()[0]}/"
            rf"{direct_source['target'].split()[0]}{direct_source['target'].split()[1]}[.]txt$",
            direct_payload["source_file"].replace(chr(92), "/"))
        and isinstance(direct_payload.get("line_start"), int)
        and isinstance(direct_payload.get("line_end"), int)
        and 1 <= direct_payload["line_start"] <= direct_payload["line_end"]
        and direct_payload.get("source_citation") ==
        f'{direct_payload.get("source_file")}:{direct_payload.get("line_start")}-{direct_payload.get("line_end")}'
        and direct_payload.get("target") == direct_source["target"]
        and direct_payload.get("runtime_executed") is False)
    direct_source_provenance = {
        "status": ("reader_attested" if direct_reader_verified
                   else "unverified" if direct_reader_retrieved
                   else "unavailable"),
        "reader_sha256_present": bool(
            isinstance(direct_payload, dict)
            and isinstance(direct_payload.get("source_sha256"), str)),
        "independent_hash_verified": False,
        "runtime_verified": False,
    }
    evidence_sources = {
        "canonical_catalog": {
            "attempted": True,
            "retrieved": bool(discovery.get("evidence")),
            "consumed": bool(steps),
            "stale": any(x.get("reason") in ("artifact_digest_changed", "artifact_stale")
                         for x in unresolved),
            "missing": not bool(discovery.get("evidence")),
        },
        "rbp": {
            "attempted": bool(discovery.get("evidence")),
            "retrieved": bool(discovery.get("evidence")),
            "consumed": bool(steps),
            "stale": any(x.get("reason") in ("artifact_digest_changed", "artifact_stale")
                         for x in unresolved),
            "missing": not bool(steps),
        },
        "dependency_graph": {
            "attempted": inspect_source,
            "retrieved": bool(graph_processes),
            "consumed": bool(graph_consumed) and graph_identity["graph_source_verified"],
            "stale": graph_identity["status"] in ("stale", "invalid"),
            "missing": inspect_source and not bool(graph_processes),
        },
        "source_objects": {
            "attempted": inspect_source,
            "retrieved": bool(consumed_citations) or direct_reader_retrieved,
            "consumed": bool(consumed_citations) or direct_reader_verified,
            "stale": any(status == "artifact_stale" for status in citation_checks.values()),
            "missing": inspect_source and not (bool(consumed_citations) or direct_reader_retrieved),
        },
    }
    # Failure is a recorded tool/verification error, not a synonym for absence.
    graph_tool_failed = bool(
        isinstance(graph_analysis, dict)
        and graph_analysis.get("status") in ("error", "failed", "unavailable"))
    source_verification_failed = any(
        status in ("error", "failed", "unavailable")
        for status in citation_checks.values()) or direct_reader_status in ("error", "failed", "unavailable")
    # A malformed attested reader payload is a verification failure.
    # Legacy readers without the contract envelope remain unconsumed, not failed.
    if (isinstance(direct_reader, dict)
            and direct_reader_status in ("success", "ok")
            and direct_reader.get("tool_name") == "get_object_source"
            and not direct_reader_verified):
        source_verification_failed = True
    for name, item in evidence_sources.items():
        item["failed"] = bool(item["attempted"] and (
            (name == "dependency_graph" and graph_tool_failed and not item["consumed"])
            or (name == "source_objects" and source_verification_failed
                and not item["consumed"])))
        item["irrelevant"] = not item["attempted"]
        # Missing and stale are mutually exclusive classifications; a failed
        # retrieval is surfaced separately rather than silently called missing.
        if item["stale"] or item["failed"]:
            item["missing"] = False
    evidence_requirements["assessment"] = {
        name: ("irrelevant" if name not in mandatory_evidence
               else "stale" if evidence_sources[name]["stale"]
               else "failed" if evidence_sources[name]["failed"]
               else "consumed" if evidence_sources[name]["consumed"]
               else "retrieved_not_consumed" if evidence_sources[name]["retrieved"]
               else "missing" if evidence_sources[name]["missing"]
               else "not_attempted")
        for name in ("canonical_catalog", "rbp", "dependency_graph", "source_objects")
    }
    evidence_requirements["retrieval_summary"] = {
        "attempted": [name for name in mandatory_evidence
                      if evidence_sources[name]["attempted"]],
        "retrieved": [name for name in mandatory_evidence
                      if evidence_sources[name]["retrieved"]],
        "consumed": [name for name in mandatory_evidence
                     if evidence_sources[name]["consumed"]],
        "unmet": [name for name in mandatory_evidence
                  if evidence_requirements["assessment"][name] != "consumed"],
    }
    evidence_requirements["mandatory_satisfied"] = all(
        evidence_requirements["assessment"][name] == "consumed"
        for name in mandatory_evidence)
    evidence_requirements["mandatory_unmet"] = [
        {"source": name, "status": evidence_requirements["assessment"][name]}
        for name in mandatory_evidence
        if evidence_requirements["assessment"][name] != "consumed"
    ]
    # Make unmet mandatory sources actionable without converting static
    # observations into proof or silently falling back to a single source.
    evidence_requirements["next_actions"] = [
        {
            "source": item["source"],
            "action": (
                "refresh_source_identity" if item["status"] == "stale"
                else "retry_source_tool" if item["status"] == "failed"
                else "inspect_verified_source_spans" if item["source"] == "source_objects"
                else ("correlate_indexed_graph_roots_with_canonical_step_objects" if item["status"] == "retrieved_not_consumed" else "resolve_graph_provenance") if item["source"] == "dependency_graph"
                else "retrieve_compatible_canonical_artifact"
            ),
            "reason": item["status"],
        }
        for item in evidence_requirements["mandatory_unmet"]
    ]
    claim_coverage = {
        kind: {
            "reported": sum(c["kind"] == kind for s in steps for c in s["claims"]),
            "token_correlated": sum(c["kind"] == kind and c["status"] == "token_correlated"
                                    for s in steps for c in s["claims"]),
            "semantically_verified": 0,
        }
        for kind in ("entrypoint", "branch", "validation", "exception",
                     "transaction", "mutation", "ledger")
    }
    for kind, coverage in claim_coverage.items():
        coverage["status"] = ("token_correlated_not_semantically_verified"
                              if coverage["token_correlated"]
                              else "reported_without_source_correlation"
                              if coverage["reported"] else "not_observed")
        coverage["gap"] = ("semantic_verification_missing"
                           if coverage["token_correlated"]
                           else "source_correlation_missing"
                           if coverage["reported"] else "claim_not_observed")
        coverage["runtime_verified"] = False
    # Citation register preserves the distinction between source-backed tokens and
    # unverified business semantics. Never manufacture branch or ledger proof.
    claim_citations = []
    seen_claim_citations = set()
    for step in steps:
        for claim in step["claims"]:
            for span in claim["source_token_spans"]:
                identity = (step["artifact_id"], claim["kind"], span["path"],
                            span["start"], span["end"])
                if identity in seen_claim_citations:
                    continue
                seen_claim_citations.add(identity)
                claim_citations.append({
                    "artifact_id": step["artifact_id"],
                    "artifact_sha256": step["artifact_sha256"],
                    "report_line_start": step["report_line_start"],
                    "report_line_end": step["report_line_end"],
                    "kind": claim["kind"],
                    "source_path": span["path"],
                    "source_line_start": span["start"],
                    "source_line_end": span["end"],
                    "verification_scope": "excerpt_token_only",
                    "semantic_verified": False,
                    "runtime_verified": False,
                })
    # Classify cross-report observations without treating different wording as
    # an implementation conflict. A conflict requires the same cited source span
    # and claim kind with incompatible observed text; preserve both provenances.
    evidence_fusion = {"deduplicated": [], "conflicts": [], "unresolved": []}
    fused = {}
    for step in steps:
        for claim in step["claims"]:
            for span in claim["source_token_spans"]:
                key = (step["process"], claim["kind"], span["path"].casefold(),
                       span["start"], span["end"])
                item = {
                    "canonical_process": step["process"],
                    "object_references": step["object_references"],
                    "procedure_references": step["procedure_references"],
                    "kind": claim["kind"],
                    "source_path": span["path"], "start": span["start"], "end": span["end"],
                    "artifact_id": step["artifact_id"],
                    "report_line_start": step["report_line_start"],
                    "observation": claim["report_observation"],
                    "semantic_verified": False,
                }
                fused.setdefault(key, []).append(item)
            if not claim["source_token_spans"]:
                evidence_fusion["unresolved"].append({
                    "canonical_process": step["process"],
                    "artifact_id": step["artifact_id"], "kind": claim["kind"],
                    "object_references": step["object_references"],
                    "procedure_references": step["procedure_references"],
                    "reason": "no_verified_source_token_span"})
    for key, items in fused.items():
        unique = list({(x["artifact_id"], x["report_line_start"], x["observation"]): x
                       for x in items}.values())
        evidence_fusion["deduplicated"].append({
            "canonical_process": key[0], "kind": key[1],
            "source_path": unique[0]["source_path"],
            "start": key[3], "end": key[4],
            "provenance": unique[:8],
            "provenance_truncated": len(unique) > 8,
            "evidence_class": "source_token_correlated_report",
            "semantic_verified": False,
            "runtime_verified": False,
        })
        # Within one canonical artifact, adjacent bullet observations can share
        # token spans without disagreeing. Reserve cross-report conflict review
        # for distinct artifact IDs; keep all same-artifact observations in
        # deduplicated provenance for audit without false conflict alerts.
        if (len({x["artifact_id"] for x in unique}) > 1
                and len({x["observation"] for x in unique}) > 1):
            evidence_fusion["conflicts"].append({
                "canonical_process": key[0], "kind": key[1],
                "source_path": unique[0]["source_path"],
                "start": key[3], "end": key[4],
                "reason": "different_report_observations_same_source_span",
                "classification": "potential_narrative_disagreement",
                "confirmed_semantic_contradiction": False,
                "observations": list(dict.fromkeys(x["observation"] for x in unique))[:8],
                "observation_provenance": [
                    {"observation": x["observation"], "artifact_id": x["artifact_id"],
                     "report_line_start": x["report_line_start"],
                     "source_path": x["source_path"], "source_line_start": x["start"],
                     "source_line_end": x["end"]}
                    for x in unique[:8]
                ],
                "observation_provenance_truncated": len(unique) > 8,
                "requires_semantic_review": True,
            })
    from .literal_disagreements import literal_disagreements
    literal_reviews = literal_disagreements([item for items in fused.values() for item in items])
    evidence_fusion["literal_disagreements"] = literal_reviews[:40]
    evidence_fusion["literal_disagreements_truncated"] = len(literal_reviews) > 40
    evidence_fusion["semantic_review_scope"] = "single_line_opposing_boolean_quotes_only"
    for name in ("deduplicated", "conflicts", "unresolved"):
        limit = 120 if name == "deduplicated" else 40
        evidence_fusion[name + "_truncated"] = len(evidence_fusion[name]) > limit
        evidence_fusion[name] = evidence_fusion[name][:limit]
    # A compact, stable response index lets clients request narrower follow-up
    # evidence without mistaking truncated payloads for complete coverage.
    process_phases = [s for s in steps if s["counts_as_process_phase"]]
    context_sections = [s for s in steps if not s["counts_as_process_phase"]]
    response_index = {
        "canonical_artifact_ids": sorted({step["artifact_id"] for step in steps}),
        "phase_count": len(process_phases),
        "report_section_count": len(steps),
        "context_section_count": len(context_sections),
        "source_citation_count": len(consumed_citations),
        "claim_citation_count": len(claim_citations),
        "fusion_entry_count": len(fused),
        "unresolved_count": len(unresolved),
        "partial": (len(claim_citations) > 120
                    or len(fused) > 120
                    or any(evidence_fusion[k + "_truncated"]
                           for k in ("conflicts", "unresolved"))
                    or remaining_sections),
        "continuation": ("resume_with_continuation_cursor" if next_cursor
                         else "narrow_query_if_evidence_unresolved"),
        "continuation_cursor": next_cursor,
        "has_more_sections": remaining_sections,
        "page_positions": next_positions,
        "runtime_verified": False,
    }
    # Stable bounded evidence package for clients that cannot consume the full
    # orchestrator payload. IDs and citations are retained for follow-up reads.
    structured_evidence = {
        "canonical_artifact_ids": response_index["canonical_artifact_ids"],
        "phases": [{"artifact_id": s["artifact_id"],
                    "report_line_start": s["report_line_start"],
                    "report_line_end": s["report_line_end"],
                    "gaps": s["evidence_coverage"]["gaps"][:16]}
                   for s in process_phases[:max_steps]],
        "context_sections": [{"artifact_id": s["artifact_id"],
                              "report_line_start": s["report_line_start"],
                              "report_line_end": s["report_line_end"],
                              "section_kind": s["section_kind"]}
                             for s in context_sections[:max_steps]],
        "source_citations": consumed_citations[:120],
        "claim_citations": claim_citations[:120],
        "claim_coverage_by_kind": claim_coverage,
        "source_consumption_status": {
            key: ("consumed" if value.get("consumed")
                  else "stale" if value.get("stale")
                  else "failed" if value.get("failed")
                  else "retrieved" if value.get("retrieved")
                  else "missing" if value.get("missing")
                  else "irrelevant" if not value.get("attempted")
                  else "unresolved")
            for key, value in evidence_sources.items()
        },
        "dependency_graph_provenance": graph_identity,
        "trace_status": trace_plan["status"],
        "transaction_boundaries": [
            {"artifact_id": s["artifact_id"], "report_line_start": s["report_line_start"],
             "claims": [claim for claim in s["claims"]
                        if claim.get("kind") == "transaction"][:12]}
            for s in steps if any(claim.get("kind") == "transaction"
                                  for claim in s["claims"])
        ][:24],
        "ledger_effects": [
            {"artifact_id": s["artifact_id"], "report_line_start": s["report_line_start"],
             "claims": [claim for claim in s["claims"]
                        if claim.get("kind") == "ledger"][:12]}
            for s in steps if any(claim.get("kind") == "ledger"
                                  for claim in s["claims"])
        ][:24],
        "conflicts": evidence_fusion["conflicts"],
        "unresolved": unresolved[:40],
        "unresolved_truncated": len(unresolved) > 40,
        "partial": response_index["partial"] or len(unresolved) > 40,
        "continuation": response_index["continuation"],
        "runtime_verified": False,
    }
    # Source-only requests can be answered by the bounded object reader even
    # without a matching RBP artifact. Do not imply verified business claims.
    direct_source_available = bool(
        intent in ("object_or_source", "impact") and direct_reader_retrieved)
    response_status = "success" if steps or direct_source_available else "unresolved"
    # A successful tool response must not be mistaken for complete mandatory
    # evidence. Consumers can fail closed without parsing narrative warnings.
    evidence_completeness = (
        "complete" if evidence_requirements["mandatory_satisfied"]
        else "partial" if response_status == "success"
        else "unresolved")
    # Transport success means a tool returned usable material, not that an
    # answer may assert a complete process or impact analysis.
    ambiguous_process = bool(
        intent != "object_or_source" and not explicit_impact
        and discovery.get("ambiguous", False) and not explicit_related_paths)
    answer_ready = bool(
        response_status == "success"
        and evidence_requirements["mandatory_satisfied"]
        and not ambiguous_process)
    answer_gate = {
        "ready": answer_ready,
        "status": ("ready" if answer_ready else
                   "ambiguous_canonical_process" if ambiguous_process
                   else "mandatory_evidence_unmet" if response_status == "success"
                   else "no_usable_evidence"),
        "intent": intent,
        "mandatory_unmet": evidence_requirements["mandatory_unmet"],
        "runtime_verified": False,
        "scope": "mandatory_evidence_readiness_not_complete_process_coverage",
        "complete_process_coverage": False,
        "response_partial": bool(response_index["partial"] or unresolved),
        "unresolved_reasons": sorted({str(item.get("reason")) for item in unresolved
                                      if isinstance(item, dict) and item.get("reason")})[:24],
        "claims_semantically_verified": 0,
        "complete_answer_ready": False,
        "answer_claim_scope": "bounded_static_source_not_complete_business_flow",
    }
    return {"status": response_status,
            "evidence_completeness": evidence_completeness,
            "answer_ready": answer_ready, "answer_gate": answer_gate,
            "query": query, "steps": steps, "source_reads": source_reads,
            "continuation_cursor": next_cursor,
            "continuation_has_more": remaining_sections,
            "direct_source": direct_source,
            "direct_source_provenance": direct_source_provenance,
            "source_discovery": source_discovery, "graph_analysis": graph_analysis,
            "graph_fallback": graph_fallback,
            "graph_correlation_diagnostics": graph_correlation_diagnostics,
            "evidence_consumption": {
                "canonical_catalog": {"status": discovery["status"],
                                      "artifact_ids": sorted({s["artifact_id"] for s in steps})},
                "rbp": {"status": "consumed" if steps else "unresolved",
                        "sections": [{"artifact_id": s["artifact_id"], "line_start": s["report_line_start"],
                                      "line_end": s["report_line_end"]} for s in steps]},
                "native_candidate_evidence": native_evidence,
                "dependency_graph": {"status": ("consumed" if graph_consumed and graph_identity["graph_source_verified"]
                                                else "unverified_correlation" if graph_consumed
                                                else graph_payload.get("status", "not_requested")),
                                     "roots": [p["root"] for p in graph_processes],
                                     "correlations": graph_consumed, "provenance": graph_identity},
                "source_objects": {
                    "status": ("span_verified" if consumed_citations
                               else "reader_attested" if direct_reader_verified
                               else "failed" if evidence_sources["source_objects"]["failed"]
                               else "retrieved_not_consumed" if direct_reader_retrieved
                               else "unresolved"),
                    "artifact_checks": citation_checks,
                    "citations": consumed_citations,
                    "direct_source_provenance": direct_source_provenance,
                    "fallback_reads_attempted": source_reads}},
            "evidence_source_status": evidence_sources,
            "evidence_requirements": evidence_requirements,
            "claim_coverage_by_kind": claim_coverage,
            "evidence_fusion": evidence_fusion,
            "response_index": response_index,
            "retrieval_performance": {
                "elapsed_ms": round((time.perf_counter() - orchestration_started) * 1000, 3),
                "source_timings_ms": source_timings_ms,
                "trace_checkpoint_hits": trace_plan.get("checkpoint_hits", 0),
                "runtime_verified": False,
            },
            "native_candidate_evidence": native_evidence,
            "structured_evidence": structured_evidence,
            "claim_citations": claim_citations[:120],
            "claim_citations_truncated": len(claim_citations) > 120,
            "multi_source_present": bool(steps and consumed_citations and graph_consumed),
            "multi_source_complete": False,
            "coverage": {"phases_with_gaps": sum(bool(s["evidence_coverage"]["gaps"]) for s in process_phases),
                         "phases_returned": len(process_phases),
                         "report_sections_returned": len(steps),
                         "context_sections_returned": len(context_sections),
                         "phase_classification_scope": "report_structure_not_execution_proof",
                         "claims_returned": sum(len(s["claims"]) for s in steps),
                         "claims_semantically_verified": 0,
                         "claim_semantics_verified": False,
                         "complete_process_coverage": False},
            "trace_executed": any(a.get("payload_validated", False)
                                  for a in trace_plan["attempts"]),
            "targeted_trace": trace_plan, "runtime_verified": False,
            "ambiguous": ambiguous_process,
            "explicit_related_process_intent": explicit_related_paths,
            "related_paths": discovery.get("related_paths", []),
            "diagnostics": discovery.get("diagnostics", []),
            "unresolved": unresolved,
            "next_step": "inspect_unresolved_source_and_call_edges",
            "evidence_policy": "static_canonical_artifact_not_executed_control_flow"}
