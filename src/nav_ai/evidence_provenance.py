"""Independent identities and conservative coverage for canonical business evidence."""
from __future__ import annotations

import hashlib
import json
import re
import zipfile
from pathlib import Path

from .reconstruction_registry import get_reconstruction_artifact
from .reconstruction_index import indexed_sections


def evidence_provenance(artifact_id: str, results_dir: str = "reports/datascrip/business_process") -> dict:
    """Validate the published artifact before computing retrieval-only identity."""
    artifact = get_reconstruction_artifact(artifact_id, results_dir)
    if artifact["status"] != "success":
        return {"status": artifact["status"], "reason": artifact.get("reason"),
                "artifact_id": artifact_id, "source_lines_verified": False}
    indexed = indexed_sections(artifact_id, results_dir)
    if indexed["status"] != "success" or indexed["artifact_sha256"] != artifact["artifact_sha256"]:
        return {"status": "artifact_invalid", "reason": "section_digest_mismatch",
                "artifact_id": artifact_id, "source_lines_verified": False}
    pointers = sorted({p for section in indexed["sections"]
                       for p in section.get("source_object_paths", [])})
    # Retrieval-index identity is deliberately separate from the source and
    # candidate analysis fingerprints; changes here cannot invalidate tracing.
    identity = {"artifact_id": artifact_id,
                "artifact_sha256": artifact["artifact_sha256"],
                "section_count": len(indexed["sections"]),
                "source_object_paths": pointers}
    retrieval_digest = hashlib.sha256(json.dumps(identity, sort_keys=True,
                                                 separators=(",", ":")).encode()).hexdigest()
    return {"status": "success", "artifact_id": artifact_id,
            "source_sha": artifact.get("source_sha"),
            "source_zip_sha256": artifact.get("source_zip_sha256"),
            "semantic_candidate_fingerprint": artifact.get("analysis_fingerprint"),
            "artifact_sha256": artifact["artifact_sha256"],
            "retrieval_index_fingerprint": retrieval_digest,
            "source_lines_verified": False,
            "coverage": {"report_sections": len(indexed["sections"]),
                         "source_object_paths": len(pointers),
                         "verified_source_lines": 0,
                         "reachable_procedures": None,
                         "unresolved_dynamic_calls": None,
                         "entry_point_coverage": "unverified"},
            "identity_policy": "retrieval_index_independent_of_candidate_fingerprint"}


_SOURCE_CITATION = re.compile(
    r"(?i)\b((?:codeunit|page|table|report|xmlport|query)/[A-Za-z]+\d+\.txt):(\d+)(?:-(\d+))?"
)
# Older canonical evidence registers cite NAV object/line shorthand such as
# Codeunit415:224 and Page50:26-37. Resolve only explicit object IDs; bare
# ":37" inherits no context and is deliberately not promoted to evidence.
_SHORTHAND_SOURCE_CITATION = re.compile(
    r"(?i)\b(codeunit|page|table|report|xmlport|query)\s*(\d+):(\d+)(?:[-–](\d+))?"
)


def _extract_source_citation_refs(report_text: str) -> list[tuple[str, int, int]]:
    matches = []
    for m in _SOURCE_CITATION.finditer(report_text):
        matches.append((m.start(), m.group(1), int(m.group(2)),
                        int(m.group(3) or m.group(2))))
    for m in _SHORTHAND_SOURCE_CITATION.finditer(report_text):
        kind, object_id = m.group(1).lower(), m.group(2)
        member = f"{kind}/{kind.title()}{object_id}.txt"
        if kind == "xmlport":
            member = f"xmlport/XMLport{object_id}.txt"
        matches.append((m.start(), member, int(m.group(3)),
                        int(m.group(4) or m.group(3))))
    return list(dict.fromkeys((path, start, end)
                              for _, path, start, end in sorted(matches)))



