from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path

from scripts.workflows.build_candidate_inventory_summary import (
    build_inventory_summary,
    similarity_clusters,
    similarity_components,
)


def _write_candidate_zip(path: Path, candidate_id: str, trace: dict, detail: dict | None = None):
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "candidate_metadata.json",
            json.dumps({"candidate_id": candidate_id}),
        )
        archive.writestr(
            "process_inventory.json",
            json.dumps({"traces": {candidate_id: trace}}),
        )
        if detail is not None:
            archive.writestr(
                f"objects/{candidate_id.replace(' ', '_')}.json",
                json.dumps(detail),
            )


def test_similarity_components_exposes_transitive_cluster_sensitivity():
    nodes = ["Page 1", "Page 2", "Page 3", "Page 4"]
    edges = [
        {"left": "Page 1", "right": "Page 2", "jaccard_similarity": 0.8},
        {"left": "Page 2", "right": "Page 3", "jaccard_similarity": 0.6},
        {"left": "Page 3", "right": "Page 4", "jaccard_similarity": 0.3},
    ]

    result = similarity_components(nodes, edges, thresholds=(0.25, 0.7))

    assert result[0]["cluster_count"] == 1
    assert result[0]["largest_component_size"] == 4
    assert result[1]["cluster_count"] == 1
    assert result[1]["largest_component_size"] == 2


def test_similarity_clusters_uses_the_balanced_default_threshold():
    nodes = ["Page 1", "Page 2", "Page 3", "Page 4"]
    edges = [
        {"left": "Page 1", "right": "Page 2", "jaccard_similarity": 0.8},
        {"left": "Page 2", "right": "Page 3", "jaccard_similarity": 0.6},
        {"left": "Page 3", "right": "Page 4", "jaccard_similarity": 0.3},
    ]

    clusters = similarity_clusters(nodes, edges, threshold=0.5)

    assert clusters == [{"members": ["Page 1", "Page 2", "Page 3"]}]


