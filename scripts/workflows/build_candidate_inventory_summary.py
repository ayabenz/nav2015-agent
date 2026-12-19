#!/usr/bin/env python3
"""Build a consolidated, evidence-qualified index of all candidate traces."""
from __future__ import annotations

import hashlib
import json
import os
import re
import zipfile
import time
import resource
import sys

from collections import Counter
from pathlib import Path
from typing import Any

try:
    import orjson as _orjson
except ImportError:
    _orjson = None

try:
    import ijson as _ijson
except ImportError:
    _ijson = None


def _loads_archive_json(data: bytes) -> Any:
    """Decode potentially large candidate JSON with a native parser when available."""
    return _orjson.loads(data) if _orjson is not None else json.loads(data)


def _peak_rss_mib() -> float:
    """Maximum resident memory of this process, in MiB (Linux/macOS)."""
    usage = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return usage / (1024 * 1024 if sys.platform == "darwin" else 1024)


SUMMARY_CACHE_IDENTITY = "candidate-summary-metrics-v1"
# Accept the exact previous builder source via its Git blob identity.
LEGACY_BUILDER_BLOB = "20629412d31afce119063331688d211b7ac76294"

def accepted_cache_identity(identity):
    if identity == SUMMARY_CACHE_IDENTITY:
        return True
    import subprocess
    result = subprocess.run(["git", "cat-file", "blob", LEGACY_BUILDER_BLOB], capture_output=True)
    return result.returncode == 0 and identity == hashlib.sha256(result.stdout).hexdigest()

DEFAULT_THRESHOLDS = (0.25, 0.35, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90)


def _slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._-") or "nav_process"


def _cell(value: Any) -> str:
    return str(value if value is not None else "").replace("|", "\\|").replace("\n", " ")


def similarity_components(
    candidate_nodes: list[str],
    similarities: list[dict[str, Any]],
    thresholds: tuple[float, ...] = DEFAULT_THRESHOLDS,
) -> list[dict[str, Any]]:
    """Measure connected-component sensitivity without asserting process boundaries."""
    node_set = set(candidate_nodes)
    results = []
    for threshold in thresholds:
        parent = {node: node for node in candidate_nodes}

        def find(node: str) -> str:
            while parent[node] != node:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        edge_count = 0
        for edge in similarities:
            left, right = str(edge.get("left", "")), str(edge.get("right", ""))
            if left not in node_set or right not in node_set:
                continue
            try:
                score = float(edge.get("jaccard_similarity", 0.0))
            except (TypeError, ValueError):
                continue
            if score < threshold:
                continue
            edge_count += 1
            left_root, right_root = find(left), find(right)
            if left_root != right_root:
                parent[right_root] = left_root

        groups: dict[str, list[str]] = {}
        for node in candidate_nodes:
            groups.setdefault(find(node), []).append(node)
        sizes = sorted((len(members) for members in groups.values()), reverse=True)
        non_singletons = [size for size in sizes if size >= 2]
        results.append({
            "threshold": threshold,
            "pairwise_edge_count": edge_count,
            "component_count": len(groups),
            "cluster_count": len(non_singletons),
            "clustered_candidate_count": sum(non_singletons),
            "largest_component_size": max(sizes, default=0),
            "largest_component_sizes": sizes[:10],
        })
    return results


def similarity_clusters(
    candidate_nodes: list[str],
    similarities: list[dict[str, Any]],
    threshold: float,
) -> list[dict[str, Any]]:
    """Return deterministic non-singleton connected components at one threshold."""
    node_set = set(candidate_nodes)
    parent = {node: node for node in candidate_nodes}

    def find(node: str) -> str:
        while parent[node] != node:
            parent[node] = parent[parent[node]]
            node = parent[node]
        return node

    for edge in similarities:
        left, right = str(edge.get("left", "")), str(edge.get("right", ""))
        if left not in node_set or right not in node_set:
            continue
        try:
            score = float(edge.get("jaccard_similarity", 0.0))
        except (TypeError, ValueError):
            continue
        if score >= threshold:
            left_root, right_root = find(left), find(right)
            if left_root != right_root:
                parent[right_root] = left_root

    groups: dict[str, list[str]] = {}
    for node in candidate_nodes:
        groups.setdefault(find(node), []).append(node)
    clusters = [
        {"members": sorted(members)}
        for members in groups.values()
        if len(members) >= 2
    ]
    return sorted(
        clusters,
        key=lambda item: (-len(item["members"]), item["members"][0]),
    )


def _read_trace(candidate_zip: Path, candidate_id: str, *, opened=None) -> dict[str, Any]:
    from contextlib import nullcontext
    with (nullcontext(opened) if opened is not None else zipfile.ZipFile(candidate_zip)) as archive:
        matches = [
            name for name in archive.namelist()
            if not name.endswith("/") and name.endswith("process_inventory.json")
        ]
        if len(matches) != 1:
            raise ValueError(
                f"{candidate_id}: expected one process_inventory.json in {candidate_zip}; "
                f"found {len(matches)}"
            )
        payload = _loads_archive_json(archive.read(matches[0]))
        traces = payload.get("traces", {})
        trace = traces.get(candidate_id)
        if trace is None:
            for key, value in traces.items():
                if str(key).casefold() == candidate_id.casefold():
                    trace = value
                    break
        if not isinstance(trace, dict):
            raise ValueError(f"{candidate_id}: trace entry is missing from {candidate_zip}")
        metadata_names = [
            name for name in archive.namelist()
            if not name.endswith("/") and name.endswith("candidate_metadata.json")
        ]
        if len(metadata_names) == 1:
            metadata = _loads_archive_json(archive.read(metadata_names[0]))
            metadata_id = metadata.get("candidate_id")
            if metadata_id and str(metadata_id).casefold() != candidate_id.casefold():
                raise ValueError(
                    f"{candidate_id}: candidate ZIP metadata identifies {metadata_id}"
                )
        return trace