def verify_source_citations(artifact_id: str,
                            results_dir: str = "reports/datascrip/business_process",
                            max_citations: int = 40, *, data_dir: str | None = None) -> dict:
    """Verify cited archive member and exact line span; never infer statement semantics."""
    if type(max_citations) is not int or not 1 <= max_citations <= 1000:
        return {"status": "invalid_limit"}
    provenance = evidence_provenance(artifact_id, results_dir)
    if provenance["status"] != "success":
        return provenance
    root = Path(results_dir)
    repo = root.resolve().parents[2] if len(root.resolve().parents) >= 3 else None
    if data_dir is None and (repo is None or not (repo / "pyproject.toml").is_file()):
        return {"status": "source_unavailable", "reason": "repository_root_unavailable"}
    archive_path = (Path(data_dir) / "input/datascrip/datascrip.zip" if data_dir is not None
                    else repo / "data/input/datascrip/datascrip.zip")
    artifact = get_reconstruction_artifact(artifact_id, results_dir)
    # Read the complete checksum-validated report, not the default 24k preview.
    report_path = root / artifact["uri"]
    try:
        report_bytes = report_path.read_bytes()
    except OSError:
        return {"status": "artifact_invalid", "reason": "read_failed"}
    if hashlib.sha256(report_bytes).hexdigest() != provenance["artifact_sha256"]:
        return {"status": "artifact_invalid", "reason": "checksum_mismatch"}
    try:
        report_text = report_bytes.decode("utf-8")
    except UnicodeDecodeError:
        return {"status": "artifact_invalid", "reason": "invalid_report_encoding",
                "source_statement_verified": False, "runtime_verified": False}
    references = _extract_source_citation_refs(report_text)
    if not references:
        return {"status": "unresolved", "reason": "no_source_citations",
                "artifact_id": artifact_id, "checked": 0, "total_citations": 0,
                "truncated": False, "citations": [],
                "source_statement_verified": False, "runtime_verified": False}
    checks = []
    try:
        # Reject a changed source archive before examining any cited statement.
        from .reconstruction_registry import _archive_digest, _archive_identity
        if _archive_digest(archive_path, _archive_identity(archive_path)) != provenance["source_zip_sha256"]:
            return {"status": "artifact_stale", "reason": "source_archive_checksum_mismatch",
                    "artifact_id": artifact_id, "source_statement_verified": False}
        with zipfile.ZipFile(archive_path) as archive:
            names = set(archive.namelist())
            for member, start, end in references[:max_citations]:
                valid_path = member in names and not member.startswith("/")
                if not valid_path or start < 1 or end < start:
                    checks.append({"path": member, "start": start, "end": end,
                                   "status": "invalid_reference"})
                    continue
                with archive.open(member) as stream:
                    lines = stream.read().decode("utf-8-sig", errors="replace").splitlines()
                span_exists = end <= len(lines)
                snippet = "\n".join(lines[start - 1:end]) if span_exists else ""
                # Presence of source statements is distinct from proof of report interpretation.
                operation_tokens = sorted(set(re.findall(
                    r"(?i)\b(?:INSERT|MODIFY|DELETE|RENAME|VALIDATE|COMMIT|ERROR|TESTFIELD)\b",
                    snippet)), key=str.casefold)
                checks.append({"path": member, "start": start, "end": end,
                               "status": "line_span_exists" if span_exists else "line_span_missing",
                               "source_excerpt": snippet[:2000] if span_exists else None,
                               "source_excerpt_truncated": len(snippet) > 2000,
                               "operation_tokens": operation_tokens,
                               "source_statement_present": bool(snippet.strip()) if span_exists else False,
                               "source_statement_verified": False})
    except (OSError, zipfile.BadZipFile, KeyError, UnicodeError):
        return {"status": "source_unavailable", "reason": "source_archive_unreadable"}
    return {"status": ("success" if len(references) <= max_citations and
                       all(x["status"] == "line_span_exists" for x in checks)
                       else "partial"),
            "artifact_id": artifact_id, "checked": len(checks),
            "total_citations": len(references), "truncated": len(references) > max_citations,
            "citations": checks, "source_statement_verified": False,
            "runtime_verified": False}


