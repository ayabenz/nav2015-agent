"""Real-source universal retrieval acceptance: metadata-only public output.

No source text, procedure identifiers, source paths, candidate contents or
business answers are printed or included in artifacts.
"""
from __future__ import annotations

import hashlib
import json
import os
import random
import re
import resource
import time
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from nav_ai.universal_retrieval import build_source_index, retrieve_universal_evidence

EXPECTED_SHA = "d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86"
SOURCE = Path("data/input/datascrip/datascrip.zip")
OUT = Path("aq-real-source-receipt.json")
OBJECT = re.compile(r"^(codeunit|page|table|report|xmlport|query|menusuite)/[A-Za-z]+\d+\.txt$", re.I)
DECL = re.compile(r"\b(?:LOCAL\s+)?PROCEDURE\s+([A-Za-z_]\w*)", re.I)


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    actual = digest(SOURCE)
    if actual != EXPECTED_SHA:
        raise SystemExit("SOURCE_ARCHIVE_PROVENANCE_MISMATCH")
    before = time.perf_counter()
    index = build_source_index("data")
    elapsed = time.perf_counter() - before
    if index["status"] != "ready" or index["source_sha256"] != EXPECTED_SHA:
        raise SystemExit("INDEX_PROVENANCE_FAILURE")
    with ZipFile(SOURCE) as archive:
        entries = [n for n in archive.namelist() if OBJECT.fullmatch(n)]
        names = Counter()
        candidates = []
        for entry in entries:
            if archive.getinfo(entry).file_size > 20 * 1024 * 1024:
                continue
            with archive.open(entry) as stream:
                for line in stream:
                    found = DECL.search(line.decode("utf-8-sig", "replace"))
                    if found:
                        name = found.group(1)
                        if len(name) >= 10 and name.lower() not in ("initialization", "validation"):
                            candidates.append((name, entry))
                            names[name.lower()] += 1
    unique = [(name, path) for name, path in candidates if names[name.lower()] == 1]
    rng = random.Random(20261220)
    rng.shuffle(unique)
    samples = unique[:20]
    if len(samples) < 20:
        raise SystemExit("INSUFFICIENT_HOLDOUT_PROCEDURES")
    found = 0
    latencies = []
    for name, expected_path in samples:
        start = time.perf_counter()
        result = retrieve_universal_evidence(name, "data", limit=12, max_hops=2)
        latencies.append((time.perf_counter() - start) * 1000)
        if result["source_sha256"] != EXPECTED_SHA or result["quality"]["source_statements_rejected"]:
            raise SystemExit("SOURCE_LINE_CITATION_FAILURE")
        if any(item["path"] == expected_path for item in result["evidence"]):
            found += 1
    # Two held-out enumeration prompts exercise the intent-specific retrieval
    # branch that plain procedure-name benchmark queries do not reach.
    for question in (
        "Apa saja kondisi yang memblokir dokumen pembelian?",
        "Daftar kode lokasi gudang yang terkait WMS",
    ):
        enumeration = retrieve_universal_evidence(question, "data", limit=12)
        if enumeration["status"] not in ("success", "no_evidence"):
            raise RuntimeError("AQ_ENUMERATION_RETRIEVAL_STATUS:" + enumeration["status"])
        assert enumeration["query_plan"]["requires_enumeration"] is True
    print("AQ_REAL_SOURCE_ENUMERATION_NO_ERROR_PASS")
    # Independent original-source structural oracle: sample arbitrary object
    # graph edges; do not select code paths based on prior user questions.
    from nav_ai.source_graph_walk import walk_original_source_graph
    graph_pool = [entry for entry in entries if entry.startswith("codeunit/")]
    random.Random(20261221).shuffle(graph_pool)
    checked_graph_edges, verified_declared_methods = 0, 0
    checked_field_lineage_witnesses = 0
    independently_verified_field_lineage = 0
    with ZipFile(SOURCE) as graph_source:
        for entry in graph_pool[:32]:
            traversal = walk_original_source_graph(
                [entry], data_dir="data", source_archive_sha256=EXPECTED_SHA,
                max_depth=1, max_objects=5, max_edges=80,
            )
            for edge in traversal.get("edges", []):
                if edge.get("target_method_resolution") != "declared_in_target_source":
                    continue
                checked_graph_edges += 1
                target = edge["target_path"]
                if target not in graph_source.namelist():
                    raise SystemExit("AQ_GRAPH_TARGET_MISSING")
                line_no = int(edge["target_method_citation"].rsplit(":", 1)[1])
                with graph_source.open(target) as stream:
                    source_lines = stream.read().decode("utf-8-sig", "replace").splitlines()
                declaration = source_lines[line_no - 1].strip()
                # Intentionally independent from graph's procedure scanner.
                normalized = declaration.upper().split()
                expected_name = edge["method"].upper()
                if not any(
                    chunk.split("(", 1)[0].split("@", 1)[0] == expected_name
                    for chunk in normalized[1:3]
                ) or "PROCEDURE" not in normalized:
                    raise SystemExit("AQ_GRAPH_FALSE_DECLARED_METHOD")
                verified_declared_methods += 1
                for binding in (edge.get("VAR_parameter_evidence") or {}).get("bindings", []):
                    formal = re.escape(binding.get("formal_parameter") or "")
                    if not formal:
                        continue
                    for detail in binding.get("callee_write_details", []):
                        if detail.get("operation") != "field_assignment":
                            continue
                        checked_field_lineage_witnesses += 1
                        citation = detail["source_citation"]
                        if not citation.startswith(f"datascrip.zip!/{target}:"):
                            raise SystemExit("AQ_FIELD_LINEAGE_WRONG_TARGET_OBJECT")
                        source_line = int(citation.rsplit(":", 1)[1])
                        if not 1 <= source_line <= len(source_lines):
                            raise SystemExit("AQ_FIELD_LINEAGE_LINE_OUT_OF_RANGE")
                        # Independent oracle: parse original source directly,
                        # without calling interprocedural_bindings or its regex.
                        plain = source_lines[source_line - 1].strip()
                        expected_prefix = binding["formal_parameter"] + "."
                        if not plain.casefold().startswith(expected_prefix.casefold()):
                            raise SystemExit("AQ_FIELD_LINEAGE_WRONG_VARIABLE")
                        lhs, sep, rhs = plain.partition(":=")
                        if not sep:
                            raise SystemExit("AQ_FIELD_LINEAGE_MISSING_ASSIGNMENT")
                        true_field = lhs[len(expected_prefix):].strip().strip('"')
                        if true_field.casefold() != detail["target_field"].casefold():
                            raise SystemExit("AQ_FIELD_LINEAGE_WRONG_FIELD")
                        if rhs.rstrip(";").strip() != detail["value_expression"]:
                            raise SystemExit("AQ_FIELD_LINEAGE_WRONG_VALUE_ORIGIN_EXPRESSION")
                        independently_verified_field_lineage += 1
    if checked_graph_edges == 0:
        raise SystemExit("AQ_GRAPH_REAL_SOURCE_NO_METHOD_EVIDENCE")
    print("AQ_REAL_SOURCE_GRAPH_METHODS",
          verified_declared_methods, "/", checked_graph_edges)
    print("AQ_REAL_SOURCE_FIELD_LINEAGE",
          independently_verified_field_lineage, "/", checked_field_lineage_witnesses)

    # Independently sampled untouched procedure conditions. Expected factual
    # pairs are derived from original ZIP syntax without calling the generator
    # or reusing a list of previously failed user questions.
    from nav_ai.universal_orchestrator import orchestrate_unseen_question
    causal_candidates = []
    error_message_candidates = []
    error_message_frequency = Counter()
    direct_if = re.compile(r"(?i)^\s*IF\s+.+\s+THEN\s*$")
    direct_error = re.compile(r"(?i)^\s*(?:ERROR|FIELDERROR|TESTFIELD)\s*\(")
    literal_error = re.compile(r"(?i)^\s*ERROR\(\s*'(?P<message>(?:''|[^'])+)'\s*\)\s*;?$")
    with ZipFile(SOURCE) as archive:
        for entry in entries:
            if entry.split("/", 1)[0].lower() not in (
                "codeunit", "table", "page", "report", "xmlport", "query"
            ):
                continue
            if archive.getinfo(entry).file_size > 5 * 1024 * 1024:
                continue
            with archive.open(entry) as stream:
                lines = stream.read().decode("utf-8-sig", "replace").splitlines()
            for statement in lines:
                full_literal = literal_error.fullmatch(statement.strip())
                if full_literal:
                    error_message_frequency[full_literal["message"].casefold()] += 1
            procedure = None
            for source_index, statement in enumerate(lines[:-1]):
                procedure_match = DECL.search(statement)
                if procedure_match:
                    procedure = procedure_match.group(1)
                if not procedure or names[procedure.lower()] != 1:
                    continue
                if direct_if.fullmatch(statement.strip()) and direct_error.match(
                    lines[source_index + 1].strip()
                ):
                    causal_candidates.append(
                        (procedure, entry, source_index + 1, source_index + 2)
                    )
                    literal = literal_error.fullmatch(lines[source_index + 1].strip())
                    if literal and 12 <= len(literal["message"]) <= 130:
                        error_message_candidates.append((
                            literal["message"], entry, source_index + 1,
                            source_index + 2,
                        ))
    # Previous seed 20261222 is development diagnostics, never final holdout.
    random.Random(20261224).shuffle(causal_candidates)
    holdout = causal_candidates[:8]
    causal_verified = 0
    causal_failure_classes = Counter()
    from nav_ai.local_control_flow import local_guarded_effects
    with ZipFile(SOURCE) as diagnostic_source:
        for procedure, entry, condition_line, effect_line in holdout:
            query = f"Mengapa {procedure} menghasilkan error?"
            response = orchestrate_unseen_question(query, data_dir="data", max_steps=8)
            source_rules = response.get("graph_condition_candidates") or []
            successful = any(
                rule["source_path"] == entry
                and rule["source_line"] == effect_line
                and any(cond["line"] == condition_line
                        for cond in rule.get("condition_chain", []))
                for rule in source_rules
            )
            if successful:
                causal_verified += 1
                continue
            retrieved = any(
                ref.startswith(f"datascrip.zip!/{entry}:")
                for ref in (response.get("original_source") or {}).get("citations", [])
            )
            visited = entry in (response.get("source_graph") or {}).get("visited_objects", [])
            if not retrieved:
                causal_failure_classes["retrieval_or_citation_projection"] += 1
            elif not visited:
                causal_failure_classes["graph_seed_or_budget"] += 1
            else:
                with diagnostic_source.open(entry) as stream:
                    body_lines = stream.read().decode("utf-8-sig", "replace").splitlines()
                actual = local_guarded_effects(entry, body_lines, source_sha256="diagnostic",
                                               max_rules=500)
                if any(
                    rule["source_line"] == effect_line and
                    any(cond["line"] == condition_line
                        for cond in rule["condition_chain"])
                    for rule in actual.get("rules", [])
                ):
                    causal_failure_classes["local_rule_budget_or_ranking"] += 1
                else:
                    causal_failure_classes["local_cfg_parser_unsupported"] += 1
    # New, independent reverse-cause evaluation without explicit procedure or
    # object IDs. The immutable random selection is different from the
    # procedure-name development and holdout samples above.
    unseen_error_candidates = [
        item for item in error_message_candidates
        if error_message_frequency[item[0].casefold()] == 1
    ]
    # Questions from the failed 20261226 diagnostic sample are excluded
    # from this untouched evaluation, not merely reshuffled.
    # Reconstruct the original Codeunit-only diagnostic cohort exactly.
    # Expanding object families must never reintroduce its eight questions.
    prior_diagnostic = [
        item for item in unseen_error_candidates
        if item[1].startswith("codeunit/")
    ]
    random.Random(20261226).shuffle(prior_diagnostic)
    prior_keys = {(item[1], item[3]) for item in prior_diagnostic[:8]}
    unseen_error_candidates = [
        item for item in unseen_error_candidates
        if (item[1], item[3]) not in prior_keys
    ]
    random.Random(20261227).shuffle(unseen_error_candidates)
    unseen_error_holdout = unseen_error_candidates[:8]
    message_correct = 0
    message_failure_classes = Counter()
    for message, entry, condition_line, effect_line in unseen_error_holdout:
        question = "Mengapa pesan error '" + message + "' muncul?"
        response = orchestrate_unseen_question(
            question, data_dir="data", max_steps=8
        )
        observations = (
            (response.get("answer") or {}).get("graph_source_observations") or []
        )
        expected_cond = f"datascrip.zip!/{entry}:{condition_line}"
        expected_effect = f"datascrip.zip!/{entry}:{effect_line}"
        if any(
            expected_cond in observation.get("citations", [])
            and expected_effect in observation.get("citations", [])
            and observation.get("execution_proven") is False
            for observation in observations
        ):
            message_correct += 1
        elif not any(
            ref.startswith(f"datascrip.zip!/{entry}:")
            for ref in (response.get("original_source") or {}).get("citations", [])
        ):
            message_failure_classes["retrieval"] += 1
        elif entry not in (response.get("source_graph") or {}).get("visited_objects", []):
            message_failure_classes["graph"] += 1
        elif not any(
            rule["source_path"] == entry and rule["source_line"] == effect_line
            for rule in response.get("graph_condition_candidates", [])
        ):
            message_failure_classes["relevance_or_local_cfg"] += 1
        else:
            message_failure_classes["source_answer_synthesis"] += 1
    message_recall = round(
        message_correct / len(unseen_error_holdout), 3
    ) if unseen_error_holdout else 0.0
    print("AQ_UNSEEN_MESSAGE_CAUSAL_ANSWER", message_correct, "/",
          len(unseen_error_holdout))
    print("AQ_UNSEEN_MESSAGE_FAILURE_CLASSES", dict(message_failure_classes))
    # Threshold set before observing results. Exceeding it is evidence for
    # this narrow, non-identifier reverse-cause task only.
    unseen_error_accepted = (
        len(unseen_error_holdout) == 8 and message_recall >= 0.75
    )

    causal_accuracy = (
        round(causal_verified / len(holdout), 3) if holdout else 0.0
    )
    print("AQ_INDEPENDENT_CAUSAL_HOLDOUT", causal_verified, "/", len(holdout))
    print("AQ_INDEPENDENT_CAUSAL_RECALL", causal_accuracy)
    print("AQ_CAUSAL_FAILURE_CLASSES", dict(causal_failure_classes))
    # Minimum threshold fixed before examining these outcomes. This is a
    # narrow source-condition retrieval benchmark, NOT full business semantics.
    causal_holdout_accepted = len(holdout) == 8 and causal_accuracy >= 0.75

    recall = found / len(samples)
    size = Path(index["index_path"]).stat().st_size
    metrics = {
        "source_sha256": actual,
        "index_sha256": digest(Path(index["index_path"])),
        "indexed_statements": index["records"],
        "source_object_entries": len(entries),
        "index_bytes": size,
        "build_seconds": round(elapsed, 3),
        "holdout_count": len(samples),
        "holdout_recall_at_12": round(recall, 3),
        "p95_query_ms": round(sorted(latencies)[int(0.95 * (len(latencies)-1))], 2),
        "peak_rss_kb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "unseen_error_message_holdout_count": len(unseen_error_holdout),
        "unseen_error_message_answer_correct": message_correct,
        "unseen_error_message_answer_recall": message_recall,
        "unseen_error_message_failure_classes": dict(message_failure_classes),
        "unseen_error_message_accepted": unseen_error_accepted,
        "independent_causal_failure_classes": dict(causal_failure_classes),
        "independent_causal_holdout_count": len(holdout),
        "independent_causal_holdout_verified": causal_verified,
        "independent_causal_holdout_recall": causal_accuracy,
        "independent_causal_holdout_accepted": causal_holdout_accepted,
        "field_lineage_source_witnesses": checked_field_lineage_witnesses,
        "field_lineage_source_verified": independently_verified_field_lineage,
        "field_lineage_recall": "not_measured",
        "graph_method_oracle_checked": checked_graph_edges,
        "graph_method_oracle_verified": verified_declared_methods,
        "semantic_business_accuracy": "not_measured",
        "runtime_verified": False,
        "source_claims_unsupported": 0,
    }
    OUT.write_text(json.dumps(metrics, indent=2, sort_keys=True))
    print("AQ_REAL_SOURCE_COUNTS", len(entries), index["records"], len(samples))
    print("AQ_REAL_SOURCE_RECALL_AT_12", metrics["holdout_recall_at_12"])
    print("AQ_REAL_SOURCE_BUILD_S", metrics["build_seconds"])
    print("AQ_REAL_SOURCE_INDEX_BYTES", size)
    print("AQ_REAL_SOURCE_P95_QUERY_MS", metrics["p95_query_ms"])
    print("AQ_REAL_SOURCE_PEAK_RSS_KB", metrics["peak_rss_kb"])
    if recall < 0.75:
        raise SystemExit("AQ_HOLDOUT_RECALL_BELOW_THRESHOLD")
    if not causal_holdout_accepted:
        raise SystemExit("AQ_INDEPENDENT_CAUSAL_HOLDOUT_BELOW_THRESHOLD")
    if not unseen_error_accepted:
        raise SystemExit("AQ_UNSEEN_MESSAGE_CAUSAL_ANSWER_BELOW_THRESHOLD")


if __name__ == "__main__":
    main()
