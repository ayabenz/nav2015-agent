#!/usr/bin/env python3
import concurrent.futures
import io
import hashlib
import json
import os
import re
import subprocess
import time
from pathlib import Path
import zipfile
import urllib.error
import urllib.request


def slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("._-") or "nav_process"


def compute_analysis_fingerprint(global_fingerprint: str) -> str:
    """Fingerprint candidate semantics, not orchestration mechanics.

    Global Analysis already identifies NAV source and core analyzer. Candidate
    tracing additionally depends on the analyzer overlay and instrumentation.
    """
    root = Path(__file__).resolve().parents[2]
    code_paths = [
        root / "pyproject.toml",
        root / ".github/actions/restore-nav-source-object-cache/action.yml",
        root / "scripts/nav_source_object_cache.py",
        root / "scripts/run_candidate_inventory_shard.py",
        root / "scripts/apply_trace_instrumentation.py",
        root / "scripts/workflows/inventory_utils.py",
        root / "scripts/workflows/plan_candidate_matrix.py",
        root / "scripts/workflows/validate_reusable_manifests.py",
        root / "scripts/workflows/merge_candidate_results.py",
        root / "scripts/workflows/build_candidate_inventory_summary.py",
        root / "scripts/workflows/download_current_run_candidate_zips.py",
        root / "scripts/workflows/download_reusable_zips.py",
        root / ".github/workflows/datascrip-candidate-inventory-hardened.yml",
        *sorted((root / "src/nav_ai/analysis").glob("*.py")),
    ]
    code_hashes = {
        str(path.relative_to(root)): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in code_paths if path.is_file()
    }
    config = {
        "global_analysis_fingerprint": global_fingerprint,
        "candidate_analyzer_code": code_hashes,
        "max_depth": 2,
        "max_nodes": 500,
        "max_interprocedural_depth": 2,
        "analyze_conditions": True,
        "include_standard": False,
    }
    return hashlib.sha256(
        json.dumps(config, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


LEGACY_FINGERPRINT_BASE_COMMIT = "b6801976db50092b5548ca308b5fa12d99509928"


def _committed_file_hashes(root: Path, revision: str, paths, *, allow_missing=False):
    """Hash exact committed bytes using a single Git batch process."""
    relative_paths = [str(path.relative_to(root)) for path in paths]
    queries = "".join(f"{revision}:{name.replace(chr(92), '/') }\n" for name in relative_paths)
    result = subprocess.run(["git", "cat-file", "--batch"], cwd=root,
                            input=queries.encode(), capture_output=True, check=True)
    import io
    stream = io.BytesIO(result.stdout)
    hashes = {}
    for name in relative_paths:
        header = stream.readline().rstrip(b"\n")
        if header.endswith(b" missing") and allow_missing:
            continue
        fields = header.split()
        if len(fields) != 3 or fields[1] != b"blob":
            raise RuntimeError(f"Git batch could not read {revision}:{name}: {header!r}")
        size = int(fields[2])
        data = stream.read(size)
        if len(data) != size or stream.read(1) != b"\n":
            raise RuntimeError(f"Invalid Git batch response for {name}")
        hashes[name] = hashlib.sha256(data).hexdigest()
    if stream.read(1):
        raise RuntimeError("Unexpected trailing Git batch response")
    return hashes


def compute_legacy_analysis_fingerprint(global_fingerprint: str) -> str:
    """Reproduce the exact pre-split fingerprint from the branch base revision.

    The legacy algorithm hashed inventory_utils.py itself. Reading that file
    from the pinned base commit avoids self-referential drift as this module
    evolves. Fail closed if the historical revision is unavailable.
    """
    root = Path(__file__).resolve().parents[2]
    code_paths = [
        root / "pyproject.toml",
        root / ".github/actions/restore-nav-source-object-cache/action.yml",
        root / "scripts/nav_source_object_cache.py",
        root / "scripts/run_candidate_inventory_shard.py",
        root / "scripts/apply_trace_instrumentation.py",
        root / "scripts/workflows/inventory_utils.py",
        root / "scripts/workflows/plan_candidate_matrix.py",
        root / "scripts/workflows/validate_reusable_manifests.py",
        root / "scripts/workflows/merge_candidate_results.py",
        root / "scripts/workflows/build_candidate_inventory_summary.py",
        root / "scripts/workflows/download_current_run_candidate_zips.py",
        root / "scripts/workflows/download_reusable_zips.py",
        root / ".github/workflows/datascrip-candidate-inventory-hardened.yml",
        *sorted((root / "src/nav_ai/analysis").glob("*.py")),
    ]
    # The historical baseline is immutable. Persist its exact file digests,
    # bound to the baseline revision and the current path inventory.
    cache_path = root / "legacy-fingerprint-code-hashes.json"
    relative_paths = [str(path.relative_to(root)) for path in code_paths]
    code_hashes = None
    if cache_path.is_file():
        try:
            cached = json.loads(cache_path.read_text(encoding="utf-8"))
            if cached.get("revision") == LEGACY_FINGERPRINT_BASE_COMMIT and cached.get("paths") == relative_paths:
                hashes = cached["hashes"]
                if isinstance(hashes, dict) and all(k in relative_paths and re.fullmatch(r"[0-9a-f]{64}", v) for k, v in hashes.items()):
                    code_hashes = hashes
        except (OSError, ValueError, KeyError, TypeError):
            pass
    if code_hashes is None:
        code_hashes = _committed_file_hashes(root, LEGACY_FINGERPRINT_BASE_COMMIT, code_paths, allow_missing=True)
        if os.environ.get("PUBLISH_LEGACY_FINGERPRINT_HASHES") == "true":
            cache_path.write_text(json.dumps({"revision": LEGACY_FINGERPRINT_BASE_COMMIT, "paths": relative_paths, "hashes": code_hashes}, sort_keys=True), encoding="utf-8")
    config = {
        "global_analysis_fingerprint": global_fingerprint,
        "candidate_analyzer_code": code_hashes,
        "max_depth": 2,
        "max_nodes": 500,
        "max_interprocedural_depth": 2,
        "analyze_conditions": True,
        "include_standard": False,
    }
    return hashlib.sha256(
        json.dumps(config, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def compute_candidate_semantic_fingerprint() -> str:
    """Identify analyzer semantics independently from source and run policy."""
    root = Path(__file__).resolve().parents[2]
    semantic_paths = [
        root / "pyproject.toml",
        root / "scripts/apply_trace_instrumentation.py",
        *sorted((root / "src/nav_ai/analysis").glob("*.py")),
    ]
    # Workers apply deterministic diagnostic instrumentation after checkout.
    # Hash committed analyzer bytes, not the instrumented working tree.
    code_hashes = _committed_file_hashes(root, "HEAD", semantic_paths)
    config = {
        "candidate_semantic_code": code_hashes,
        "max_interprocedural_depth": 2,
        "analyze_conditions": True,
        "include_standard": False,
        "semantic_contract_version": 2,
    }
    return hashlib.sha256(
        json.dumps(config, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def compute_candidate_trace_identity(global_fingerprint: str) -> str:
    """Bind resumable traversal checkpoints to both analyzer and exact source graph."""
    payload = {
        "semantic_fingerprint": compute_candidate_semantic_fingerprint(),
        "global_analysis_fingerprint": str(global_fingerprint),
        "checkpoint_identity_contract_version": 1,
    }
    return hashlib.sha256(
        json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def candidate_run_policy(*, max_depth: int, max_nodes: int) -> dict:
    """Normalize execution limits as metadata, not semantic identity."""
    depth = int(max_depth)
    nodes = int(max_nodes)
    if depth < 0:
        raise ValueError("max_depth must be non-negative")
    if nodes < 1:
        raise ValueError("max_nodes must be positive")
    return {
        "schema_version": 1,
        "requested_max_depth": depth,
        "max_nodes": nodes,
    }



def candidate_policy_requires_extension(
    prior_policy: dict,
    *,
    requested_depth: int,
    requested_nodes: int,
    legacy_completed_only: bool = False,
    prior_truncated: bool | None = None,
) -> bool:
    """Return whether a completed candidate needs more depth or node budget."""
    policy = prior_policy if isinstance(prior_policy, dict) else {}
    prior_depth = policy.get("requested_max_depth")
    prior_nodes = policy.get("max_nodes")
    if legacy_completed_only:
        prior_depth = 2 if prior_depth is None else prior_depth
        prior_nodes = 500 if prior_nodes is None else prior_nodes
    return (
        isinstance(prior_depth, int) and requested_depth > prior_depth
    ) or (
        isinstance(prior_nodes, int)
        and requested_nodes > prior_nodes
        and (prior_truncated is not False or legacy_completed_only)
    )


def build_candidate_dependency_snapshot(trace: dict, candidate_id: str) -> dict:
    """Persist a candidate footprint and explicit static-graph coverage gates."""
    procedures = trace.get("procedures", []) if isinstance(trace, dict) else []
    edges = trace.get("call_edges", []) if isinstance(trace, dict) else []
    objects = set()
    source_labels = {}
    source_resolution_complete = bool(procedures)
    table_dependencies = trace.get("table_dependencies", []) if isinstance(trace, dict) else []
    for procedure in procedures + table_dependencies:
        if not isinstance(procedure, dict):
            source_resolution_complete = False
            continue
        object_node = str(procedure.get("object_node") or "").strip()
        if object_node:
            objects.add(object_node)
        else:
            source_resolution_complete = False
        source = procedure.get("source") or {}
        label = source.get("source_label") if isinstance(source, dict) else None
        if (
            object_node
            and label
            and isinstance(source, dict)
            and source.get("status") == "resolved"
        ):
            source_labels.setdefault(object_node, set()).add(str(label).replace("\\", "/"))
        else:
            source_resolution_complete = False
    normalized_edges = sorted({
        (str(edge.get("src")), str(edge.get("dst")))
        for edge in edges
        if isinstance(edge, dict) and edge.get("src") and edge.get("dst")
    })
    unresolved = trace.get("unresolved_call_targets", []) if isinstance(trace, dict) else []
    object_dispatch = trace.get("object_dispatch_targets", []) if isinstance(trace, dict) else []
    checkpoint = trace.get('traversal_checkpoint', {}) if isinstance(trace, dict) else {}
    frontier = checkpoint.get('frontier') if isinstance(checkpoint, dict) else None
    graph_complete = (
        isinstance(frontier, list)
        and not frontier
        and trace.get("table_dependency_coverage_complete") is True
        and isinstance(trace, dict)
        and trace.get("truncated") is False
        and isinstance(unresolved, list)
        and not unresolved
        and isinstance(object_dispatch, list)
        and not object_dispatch
    )
    # Keep distinct, evidence-backed failures visible. These are diagnostics,
    # never exceptions to the fail-closed cross-revision reuse contract.
    incomplete_reasons = []
    if not isinstance(frontier, list):
        incomplete_reasons.append("missing_traversal_checkpoint")
    elif frontier:
        incomplete_reasons.append("unfinished_call_frontier")
    if trace.get("truncated") is not False:
        incomplete_reasons.append("truncated_or_unknown_trace")
    if trace.get("table_dependency_coverage_complete") is not True:
        incomplete_reasons.append("table_dependency_coverage_unknown")
    if not isinstance(unresolved, list) or unresolved:
        incomplete_reasons.append("unresolved_call_targets")
    if not isinstance(object_dispatch, list) or object_dispatch:
        incomplete_reasons.append("unresolved_object_dispatch")
    if not source_resolution_complete:
        incomplete_reasons.append("unresolved_procedure_sources")
    return {
        "schema_version": 2,
        "candidate_id": str(candidate_id),
        "objects": sorted(objects, key=str.casefold),
        "call_edges": [{"src": src, "dst": dst} for src, dst in normalized_edges],
        "source_labels": {
            key: sorted(values, key=str.casefold)
            for key, values in sorted(source_labels.items(), key=lambda item: item[0].casefold())
        },
        "coverage": {
            "schema_version": 3,
            "frontier_count": len(frontier) if isinstance(frontier, list) else None,
            "source_resolution_complete": source_resolution_complete,
            "static_call_graph_complete": graph_complete,
            "table_dependency_coverage_complete": trace.get("table_dependency_coverage_complete") is True,
            "incomplete_reasons": incomplete_reasons,
            "unresolved_call_target_count": len(unresolved) if isinstance(unresolved, list) else None,
            "object_dispatch_target_count": len(object_dispatch) if isinstance(object_dispatch, list) else None,
            "scope": "resolved static CALL graph only; dynamic dispatch, triggers and implicit calls are not inferred",
        },
    }


def source_archive_member_hashes(archive_bytes: bytes) -> dict[str, str]:
    """Return normalized source-member SHA-256 values; reject ambiguous ZIP paths."""
    hashes = {}
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        for info in archive.infolist():
            if info.is_dir():
                continue
            label = info.filename.replace("\\", "/")
            if label.startswith("/"):
                raise ValueError(f"unsafe source archive member: {info.filename}")
            parts = [part for part in label.split("/") if part not in ("", ".")]
            if not parts or ".." in parts:
                raise ValueError(f"unsafe source archive member: {info.filename}")
            label = "/".join(parts)
            if label in hashes:
                raise ValueError(f"duplicate normalized source archive member: {label}")
            hashes[label] = hashlib.sha256(archive.read(info)).hexdigest()
    return hashes


def changed_source_labels(previous: dict[str, str], current: dict[str, str]) -> set[str]:
    """Identify added, deleted, and content-modified source archive members."""
    if not isinstance(previous, dict) or not isinstance(current, dict):
        raise TypeError("source member hash indexes must be dictionaries")
    return {
        label for label in set(previous) | set(current)
        if previous.get(label) != current.get(label)
    }


def assess_candidate_source_impact(snapshot: dict, changed_labels: set[str]) -> dict:
    """Fail closed unless every reached object has a source-label mapping."""
    if not isinstance(snapshot, dict) or snapshot.get("schema_version") != 2:
        return {"reusable": False, "reason": "missing_or_unsupported_snapshot"}
    coverage = snapshot.get("coverage")
    if (
        not isinstance(coverage, dict)
        or coverage.get("schema_version") != 3
        or coverage.get("frontier_count") != 0
        or coverage.get("source_resolution_complete") is not True
        or coverage.get("static_call_graph_complete") is not True
    ):
        return {"reusable": False, "reason": "incomplete_dependency_coverage"}
    objects = snapshot.get("objects")
    labels_by_object = snapshot.get("source_labels")
    if (
        not isinstance(objects, list) or not objects
        or not isinstance(labels_by_object, dict)
        or any(not isinstance(item, str) or not item for item in objects)
        or any(item not in labels_by_object for item in objects)
        or any(not isinstance(labels_by_object[item], list) or not labels_by_object[item] for item in objects)
    ):
        return {"reusable": False, "reason": "incomplete_source_mapping"}
    def normalize_label(value: str) -> str:
        return str(value).replace("\\", "/").strip().casefold()

    normalized_changes = {
        normalize_label(label) for label in changed_labels
    }
    changed_basenames = {
        label.rsplit("/", 1)[-1] for label in normalized_changes
    }
    used = {
        normalize_label(label)
        for object_labels in labels_by_object.values()
        for label in object_labels
    }
    impacted = sorted(
        (
            label for label in used
            if label in normalized_changes
            or label.rsplit("/", 1)[-1] in changed_basenames
        ),
        key=str.casefold,
    )
    return {
        "reusable": not impacted,
        "reason": "source_dependency_changed" if impacted else "source_dependencies_unchanged",
        "impacted_labels": impacted,
    }

def compute_execution_fingerprint(config: dict) -> str:
    """Diagnostic identity for worker/shard settings; never gates result reuse."""
    payload = json.dumps(config, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()



def artifact_cache_path(kind: str, artifact_id: int) -> Path:
    """Return a stable cache path for an immutable GitHub artifact ID."""
    if kind not in {"manifests", "results"}:
        raise ValueError(f"Unsupported artifact cache kind: {kind}")
    root = Path(os.environ.get("NAV_ARTIFACT_CACHE_DIR", ".cache/nav-artifacts"))
    return root / kind / f"{int(artifact_id)}.zip"


def read_cached_artifact(kind: str, artifact_id: int, *, expected_size: int | None = None) -> bytes | None:
    path = artifact_cache_path(kind, artifact_id)
    try:
        payload = path.read_bytes()
    except FileNotFoundError:
        return None
    if expected_size is not None and len(payload) != int(expected_size):
        path.unlink(missing_ok=True)
        print(f"[artifact cache] INVALID kind={kind} id={artifact_id}; evicted", flush=True)
        return None
    print(f"[artifact cache] HIT kind={kind} id={artifact_id} bytes={len(payload)}", flush=True)
    return payload


def write_cached_artifact(kind: str, artifact_id: int, payload: bytes) -> None:
    path = artifact_cache_path(kind, artifact_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_bytes(payload)
    temporary.replace(path)
    print(f"[artifact cache] STORE kind={kind} id={artifact_id} bytes={len(payload)}", flush=True)


def _download_with_retry(artifact_id: int) -> bytes:
    last_error = None
    for attempt in range(3):
        try:
            return download_artifact(artifact_id)
        except Exception as exc:
            last_error = exc
            if attempt < 2:
                time.sleep(1 + attempt * 2)
    assert last_error is not None
    raise last_error


def download_artifacts_parallel(
    artifact_ids: list[int], *, max_workers: int = 12,
    artifact_sizes: dict[int, int] | None = None,
) -> dict[int, bytes]:
    """Download small manifest artifacts concurrently, with bounded fan-out."""
    unique_ids = list(dict.fromkeys(int(value) for value in artifact_ids))
    if not unique_ids:
        return {}
    workers = max(1, min(max_workers, len(unique_ids)))
    results: dict[int, bytes] = {}
    failures: list[tuple[int, Exception]] = []

    def obtain(artifact_id: int) -> bytes:
        expected_size = (artifact_sizes or {}).get(artifact_id)
        cached = read_cached_artifact("manifests", artifact_id, expected_size=expected_size)
        if cached is not None:
            try:
                with zipfile.ZipFile(io.BytesIO(cached)) as archive:
                    if archive.testzip() is not None:
                        raise ValueError("cached manifest ZIP failed CRC validation")
                return cached
            except (OSError, zipfile.BadZipFile, ValueError):
                artifact_cache_path("manifests", artifact_id).unlink(missing_ok=True)
                print(f"[artifact cache] INVALID kind=manifests id={artifact_id}; ZIP validation failed; evicted", flush=True)
        payload = _download_with_retry(artifact_id)
        if expected_size is not None and len(payload) != int(expected_size):
            raise ValueError(f"manifest artifact {artifact_id} size mismatch")
        with zipfile.ZipFile(io.BytesIO(payload)) as archive:
            if archive.testzip() is not None:
                raise ValueError(f"manifest artifact {artifact_id} failed ZIP CRC validation")
        write_cached_artifact("manifests", artifact_id, payload)
        return payload

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(obtain, artifact_id): artifact_id
            for artifact_id in unique_ids
        }
        for future in concurrent.futures.as_completed(futures):
            artifact_id = futures[future]
            try:
                results[artifact_id] = future.result()
            except Exception as exc:
                failures.append((artifact_id, exc))
    for artifact_id, exc in failures:
        print(
            f"[manifest-only] DOWNLOAD FAILED artifact_id={artifact_id}: "
            f"{type(exc).__name__}: {exc}",
            flush=True,
        )
    return results


def download_artifact(
    artifact_id: int,
    *,
    api_timeout: int = 60,
    redirect_timeout: int = 90,
) -> bytes:
    url = (
        f"https://api.github.com/repos/{os.environ['GH_REPOSITORY']}"
        f"/actions/artifacts/{artifact_id}/zip"
    )
    request = urllib.request.Request(
        url,
        headers={
            "Authorization": f"Bearer {os.environ['GH_TOKEN']}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "nav2015-candidate-inventory",
        },
    )

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            return None

    opener = urllib.request.build_opener(NoRedirect)
    try:
        with opener.open(request, timeout=api_timeout) as response:
            return response.read()
    except urllib.error.HTTPError as redirect:
        if redirect.code not in (301, 302, 303, 307, 308):
            raise
        location = redirect.headers.get("Location")
        if not location:
            raise RuntimeError("artifact API redirect missing Location")
        with urllib.request.urlopen(location, timeout=redirect_timeout) as response:
            return response.read()