def evidence_coverage(artifact_id: str,
                      results_dir: str = "reports/datascrip/business_process") -> dict:
    """Measure explicit report references; unknown graph reachability remains unknown."""
    provenance = evidence_provenance(artifact_id, results_dir)
    if provenance["status"] != "success":
        return provenance
    sections = indexed_sections(artifact_id, results_dir)["sections"]
    entry_points = set()
    procedures = set()
    source_paths = set()
    dynamic_mentions = 0
    unresolved = 0
    for section in sections:
        entry_points.update(section["object_references"])
        procedures.update(section["procedure_references"])
        source_paths.update(section["source_object_paths"])
        body = section["body"]
        dynamic_mentions += len(re.findall(r"(?i)\b(?:RUN|RUNMODAL|CODEUNIT\.RUN)\s*\(", body))
        unresolved += len(re.findall(r"(?i)\b(?:unresolved|unverified|not proven|unknown)\b", body))
    from .reconstruction_registry import list_reconstructions
    registry = list_reconstructions(results_dir)
    missing = [item["artifact_id"] for item in registry["artifacts"]
               if item["status"] != "success"]
    return {"status": "success", "artifact_id": artifact_id,
            "artifact_sha256": provenance["artifact_sha256"],
            "retrieval_index_fingerprint": provenance["retrieval_index_fingerprint"],
            "observed_entry_point_references": len(entry_points),
            "observed_procedure_references": len(procedures),
            "observed_source_object_paths": len(source_paths),
            "observed_dynamic_call_mentions": dynamic_mentions,
            "unresolved_language_mentions": unresolved,
            "reachable_procedures": None,
            "unresolved_dynamic_calls": None,
            "entry_point_coverage_ratio": None,
            "missing_artifacts": missing,
            "missing_artifact_count": len(missing),
            "coverage_class": "report_reference_counts_and_registry_presence_only",
            "runtime_verified": False}



def _cal_executable_code(source: str) -> str:
    """Mask C/AL quoted literals and comments without shifting source positions."""
    out = list(source)
    state = "code"
    i = 0
    while i < len(source):
        ch = source[i]
        nxt = source[i + 1] if i + 1 < len(source) else ""
        if state == "code":
            if ch == "'" or ch == '"':
                state = "single" if ch == "'" else "double"
                out[i] = " "
            elif ch == "/" and nxt in ("/", "*"):
                state = "line" if nxt == "/" else "block"
                out[i] = out[i + 1] = " "
                i += 1
            elif ch == "{":
                state = "brace"
                out[i] = " "
        elif state in ("single", "double"):
            quote = "'" if state == "single" else '"'
            out[i] = "\n" if ch == "\n" else " "
            if ch == quote:
                if nxt == quote:
                    out[i + 1] = " "
                    i += 1
                else:
                    state = "code"
        elif state == "line":
            if ch == "\n":
                state = "code"
            else:
                out[i] = " "
        elif state == "block":
            out[i] = "\n" if ch == "\n" else " "
            if ch == "*" and nxt == "/":
                out[i + 1] = " "
                i += 1
                state = "code"
        elif state == "brace":
            out[i] = "\n" if ch == "\n" else " "
            if ch == "}":
                state = "code"
        i += 1
    return "".join(out)




def inspect_cal_record_operation(source: str, operation: str,
                                 receiver: str | None = None) -> dict:
    """Static receiver evidence only: no reachability or runtime assertion.

    C/AL global/local VAR declarations are searched conservatively. A receiver
    must be explicitly declared as Record <number> to identify a target table.
    """
    allowed = {"INSERT", "MODIFY", "DELETE", "RENAME", "VALIDATE", "TESTFIELD"}
    if operation not in allowed:
        return {"status": "invalid_operation", "table_write_verified": False}
    clean = _cal_executable_code(source)
    call_re = re.compile(r"(?i)\b([A-Za-z_][A-Za-z_0-9]*)\s*\.\s*"
                         + re.escape(operation) + r"\s*(?:\(|;)")
    calls = [m for m in call_re.finditer(clean)
             if receiver is None or m.group(1).casefold() == receiver.casefold()]
    if not calls:
        return {"status": "unresolved", "reason": "receiver_call_not_found",
                "table_write_verified": False}
    declarations = {}
    for match in re.finditer(
            r"(?im)^\s*([A-Za-z_][A-Za-z_0-9]*)\s*:\s*Record\s+(\d+)\b",
            clean):
        declarations.setdefault(match.group(1).casefold(), set()).add(int(match.group(2)))
    resolved = []
    for call in calls:
        name = call.group(1)
        targets = declarations.get(name.casefold(), set())
        resolved.append({"receiver": name, "table_id": next(iter(targets)) if len(targets) == 1 else None,
                         "declaration_unique": len(targets) == 1})
    if len(resolved) != 1 or not resolved[0]["declaration_unique"]:
        return {"status": "unresolved", "reason": "ambiguous_or_untyped_receiver",
                "matches": resolved, "table_write_verified": False}
    return {"status": "success", "receiver": resolved[0]["receiver"],
            "table_id": resolved[0]["table_id"],
            "verification_scope": "static_record_declaration_and_call_only",
            "table_write_verified": False, "reachable_path_verified": False,
            "runtime_verified": False}