def test_build_inventory_summary_joins_all_candidate_traces(tmp_path: Path):
    global_dir = tmp_path / "global-analysis"
    results_dir = tmp_path / "candidate-results" / "reused"
    output_dir = tmp_path / "reports"
    global_dir.mkdir(parents=True)

    catalog = {
        "candidate_count": 2,
        "total_candidate_count": 2,
        "min_similarity": 0.25,
        "candidates": [
            {
                "object": "Page 1", "type": "Page", "name": "Order Card",
                "origin": "CUSTOM", "score": 90, "procedure_count": 0,
                "reachable_procedure_count": 0, "table_ids": [],
                "tables": [], "truncated": False, "unresolved_call_targets": [],
                "domain_classification": {
                    "primary_domain": "sales", "confidence": "moderate_heuristic",
                    "operational_profile": {"role_hint": "read_or_inquiry_candidate"},
                },
            },
            {
                "object": "Codeunit 2", "type": "Codeunit", "name": "Posting",
                "origin": "MODIFIED_STANDARD", "score": 80, "procedure_count": 1,
                "reachable_procedure_count": 1, "table_ids": ["Table 36"],
                "tables": [{"table": "Table 36", "name": "Sales Header"}],
                "truncated": False, "unresolved_call_targets": [],
                "domain_classification": {
                    "primary_domain": "sales", "confidence": "moderate_heuristic",
                    "operational_profile": {"role_hint": "posting_or_transaction_candidate"},
                },
            },
        ],
        "similarities": [
            {"left": "Page 1", "right": "Codeunit 2", "jaccard_similarity": 0.8}
        ],
        "clusters": [{
            "members": ["Page 1", "Codeunit 2"],
            "shared_table_universe": ["Table 36"],
        }],
    }
    catalog_bytes = json.dumps(catalog).encode()
    (global_dir / "candidate_catalog.json").write_bytes(catalog_bytes)
    (global_dir / "manifest.json").write_text(json.dumps({
        "complete": True,
        "source_fingerprint": "source-only-fingerprint-1",
        "global_analysis_fingerprint": "fingerprint-1",
        "files": {"candidate_catalog.json": hashlib.sha256(catalog_bytes).hexdigest()},
    }), encoding="utf-8")

    manifest = {
        "global_analysis_fingerprint": "fingerprint-1",
        "source_sha": "source-1",
        "analysis_fingerprint": "analysis-1",
        "total_candidate_count": 2,
        "completed_candidate_count": 2,
        "remaining_candidate_count": 0,
        "candidates": {
            "Page 1": {
                "candidate_id": "Page 1", "status": "completed",
                "trace_status": "generated", "procedure_count": 0,
                "report": "candidates/Page_1.md",
            },
            "Codeunit 2": {
                "candidate_id": "Codeunit 2", "status": "completed",
                "trace_status": "generated", "procedure_count": 1,
                "report": "candidates/Codeunit_2.md",
            },
        },
    }
    manifest_path = tmp_path / "candidate_manifest.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    _write_candidate_zip(results_dir / "Page_1" / "Page_1.zip", "Page 1", {
        "status": "generated", "analysis_kind": "object_structure",
        "evidence_class": "metadata_only", "procedure_count": 0,
    })
    _write_candidate_zip(
        results_dir / "Codeunit_2" / "Codeunit_2.zip",
        "Codeunit 2",
        {
            "status": "generated", "analysis_kind": "call_graph",
            "procedure_count": 1,
        },
        {
            "procedure_count": 1,
            "condition_analysis_count": 1,
            "procedures": [{
                "condition_analysis": {
                    "status": "analyzed",
                    "nodes": [{
                        "type": "if",
                        "condition_resolution": {
                            "field_references": [{
                                "resolution": "resolved",
                                "table_id": 36,
                                "table_name": "Sales Header",
                                "field": "Status",
                            }],
                            "option_members": [{
                                "resolution": "resolved",
                                "field": "Document Type",
                                "allowed_values": ["Order", "Invoice"],
                            }],
                        },
                    }],
                },
            }],
            "process_summary": {
                "branch_effect_counts": {"record_filter": 2},
            },
        },
    )

    summary = build_inventory_summary(
        global_dir, manifest_path, tmp_path / "candidate-results", output_dir
    )

    assert summary["total_candidate_count"] == 2
    assert summary["trace_status_counts"] == {"generated": 2}
    assert summary["analysis_kind_counts"] == {
        "call_graph": 1, "object_structure": 1
    }
    assert summary["conditional_logic"]["call_graph_candidate_count"] == 1
    assert summary["conditional_logic"]["if_node_count"] == 1
    assert summary["conditional_logic"]["field_reference_resolution_counts"] == {"resolved": 1}
    assert summary["conditional_logic"]["option_member_resolution_counts"] == {"resolved": 1}
    assert summary["conditional_logic"]["branch_effect_counts"] == {"record_filter": 2}
    assert summary["evidence_class_counts"] == {"metadata_only": 1, "not_specified": 1}
    assert summary["quality"]["trace_procedure_count_zero"] == 1
    assert summary["schema_version"] == 2
    assert summary["cluster_analysis"]["default_threshold"] == 0.5
    assert "transitive over-merging" in summary["cluster_analysis"]["threshold_rationale"]
    assert summary["cluster_analysis"]["catalog_similarity_floor"] == 0.25
    assert summary["cluster_analysis"]["default_cluster_count"] == 1
    assert summary["cluster_analysis"]["default_largest_cluster_size"] == 2
    assert (output_dir / "candidate_inventory_summary.md").is_file()
    assert (output_dir / "candidate_inventory_summary.json").is_file()

    warm = build_inventory_summary(
        global_dir, manifest_path, tmp_path / "candidate-results", output_dir
    )
    assert warm == summary
    _write_candidate_zip(results_dir / "Page_1" / "Page_1.zip", "Page 1", {
        "status": "generated", "analysis_kind": "object_structure",
        "evidence_class": "updated", "procedure_count": 0,
    })
    incremental = build_inventory_summary(
        global_dir, manifest_path, tmp_path / "candidate-results", output_dir
    )
    (output_dir / "candidate_summary_cache.json").unlink()
    fresh = build_inventory_summary(
        global_dir, manifest_path, tmp_path / "candidate-results", output_dir
    )
    assert incremental == fresh
    assert incremental["evidence_class_counts"]["updated"] == 1

    # Worker-side native metrics receipt must exactly reproduce bounded-memory
    # Aggregate results and be bound to the independently validated ZIP digest.
    from scripts.workflows.build_candidate_inventory_summary import calculate_worker_summary_metrics
    updated_page_zip = results_dir / "Page_1" / "Page_1.zip"
    with zipfile.ZipFile(updated_page_zip) as archive:
        page_trace = json.loads(archive.read("process_inventory.json"))["traces"]["Page 1"]
    page_metrics = calculate_worker_summary_metrics("Page 1", page_trace, tmp_path / "missing-page-detail.json")
    page_receipt = {"zip_sha256": hashlib.sha256(updated_page_zip.read_bytes()).hexdigest(), "summary_metrics": page_metrics}
    (output_dir / "candidate_summary_cache.json").unlink()
    received = build_inventory_summary(
        global_dir, manifest_path, tmp_path / "candidate-results", output_dir,
        verified_worker_metrics={"Page 1": page_receipt}
    )
    assert received == fresh
    (output_dir / "candidate_summary_cache.json").unlink()
    import pytest
    with pytest.raises(ValueError, match="SHA-bound worker summary metrics"):
        build_inventory_summary(
            global_dir, manifest_path, tmp_path / "candidate-results", output_dir,
            verified_worker_metrics={"Page 1": {**page_receipt, "zip_sha256": "0" * 64}}
        )
    # Leave the tested cached data available for ZERO_WORK/DELTA_MERGE cases.
    build_inventory_summary(global_dir, manifest_path, tmp_path / "candidate-results", output_dir)


    # ZERO_WORK: all candidate ZIPs are absent; use only digest-bound cache.
    old_codeunit_zip = (results_dir / "Codeunit_2" / "Codeunit_2.zip").read_bytes()
    for cid, record in manifest["candidates"].items():
        zip_path = next(results_dir.rglob(cid.replace(" ", "_") + ".zip"))
        record["zip_sha256"] = hashlib.sha256(zip_path.read_bytes()).hexdigest()
        zip_path.unlink()
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    without_zips = build_inventory_summary(
        global_dir, manifest_path, results_dir, output_dir
    )
    assert without_zips == fresh

    # DELTA_MERGE: one newly rebuilt candidate ZIP plus one reused cache entry.
    rebuilt_zip = results_dir / "Page_1" / "Page_1.zip"
    _write_candidate_zip(rebuilt_zip, "Page 1", {
        "status": "generated", "analysis_kind": "object_structure",
        "evidence_class": "rebuilt", "procedure_count": 0,
    })
    manifest["candidates"]["Page 1"]["zip_sha256"] = hashlib.sha256(rebuilt_zip.read_bytes()).hexdigest()
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    delta = build_inventory_summary(global_dir, manifest_path, results_dir, output_dir)
    assert delta["evidence_class_counts"]["rebuilt"] == 1
    # Independently rebuild the complete summary using both ZIPs: exact parity.
    (results_dir / "Codeunit_2" / "Codeunit_2.zip").write_bytes(old_codeunit_zip)
    (output_dir / "candidate_summary_cache.json").unlink()
    complete = build_inventory_summary(global_dir, manifest_path, results_dir, output_dir)
    assert delta == complete