def _read_candidate_detail(candidate_zip: Path, candidate_id: str, *, opened=None) -> dict[str, Any]:
    """Read the detailed per-object trace JSON from a candidate ZIP."""
    expected = f"objects/{_slug(candidate_id)}.json"
    from contextlib import nullcontext
    with (nullcontext(opened) if opened is not None else zipfile.ZipFile(candidate_zip)) as archive:
        if expected not in archive.namelist():
            raise ValueError(f"{candidate_id}: detailed trace JSON is missing ({expected})")
        detail = _loads_archive_json(archive.read(expected))
    if not isinstance(detail, dict):
        raise ValueError(f"{candidate_id}: detailed trace JSON is not an object")
    return detail


def _walk_condition_nodes(value: Any):
    if isinstance(value, list):
        for child in value:
            yield from _walk_condition_nodes(child)
    elif isinstance(value, dict):
        if value.get("type") in {"if", "case"}:
            yield value
        for child in value.values():
            if isinstance(child, (dict, list)):
                yield from _walk_condition_nodes(child)


def _accumulate_procedure_metrics(procedure: dict[str, Any], metrics: dict[str, Any]) -> None:
    analysis = procedure.get("condition_analysis") or {}
    if analysis.get("status") == "analyzed":
        metrics["procedures_with_condition_analysis"] += 1
    for node in _walk_condition_nodes(analysis.get("nodes", [])):
        kind = str(node.get("type"))
        metrics["if_node_count" if kind == "if" else "case_node_count"] += 1
        resolution_key = "condition_resolution" if kind == "if" else "expression_resolution"
        resolution = node.get(resolution_key) or {}
        for reference in resolution.get("field_references", []):
            state = str(reference.get("resolution") or "unknown")
            metrics["field_reference_resolution_counts"][state] += 1
            field_key = (
                str(reference.get("table_id") or "unresolved"),
                str(reference.get("table_name") or "unknown"),
                str(reference.get("field") or "unknown"),
            )
            metrics["field_references"][field_key] += 1
        for option in resolution.get("option_members", []):
            state = str(option.get("resolution") or "unknown")
            metrics["option_member_resolution_counts"][state] += 1
            metrics["option_allowed_value_count"] += len(option.get("allowed_values", []))


def _accumulate_condition_metrics(detail: dict[str, Any], metrics: dict[str, Any]) -> None:
    metrics["call_graph_candidate_count"] += 1
    metrics["procedure_count"] += int(detail.get("procedure_count") or 0)
    metrics["condition_analysis_count"] += int(detail.get("condition_analysis_count") or 0)
    for effect, count in ((detail.get("process_summary") or {}).get("branch_effect_counts") or {}).items():
        metrics["branch_effect_counts"][str(effect)] += int(count or 0)
    for procedure in detail.get("procedures", []):
        _accumulate_procedure_metrics(procedure, metrics)


def _accumulate_condition_metrics_stream(archive: zipfile.ZipFile, candidate_id: str, metrics: dict[str, Any]) -> None:
    """Read one procedure at a time, never materialize a multi-GiB detailed trace.

    Each JSON reader is bounded to one scalar/subtree and shares the same
    authenticated ZIP member. This preserves the original counters and rejects
    missing/invalid data rather than publishing a partial summary.
    """
    if _ijson is None:
        raise RuntimeError("ijson is required for bounded-memory Hardened aggregate; refusing full JSON allocation")
    expected = f"objects/{_slug(candidate_id)}.json"
    if expected not in archive.namelist():
        raise ValueError(f"{candidate_id}: detailed trace JSON is missing ({expected})")
    metrics["call_graph_candidate_count"] += 1
    for key in ("procedure_count", "condition_analysis_count"):
        with archive.open(expected) as stream:
            values = list(_ijson.items(stream, key))
        if len(values) > 1:
            raise ValueError(f"{candidate_id}: multiple {key} values")
        metrics[key] += int(values[0] or 0) if values else 0
    with archive.open(expected) as stream:
        values = list(_ijson.items(stream, "process_summary.branch_effect_counts"))
    if len(values) > 1:
        raise ValueError(f"{candidate_id}: multiple process_summary.branch_effect_counts values")
    for effect, count in (values[0] if values else {}).items():
        metrics["branch_effect_counts"][str(effect)] += int(count or 0)
    count = 0
    with archive.open(expected) as stream:
        for procedure in _ijson.items(stream, "procedures.item"):
            if not isinstance(procedure, dict):
                raise ValueError(f"{candidate_id}: expected procedure object")
            _accumulate_procedure_metrics(procedure, metrics)
            count += 1
    print(f"[summary stream] candidate={candidate_id} procedures={count}", flush=True)


def _load_worker_aggregate_metrics(
    path: Path, candidate_id: str, zip_sha256: str,
    global_fingerprint: str, analysis_fingerprint: str,
    expected_fields: dict[str, Any],
) -> dict[str, Any]:
    """Consume authenticated Worker receipt; refuse stale or incomplete counters."""
    receipt = _loads_archive_json(path.read_bytes())
    identity = {
        "schema": "nav-worker-aggregate-metrics-v1",
        "candidate_id": candidate_id,
        "candidate_zip_sha256": zip_sha256,
        "global_analysis_fingerprint": global_fingerprint,
        "analysis_fingerprint": analysis_fingerprint,
    }
    if not isinstance(receipt, dict) or any(receipt.get(k) != v for k, v in identity.items()):
        raise ValueError(f"{candidate_id}: Worker metric identity/fingerprint/ZIP SHA mismatch")
    if not re.fullmatch(r"[0-9a-f]{64}", str(receipt.get("sqlite_sha256", ""))):
        raise ValueError(f"{candidate_id}: missing canonical Worker SQLite SHA256")
    metrics = receipt.get("metrics")
    if not isinstance(metrics, dict) or set(metrics) != set(expected_fields):
        raise ValueError(f"{candidate_id}: Worker metric keys incomplete")
    for name, template in expected_fields.items():
        value = metrics[name]
        if isinstance(template, Counter):
            if not isinstance(value, list):
                raise ValueError(f"{candidate_id}: {name} must be counter entries")
            keys = set()
            for pair in value:
                if not isinstance(pair, list) or len(pair) != 2:
                    raise ValueError(f"{candidate_id}: malformed {name} entry")
                key, count = pair
                if isinstance(key, list):
                    if not all(isinstance(part, str) for part in key):
                        raise ValueError(f"{candidate_id}: invalid {name} compound key")
                    identity_key = tuple(key)
                elif isinstance(key, str):
                    identity_key = key
                else:
                    raise ValueError(f"{candidate_id}: invalid {name} key")
                if identity_key in keys or type(count) is not int or count < 0:
                    raise ValueError(f"{candidate_id}: duplicate/invalid {name} count")
                keys.add(identity_key)
        elif type(value) is not int or value < 0:
            raise ValueError(f"{candidate_id}: invalid {name} scalar")
    return metrics