def verify_cited_record_receiver(artifact_id: str, source_path: str,
                                 start_line: int, end_line: int,
                                 operation: str, receiver: str,
                                 results_dir: str = "reports/datascrip/business_process") -> dict:
    """Bind static Record typing to the digest-checked canonical ZIP and citation.

    Only source-level receiver identity is verified. This is not evidence that
    the business flow reaches the operation or that NAV executed a table write.
    """
    if (not isinstance(receiver, str)
            or not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", receiver)):
        return {"status": "invalid_claim", "receiver_verified": False}
    cited = verify_source_claim(artifact_id, source_path, start_line, end_line,
                                operation, results_dir)
    if cited.get("status") != "success":
        return {"status": "unresolved", "reason": "source_operation_unverified",
                "receiver_verified": False, "source_claim": cited}
    root = Path(results_dir).resolve()
    if len(root.parents) < 3 or not (root.parents[2] / "pyproject.toml").is_file():
        return {"status": "source_unavailable", "receiver_verified": False}
    archive_path = root.parents[2] / "data/input/datascrip/datascrip.zip"
    try:
        with zipfile.ZipFile(archive_path) as archive:
            # The citation verifier has already validated archive identity and
            # the cited line span; never select an archive member by guesswork.
            source = archive.read(source_path).decode("utf-8-sig")
    except (OSError, KeyError, UnicodeError, zipfile.BadZipFile):
        return {"status": "source_unavailable", "receiver_verified": False}
    lines = source.splitlines()
    if end_line > len(lines):
        return {"status": "unresolved", "reason": "line_out_of_range",
                "receiver_verified": False}
    clean = _cal_executable_code(source)
    executable_lines = clean.splitlines()
    requested = "\n".join(executable_lines[start_line - 1:end_line])
    call = re.search(r"(?i)\b" + re.escape(receiver) + r"\s*\.\s*"
                     + re.escape(operation) + r"\s*(?:\(|;)", requested)
    if not call:
        return {"status": "unresolved", "reason": "receiver_not_on_cited_lines",
                "receiver_verified": False}
    # Resolve the Record declaration from the same source object. Conservative
    # duplicate handling rejects conflicting table IDs.
    declarations = {int(m.group(1)) for m in re.finditer(
        r"(?im)^\s*" + re.escape(receiver) + r"\s*:\s*Record\s+(\d+)\b", clean)}
    if len(declarations) != 1:
        return {"status": "unresolved", "reason": "record_declaration_ambiguous_or_missing",
                "receiver_verified": False}
    return {"status": "success", "receiver_verified": True,
            "receiver": receiver, "table_id": next(iter(declarations)),
            "operation": operation, "source_path": source_path,
            "start_line": start_line, "end_line": end_line,
            "verification_scope": "canonical_source_cited_record_declaration_and_call",
            "table_write_verified": False, "reachable_path_verified": False,
            "runtime_verified": False}



def verify_source_claim(artifact_id: str, source_path: str, start_line: int,
                        end_line: int, expected_operation: str,
                        results_dir: str = "reports/datascrip/business_process") -> dict:
    """Verify an explicitly cited C/AL operation, never infer runtime execution."""
    allowed = {"INSERT", "MODIFY", "DELETE", "RENAME", "VALIDATE",
               "COMMIT", "ERROR", "TESTFIELD"}
    if expected_operation not in allowed or type(start_line) is not int or type(end_line) is not int:
        return {"status": "invalid_claim", "claim_verified": False}
    if not 1 <= start_line <= end_line:
        return {"status": "invalid_claim", "claim_verified": False}
    result = verify_source_citations(artifact_id, results_dir, max_citations=200)
    if result["status"] not in ("success", "partial") or result.get("truncated"):
        return {"status": "unresolved", "reason": "incomplete_source_citations",
                "claim_verified": False}
    matched = [item for item in result["citations"]
               if item["path"].casefold() == source_path.casefold()
               and item["start"] <= start_line and item["end"] >= end_line]
    if not matched:
        return {"status": "unresolved", "reason": "claim_not_cited",
                "claim_verified": False}
    match = matched[0]
    if match["status"] != "line_span_exists" or match["source_excerpt_truncated"]:
        return {"status": "unresolved", "reason": "source_span_unavailable",
                "claim_verified": False}
    # Match the requested subspan, never a token elsewhere in a wider citation.
    excerpt_lines = match["source_excerpt"].splitlines()
    subspan = "\n".join(excerpt_lines[start_line - match["start"]:end_line - match["start"] + 1])
    token_found = bool(re.search(r"(?i)\b" + re.escape(expected_operation) + r"\b",
                                 _cal_executable_code(subspan)))
    return {"status": "success" if token_found else "unresolved",
            "claim_verified": token_found,
            "verification_scope": "cited_source_operation_token_only",
            "source_path": match["path"], "start_line": start_line,
            "end_line": end_line, "operation": expected_operation,
            "source_excerpt": subspan,
            "table_write_verified": False, "reachable_path_verified": False,
            "runtime_verified": False}



def classify_cal_dynamic_calls(source: str, max_sites: int = 500) -> dict:
    """Inventory dynamic invocation syntax without inventing resolved targets.

    This is source-text evidence only, not graph reachability or runtime proof.
    Static numeric targets are separated from expressions requiring resolution.
    """
    if not isinstance(source, str) or type(max_sites) is not int or not 1 <= max_sites <= 10000:
        return {"status": "invalid_limit"}
    clean = _cal_executable_code(source)
    # Preserve source line numbers and exclude comments/quoted strings.
    pattern = re.compile(
        r"(?i)(?<![A-Za-z_0-9.])(?:(CODEUNIT|PAGE|REPORT|XMLPORT)\s*\.\s*)?"
        r"(RUNMODAL|RUN)\s*\(\s*([^,;()\n]+)")
    sites = []
    count = 0
    for match in pattern.finditer(clean):
        count += 1
        if len(sites) >= max_sites:
            continue
        target = match.group(3).strip()
        numeric = bool(re.fullmatch(r"\d+", target))
        sites.append({"line": clean.count("\n", 0, match.start()) + 1,
                      "kind": (match.group(1) or "implicit").upper(),
                      "invocation": match.group(2).upper(),
                      "target": target, "classification": "literal_numeric" if numeric else "expression_unresolved"})
    return {"status": "partial" if count > max_sites else "success",
            "total_sites": count, "checked": len(sites), "sites": sites,
            "truncated": count > max_sites,
            "literal_numeric_calls": sum(x["classification"] == "literal_numeric" for x in sites),
            "unresolved_dynamic_calls": sum(x["classification"] == "expression_unresolved" for x in sites)
                                        if count <= max_sites else None,
            "coverage_class": "static_source_syntax_only",
            "runtime_verified": False}




def _sha256_file_streamed(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()



def graph_reachability_coverage(entry_points: list[str], graph_db_path: str,
                                max_nodes: int = 5000,
                                source_zip_sha256: str | None = None,
                                graph_manifest_path: str | None = None,
                                source_zip_path: str | None = None) -> dict:
    """Compute bounded CALL reachability from an existing depgraph SQLite snapshot.

    Graph snapshot identity is not automatically tied to canonical source; do
    not promote these metrics to verified canonical coverage without that proof.
    """
    import sqlite3
    from collections import deque
    if (not isinstance(entry_points, list) or not entry_points
            or len(entry_points) > 100 or any(not isinstance(p, str) or not p.strip()
                                               for p in entry_points)
            or type(max_nodes) is not int or not 1 <= max_nodes <= 50000):
        return {"status": "invalid_limit", "graph_source_verified": False}
    path = Path(graph_db_path)
    if not path.is_file():
        return {"status": "graph_unavailable", "graph_source_verified": False}
    # An explicit digest-bound graph manifest is required before interpreting
    # the snapshot as belonging to the canonical source.
    graph_source_verified = False
    if source_zip_sha256 is not None or graph_manifest_path is not None or source_zip_path is not None:
        if (not isinstance(source_zip_sha256, str)
                or not re.fullmatch(r"[a-f0-9]{64}", source_zip_sha256)
                or not isinstance(graph_manifest_path, str)
                or not isinstance(source_zip_path, str)):

            return {"status": "invalid_identity", "graph_source_verified": False}
        try:
            manifest = json.loads(Path(graph_manifest_path).read_text(encoding="utf-8"))
            actual_source_digest = _sha256_file_streamed(Path(source_zip_path))
            if (manifest.get("schema_version") != 1
                    or manifest.get("source_zip_sha256") != source_zip_sha256
                    or actual_source_digest != source_zip_sha256
                    or manifest.get("graph_sha256") != _sha256_file_streamed(path)):
                return {"status": "graph_stale", "reason": "graph_identity_mismatch",
                        "graph_source_verified": False}
        except (OSError, ValueError, TypeError, AttributeError):
            return {"status": "graph_invalid", "graph_source_verified": False}
        graph_source_verified = True
    try:
        # Read-only connection: never mutate candidate inventory or graph.
        with sqlite3.connect(f"file:{path.resolve().as_posix()}?mode=ro", uri=True) as db:
            db.execute("PRAGMA query_only=ON")
            db.execute("SELECT src, dst, kind FROM edges LIMIT 1").fetchall()
            known = {row[0] for row in db.execute("SELECT node FROM procedures")}
            known.update(row[0] for row in db.execute("SELECT node FROM objects"))
            edges = {}
            for src, dst in db.execute("SELECT src, dst FROM edges WHERE kind='CALL'"):
                edges.setdefault(src, set()).add(dst)
    except (sqlite3.Error, OSError, ValueError):
        return {"status": "graph_invalid", "graph_source_verified": False}
    seeds = sorted(set(entry_points))
    missing_seeds = sorted(set(seeds) - known)
    if missing_seeds:
        return {"status": "unresolved", "reason": "entry_points_missing_from_graph",
                "missing_entry_points": missing_seeds,
                "graph_source_verified": graph_source_verified}
    queue = deque(seeds)
    scheduled = set(seeds)
    reached = set()
    while queue and len(reached) < max_nodes:
        node = queue.popleft()
        reached.add(node)
        for target in sorted(edges.get(node, ())):
            if target in known and target not in scheduled:
                scheduled.add(target)
                queue.append(target)
    # The remaining queue is precisely the frontier not yet visited.
    return {"status": "partial" if queue else "success",
            "entry_points": seeds, "reachable_nodes": len(reached),
            "reachable_procedures": sum(node in reached for node in known if "." in node),
            "reachable_known_entry_points": len(set(seeds) & reached),
            "entry_point_coverage_ratio": len(set(seeds) & reached) / len(seeds),
            "unresolved_graph_target_count": len({dst for src in reached
                                                   for dst in edges.get(src, ()) if dst not in known}),
            "unresolved_dynamic_calls": None,
            "dynamic_call_coverage_status": "not_measured_by_depgraph",
            "unresolved_graph_targets": sorted({dst for src in reached
                                                for dst in edges.get(src, ())
                                                if dst not in known})[:100],
            "truncated": bool(queue), "graph_source_verified": graph_source_verified,
            "coverage_class": ("source_digest_bound_dependency_graph" if graph_source_verified
                               else "unbound_dependency_graph_snapshot"),
            "runtime_verified": False}