def test_build_inventory_summary_reuses_verified_summary_when_candidate_zips_are_gone(tmp_path: Path):
    global_dir = tmp_path / "global-analysis"
    output_dir = tmp_path / "reports/datascrip/business_process"
    candidate_report = output_dir / "candidates/Page_1.md"
    global_dir.mkdir(parents=True)
    candidate_report.parent.mkdir(parents=True)
    candidate_report.write_text("Existing verified candidate report\\n", encoding="utf-8")

    catalog = {"candidates": [{"object": "Page 1"}]}
    catalog_bytes = json.dumps(catalog).encode()
    (global_dir / "candidate_catalog.json").write_bytes(catalog_bytes)
    fingerprint = "fingerprint-reuse"
    analysis_fingerprint = "analysis-reuse"
    (global_dir / "manifest.json").write_text(
        json.dumps({
            "complete": True,
            "source_fingerprint": "source-only-" + fingerprint,
            "global_analysis_fingerprint": fingerprint,
            "files": {
                "candidate_catalog.json": hashlib.sha256(catalog_bytes).hexdigest()
            },
        }),
        encoding="utf-8",
    )

    manifest = {
        "global_analysis_fingerprint": fingerprint,
        "analysis_fingerprint": analysis_fingerprint,
        "source_sha": "current-source-sha",
        "total_candidate_count": 1,
        "completed_candidate_count": 1,
        "remaining_candidate_count": 0,
        "candidates": {
            "Page 1": {
                "status": "completed",
                "trace_status": "generated",
                "report": "candidates/Page_1.md",
            }
        },
    }
    manifest_path = output_dir / "candidate_manifest.json"
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

    previous_summary = {
        "schema_version": 2,
        "global_analysis_fingerprint": fingerprint,
        "analysis_fingerprint": analysis_fingerprint,
        "source_sha": "older-source-sha",
        "total_candidate_count": 1,
        "completed_candidate_count": 1,
        "remaining_candidate_count": 0,
        "analysis_kind_counts": {"call_graph": 1},
        "conditional_logic": {"if_node_count": 12, "runtime_evaluated": False},
        "candidates": [{
            "object": "Page 1",
            "trace_status": "generated",
            "report": "candidates/Page_1.md",
        }],
    }
    summary_path = output_dir / "candidate_inventory_summary.json"
    summary_path.write_text(json.dumps(previous_summary), encoding="utf-8")
    (output_dir / "candidate_inventory_summary.md").write_text(
        "# Existing verified summary\\n", encoding="utf-8"
    )

    summary = build_inventory_summary(
        global_dir, manifest_path, tmp_path / "candidate-results", output_dir
    )

    assert summary["source_sha"] == "current-source-sha"
    assert summary["analysis_kind_counts"] == {"call_graph": 1}
    assert summary["conditional_logic"]["if_node_count"] == 12
    assert summary["conditional_logic"]["runtime_evaluated"] is False
    assert json.loads(summary_path.read_text())["source_sha"] == "current-source-sha"