def _empty_condition_metrics() -> dict[str, Any]:
    return {
        "call_graph_candidate_count": 0,
        "procedure_count": 0,
        "condition_analysis_count": 0,
        "procedures_with_condition_analysis": 0,
        "if_node_count": 0,
        "case_node_count": 0,
        "field_reference_resolution_counts": Counter(),
        "field_references": Counter(),
        "option_member_resolution_counts": Counter(),
        "option_allowed_value_count": 0,
        "branch_effect_counts": Counter(),
    }


def calculate_worker_summary_metrics(candidate_id: str, trace: dict[str, Any], detail_path: Path) -> dict[str, Any]:
    """Compute immutable candidate summary values without reopening the finished ZIP.

    The same condition metric accumulator is used by the Aggregate fallback.
    This receipt is only trusted after its containing worker artifact and matching
    candidate ZIP SHA-256 have been validated by Aggregate.
    """
    metrics = _empty_condition_metrics()
    if trace.get("analysis_kind") == "call_graph":
        native_path = detail_path.with_suffix(".sqlite")
        if native_path.is_file():
            if __package__:
                from .native_candidate_sqlite import field_value, iter_members
            else:
                from native_candidate_sqlite import field_value, iter_members
            import sqlite3
            with sqlite3.connect(native_path.resolve().as_uri()+"?mode=ro", uri=True) as db:
                detail = {key: field_value(db, key) for key in ("procedure_count", "condition_analysis_count", "process_summary")}
                detail["procedures"] = (value for _, value in iter_members(db, "procedures"))
                _accumulate_condition_metrics(detail, metrics)
            detail = None
        else:
            detail = _loads_archive_json(detail_path.read_bytes())
        if detail is not None:
            if not isinstance(detail, dict):
                raise ValueError(f"{candidate_id}: detail JSON is not an object")
            _accumulate_condition_metrics(detail, metrics)
    return {
        "schema_version": 1,
        "candidate_id": candidate_id,
        "trace": {name: trace.get(name) for name in ("status", "analysis_kind", "evidence_class")},
        "metrics": {
            name: list(value.items()) if isinstance(value, Counter) else value
            for name, value in metrics.items()
        },
    }

def _top_tables(candidates: list[dict[str, Any]], member_ids: list[str]) -> list[dict[str, Any]]:
    members = set(member_ids)
    counts: Counter[str] = Counter()
    names: dict[str, str] = {}
    for candidate in candidates:
        if candidate["object"] not in members:
            continue
        for table in candidate.get("tables", []):
            table_id = str(table.get("table") or "")
            if not table_id:
                continue
            counts[table_id] += 1
            if table.get("name"):
                names[table_id] = str(table["name"])
    return [
        {"table": table_id, "name": names.get(table_id, "unknown"), "candidate_count": count}
        for table_id, count in counts.most_common(20)
    ]