def test_build_inventory_summary_reuses_verified_summary_with_mixed_zip_and_registry_results(tmp_path: Path):
    global_dir = tmp_path / "global-analysis"
    output_dir = tmp_path / "reports/datascrip/business_process"
    results_dir = tmp_path / "candidate-results"
    global_dir.mkdir(parents=True)
    output_dir.mkdir(parents=True)
    (output_dir / "candidates").mkdir()
    (output_dir / "candidates/Page_1.md").write_text("Page report\\n", encoding="utf-8")
    (output_dir / "candidates/Codeunit_2.md").write_text("Codeunit report\\n", encoding="utf-8")

    catalog = {"candidates": [
        {"object": "Page 1"},
        {"object": "Codeunit 2"},
    ]}
    catalog_bytes = json.dumps(catalog).encode()
    (global_dir / "candidate_catalog.json").write_bytes(catalog_bytes)
    fingerprint = "mixed-zip-registry-fingerprint"
    analysis_fingerprint = "mixed-analysis-fingerprint"
    (global_dir / "manifest.json").write_text(json.dumps({
        "complete": True,
        "global_analysis_fingerprint": fingerprint,
        "files": {"candidate_catalog.json": hashlib.sha256(catalog_bytes).hexdigest()},
    }), encoding="utf-8")

    records = {
        "Page 1": {
            "status": "completed", "trace_status": "generated",
            "report": "candidates/Page_1.md",
        },
        "Codeunit 2": {
            "status": "completed", "trace_status": "generated",
            "report": "candidates/Codeunit_2.md",
        },
    }
    manifest_path = output_dir / "candidate_manifest.json"
    manifest_path.write_text(json.dumps({
        "global_analysis_fingerprint": fingerprint,
        "analysis_fingerprint": analysis_fingerprint,
        "source_sha": "current-source",
        "total_candidate_count": 2,
        "completed_candidate_count": 2,
        "remaining_candidate_count": 0,
        "candidates": records,
    }), encoding="utf-8")

    previous = {
        "schema_version": 2,
        "global_analysis_fingerprint": fingerprint,
        "analysis_fingerprint": analysis_fingerprint,
        "source_sha": "previous-source",
        "total_candidate_count": 2,
        "completed_candidate_count": 2,
        "remaining_candidate_count": 0,
        "candidates": [
            {"object": "Page 1", "trace_status": "generated", "report": "candidates/Page_1.md"},
            {"object": "Codeunit 2", "trace_status": "generated", "report": "candidates/Codeunit_2.md"},
        ],
        "analysis_kind_counts": {"call_graph": 1, "object_structure": 1},
        "conditional_logic": {"if_node_count": 7, "runtime_evaluated": False},
    }
    summary_path = output_dir / "candidate_inventory_summary.json"
    summary_path.write_text(json.dumps(previous), encoding="utf-8")
    (output_dir / "candidate_inventory_summary.md").write_text(
        "# Verified prior summary\\n", encoding="utf-8"
    )

    _write_candidate_zip(results_dir / "Page_1" / "Page_1.zip", "Page 1", {
        "status": "generated", "analysis_kind": "object_structure",
        "evidence_class": "metadata_only", "procedure_count": 0,
    })

    summary = build_inventory_summary(
        global_dir, manifest_path, results_dir, output_dir
    )

    assert summary["source_sha"] == "current-source"
    assert summary["total_candidate_count"] == 2
    assert summary["completed_candidate_count"] == 2
    assert summary["analysis_kind_counts"] == {"call_graph": 1, "object_structure": 1}
    assert summary["conditional_logic"]["if_node_count"] == 7
    assert "Page 1" in {row["object"] for row in summary["candidates"]}
    assert "Codeunit 2" in {row["object"] for row in summary["candidates"]}
    assert json.loads(summary_path.read_text(encoding="utf-8"))["source_sha"] == "current-source"


def test_build_inventory_summary_rejects_present_zip_that_disagrees_with_registry(tmp_path: Path):
    global_dir = tmp_path / "global-analysis"
    output_dir = tmp_path / "reports"
    results_dir = tmp_path / "candidate-results"
    global_dir.mkdir(parents=True)
    output_dir.mkdir(parents=True)
    (output_dir / "candidates").mkdir()
    (output_dir / "candidates/Page_1.md").write_text("Page report\\n", encoding="utf-8")
    catalog = {"candidates": [{"object": "Page 1"}, {"object": "Codeunit 2"}]}
    catalog_bytes = json.dumps(catalog).encode()
    (global_dir / "candidate_catalog.json").write_bytes(catalog_bytes)
    fingerprint = "mixed-mismatch-fingerprint"
    (global_dir / "manifest.json").write_text(json.dumps({
        "complete": True, "global_analysis_fingerprint": fingerprint,
        "files": {"candidate_catalog.json": hashlib.sha256(catalog_bytes).hexdigest()},
    }), encoding="utf-8")
    manifest_path = output_dir / "candidate_manifest.json"
    manifest_path.write_text(json.dumps({
        "global_analysis_fingerprint": fingerprint, "analysis_fingerprint": "analysis",
        "total_candidate_count": 2, "completed_candidate_count": 2, "remaining_candidate_count": 0,
        "candidates": {
            "Page 1": {"status": "completed", "trace_status": "generated", "report": "candidates/Page_1.md"},
            "Codeunit 2": {"status": "completed", "trace_status": "generated", "report": "candidates/Codeunit_2.md"},
        },
    }), encoding="utf-8")
    previous = {
        "schema_version": 2, "global_analysis_fingerprint": fingerprint,
        "analysis_fingerprint": "analysis", "total_candidate_count": 2,
        "completed_candidate_count": 2, "remaining_candidate_count": 0,
        "candidates": [
            {"object": "Page 1", "trace_status": "generated", "report": "candidates/Page_1.md"},
            {"object": "Codeunit 2", "trace_status": "generated", "report": "candidates/Codeunit_2.md"},
        ],
    }
    (output_dir / "candidate_inventory_summary.json").write_text(json.dumps(previous), encoding="utf-8")
    (output_dir / "candidate_inventory_summary.md").write_text("# Prior summary\\n", encoding="utf-8")
    _write_candidate_zip(results_dir / "Page_1" / "Page_1.zip", "Page 1", {
        "status": "failed", "analysis_kind": "object_structure",
    })

    import pytest
    with pytest.raises(ValueError, match="does not match candidate registry status"):
        build_inventory_summary(global_dir, manifest_path, results_dir, output_dir)