def build_inventory_summary(
    global_analysis_dir: Path,
    candidate_manifest_path: Path,
    candidate_results_dir: Path,
    output_dir: Path,
    *,
    verified_worker_metrics: dict[str, Any] | None = None,
) -> dict[str, Any]:
    global_manifest_path = global_analysis_dir / "manifest.json"
    catalog_path = global_analysis_dir / "candidate_catalog.json"
    if not global_manifest_path.is_file() or not catalog_path.is_file():
        raise FileNotFoundError("Verified Global Analysis manifest/catalog are required")

    global_manifest = json.loads(global_manifest_path.read_text(encoding="utf-8"))
    catalog_digest = hashlib.sha256(catalog_path.read_bytes()).hexdigest()
    expected_digest = global_manifest.get("files", {}).get("candidate_catalog.json")
    if global_manifest.get("complete") is not True or catalog_digest != expected_digest:
        raise ValueError("Global Analysis candidate catalog is incomplete or checksum-invalid")

    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    manifest = json.loads(candidate_manifest_path.read_text(encoding="utf-8"))
    fingerprint = str(manifest.get("global_analysis_fingerprint") or "")
    if not fingerprint or fingerprint != str(global_manifest.get("global_analysis_fingerprint") or global_manifest.get("source_fingerprint") or ""):
        raise ValueError("Candidate manifest and Global Analysis fingerprints do not match")

    catalog_candidates = catalog.get("candidates", [])
    manifest_candidates = manifest.get("candidates", {})
    catalog_by_id = {str(item["object"]): item for item in catalog_candidates}
    if len(catalog_by_id) != len(catalog_candidates):
        raise ValueError("Global Analysis candidate catalog contains duplicate object IDs")
    if set(catalog_by_id) != set(manifest_candidates):
        missing_catalog = sorted(set(manifest_candidates) - set(catalog_by_id))
        missing_manifest = sorted(set(catalog_by_id) - set(manifest_candidates))
        raise ValueError(
            "Candidate coverage mismatch; "
            f"missing_catalog={missing_catalog[:10]}, missing_manifest={missing_manifest[:10]}"
        )
    total = int(manifest.get("total_candidate_count", 0))
    if total != len(catalog_candidates) or total != len(manifest_candidates):
        raise ValueError(
            f"Candidate total mismatch: manifest={total}, catalog={len(catalog_candidates)}"
        )

    started = time.monotonic()
    available_zips = (
        list(candidate_results_dir.rglob("*.zip"))
        if candidate_results_dir.is_dir()
        else []
    )
    zip_index: dict[str, list[Path]] = {}
    for path in available_zips:
        zip_index.setdefault(path.name, []).append(path)
    cache_path = output_dir / "candidate_summary_cache.json"
    cache_identity = SUMMARY_CACHE_IDENTITY
    cache = {}
    if cache_path.is_file():
        try:
            cache = _loads_archive_json(cache_path.read_bytes())
        except (ValueError, OSError):
            pass
    if not accepted_cache_identity(cache.get("identity")):
        cache = {}
    previous_metrics = cache.get("metrics", {})
    next_metrics = {}
    hits = 0
    if len(available_zips) < total and not all(
        zip_index.get(f"{_slug(cid)}.zip") or (
            record.get("zip_sha256") and previous_metrics.get(cid, {}).get("sha256") == record.get("zip_sha256")
        ) for cid, record in manifest_candidates.items()
    ):
        json_path = output_dir / "candidate_inventory_summary.json"
        markdown_path = output_dir / "candidate_inventory_summary.md"
        if not json_path.is_file() or not markdown_path.is_file():
            raise ValueError(
                "Candidate ZIP coverage is incomplete and no prior consolidated "
                "summary exists for safe reuse"
            )
        previous = json.loads(json_path.read_text(encoding="utf-8"))
        if (
            previous.get("schema_version") != 2
            or previous.get("global_analysis_fingerprint") != fingerprint
            or previous.get("analysis_fingerprint") != manifest.get("analysis_fingerprint")
            or int(previous.get("total_candidate_count", -1)) != total
            or int(previous.get("completed_candidate_count", -1)) != total
            or int(previous.get("remaining_candidate_count", -1)) != 0
        ):
            raise ValueError(
                "Candidate ZIP coverage is incomplete and the prior summary "
                "does not match the complete current fingerprints/coverage"
            )
        previous_rows = previous.get("candidates", [])
        previous_by_id = {
            str(item.get("object")): item
            for item in previous_rows
            if isinstance(item, dict) and item.get("object") is not None
        }
        if len(previous_by_id) != len(previous_rows) or set(previous_by_id) != set(catalog_by_id):
            raise ValueError(
                "Prior consolidated summary candidate coverage does not match "
                "the current Global Analysis catalog"
            )
        for candidate_id, record in manifest_candidates.items():
            row = previous_by_id[candidate_id]
            if record.get("status") != "completed":
                raise ValueError(
                    f"{candidate_id}: candidate registry is not completed; "
                    "cannot reuse the prior summary"
                )
            if (
                str(row.get("trace_status") or "unknown")
                != str(record.get("trace_status") or "unknown")
                or row.get("report") != record.get("report")
            ):
                raise ValueError(
                    f"{candidate_id}: prior summary does not match the candidate registry"
                )
            report = Path(str(row.get("report") or ""))
            if report.is_absolute() or ".." in report.parts or not (output_dir / report).is_file():
                raise ValueError(
                    f"{candidate_id}: prior summary report is missing or unsafe"
                )

            # ZIPs may be absent for registry-backed candidates, but any ZIP
            # that is present must be unique and agree with the same registry.
            candidate_matches = zip_index.get(f"{_slug(candidate_id)}.zip", [])
            if len(candidate_matches) > 1:
                raise ValueError(
                    f"{candidate_id}: expected at most one reusable/current candidate ZIP; "
                    f"found {len(candidate_matches)}"
                )
            if candidate_matches:
                trace = _read_trace(candidate_matches[0], candidate_id)
                zip_status = str(trace.get("status") or "unknown")
                registry_status = str(record.get("trace_status") or "unknown")
                if zip_status != registry_status:
                    raise ValueError(
                        f"{candidate_id}: ZIP trace status {zip_status} does not match "
                        f"candidate registry status {registry_status}"
                    )
        # Legacy compatibility is limited to registries without per-result provenance.
        # Modern registries must supply all ZIPs until digest-backed reuse is available.
        if any(record.get("completed_run_id") for record in manifest_candidates.values()):
            raise ValueError("Candidate ZIP coverage is incomplete for provenance-aware registry")
        previous["source_sha"] = manifest.get("source_sha")
        json_path.write_text(
            json.dumps(previous, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(
            "Reused the existing consolidated summary because candidate ZIP coverage "
            "is incomplete; fingerprints, 100% candidate coverage, registry statuses, "
            "report files, and every ZIP that was present were verified.",
            flush=True,
        )
        return previous

    rows: list[dict[str, Any]] = []
    trace_statuses: Counter[str] = Counter()
    analysis_kinds: Counter[str] = Counter()
    evidence_classes: Counter[str] = Counter()
    condition_metrics: dict[str, Any] = {
        "call_graph_candidate_count": 0,
        "procedure_count": 0,
        "condition_analysis_count": 0,
        "procedures_with_condition_analysis": 0,
        "if_node_count": 0,
        "case_node_count": 0,
        "field_reference_resolution_counts": Counter(),
        "field_references": Counter(),
        "option_member_resolution_counts": Counter(),
        "option_allowed_value_count": 0,
        "branch_effect_counts": Counter(),
    }
    mismatches: list[str] = []
    # Avoid concurrent decompression / JSON allocations across huge candidate
    # artifacts. One streaming procedure is retained at a time in a stable order.
    def load_candidate(candidate_id: str):
        phase = time.monotonic()
        timings = {}
        candidate = catalog_by_id[candidate_id]
        record = manifest_candidates[candidate_id]
        if record.get("status") != "completed":
            raise ValueError(f"{candidate_id}: candidate registry status is not completed")
        candidate_slug = _slug(candidate_id)
        zip_matches = zip_index.get(f"{candidate_slug}.zip", [])
        if len(zip_matches) > 1 or (not zip_matches and not record.get("zip_sha256")):
            raise ValueError(
                f"{candidate_id}: expected one reusable/current candidate ZIP; "
                f"found {len(zip_matches)}"
            )
        if zip_matches:
            digest = hashlib.sha256()
            with zip_matches[0].open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            key = digest.hexdigest()
            if record.get("zip_sha256") and record["zip_sha256"] != key:
                raise ValueError(f"{candidate_id}: registry ZIP checksum mismatch")
        else:
            key = record["zip_sha256"]
        timings["checksum"] = time.monotonic() - phase
        cached = previous_metrics.get(candidate_id, {})
        if cached.get("sha256") == key:
            trace = cached["trace"]
            local_metrics = cached["metrics"]
            cache_hit = True
        elif verified_worker_metrics is not None and candidate_id in verified_worker_metrics:
            receipt = verified_worker_metrics[candidate_id]
            metric_data = receipt.get("summary_metrics") if isinstance(receipt, dict) else None
            if (not isinstance(receipt, dict) or receipt.get("zip_sha256") != key
                    or not isinstance(metric_data, dict)
                    or metric_data.get("schema_version") != 1
                    or metric_data.get("candidate_id") != candidate_id
                    or not isinstance(metric_data.get("trace"), dict)
                    or not isinstance(metric_data.get("metrics"), dict)
                    or set(metric_data["metrics"]) != set(condition_metrics)):
                raise ValueError(f"{candidate_id}: incompatible SHA-bound worker summary metrics")
            for field, template in condition_metrics.items():
                value = metric_data["metrics"][field]
                if isinstance(template, Counter):
                    if not isinstance(value, list):
                        raise ValueError(f"{candidate_id}: worker summary counter invalid: {field}")
                elif type(value) is not int or value < 0:
                    raise ValueError(f"{candidate_id}: worker summary scalar invalid: {field}")
            trace = metric_data["trace"]
            local_metrics = metric_data["metrics"]
            cache_hit = False
            print(f"[summary worker receipt] verified ZIP digest and native summary: {candidate_id}", flush=True)
        else:
            cache_hit = False
            if not zip_matches:
                raise ValueError(f"{candidate_id}: missing ZIP for cache miss")
            local_metrics = {
                name: Counter() if isinstance(value, Counter) else 0
                for name, value in condition_metrics.items()
            }
            with zipfile.ZipFile(zip_matches[0]) as archive:
                phase = time.monotonic()
                trace = _read_trace(zip_matches[0], candidate_id, opened=archive)
                timings["trace_read"] = time.monotonic() - phase
                if trace.get("analysis_kind") == "call_graph":
                    phase = time.monotonic()
                    # Benchmark-only selector. Production keeps bounded-memory streaming.
                    # The full-object path is the legacy orjson algorithm and must
                    # not be enabled outside isolated performance experiments.
                    parser = os.environ.get("NAV_SUMMARY_BENCHMARK_PARSER", "ijson")
                    if parser == "orjson":
                        if _orjson is None:
                            raise RuntimeError("orjson is unavailable")
                        # Deliberately reject unsafe full-object allocation. This
                        # experiment must not reproduce the OOM on large traces.
                        member = archive.getinfo(f"objects/{candidate_slug}.json")
                        ceiling = int(os.environ.get("NAV_ORJSON_MAX_DETAIL_BYTES", str(16 * 1024 * 1024)))
                        if member.file_size > ceiling:
                            raise RuntimeError(
                                f"{candidate_id}: orjson full-object benchmark unsafe: "
                                f"detail_json_bytes={member.file_size} > ceiling={ceiling}. "
                                "Use hybrid benchmark or streaming ijson."
                            )
                        detail = _read_candidate_detail(zip_matches[0], candidate_id, opened=archive)
                        _accumulate_condition_metrics(detail, local_metrics)
                        del detail
                    elif parser == "hybrid":
                        member = archive.getinfo(f"objects/{candidate_slug}.json")
                        ceiling = int(os.environ.get("NAV_ORJSON_MAX_DETAIL_BYTES", str(16 * 1024 * 1024)))
                        if member.file_size <= ceiling:
                            if _orjson is None:
                                raise RuntimeError("orjson is unavailable")
                            detail = _read_candidate_detail(zip_matches[0], candidate_id, opened=archive)
                            _accumulate_condition_metrics(detail, local_metrics)
                            del detail
                            print(f"[summary hybrid] orjson candidate={candidate_id} bytes={member.file_size}", flush=True)
                        else:
                            _accumulate_condition_metrics_stream(archive, candidate_id, local_metrics)
                            print(f"[summary hybrid] ijson candidate={candidate_id} bytes={member.file_size}", flush=True)
                    else:
                        worker_metrics = os.environ.get("NAV_SUMMARY_WORKER_METRICS", "false").lower() == "true"
                        worker_path = Path(os.environ.get("NAV_WORKER_METRICS_DIR", "candidate-metrics")) / (candidate_slug + ".json")
                        if worker_metrics and worker_path.is_file():
                            local_metrics = _load_worker_aggregate_metrics(
                                worker_path, candidate_id, key, fingerprint,
                                str(manifest.get("analysis_fingerprint") or ""), condition_metrics,
                            )
                            print(f"[summary worker metrics] verified candidate={candidate_id}", flush=True)
                        elif worker_metrics:
                            if ("current-run" in zip_matches[0].parts
                                    and not os.environ.get("CANDIDATE_ARTIFACT_RUN_ID")):
                                raise ValueError(f"{candidate_id}: missing current-run Worker metrics; refusing incomplete publication")
                            _accumulate_condition_metrics_stream(archive, candidate_id, local_metrics)
                            print(f"[summary legacy] verified ZIP streaming: {candidate_id}", flush=True)
                        else:
                            worker_sqlite = os.environ.get("NAV_SUMMARY_WORKER_SQLITE", "false").lower() == "true"
                            worker_root = Path(os.environ.get("NAV_WORKER_SQLITE_DIR", "candidate-sqlite"))
                            if worker_sqlite and (worker_root / candidate_slug).exists():
                                # Use persistent, immutable Worker artifact, never build SQLite here.
                                from sqlite_summary_integration import metrics_from_verified_sqlite
                                local_metrics = metrics_from_verified_sqlite(
                                    candidate_id, key, worker_root, sys.modules[__name__],
                                    global_fingerprint=fingerprint,
                                    analysis_fingerprint=str(manifest.get("analysis_fingerprint") or ""))
                                print(f"[summary worker sqlite] verified candidate={candidate_id}", flush=True)
                            elif worker_sqlite:
                                # Old manifests created before worker SQLite rollout retain their
                                # verified original ZIP. Do not regenerate SQLite in Aggregate.
                                if any("current-run" in match.parts for match in zip_matches):
                                    raise ValueError(f"{candidate_id}: missing required current-run Worker SQLite artifact")
                                print(f"[summary legacy] immutable ZIP streaming (no worker SQLite): {candidate_id}", flush=True)
                                _accumulate_condition_metrics_stream(archive, candidate_id, local_metrics)
                            elif os.environ.get("NAV_SUMMARY_DIRECT_SQLITE", "false").lower() == "true":
                                from sqlite_summary_integration import metrics_from_fresh_sqlite
                                local_metrics = metrics_from_fresh_sqlite(
                                    candidate_id, key, zip_matches[0], sys.modules[__name__],
                                    global_fingerprint=fingerprint,
                                    analysis_fingerprint=str(manifest.get("analysis_fingerprint") or ""),
                                    original_candidate_run_id=int(record.get("completed_run_id") or 0),
                                )
                                print(f"[summary sqlite direct] verified candidate={candidate_id}", flush=True)
                            else:
                                _accumulate_condition_metrics_stream(archive, candidate_id, local_metrics)
                    timings["detail_stream_and_metrics"] = time.monotonic() - phase
            local_metrics = {
                name: list(value.items()) if isinstance(value, Counter) else value
                for name, value in local_metrics.items()
            }
            trace = {name: trace.get(name) for name in ("status", "analysis_kind", "evidence_class")}
    
        return key, trace, local_metrics, cache_hit, timings

    ordered_ids = sorted(catalog_by_id, key=lambda value: value.casefold())
    profile = Counter()
    fold_started = time.monotonic()
    for candidate_id in ordered_ids:
        key, trace, local_metrics, cache_hit, timings = load_candidate(candidate_id)

        candidate = catalog_by_id[candidate_id]
        record = manifest_candidates[candidate_id]
        profile.update(timings)
        hits += int(cache_hit)
        next_metrics[candidate_id] = {"sha256": key, "trace": trace, "metrics": local_metrics}
        trace_status = str(trace.get("status") or "unknown")
        manifest_trace_status = str(record.get("trace_status") or "unknown")
        if trace_status != manifest_trace_status:
            mismatches.append(
                f"{candidate_id}: ZIP trace={trace_status}, manifest={manifest_trace_status}"
            )
        analysis_kind = str(trace.get("analysis_kind") or "not_specified")
        evidence_class = str(trace.get("evidence_class") or "not_specified")
        trace_statuses[trace_status] += 1
        analysis_kinds[analysis_kind] += 1
        evidence_classes[evidence_class] += 1
        for name, value in local_metrics.items():
            if isinstance(condition_metrics[name], Counter):
                for field, count in value:
                    condition_metrics[name][tuple(field) if isinstance(field, list) else field] += count
            else:
                condition_metrics[name] += value

        classification = candidate.get("domain_classification") or {}
        operational = classification.get("operational_profile") or {}
        rows.append({
            "object": candidate_id,
            "name": candidate.get("name"),
            "type": candidate.get("type"),
            "origin": candidate.get("origin"),
            "score": candidate.get("score"),
            "domain": classification.get("primary_domain") or "unclassified",
            "domain_confidence": classification.get("confidence") or "unknown",
            "role_hint": operational.get("role_hint") or "undetermined",
            "indexed_procedure_count": int(candidate.get("procedure_count") or 0),
            "reachable_procedure_count": int(candidate.get("reachable_procedure_count") or 0),
            "trace_procedure_count": int(record.get("procedure_count") or 0),
            "table_count": len(candidate.get("table_ids", [])),
            "truncated": bool(candidate.get("truncated", False)),
            "unresolved_call_target_count": len(candidate.get("unresolved_call_targets", [])),
            "trace_status": trace_status,
            "analysis_kind": analysis_kind,
            "evidence_class": evidence_class,
            "report": record.get("report"),
        })

    if mismatches:
        raise ValueError("Candidate trace/manifest status mismatches: " + "; ".join(mismatches[:10]))

    by_type = Counter(row["type"] for row in rows)
    by_origin = Counter(row["origin"] for row in rows)
    by_domain = Counter(row["domain"] for row in rows)
    by_role = Counter(row["role_hint"] for row in rows)
    by_status = Counter(row["trace_status"] for row in rows)
    zero_indexed = sum(row["indexed_procedure_count"] == 0 for row in rows)
    zero_reachable = sum(row["reachable_procedure_count"] == 0 for row in rows)
    zero_trace = sum(row["trace_procedure_count"] == 0 for row in rows)
    truncated = sum(row["truncated"] for row in rows)
    unresolved_calls = sum(row["unresolved_call_target_count"] for row in rows)

    candidate_nodes = [str(item["object"]) for item in catalog_candidates]
    similarities = catalog.get("similarities", [])
    default_threshold = 0.50
    print(f"[summary profile] candidate phase wall={time.monotonic()-fold_started:.3f}s worker cumulative={dict(profile)}", flush=True)
    cluster_started = time.monotonic()
    cluster_cache = cache.get("clusters", {})
    if cluster_cache.get("catalog_sha256") == catalog_digest:
        sensitivity = cluster_cache["sensitivity"]
        stored_clusters = cluster_cache["stored_clusters"]
    else:
        sensitivity = similarity_components(candidate_nodes, similarities)
        stored_clusters = similarity_clusters(candidate_nodes, similarities, default_threshold)
    cluster_cache = {"catalog_sha256": catalog_digest, "sensitivity": sensitivity,
                     "stored_clusters": stored_clusters}
    print(f"[summary profile] cluster phase wall={time.monotonic()-cluster_started:.3f}s", flush=True)
    output_started = time.monotonic()
    largest_cluster = max(stored_clusters, key=lambda item: len(item.get("members", [])), default={})
    largest_members = [str(item) for item in largest_cluster.get("members", [])]
    shared_tables = _top_tables(catalog_candidates, largest_members)

    ranked = sorted(
        rows,
        key=lambda row: (-int(row["score"] or 0), row["object"].casefold()),
    )
    conditional_logic = {
        "call_graph_candidate_count": condition_metrics["call_graph_candidate_count"],
        "procedure_count": condition_metrics["procedure_count"],
        "condition_analysis_count": condition_metrics["condition_analysis_count"],
        "procedures_with_condition_analysis": condition_metrics["procedures_with_condition_analysis"],
        "if_node_count": condition_metrics["if_node_count"],
        "case_node_count": condition_metrics["case_node_count"],
        "field_reference_resolution_counts": dict(sorted(condition_metrics["field_reference_resolution_counts"].items())),
        "field_references": [
            {"table_id": key[0], "table_name": key[1], "field": key[2], "reference_count": count}
            for key, count in condition_metrics["field_references"].most_common(30)
        ],
        "option_member_resolution_counts": dict(sorted(condition_metrics["option_member_resolution_counts"].items())),
        "option_allowed_value_count": condition_metrics["option_allowed_value_count"],
        "branch_effect_counts": dict(sorted(condition_metrics["branch_effect_counts"].items())),
        "runtime_evaluated": False,
    }
    summary = {
        "schema_version": 2,
        "company": "PT DATASCRIP",
        "global_analysis_fingerprint": fingerprint,
        "source_sha": manifest.get("source_sha"),
        "analysis_fingerprint": manifest.get("analysis_fingerprint"),
        "total_candidate_count": total,
        "completed_candidate_count": int(manifest.get("completed_candidate_count", 0)),
        "remaining_candidate_count": int(manifest.get("remaining_candidate_count", 0)),
        "trace_status_counts": dict(sorted(by_status.items())),
        "analysis_kind_counts": dict(sorted(analysis_kinds.items())),
        "evidence_class_counts": dict(sorted(evidence_classes.items())),
        "candidate_type_counts": dict(sorted(by_type.items())),
        "candidate_origin_counts": dict(sorted(by_origin.items())),
        "domain_hint_counts": dict(sorted(by_domain.items())),
        "role_hint_counts": dict(sorted(by_role.items())),
        "conditional_logic": conditional_logic,
        "quality": {
            "indexed_procedure_count_zero": zero_indexed,
            "reachable_procedure_count_zero": zero_reachable,
            "trace_procedure_count_zero": zero_trace,
            "truncated_candidate_count": truncated,
            "unresolved_call_target_count": unresolved_calls,
            "trace_manifest_mismatch_count": len(mismatches),
        },
        "cluster_analysis": {
            "method": "connected components of pairwise Jaccard similarity between bounded CALL-reachable Table sets",
            "catalog_similarity_floor": float(catalog.get("min_similarity", 0.25)),
            "default_threshold": default_threshold,
            "threshold_rationale": "0.50 balances broad related-candidate grouping against transitive over-merging seen at lower thresholds.",
            "default_cluster_count": len(stored_clusters),
            "default_largest_cluster_size": len(largest_members),
            "default_largest_cluster_members_sample": largest_members[:20],
            "default_largest_cluster_shared_tables": shared_tables,
            "sensitivity": sensitivity,
            "semantics": "heuristic related-candidate groups only; not confirmed business-process boundaries",
        },
        "candidates": rows,
        "top_ranked_candidates": ranked[:50],
        "semantics": {
            "evidence": "static NAV source declarations and dependency-graph relationships",
            "runtime_executed": False,
            "business_process_validated": False,
            "domain_and_role_hints": "heuristic source vocabulary and indexed Table usage",
            "candidate_clusters": "heuristic connected components; shared master Tables can merge unrelated workflows",
        },
    }

    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "candidate_inventory_summary.json"
    markdown_path = output_dir / "candidate_inventory_summary.md"
    json_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Datascrip — Consolidated Candidate Inventory",
        "",
        "> Static source/dependency analysis. This report consolidates candidate traces; it does not confirm runtime execution or end-to-end business-process boundaries.",
        "",
        "## Coverage",
        "",
        f"- Global Analysis fingerprint: {fingerprint}",
        f"- Candidates: {total}",
        f"- Completed: {summary['completed_candidate_count']}",
        f"- Remaining: {summary['remaining_candidate_count']}",
        f"- Trace statuses: {', '.join(f'{key}={value}' for key, value in sorted(by_status.items()))}",
        "",
        "## Candidate distribution",
        "",
        "| Dimension | Count |",
        "|---|---:|",
    ]
    for title, counts in (
        ("Object type", by_type),
        ("Company origin", by_origin),
        ("Domain hint", by_domain),
        ("Role hint", by_role),
        ("Analysis kind", analysis_kinds),
        ("Evidence class", evidence_classes),
    ):
        for key, value in sorted(counts.items()):
            lines.append(f"| {title}: {_cell(key)} | {value} |")
    lines += [
        "",
        "## Trace coverage quality",
        "",
        "| Measure | Count |",
        "|---|---:|",
        f"| Zero indexed procedures | {zero_indexed} |",
        f"| Zero reachable procedures | {zero_reachable} |",
        f"| Zero procedures in candidate trace | {zero_trace} |",
        f"| Truncated candidate traversals | {truncated} |",
        f"| Unresolved CALL targets across candidates | {unresolved_calls} |",
        "",
        "A generated structural inventory is not equivalent to a procedure trace. Check the analysis kind and evidence class before treating an object as executable business logic.",
        "",
        "## Conditional logic evidence coverage",
        "",
        "| Measure | Count |",
        "|---|---:|",
        f"| Candidate traces with CALL-graph analysis | {conditional_logic['call_graph_candidate_count']} |",
        f"| Procedures in those traces | {conditional_logic['procedure_count']} |",
        f"| Procedures with condition analysis | {conditional_logic['procedures_with_condition_analysis']} |",
        f"| IF nodes | {conditional_logic['if_node_count']} |",
        f"| CASE nodes | {conditional_logic['case_node_count']} |",
        f"| Resolved Table-field references | {conditional_logic['field_reference_resolution_counts'].get('resolved', 0)} |",
        f"| Unresolved Table-field references | {conditional_logic['field_reference_resolution_counts'].get('unresolved', 0)} |",
        f"| Resolved option members | {conditional_logic['option_member_resolution_counts'].get('resolved', 0)} |",
        f"| Unverified option members | {conditional_logic['option_member_resolution_counts'].get('unverified', 0)} |",
        f"| Allowed option values extracted | {conditional_logic['option_allowed_value_count']} |",
        "",
        "### Most referenced condition fields",
        "",
        "| Table | Table name | Field | References |",
        "|---|---|---|---:|",
    ]
    for field in conditional_logic["field_references"][:20]:
        lines.append(
            f"| {_cell(field['table_id'])} | {_cell(field['table_name'])} | "
            f"{_cell(field['field'])} | {field['reference_count']} |"
        )
    lines += [
        "",
        "### Branch effect categories",
        "",
        "| Effect | Count |",
        "|---|---:|",
    ]
    for effect, count in sorted(conditional_logic["branch_effect_counts"].items()):
        lines.append(f"| {_cell(effect)} | {count} |")
    lines += [
        "",
        "Condition expressions and field references are static source evidence. The analyzer does not choose IF/ELSE or CASE outcomes; actual field values remain unknown without a matching runtime snapshot.",
        "",
        "## Heuristic cluster sensitivity",
        "",
        "| Jaccard threshold | Pairwise links | Clusters (2+ members) | Candidates in clusters | Largest component |",
        "|---:|---:|---:|---:|---:|",
    ]
    for item in sensitivity:
        lines.append(
            f"| {item['threshold']:.2f} | {item['pairwise_edge_count']} | "
            f"{item['cluster_count']} | {item['clustered_candidate_count']} | "
            f"{item['largest_component_size']} |"
        )
    lines += [
        "",
        f"At the configured threshold of {default_threshold:.2f}, the largest connected component contains {len(largest_members)} candidates. This is a transitive similarity component, not a single business process.",
        "",
        "### Most common Tables inside the largest component",
        "",
        "| Table | Name | Candidate count |",
        "|---|---|---:|",
    ]
    for table in shared_tables[:15]:
        lines.append(
            f"| {_cell(table['table'])} | {_cell(table['name'])} | {table['candidate_count']} |"
        )
    lines += [
        "",
        "## Highest-ranked candidates",
        "",
        "| Candidate | Origin | Score | Domain hint | Role hint | Reachable procedures | Tables | Trace | Report |",
        "|---|---|---:|---|---|---:|---:|---|---|",
    ]
    for row in ranked[:50]:
        report = str(row.get("report") or "")
        report_cell = f"[open]({report})" if report else "not available"
        lines.append(
            f"| {_cell(row['object'])} — {_cell(row.get('name'))} | "
            f"{_cell(row.get('origin'))} | {row.get('score') or 0} | "
            f"{_cell(row['domain'])} | {_cell(row['role_hint'])} | "
            f"{row['reachable_procedure_count']} | {row['table_count']} | "
            f"{_cell(row['trace_status'])} | {report_cell} |"
        )
    lines += [
        "",
        "## Interpretation limits",
        "",
        "- Candidate scores, domain hints and role hints prioritize investigation; they are not confirmed business classifications.",
        "- Shared Table usage and connected components do not prove that candidates belong to one end-to-end workflow.",
        "- Static CALL edges do not prove runtime invocation; dynamic RUN, UI actions, event dispatch, Job Queue execution and field-trigger firing need separate evidence.",
        "- Zero-procedure candidates may still have structural, UI-navigation, trigger or other entry-point evidence; inspect their analysis kind and evidence class.",
        "- Runtime field values and IF/ELSE/CASE outcomes remain unknown without a matching runtime snapshot.",
        "",
        "## Candidate-level index",
        "",
        "All candidate rows, evidence classifications, trace status and report paths are available in the companion candidate_inventory_summary.json.",
        "",
    ]
    markdown_path.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"Consolidated candidate inventory: {total} candidates; "
        f"{summary['completed_candidate_count']} completed; "
        f"{len(stored_clusters)} default heuristic clusters; "
        f"largest component={len(largest_members)}.",
        flush=True,
    )
    temporary_cache = cache_path.with_suffix(".tmp")
    payload = {"identity": cache_identity, "metrics": next_metrics, "clusters": cluster_cache}
    temporary_cache.write_bytes(_orjson.dumps(payload) if _orjson is not None else json.dumps(payload, ensure_ascii=False).encode("utf-8"))
    print(f"[summary profile] output and cache wall={time.monotonic()-output_started:.3f}s peak_rss_mib={_peak_rss_mib():.1f}", flush=True)
    temporary_cache.replace(cache_path)
    print(f"Summary metrics cache: {hits} hits, {total - hits} misses; elapsed={time.monotonic()-started:.2f}s", flush=True)
    return summary


def main() -> None:
    root = Path("reports/datascrip/business_process")
    build_inventory_summary(
        Path("global-analysis"),
        root / "candidate_manifest.json",
        Path("candidate-results"),
        root,
    )


if __name__ == "__main__":
    main()