def test_streamed_candidate_metrics_exactly_match_existing_in_memory_reference(tmp_path: Path):
    import pytest
    ijson = pytest.importorskip("ijson")
    from collections import Counter
    from scripts.workflows import build_candidate_inventory_summary as builder
    detail = {
        "procedure_count": 2,
        "condition_analysis_count": 3,
        "process_summary": {"branch_effect_counts": {"read": 3, "write": 2}},
        "procedures": [
            {"condition_analysis": {"status": "analyzed", "nodes": [
                {"type": "if", "condition_resolution": {
                    "field_references": [{"resolution": "resolved", "table_id": 36,
                                          "table_name": "Sales Header", "field": "Document Type"}],
                    "option_members": [{"resolution": "unverified", "allowed_values": ["A", "B"]}]
                }, "nested": [{"type": "case", "expression_resolution": {
                    "field_references": [{"resolution": "unresolved"}],
                    "option_members": [{"resolution": "resolved", "allowed_values": ["C"]}]
                }}]}
            ]}},
            {"condition_analysis": {"status": "skipped", "nodes": []}},
        ],
        "irrelevant_heavy_field": ["x" * 256] * 200,
    }
    keys = ("call_graph_candidate_count", "procedure_count", "condition_analysis_count",
            "procedures_with_condition_analysis", "if_node_count", "case_node_count",
            "option_allowed_value_count")
    counter_keys = ("field_reference_resolution_counts", "field_references",
                    "option_member_resolution_counts", "branch_effect_counts")
    def new_metrics():
        return {**{k: 0 for k in keys}, **{k: Counter() for k in counter_keys}}
    expected = new_metrics()
    builder._accumulate_condition_metrics(detail, expected)
    path = tmp_path / "candidate.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("objects/Codeunit_80.json", json.dumps(detail))
    actual = new_metrics()
    with zipfile.ZipFile(path) as archive:
        builder._accumulate_condition_metrics_stream(archive, "Codeunit 80", actual)
    assert actual == expected


def test_streamed_summary_requires_streaming_library_and_missing_detail_is_fail_closed(tmp_path: Path, monkeypatch):
    from scripts.workflows import build_candidate_inventory_summary as builder
    with zipfile.ZipFile(tmp_path / "empty.zip", "w") as archive:
        archive.writestr("irrelevant", "content")
    with zipfile.ZipFile(tmp_path / "empty.zip") as archive:
        import pytest
        with pytest.raises(ValueError, match="detailed trace JSON is missing"):
            builder._accumulate_condition_metrics_stream(archive, "Codeunit 80", {})
