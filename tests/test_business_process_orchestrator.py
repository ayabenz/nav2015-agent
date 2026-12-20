"""Focused Stage 5 canonical orchestration tests."""
from pathlib import Path

from nav_ai.business_process_orchestrator import orchestrate_business_process

ROOT = str(Path(__file__).resolve().parents[1] / "reports/datascrip/business_process")


def test_structural_sections_do_not_inflate_real_process_gaps():
    result = orchestrate_business_process("posting Sales Order di Datascrip", ROOT, max_steps=12)
    phases = [s for s in result["steps"] if s["counts_as_process_phase"]]
    context = [s for s in result["steps"] if not s["counts_as_process_phase"]]
    assert phases and context
    assert result["coverage"]["phases_returned"] == len(phases)
    assert result["coverage"]["report_sections_returned"] == len(phases) + len(context)
    assert result["coverage"]["phases_with_gaps"] == sum(bool(s["evidence_coverage"]["gaps"]) for s in phases)
    assert all(s["claims"] == [] and s["evidence_coverage"]["gaps"] == [] for s in context)
    assert len(result["structured_evidence"]["context_sections"]) == len(context)
    assert result["coverage"]["complete_process_coverage"] is False
    assert result["runtime_verified"] is False


def test_sales_order_orchestrates_verified_canonical_report():
    result = orchestrate_business_process("jelaskan alur posting order di datascrip", ROOT, inspect_source=False)
    assert result["status"] == "success", result
    assert result["trace_executed"] is False
    assert result["source_reads"] == 0
    assert result["runtime_verified"] is False
    assert result["steps"]
    assert all(step["artifact_id"] == "datascrip:bpr:sales_order" for step in result["steps"])
    assert all(step["ledger_effect_verified"] is False for step in result["steps"])
    assert any(step["source_pointers"] for step in result["steps"])


def test_warehouse_variant_and_budget():
    result = orchestrate_business_process("posting order WMS", ROOT, max_steps=3, inspect_source=False)
    assert result["status"] == "success", result
    assert result["related_paths"] == ["sales_order", "warehouse"]
    assert len(result["steps"]) <= 3
    assert result["ambiguous"] is True
    assert result["answer_ready"] is False
    assert result["answer_gate"]["status"] == "ambiguous_canonical_process"
    assert {step["process"] for step in result["steps"]} == {"sales_order", "warehouse"}


def test_source_inspection_is_bounded_and_uses_existing_reader(monkeypatch):
    from nav_ai import agent_contract
    calls = []

    def fake_call(name, arguments):
        calls.append((name, arguments))
        return {"status": "success", "source": "static example"}

    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    from nav_ai import evidence_provenance
    monkeypatch.setattr(evidence_provenance, "verify_source_citations",
                        lambda *a, **kw: {"status": "source_unavailable"})
    result = orchestrate_business_process("posting order", ROOT, company="datascrip",
                                          inspect_source=True, max_steps=8,
                                          max_source_reads=1)
    assert result["status"] == "success", result
    assert result["source_reads"] == 1
    assert [name for name, _ in calls] == [
        "discover_business_process", "analyze_business_process", "get_object_source"]
    assert calls[1][1]["max_nodes"] == 40
    assert calls[2][1]["max_chars"] == 4000
    assert result["source_discovery"]["status"] == "success"
    assert result["graph_analysis"]["status"] == "success"
    assert result["trace_executed"] is False


def test_invalid_limits_and_company():
    assert orchestrate_business_process("posting order", ROOT, max_steps=0)["status"] == "invalid_limit"
    assert orchestrate_business_process("posting order", ROOT, max_source_reads=-1)["status"] == "invalid_limit"
    over = orchestrate_business_process("posting order", ROOT, max_source_reads=9)
    assert over["status"] == "invalid_limit"
    assert over["parameter"] == "max_source_reads"
    assert over["maximum"] == 8
    assert over["next_actions"]
    bounded = orchestrate_business_process("posting order", ROOT, inspect_source=False,
                                           max_steps=12, max_source_reads=8)
    assert bounded["status"] != "invalid_limit"
    assert orchestrate_business_process("posting order", ROOT, company="", inspect_source=True)["status"] == "company_required"


def test_missing_canonical_artifact_fails_closed(tmp_path):
    result = orchestrate_business_process("posting order", str(tmp_path))
    assert result["status"] == "unresolved"
    assert result["steps"] == []
    assert result["trace_executed"] is False


def test_default_orchestration_consumes_real_cited_source():
    result = orchestrate_business_process("jelaskan alur posting order di datascrip", ROOT)
    assert result["status"] == "success", result
    manifest = result["evidence_consumption"]
    assert manifest["canonical_catalog"]["artifact_ids"] == ["datascrip:bpr:sales_order"]
    assert manifest["rbp"]["sections"]
    assert manifest["dependency_graph"]["status"] != "not_requested"
    assert manifest["source_objects"]["citations"], result
    assert any(p["source_line_verified"] for step in result["steps"]
               for p in step["source_pointers"])
    assert result["runtime_verified"] is False


def test_graph_contract_payload_is_correlated_not_transport_success(monkeypatch, tmp_path):
    from nav_ai import agent_contract
    def fake_call(name, arguments):
        if name == "analyze_business_process":
            return {"status": "success", "result": {"status": "found", "processes": [
                {"root": "Codeunit 80", "steps": [{"node": "Codeunit 80.Post", "depth": 0}],
                 "truncated": False}]}}
        return {"status": "success", "result": {"status": "found"}}
    monkeypatch.setattr(agent_contract, "call_tool", fake_call)
    result = orchestrate_business_process("posting order", ROOT, max_steps=20,
                                          data_dir=str(tmp_path))
    graph = result["evidence_consumption"]["dependency_graph"]
    assert graph["roots"] == ["Codeunit 80"]
    assert graph["status"] == "unverified_correlation", result
    assert graph["provenance"]["graph_source_verified"] is False
    assert result["evidence_requirements"]["assessment"]["dependency_graph"] != "consumed"
    assert any("Codeunit 80.Post" in c["nodes"] for c in graph["correlations"])
    assert any(step["graph_evidence"] for step in result["steps"])


def test_graph_missing_payload_is_not_consumed(monkeypatch, tmp_path):
    from nav_ai import agent_contract
    monkeypatch.setattr(agent_contract, "call_tool", lambda *a, **kw:
                        {"status": "success", "result": {"status": "partial", "processes": []}})
    result = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path))
    assert result["evidence_consumption"]["dependency_graph"]["status"] == "partial"
    assert result["multi_source_complete"] is False
    assert {"reason": "no_correlated_dependency_graph_evidence"} in result["unresolved"]


def test_phase_coverage_does_not_equate_source_presence_with_semantics():
    result = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    assert result["coverage"]["complete_process_coverage"] is False
    assert result["coverage"]["claim_semantics_verified"] is False
    assert result["coverage"]["phases_with_gaps"] == sum(s["counts_as_process_phase"] for s in result["steps"])
    for step in result["steps"]:
        coverage = step["evidence_coverage"]
        if step["counts_as_process_phase"]:
            assert "source_span_missing" in coverage["gaps"]
            assert "graph_object_correlation_missing" in coverage["gaps"]
        else:
            assert coverage["gaps"] == []
            assert step["claims"] == []
        assert coverage["claim_semantics_verified"] is False


def test_canonical_graph_fallback_consumes_indexed_edges(monkeypatch, tmp_path):
    import sqlite3
    from nav_ai import agent_contract
    from nav_ai import evidence_provenance
    from nav_ai.reconstruction_index import indexed_sections
    import re
    sections = indexed_sections("datascrip:bpr:sales_order", ROOT)["sections"]
    match = next(m for section in sections for m in re.finditer(
        r"(?i)(codeunit|page|table|report|xmlport|query)/[A-Za-z]+(\d+)\.txt:\d+",
        section["body"]))
    root = f"{match.group(1).capitalize()} {match.group(2)}"
    source = tmp_path / "input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    source.symlink_to(Path(ROOT).parents[2] / "data/input/datascrip/datascrip.zip")
    graph = tmp_path / "depgraph/datascrip/depgraph.db"
    graph.parent.mkdir(parents=True)
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE procedures(node TEXT,object_node TEXT)")
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INTEGER)")
        db.execute("INSERT INTO edges VALUES (?, ?, 'CALL')", (root, root + ".Fixture"))
    monkeypatch.setattr(agent_contract, "call_tool", lambda *a, **kw:
                        {"status": "success", "result": {"status": "partial", "processes": []}})
    result = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path), max_steps=20)
    assert result["graph_fallback"] is not None
    assert result["evidence_consumption"]["dependency_graph"]["status"] == "unverified_correlation", result
    assert any(root + ".Fixture" in c["nodes"] for c in
               result["evidence_consumption"]["dependency_graph"]["correlations"])
    assert result["trace_executed"] is False
    assert result["multi_source_complete"] is False
    assert result["evidence_consumption"]["dependency_graph"]["provenance"]["status"] == "unbound"
    from nav_ai.analysis.depgraph import write_graph_manifest
    write_graph_manifest(graph, source)
    verified = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path), max_steps=20)
    assert verified["multi_source_present"] is True
    assert verified["evidence_consumption"]["dependency_graph"]["status"] == "consumed"
    diag = verified["graph_correlation_diagnostics"]
    assert diag["matching_root_identity_count"] <= diag["matching_root_object_count"]
    assert diag["matching_unique_identity_count"] <= diag["matching_object_count"]
    assert diag["canonical_unique_identity_count"] <= diag["canonical_object_total"]
    assert verified["multi_source_complete"] is False
    graph.with_name("depgraph_manifest.json").write_text("{}")
    stale = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path), max_steps=20)
    assert stale["multi_source_complete"] is False
    assert not stale["evidence_consumption"]["dependency_graph"]["correlations"]


def test_unrelated_query_roots_trigger_canonical_graph_fallback(monkeypatch, tmp_path):
    import sqlite3
    from nav_ai import agent_contract
    from nav_ai.reconstruction_index import indexed_sections
    import re
    sections = indexed_sections("datascrip:bpr:sales_order", ROOT)["sections"]
    match = next(m for section in sections for m in re.finditer(
        r"(?i)(codeunit|page|table|report|xmlport|query)/[A-Za-z]+(\d+)\.txt:\d+",
        section["body"]))
    root = f"{match.group(1).capitalize()} {match.group(2)}"
    source = tmp_path / "input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    source.symlink_to(Path(ROOT).parents[2] / "data/input/datascrip/datascrip.zip")
    graph = tmp_path / "depgraph/datascrip/depgraph.db"
    graph.parent.mkdir(parents=True)
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE procedures(node TEXT,object_node TEXT)")
        db.execute("CREATE TABLE edges(src TEXT,dst TEXT,kind TEXT)")
        db.execute("CREATE TABLE table_usage(src TEXT,src_object TEXT,table_node TEXT,usage TEXT,count INTEGER)")
        db.execute("INSERT INTO edges VALUES (?, ?, 'CALL')", (root, root + ".Fixture"))
    monkeypatch.setattr(agent_contract, "call_tool", lambda *a, **kw:
                        {"status": "success", "result": {"status": "partial", "processes": [
                            {"root": "Codeunit 100.CheckGLAcc",
                             "steps": [{"node": "Codeunit 100.CheckGLAcc"}]}
                        ]}})
    result = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path),
                                          max_steps=20)
    assert result["graph_fallback"] is not None
    assert result["graph_correlation_diagnostics"]["root_identity_is_reachability_proof"] is False
    assert result["graph_correlation_diagnostics"]["matching_root_object_count"] >= 1
    assert result["graph_correlation_diagnostics"]["matching_object_count"] > 0
    assert result["evidence_consumption"]["dependency_graph"]["status"] == "unverified_correlation"
    assert result["trace_executed"] is False


def test_procedure_root_resolution_requires_exact_indexed_object(tmp_path):
    import sqlite3
    from nav_ai.business_process_analysis import resolve_indexed_procedure_roots
    path = tmp_path / "depgraph/datascrip/depgraph.db"
    path.parent.mkdir(parents=True)
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE procedures(node TEXT,object_node TEXT)")
        db.executemany("INSERT INTO procedures VALUES (?,?)", [
            ("Codeunit 80.Post", "Codeunit 80"),
            ("Codeunit 90.Post", "Codeunit 90")])
    assert resolve_indexed_procedure_roots("datascrip", tmp_path, ["Codeunit 80"],
                                          ["post", "Missing"]) == ["Codeunit 80.Post"]


def test_cross_company_canonical_evidence_is_rejected():
    result = orchestrate_business_process("posting order", ROOT, company="other")
    assert result["reason"] == "canonical_company_mismatch"
    assert result["steps"] == []


def test_selected_source_archive_mismatch_is_rejected(tmp_path):
    source = tmp_path / "input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    source.write_bytes(b"wrong archive")
    result = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path))
    assert result["steps"] == []
    assert any(x["reason"] == "artifact_stale" for x in result["unresolved"])


def test_cross_company_canonical_evidence_rejected():
    result = orchestrate_business_process("posting order", ROOT, company="other")
    assert result["reason"] == "canonical_company_mismatch"
    assert not result["steps"]


def test_requested_source_archive_mismatch_rejected(tmp_path):
    archive = tmp_path / "input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    archive.write_bytes(b"not the canonical source archive")
    result = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path))
    assert result["status"] == "unresolved"
    assert not result["steps"]
    assert any(gap.get("reason") == "artifact_stale" for gap in result["unresolved"])


def test_claim_presence_never_promotes_semantic_verification():
    result = orchestrate_business_process("posting order", ROOT, max_steps=20)
    claims = [claim for step in result["steps"] for claim in step["claims"]]
    assert claims
    assert result["coverage"]["claims_returned"] == len(claims)
    assert result["coverage"]["claims_semantically_verified"] == 0
    assert all(not c["semantic_verified"] for c in claims)
    assert all(c["status"] in ("token_correlated", "unresolved") for c in claims)
    assert result["multi_source_complete"] is False


def test_claim_token_spans_are_cited_and_not_semantic_proof():
    result = orchestrate_business_process("posting order", ROOT, max_steps=20)
    for step in result["steps"]:
        spans = {(p["source_path"], p["line_start"], p["line_end"])
                 for p in step["source_pointers"] if p["source_line_verified"]}
        for claim in step["claims"]:
            assert claim["verification_scope"] == "excerpt_token_only"
            assert not claim["semantic_verified"]
            assert all((p["path"], p["start"], p["end"]) in spans
                       for p in claim["source_token_spans"])


def test_unbound_graph_never_triggers_recursive_trace(monkeypatch):
    from nav_ai import agent_contract
    calls = []
    original = agent_contract.call_tool
    def spy(name, args):
        calls.append(name)
        return original(name, args)
    monkeypatch.setattr(agent_contract, "call_tool", spy)
    result = orchestrate_business_process("posting order", ROOT)
    if not result["evidence_consumption"]["dependency_graph"]["provenance"]["graph_source_verified"]:
        assert result["targeted_trace"]["status"] == "graph_identity_unverified"
        assert "trace_process_recursive" not in calls
        assert result["trace_executed"] is False


def test_report_only_never_traces():
    result = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    assert result["targeted_trace"]["status"] == "report_only"
    assert result["targeted_trace"]["attempts"] == []


def test_targeted_trace_payload_consumption(monkeypatch, tmp_path):
    import sqlite3
    from nav_ai import agent_contract, business_process_analysis
    from nav_ai.analysis.depgraph import write_graph_manifest
    source = tmp_path / "input/datascrip/datascrip.zip"
    source.parent.mkdir(parents=True)
    source.symlink_to(Path(ROOT).parents[2] / "data/input/datascrip/datascrip.zip")
    graph = tmp_path / "depgraph/datascrip/depgraph.db"
    graph.parent.mkdir(parents=True)
    with sqlite3.connect(graph) as db:
        db.execute("CREATE TABLE fixture(id INTEGER)")
    write_graph_manifest(graph, source)
    target = "Codeunit 80.Post"
    from nav_ai import business_process_orchestrator as orchestrator
    original_index = orchestrator.indexed_sections
    def indexed_with_gap(*args, **kwargs):
        import copy
        result = copy.deepcopy(original_index(*args, **kwargs))
        for section in result.get("sections", []):
            if "codeunit/Codeunit80.txt:" in section["body"]:
                section["procedure_references"] = ["Post"]
        return result
    monkeypatch.setattr(orchestrator, "indexed_sections", indexed_with_gap)
    monkeypatch.setattr(business_process_analysis, "resolve_indexed_procedure_roots",
                        lambda *a, **kw: [target])
    monkeypatch.setattr(business_process_analysis, "analyze_indexed_roots",
                        lambda *a, **kw: {"processes": []})
    calls = []
    def invoke(name, args):
        calls.append(name)
        if name == "trace_process_recursive":
            assert args["max_nodes"] == 40
            return {"status": "success", "result": {"target": target,
                    "visited_count": 2, "call_edges": [{"src": target, "dst": "Codeunit 12.Run", "src_depth": 0, "dst_depth": 1},
                    {"src": "Codeunit 999.Other", "dst": "Codeunit 998.Run", "src_depth": 0, "dst_depth": 1}]}}
        return {"status": "success", "result": {"processes": []}}
    monkeypatch.setattr(agent_contract, "call_tool", invoke)
    result = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path), max_steps=20)
    assert any("procedure_correlation_missing" in s["evidence_coverage"]["gaps"] for s in result["steps"])
    assert calls.count("trace_process_recursive") == 1
    assert result["trace_executed"]
    assert any(s.get("trace_evidence", {}).get("status") == "consumed" for s in result["steps"])
    edges = [e for s in result["steps"] for e in s.get("trace_evidence", {}).get("call_edges", [])]
    assert len(edges) == 1
    assert edges[0]["src"] == target


def test_real_recursive_engine_returns_root_connected_edges(tmp_path, monkeypatch):
    import sqlite3
    from nav_ai.mcp_recursive import trace_process_recursive
    root = Path(ROOT).parents[2].resolve()
    source = tmp_path / "input/datascrip/datascrip.zip"
    graph = tmp_path / "depgraph/datascrip/depgraph.db"
    source.parent.mkdir(parents=True)
    graph.parent.mkdir(parents=True)
    source.symlink_to(root / "data/input/datascrip/datascrip.zip")
    graph.symlink_to(root / "data/depgraph/datascrip/depgraph.db")
    with sqlite3.connect(f"file:{graph}?mode=ro", uri=True) as db:
        row = db.execute("SELECT p.node FROM procedures p JOIN edges e "
                         "ON e.src=p.node AND e.kind='CALL' "
                         "WHERE p.object_node='Codeunit 80' "
                         "GROUP BY p.node ORDER BY COUNT(*) ASC, p.node LIMIT 1").fetchone()
    assert row is not None
    result = trace_process_recursive("datascrip", row[0], tmp_path,
                                     max_depth=2, max_nodes=40,
                                     timeout_seconds=10, max_chars=4000)
    assert result.get("status") != "partial_timeout", result
    assert result["target"] == row[0]
    assert 1 < result["visited_count"] <= 40
    assert any(e["src"] == row[0] and e["src_depth"] == 0
               for e in result["call_edges"])
    assert result["runtime_executed"] is False

    # Reuse the actual engine checkpoint, but force a retrieval gap in a copied
    # report section to exercise the orchestration policy deterministically.
    from nav_ai import agent_contract, business_process_analysis
    from nav_ai import business_process_orchestrator as orchestrator
    from nav_ai.analysis.depgraph import write_graph_manifest
    write_graph_manifest(graph, source)
    original_index = orchestrator.indexed_sections
    def indexed_with_gap(*args, **kwargs):
        import copy
        indexed = copy.deepcopy(original_index(*args, **kwargs))
        for section in indexed.get("sections", []):
            if "codeunit/Codeunit80.txt:" in section["body"]:
                section["procedure_references"] = [row[0].split(".", 1)[1]]
        return indexed
    monkeypatch.setattr(orchestrator, "indexed_sections", indexed_with_gap)
    monkeypatch.setattr(business_process_analysis, "analyze_indexed_roots",
                        lambda *a, **kw: {"processes": []})
    original_call = agent_contract.call_tool
    calls = []
    def invoke(name, args):
        calls.append(name)
        if name == "trace_process_recursive":
            return original_call(name, args)
        return {"status": "success", "result": {"processes": []}}
    monkeypatch.setattr(agent_contract, "call_tool", invoke)
    package = orchestrate_business_process("posting order", ROOT,
                                           data_dir=str(tmp_path), max_steps=20)
    assert calls.count("trace_process_recursive") == 1, package["targeted_trace"]
    assert package["trace_executed"], package["targeted_trace"]
    assert package["targeted_trace"]["policy"]["eligible_phase_count"] >= 1
    assert package["targeted_trace"]["policy"]["attempt_count"] == 1
    assert package["targeted_trace"]["status"] == "consumed"
    assert package["targeted_trace"]["policy"]["max_depth"] == 2
    assert package["targeted_trace"]["policy"]["max_nodes"] == 40
    assert package["targeted_trace"]["policy"]["timeout_seconds"] == 10
    consumed = [s["trace_evidence"] for s in package["steps"]
                if s.get("trace_evidence", {}).get("status") == "consumed"]
    assert consumed
    assert consumed[0]["target"] == row[0]
    assert consumed[0]["call_edges"]


def test_real_datascrip_stale_archive_and_missing_report_are_not_silently_replaced(tmp_path):
    """An incompatible source archive or missing canonical root cannot yield a plausible process."""
    archive = tmp_path / "input/datascrip/datascrip.zip"
    archive.parent.mkdir(parents=True)
    archive.write_bytes(b"not-the-canonical-datascrip-archive")
    stale = orchestrate_business_process("posting order", ROOT, data_dir=str(tmp_path))
    assert stale["status"] == "unresolved", stale
    assert stale["steps"] == [], stale
    assert any(gap.get("reason") == "artifact_stale" for gap in stale["unresolved"]), stale
    assert stale["trace_executed"] is False
    missing = orchestrate_business_process("posting order", str(tmp_path / "missing-report"))
    assert missing["status"] == "unresolved", missing
    assert missing["steps"] == [], missing
    assert missing["trace_executed"] is False


def test_stage9_focused_cold_warm_canonical_archive_cache_metrics():
    """Measure real artifact identity cache reuse without changing source fingerprint."""
    from time import perf_counter
    from nav_ai.reconstruction_registry import _archive_digest, get_reconstruction_artifact
    _archive_digest.cache_clear()
    started = perf_counter()
    cold = get_reconstruction_artifact("datascrip:bpr:sales_order", ROOT, 1000)
    cold_ms = (perf_counter() - started) * 1000
    info_cold = _archive_digest.cache_info()
    started = perf_counter()
    warm = get_reconstruction_artifact("datascrip:bpr:sales_order", ROOT, 1000)
    warm_ms = (perf_counter() - started) * 1000
    info_warm = _archive_digest.cache_info()
    assert cold["status"] == warm["status"] == "success"
    assert cold["artifact_sha256"] == warm["artifact_sha256"]
    assert info_warm.hits > info_cold.hits, (info_cold, info_warm)
    assert cold_ms >= 0 and warm_ms >= 0
    print(f"stage9 canonical archive cold_ms={cold_ms:.3f} warm_ms={warm_ms:.3f} "
          f"cache_hits={info_warm.hits-info_cold.hits}")



def test_evidence_source_status_and_claim_coverage_are_not_runtime_proof():
    result = orchestrate_business_process("posting order", ROOT, max_steps=8)
    assert result["status"] == "success"
    sources = result["evidence_source_status"]
    assert set(sources) == {"canonical_catalog", "rbp", "dependency_graph", "source_objects"}
    for source in sources.values():
        assert set(source) == {"attempted", "retrieved", "consumed",
                               "stale", "missing", "failed", "irrelevant"}
        assert all(type(value) is bool for value in source.values())
        assert not (source["consumed"] and not source["retrieved"])
    assert sources["canonical_catalog"]["consumed"]
    assert sources["rbp"]["consumed"]
    assert sources["source_objects"]["consumed"]
    assert sources["dependency_graph"]["consumed"]
    claims = result["claim_coverage_by_kind"]
    assert set(claims) == {"entrypoint", "branch", "validation", "exception",
                           "transaction", "mutation", "ledger"}
    assert sum(item["reported"] for item in claims.values()) >= result["coverage"]["claims_returned"]
    assert all(item["semantically_verified"] == 0 for item in claims.values())
    assert result["runtime_verified"] is False


def test_report_only_evidence_policy_marks_graph_and_source_irrelevant():
    result = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    sources = result["evidence_source_status"]
    assert sources["rbp"]["consumed"]
    assert sources["dependency_graph"]["irrelevant"]
    assert sources["source_objects"]["irrelevant"]
    assert not sources["source_objects"]["attempted"]
    assert result["trace_executed"] is False



def test_claim_citation_register_is_deduplicated_bounded_and_source_backed():
    result = orchestrate_business_process("posting order", ROOT, max_steps=20)
    assert result["status"] == "success", result
    citations = result["claim_citations"]
    assert len(citations) <= 120
    assert isinstance(result["claim_citations_truncated"], bool)
    keys = [(c["artifact_id"], c["kind"], c["source_path"],
             c["source_line_start"], c["source_line_end"]) for c in citations]
    assert len(keys) == len(set(keys))
    source_spans = {(c["path"], c["start"], c["end"]) for c in
                    result["evidence_consumption"]["source_objects"]["citations"]}
    for citation in citations:
        assert citation["kind"] in result["claim_coverage_by_kind"]
        assert (citation["source_path"], citation["source_line_start"],
                citation["source_line_end"]) in source_spans
        assert citation["artifact_sha256"]
        assert citation["report_line_start"] > 0
        assert citation["verification_scope"] == "excerpt_token_only"
        assert citation["semantic_verified"] is False
        assert citation["runtime_verified"] is False
    assert result["runtime_verified"] is False



def test_evidence_fusion_preserves_provenance_and_marks_potential_conflicts():
    result = orchestrate_business_process("posting order", ROOT, max_steps=20)
    assert result["status"] == "success", result
    fusion = result["evidence_fusion"]
    assert fusion["semantic_review_scope"] == "single_line_opposing_boolean_quotes_only"
    assert isinstance(fusion["literal_disagreements"], list)
    assert len(fusion["deduplicated"]) <= 120
    assert len(fusion["conflicts"]) <= 40
    assert len(fusion["unresolved"]) <= 40
    assert all(type(fusion[name + "_truncated"]) is bool
               for name in ("deduplicated", "conflicts", "unresolved"))
    keys = [(item["kind"], item["source_path"].casefold(),
             item["start"], item["end"]) for item in fusion["deduplicated"]]
    assert len(keys) == len(set(keys))
    for item in fusion["deduplicated"]:
        assert item["provenance"]
        assert item["semantic_verified"] is False
        assert all(p["artifact_id"].startswith("datascrip:bpr:")
                   and p["report_line_start"] > 0 for p in item["provenance"])
    assert all(conflict["requires_semantic_review"]
               for conflict in fusion["conflicts"])
    for conflict in fusion["conflicts"]:
        assert conflict["confirmed_semantic_contradiction"] is False
        assert conflict["classification"] == "potential_narrative_disagreement"
        assert type(conflict["observation_provenance_truncated"]) is bool
        assert 1 <= len(conflict["observation_provenance"]) <= 8
        for provenance in conflict["observation_provenance"]:
            assert provenance["observation"] in conflict["observations"]
            assert provenance["artifact_id"].startswith("datascrip:bpr:")
            assert provenance["report_line_start"] > 0
            assert provenance["source_path"] == conflict["source_path"]
            assert provenance["source_line_start"] == conflict["start"]
            assert provenance["source_line_end"] == conflict["end"]
    assert result["runtime_verified"] is False



def test_same_artifact_bullet_observations_do_not_create_fusion_conflicts():
    # Production Stage 10 query previously reported seven false positives:
    # two overlapping warehouse COMMIT bullets and five multi-object ledger bullets.
    result = orchestrate_business_process(
        "posting Sales Order di Datascrip", ROOT, company="datascrip",
        inspect_source=True, max_steps=12, max_source_reads=8)
    assert result["status"] == "success", result
    assert result["evidence_fusion"]["conflicts"] == []
    assert result["evidence_fusion"]["deduplicated"]
    assert result["runtime_verified"] is False


def test_targeted_trace_policy_is_bounded_and_auditable():
    result = orchestrate_business_process("posting order", ROOT, max_steps=8)
    policy = result["targeted_trace"]["policy"]
    assert policy["max_targets"] == 1
    assert policy["max_depth"] == 2
    assert policy["max_nodes"] == 40
    assert policy["timeout_seconds"] == 10
    assert policy["attempt_count"] == len(result["targeted_trace"]["attempts"])
    assert policy["eligible_phase_count"] <= len(result["steps"])
    assert policy["reason"] == result["targeted_trace"]["status"]
    assert policy["runtime_verified"] is False


def test_report_only_trace_policy_does_not_attempt_tracing():
    result = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    policy = result["targeted_trace"]["policy"]
    assert policy["reason"] == "report_only"
    assert policy["eligible_phase_count"] == 0
    assert policy["attempt_count"] == 0
    assert result["trace_executed"] is False



def test_bounded_response_index_exposes_partial_continuation_without_overclaim():
    result = orchestrate_business_process("posting order", ROOT, max_steps=2)
    index = result["response_index"]
    assert index["canonical_artifact_ids"]
    assert index["phase_count"] == sum(s["counts_as_process_phase"] for s in result["steps"])
    assert index["report_section_count"] == len(result["steps"])
    assert index["claim_citation_count"] >= len(result["claim_citations"])
    assert index["source_citation_count"] == len(
        result["evidence_consumption"]["source_objects"]["citations"])
    assert index["partial"] is True
    assert index["continuation"] == "narrow_query_or_increase_max_steps_within_limits"
    assert index["runtime_verified"] is False



def test_evidence_source_lifecycle_has_exclusive_stale_failed_missing_classification():
    result = orchestrate_business_process("posting order", ROOT)
    assert result["status"] == "success"
    for source in result["evidence_source_status"].values():
        assert all(type(source[k]) is bool for k in
                   ("attempted", "retrieved", "consumed", "stale",
                    "missing", "failed", "irrelevant"))
        assert not (source["stale"] and source["missing"])
        assert not (source["failed"] and source["missing"])
        assert source["attempted"] != source["irrelevant"]



def test_intent_specific_evidence_requirement_manifest():
    cases = [
        ("jelaskan alur posting order di datascrip", "business_process",
         {"canonical_catalog", "rbp", "dependency_graph", "source_objects"}),
        ("apa dampak perubahan Sales-Post", "impact",
         {"canonical_catalog", "dependency_graph", "source_objects"}),
        ("lihat source Codeunit 80", "object_or_source", {"source_objects"}),
    ]
    for query, intent, mandatory in cases:
        result = orchestrate_business_process(query, ROOT, inspect_source=False)
        assert result["evidence_requirements"]["intent"] == intent
        assert set(result["evidence_requirements"]["mandatory"]) == mandatory
        assert result["evidence_requirements"]["runtime_verified"] is False



def test_mandatory_evidence_assessment_does_not_claim_unattempted_sources():
    result = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    req = result["evidence_requirements"]
    assert req["intent"] == "business_process"
    assert req["mandatory_satisfied"] is False
    assert req["assessment"]["dependency_graph"] == "not_attempted"
    assert req["assessment"]["source_objects"] == "not_attempted"
    assert {"dependency_graph", "source_objects"} <= {
        item["source"] for item in req["mandatory_unmet"]}
    assert req["runtime_verified"] is False


def test_source_only_evidence_policy_marks_nonmandatory_sources_irrelevant():
    result = orchestrate_business_process("lihat source Codeunit 80", ROOT,
                                          inspect_source=False)
    req = result["evidence_requirements"]
    assert req["intent"] == "object_or_source"
    assert req["assessment"]["canonical_catalog"] == "irrelevant"
    assert req["assessment"]["rbp"] == "irrelevant"
    assert req["assessment"]["dependency_graph"] == "irrelevant"
    assert req["mandatory_satisfied"] is False



def test_mandatory_evidence_recovery_actions_are_source_specific():
    result = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    requirements = result["evidence_requirements"]
    actions = {item["source"]: item for item in requirements["next_actions"]}
    assert set(actions) == {item["source"] for item in requirements["mandatory_unmet"]}
    assert actions["dependency_graph"]["action"] == "resolve_graph_provenance"
    assert actions["source_objects"]["action"] == "inspect_verified_source_spans"
    assert all(item["reason"] == requirements["assessment"][item["source"]]
               for item in actions.values())
    assert result["trace_executed"] is False



def test_source_only_query_skips_irrelevant_graph_tool(monkeypatch):
    from nav_ai import agent_contract
    called = []
    original = agent_contract.call_tool

    def tracked(name, arguments):
        called.append(name)
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", tracked)
    result = orchestrate_business_process("lihat source Codeunit 80", ROOT)
    assert result["evidence_requirements"]["intent"] == "object_or_source"
    assert "discover_business_process" not in called
    assert "analyze_business_process" not in called
    assert "trace_process_recursive" not in called
    assert result["targeted_trace"]["status"] == "source_only_no_recursive_trace"
    assert result["runtime_verified"] is False



def test_source_only_explicit_object_reads_directly_with_bounded_budget(monkeypatch):
    from nav_ai import agent_contract
    calls = []
    original = agent_contract.call_tool

    def tracked(name, arguments):
        calls.append((name, arguments))
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", tracked)
    result = orchestrate_business_process(
        "lihat source Codeunit 80", ROOT, max_source_reads=1)
    assert result["direct_source"]["target"] == "Codeunit 80"
    assert result["direct_source"]["runtime_verified"] is False
    assert result["source_reads"] <= 1
    assert any(name == "get_object_source" and args["target"] == "Codeunit 80"
               for name, args in calls)
    assert not any(name in ("analyze_business_process", "trace_process_recursive")
                   for name, _ in calls)


def test_source_only_zero_source_budget_skips_direct_read(monkeypatch):
    from nav_ai import agent_contract
    called = []
    original = agent_contract.call_tool

    def tracked(name, arguments):
        called.append(name)
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", tracked)
    result = orchestrate_business_process(
        "lihat source Codeunit 80", ROOT, max_source_reads=0)
    assert result["direct_source"] is None
    assert result["source_reads"] == 0
    assert "get_object_source" not in called



def test_failed_direct_reader_does_not_count_as_retrieved_source(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def failed_reader(name, arguments):
        if name == "get_object_source":
            return {"status": "unavailable", "reason": "fixture"}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", failed_reader)
    result = orchestrate_business_process("lihat source Codeunit 80", ROOT,
                                          max_source_reads=1)
    assert result["direct_source"]["reader"]["status"] == "unavailable"
    assert result["source_reads"] == 1
    assert result["evidence_source_status"]["source_objects"]["failed"] is True
    assert result["evidence_requirements"]["mandatory_satisfied"] is False
    assert result["evidence_requirements"]["assessment"]["source_objects"] == "failed"



def test_source_only_success_does_not_claim_mandatory_evidence_complete(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def reader(name, arguments):
        if name == "get_object_source":
            return {"status": "success", "source": "OBJECT Codeunit 80"}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", reader)
    result = orchestrate_business_process("lihat source Codeunit 80", ROOT,
                                          max_source_reads=1)
    assert result["status"] == "success"
    assert result["direct_source"]["reader"]["status"] == "success"
    assert result["evidence_requirements"]["mandatory_satisfied"] is False
    assert result["evidence_requirements"]["assessment"]["source_objects"] == "retrieved_not_consumed"
    assert result["runtime_verified"] is False



def test_evidence_completeness_is_separate_from_tool_status():
    partial = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    assert partial["status"] == "success"
    assert partial["evidence_completeness"] == "partial"
    assert partial["evidence_requirements"]["mandatory_satisfied"] is False


def test_unresolved_source_only_has_unresolved_evidence_completeness(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def unavailable(name, arguments):
        if name == "get_object_source":
            return {"status": "unavailable"}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", unavailable)
    result = orchestrate_business_process("lihat source Codeunit 80", ROOT)
    if result["steps"]:
        assert result["evidence_completeness"] == "partial"
    else:
        assert result["status"] == "unresolved"
        assert result["evidence_completeness"] == "unresolved"



def test_mandatory_retrieval_summary_tracks_each_evidence_stage():
    result = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    req = result["evidence_requirements"]
    summary = req["retrieval_summary"]
    assert set(summary) == {"attempted", "retrieved", "consumed", "unmet"}
    assert set(summary["attempted"]) == {"canonical_catalog", "rbp"}
    assert {"dependency_graph", "source_objects"} <= set(summary["unmet"])
    assert set(summary["consumed"]) <= set(summary["retrieved"])
    assert set(summary["retrieved"]) <= set(summary["attempted"])
    assert set(summary["unmet"]) == {
        name for name in req["mandatory"] if req["assessment"][name] != "consumed"}



def test_direct_source_empty_success_does_not_satisfy_retrieval(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def empty_reader(name, arguments):
        if name == "get_object_source":
            return {"status": "success"}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", empty_reader)
    result = orchestrate_business_process("lihat source Codeunit 80", ROOT,
                                          max_source_reads=1)
    assert result["direct_source"]["reader"]["status"] == "success"
    assert result["evidence_source_status"]["source_objects"]["retrieved"] is False
    assert result["evidence_requirements"]["mandatory_satisfied"] is False



def test_bare_nav_object_identity_routes_to_source_without_graph(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool
    called = []

    def tracked(name, arguments):
        called.append(name)
        if name == "get_object_source":
            return {"status": "success", "source": "OBJECT Codeunit 80"}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", tracked)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["evidence_requirements"]["intent"] == "object_or_source"
    assert result["direct_source"]["target"] == "Codeunit 80"
    assert result["status"] == "success"
    assert "analyze_business_process" not in called
    assert "discover_business_process" not in called
    assert "trace_process_recursive" not in called



def test_retrieved_unconsumed_source_is_not_simultaneously_missing(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def source_reader(name, arguments):
        if name == "get_object_source":
            return {"status": "success", "source": "OBJECT Codeunit 80"}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", source_reader)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    source = result["evidence_source_status"]["source_objects"]
    assert source["retrieved"] is True
    assert source["consumed"] is False
    assert source["missing"] is False
    assert result["evidence_requirements"]["assessment"]["source_objects"] == "retrieved_not_consumed"
    assert result["evidence_completeness"] == "partial"



def test_direct_reader_provenance_can_satisfy_source_only_mandatory_evidence(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def verified_reader(name, arguments):
        if name == "get_object_source":
            return {
                "status": "success", "tool_name": "get_object_source",
                "result": {
                    "target": "Codeunit 80", "source": "1: OBJECT Codeunit 80",
                    "source_file": "codeunit/Codeunit80.txt",
                    "source_sha256": "a" * 64,
                    "line_start": 1, "line_end": 1,
                    "source_citation": "codeunit/Codeunit80.txt:1-1",
                    "runtime_executed": False,
                },
            }
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", verified_reader)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["evidence_requirements"]["mandatory_satisfied"] is True
    assert result["evidence_requirements"]["assessment"]["source_objects"] == "consumed"
    assert result["evidence_completeness"] == "complete"
    assert result["runtime_verified"] is False



def test_direct_reader_rejects_mismatched_source_line_numbers(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def mismatched_reader(name, arguments):
        if name == "get_object_source":
            return {
                "status": "success", "tool_name": "get_object_source",
                "result": {
                    "target": "Codeunit 80", "source": "2: OBJECT Codeunit 80",
                    "source_file": "codeunit/Codeunit80.txt",
                    "source_sha256": "a" * 64,
                    "line_start": 1, "line_end": 1,
                    "source_citation": "codeunit/Codeunit80.txt:1-1",
                    "runtime_executed": False,
                },
            }
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", mismatched_reader)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["evidence_source_status"]["source_objects"]["retrieved"] is True
    assert result["evidence_source_status"]["source_objects"]["consumed"] is False
    assert result["evidence_completeness"] == "partial"



def test_direct_source_provenance_does_not_claim_independent_hash_verification(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def attested_reader(name, arguments):
        if name == "get_object_source":
            return {"status": "success", "tool_name": "get_object_source",
                    "result": {"target": "Codeunit 80",
                               "source": "1: OBJECT Codeunit 80",
                               "source_file": "codeunit/Codeunit80.txt",
                               "source_sha256": "a" * 64,
                               "line_start": 1, "line_end": 1,
                               "source_citation": "codeunit/Codeunit80.txt:1-1",
                               "runtime_executed": False}}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", attested_reader)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["direct_source_provenance"] == {
        "status": "reader_attested", "reader_sha256_present": True,
        "independent_hash_verified": False, "runtime_verified": False}
    assert result["evidence_completeness"] == "complete"



def test_direct_reader_rejects_citation_from_different_nav_object(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def mismatched_object(name, arguments):
        if name == "get_object_source":
            return {"status": "success", "tool_name": "get_object_source",
                    "result": {"target": "Codeunit 80",
                               "source": "1: OBJECT Codeunit 80",
                               "source_file": "codeunit/Codeunit90.txt",
                               "source_sha256": "a" * 64,
                               "line_start": 1, "line_end": 1,
                               "source_citation": "codeunit/Codeunit90.txt:1-1",
                               "runtime_executed": False}}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", mismatched_object)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["evidence_source_status"]["source_objects"]["retrieved"] is True
    assert result["evidence_source_status"]["source_objects"]["consumed"] is False
    assert result["evidence_completeness"] == "partial"



def test_invalid_attested_reader_is_verification_failure(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def invalid_attestation(name, arguments):
        if name == "get_object_source":
            return {"status": "success", "tool_name": "get_object_source",
                    "result": {"target": "Codeunit 80",
                               "source": "1: OBJECT Codeunit 80",
                               "source_file": "codeunit/Codeunit90.txt",
                               "source_sha256": "a" * 64,
                               "line_start": 1, "line_end": 1,
                               "source_citation": "codeunit/Codeunit90.txt:1-1",
                               "runtime_executed": False}}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", invalid_attestation)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["evidence_source_status"]["source_objects"]["failed"] is True
    assert result["evidence_source_status"]["source_objects"]["missing"] is False
    assert result["evidence_consumption"]["source_objects"]["status"] == "failed"
    assert result["evidence_requirements"]["assessment"]["source_objects"] == "failed"
    assert result["evidence_requirements"]["next_actions"][0]["action"] == "retry_source_tool"



def test_source_only_unverified_payload_cannot_pass_answer_gate(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def legacy_reader(name, arguments):
        if name == "get_object_source":
            return {"status": "success", "source": "OBJECT Codeunit 80"}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", legacy_reader)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["status"] == "success"
    assert result["answer_ready"] is False
    assert result["answer_gate"]["status"] == "mandatory_evidence_unmet"
    assert result["answer_gate"]["mandatory_unmet"][0]["source"] == "source_objects"


def test_verified_source_only_payload_passes_answer_gate(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def attested_reader(name, arguments):
        if name == "get_object_source":
            return {"status": "success", "tool_name": "get_object_source",
                    "result": {"target": "Codeunit 80",
                               "source": "1: OBJECT Codeunit 80",
                               "source_file": "codeunit/Codeunit80.txt",
                               "source_sha256": "a" * 64,
                               "line_start": 1, "line_end": 1,
                               "source_citation": "codeunit/Codeunit80.txt:1-1",
                               "runtime_executed": False}}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", attested_reader)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["answer_ready"] is True
    assert result["answer_gate"]["status"] == "ready"
    assert result["answer_gate"]["runtime_verified"] is False
    assert result["evidence_consumption"]["source_objects"]["status"] == "reader_attested"



def test_empty_successful_attested_source_reader_fails_closed(monkeypatch):
    from nav_ai import agent_contract
    original = agent_contract.call_tool

    def empty_reader(name, arguments):
        if name == "get_object_source":
            return {"status": "success", "tool_name": "get_object_source",
                    "result": {"target": "Codeunit 80", "source": ""}}
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", empty_reader)
    result = orchestrate_business_process("Codeunit 80", ROOT)
    assert result["status"] == "unresolved"
    assert result["answer_ready"] is False
    assert result["answer_gate"]["status"] == "no_usable_evidence"
    assert result["evidence_requirements"]["assessment"]["source_objects"] == "failed"
    assert result["evidence_source_status"]["source_objects"]["missing"] is False



def test_rule_and_data_flow_queries_require_graph_and_source_evidence():
    for query in ("aturan posting order", "data flow posting order"):
        result = orchestrate_business_process(query, ROOT, inspect_source=False)
        assert result["evidence_requirements"]["intent"] == "impact"
        assert result["evidence_requirements"]["mandatory"] == [
            "canonical_catalog", "dependency_graph", "source_objects"]
        assert result["answer_ready"] is False
        assert "dependency_graph" in result["evidence_requirements"]["retrieval_summary"]["unmet"]
        assert "source_objects" in result["evidence_requirements"]["retrieval_summary"]["unmet"]



def test_evidence_fusion_preserves_process_identity_and_static_provenance():
    result = orchestrate_business_process("posting order WMS", ROOT, inspect_source=False)
    assert result["status"] == "success"
    fusion = result["evidence_fusion"]
    assert all(entry["canonical_process"] in ("sales_order", "warehouse")
               for entry in fusion["deduplicated"] + fusion["unresolved"])
    for entry in fusion["deduplicated"]:
        assert entry["evidence_class"] == "source_token_correlated_report"
        assert entry["semantic_verified"] is False
        assert entry["runtime_verified"] is False
        assert entry["provenance"]
        for provenance in entry["provenance"]:
            assert provenance["canonical_process"] == entry["canonical_process"]
            assert "object_references" in provenance
            assert "procedure_references" in provenance
    for entry in fusion["conflicts"]:
        assert entry["canonical_process"] in ("sales_order", "warehouse")
        assert entry["requires_semantic_review"] is True
        assert entry["classification"] == "potential_narrative_disagreement"
        assert entry["confirmed_semantic_contradiction"] is False
        assert len(entry["observations"]) >= 2



def test_claim_coverage_exposes_explicit_unverified_gaps():
    result = orchestrate_business_process("jelaskan alur posting order di datascrip",
                                          ROOT, inspect_source=False)
    coverage = result["claim_coverage_by_kind"]
    assert set(("entrypoint", "branch", "validation", "ledger", "transaction",
                "exception")).issubset(coverage)
    for kind, item in coverage.items():
        assert item["semantically_verified"] == 0, (kind, item)
        assert item["runtime_verified"] is False, (kind, item)
        assert item["gap"] in ("semantic_verification_missing",
                               "source_correlation_missing", "claim_not_observed")
        assert item["status"] in ("token_correlated_not_semantically_verified",
                                  "reported_without_source_correlation", "not_observed")



def test_targeted_trace_policy_never_traces_source_only_or_report_only(monkeypatch):
    from nav_ai import agent_contract
    calls = []
    original = agent_contract.call_tool

    def observed_call(name, arguments):
        calls.append(name)
        if name == "trace_process_recursive":
            raise AssertionError("recursive tracing must not run")
        return original(name, arguments)

    monkeypatch.setattr(agent_contract, "call_tool", observed_call)
    source = orchestrate_business_process("Codeunit 80", ROOT, inspect_source=True)
    assert source["targeted_trace"]["status"] == "source_only_no_recursive_trace"
    assert source["targeted_trace"]["policy"]["attempt_count"] == 0
    report = orchestrate_business_process("posting order", ROOT, inspect_source=False)
    assert report["targeted_trace"]["status"] == "report_only"
    assert report["targeted_trace"]["policy"]["attempt_count"] == 0
    assert "trace_process_recursive" not in calls



def test_trace_evidence_never_promotes_static_edges_to_runtime_proof():
    result = orchestrate_business_process("posting order", ROOT, max_steps=8)
    trace = result["targeted_trace"]
    assert trace["policy"]["checkpoint_reuse"] == "verified_fingerprint_scoped_process_cache"
    assert trace["policy"]["checkpoint_persistence"] == "process_local_only"
    assert trace["policy"]["checkpoint_hits"] >= 0
    assert trace["policy"]["verified_graph_evidence_reuse_is_trace_checkpoint"] is False
    assert trace["policy"]["verified_graph_evidence_reused"] >= 0
    assert trace["policy"]["max_targets"] == 1
    assert trace["policy"]["max_depth"] == 2
    assert trace["policy"]["max_nodes"] == 40
    assert trace["policy"]["timeout_seconds"] == 10
    assert trace["policy"]["attempt_count"] <= 1
    for step in result["steps"]:
        evidence = step.get("trace_evidence")
        if evidence:
            assert evidence["evidence_class"] == "bounded_static_call_graph"
            assert evidence["procedure_gap_resolved"] is False
            assert evidence["semantic_verified"] is False
            assert evidence["runtime_verified"] is False
            if evidence["call_edges"]:
                assert step["evidence_coverage"]["trace_evidence_class"] == "inferred_call_edges"
                assert step["evidence_coverage"]["claim_semantics_verified"] is False



def test_structured_evidence_package_is_bounded_and_static():
    result = orchestrate_business_process("posting order", ROOT)
    package = result["structured_evidence"]
    assert package["runtime_verified"] is False
    performance = result["retrieval_performance"]
    assert performance["elapsed_ms"] >= 0
    assert performance["source_timings_ms"]["canonical_retrieval"] >= 0
    assert performance["trace_checkpoint_hits"] >= 0
    assert package["claim_coverage_by_kind"] == result["claim_coverage_by_kind"]
    assert package["source_consumption_status"]
    assert "dependency_graph_provenance" in package
    assert len(package["transaction_boundaries"]) <= 24
    assert len(package["ledger_effects"]) <= 24
    assert package["canonical_artifact_ids"] == result["response_index"]["canonical_artifact_ids"]
    assert len(package["source_citations"]) <= 120
    assert len(package["claim_citations"]) <= 120
    assert len(package["unresolved"]) <= 40
    assert package["continuation"] == result["response_index"]["continuation"]
    assert all("artifact_id" in phase and "gaps" in phase for phase in package["phases"])



def test_trace_checkpoint_reuse_and_fingerprint_invalidation():
    from nav_ai import business_process_orchestrator as module
    module._TRACE_CHECKPOINTS.clear()
    try:
        key = ("datascrip", "/data", "source-digest-a", "graph-digest-a",
               "Codeunit 80.Post", 2, 40)
        response = {"status": "success", "result": {"call_edges": [{"src": "a", "dst": "b"}]}}
        module._trace_checkpoint_put(key, response)
        response["result"]["call_edges"].clear()
        cached = module._trace_checkpoint_get(key)
        assert len(cached["result"]["call_edges"]) == 1
        cached["result"]["call_edges"].clear()
        assert len(module._trace_checkpoint_get(key)["result"]["call_edges"]) == 1
        assert module._trace_checkpoint_get(key[:2] + ("source-digest-b",) + key[3:]) is None
        assert module._trace_checkpoint_get(key[:3] + ("graph-digest-b",) + key[4:]) is None
    finally:
        module._TRACE_CHECKPOINTS.clear()


def test_trace_checkpoint_eviction_is_bounded(monkeypatch):
    from nav_ai import business_process_orchestrator as module
    module._TRACE_CHECKPOINTS.clear()
    monkeypatch.setattr(module, "_TRACE_CHECKPOINT_LIMIT", 2)
    try:
        for i in range(3):
            module._trace_checkpoint_put(("datascrip", "source", i), {"value": i})
        assert len(module._TRACE_CHECKPOINTS) == 2
        assert module._trace_checkpoint_get(("datascrip", "source", 0)) is None
        assert module._trace_checkpoint_get(("datascrip", "source", 2)) == {"value": 2}
    finally:
        module._TRACE_CHECKPOINTS.clear()



def test_independent_discovery_and_graph_reads_execute_concurrently(monkeypatch):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    from nav_ai import business_process_orchestrator as module
    from nav_ai import agent_contract
    barrier = Barrier(2, timeout=3)
    observed = []

    def concurrent_read(name, arguments):
        if name in ("discover_business_process", "analyze_business_process"):
            observed.append(name)
            barrier.wait()
            return {"status": "unresolved", "result": {"processes": []}}
        return {"status": "unresolved"}

    monkeypatch.setattr(agent_contract, "call_tool", concurrent_read)
    monkeypatch.setattr(module, "retrieve_business_evidence",
                        lambda *a, **kw: {"status": "unresolved", "evidence": []})
    result = module.orchestrate_business_process("posting sales order",
                                                  inspect_source=True, max_steps=1)
    assert set(observed) == {"discover_business_process", "analyze_business_process"}
    assert result["retrieval_performance"]["source_timings_ms"]["discover_business_process"] >= 0
    assert result["retrieval_performance"]["source_timings_ms"]["analyze_business_process"] >= 0



def test_graph_correlation_diagnostics_are_hints_not_evidence():
    result = orchestrate_business_process(
        "jelaskan alur posting order di datascrip", ROOT, inspect_source=False)
    diagnostics = result["graph_correlation_diagnostics"]
    assert diagnostics["hint_only"] is True
    assert diagnostics["correlation_method"] == "nav_type_numeric_id_or_casefolded_object_identity"
    assert diagnostics["canonical_object_total"] >= len(diagnostics["canonical_objects"])
    assert diagnostics["indexed_node_object_total"] >= len(diagnostics["indexed_node_objects"])
    assert diagnostics["matching_object_count"] == 0
    assert diagnostics["unmatched_canonical_objects"] == diagnostics["canonical_objects"]
    assert result["answer_gate"]["ready"] is False
    assert result["trace_executed"] is False


def test_answer_gate_distinguishes_evidence_readiness_from_process_coverage():
    result = orchestrate_business_process(
        "jelaskan alur posting order di datascrip", ROOT, inspect_source=False)
    gate = result["answer_gate"]
    assert gate["scope"] == "mandatory_evidence_readiness_not_complete_process_coverage"
    assert gate["complete_process_coverage"] is False
    assert gate["claims_semantically_verified"] == 0
    assert gate["response_partial"] is True
    assert "report_only_requested" in gate["unresolved_reasons"]


def test_step_budget_is_reader_continuation_not_recursive_trace():
    result = orchestrate_business_process(
        "jelaskan alur posting order di datascrip", ROOT,
        inspect_source=False, max_steps=1)
    continuation = result["targeted_trace"]["coverage_continuation"]
    assert continuation["required"] is True
    assert "step_budget_reached" in continuation["reasons"]
    assert continuation["action"] == "increase_bounded_reader_budget_or_narrow_query"
    assert continuation["recursive_trace_for_budget_only"] is False
    assert result["trace_executed"] is False
    assert result["answer_gate"]["complete_process_coverage"] is False


def test_real_datascrip_source_budget_continuation_does_not_force_trace():
    result = orchestrate_business_process(
        "jelaskan alur posting order di datascrip", ROOT,
        inspect_source=True, max_steps=1)
    continuation = result["targeted_trace"]["coverage_continuation"]
    assert continuation["required"] is True
    assert "step_budget_reached" in continuation["reasons"]
    assert continuation["recursive_trace_for_budget_only"] is False
    assert result["answer_gate"]["response_partial"] is True
    assert result["answer_gate"]["complete_process_coverage"] is False
    assert result["targeted_trace"]["policy"]["attempt_count"] <= 1


def test_graph_correlation_diagnostics_flag_unrelated_root_without_proving_reachability():
    result = orchestrate_business_process(
        "jelaskan alur posting order di datascrip", ROOT,
        inspect_source=True, max_steps=1)
    diag = result["graph_correlation_diagnostics"]
    assert diag["unrelated_root_is_process_evidence"] is False
    assert isinstance(diag["unrelated_indexed_roots"], list)
    assert diag["canonical_graph_relevant"] == (diag["matching_object_count"] > 0)
    assert diag["root_identity_is_reachability_proof"] is False


def test_index_qualified_procedure_references_are_explicit_and_bounded(tmp_path, monkeypatch):
    from nav_ai import reconstruction_index
    report = '### Phase\nCodeunit 80.CheckDeptMAS; Page 42.Release; posting and shipping.\n'
    pattern = r'\b(?:Codeunit|Page|Table|Report|XMLport|Query)\s*\d{1,8}\.((?!txt\b)[A-Za-z_][A-Za-z_0-9]*)\b'
    report += 'Codeunit5763.txt:1205-1209; Codeunit 5763.CheckDeptMAS.\n'
    assert set(reconstruction_index.re.findall(
        pattern, report, flags=reconstruction_index.re.IGNORECASE)) == {'CheckDeptMAS', 'Release'}
    comma_pattern = r'\b(?:Codeunit|Page|Table|Report|XMLport|Query)\s*\d{1,8}\s*,\s*`([A-Za-z_][A-Za-z_0-9]*)`'
    assert reconstruction_index.re.findall(
        comma_pattern, 'Codeunit 5763, `CheckDeptMAS` (Codeunit5763.txt:1205-1209)',
        flags=reconstruction_index.re.IGNORECASE) == ['CheckDeptMAS']
    assert reconstruction_index.re.findall(
        comma_pattern, 'Codeunit5763.txt:1205-1209',
        flags=reconstruction_index.re.IGNORECASE) == []


def test_stage10_12_graph_roots_are_stable_and_span_verification_is_not_direct_read():
    """Separate verified report spans from get_object_source calls and pin current roots."""
    query = "posting Sales Order di Datascrip"
    results = [
        orchestrate_business_process(query, ROOT, company="datascrip",
                                     inspect_source=True, max_steps=12,
                                     max_source_reads=8)
        for _ in range(2)
    ]
    expected_roots = [
        "Codeunit 82.Code",
        "Codeunit 80.PostItemJnlLine",
        "Codeunit 5763.CheckDeptMAS",
    ]
    shapes = []
    for result in results:
        assert result["status"] == "success", result
        graph = result["evidence_consumption"]["dependency_graph"]
        assert graph["status"] == "consumed", graph
        assert graph["roots"] == expected_roots, graph
        shapes.append([(item["root"], item["visited_count"], item["truncated"])
                       for item in result["graph_fallback"]["processes"]])
        source = result["evidence_consumption"]["source_objects"]
        assert source["status"] == "span_verified", source
        assert source["citations"], source
        assert source["fallback_reads_attempted"] == 0, source
        assert result["source_reads"] == 0
        assert result["direct_source"] is None
        assert result["direct_source_provenance"]["independent_hash_verified"] is False
        assert result["runtime_verified"] is False
    assert shapes[0] == shapes[1]


def test_stage17_process_intent_preserves_source_evidence_request():
    from nav_ai.business_process_orchestrator import _classify_query_intent
    cases = [
        ("Jelaskan alur posting Sales Order beserta bukti source", "business_process"),
        ("Jelaskan alur posting Sales Order", "business_process"),
        ("Explain business process with code and procedure evidence", "business_process"),
        ("Apa fungsi Codeunit 80?", "object_or_source"),
        ("lihat source Codeunit 80", "object_or_source"),
        ("Codeunit 80", "object_or_source"),
        ("Apa dampak perubahan Codeunit 80?", "impact"),
        ("alur data Sales Order", "impact"),
    ]
    for query, expected in cases:
        assert _classify_query_intent(query) == expected


def test_stage17_object_evidence_does_not_require_canonical_process_steps():
    import inspect
    from nav_ai import business_process_orchestrator as module
    source = inspect.getsource(module.orchestrate_business_process)
    assert 'if not steps and intent == "business_process":' in source
    assert 'if inspect_source and not consumed_citations and not direct_source:' in source


def test_stage17_intent_matrix_mutation_error_comparison_requires_impact_evidence():
    from nav_ai.business_process_orchestrator import _classify_query_intent
    cases = [
        ("Apa yang diubah Codeunit 80?", "impact"),
        ("Where does Codeunit 80 MODIFY Sales Header?", "impact"),
        ("Mengapa error saat posting Sales Order?", "impact"),
        ("Debug failure pada Codeunit 80", "impact"),
        ("Bandingkan Codeunit 80 vs Codeunit 81", "impact"),
        ("Apa beda Table 36 dan Table 37?", "impact"),
        ("Jelaskan alur posting Sales Order beserta source", "business_process"),
        ("Apa fungsi Codeunit 80?", "object_or_source"),
    ]
    for query, expected in cases:
        assert _classify_query_intent(query) == expected, query


def test_stage17_comparison_requires_both_source_objects(monkeypatch):
    from nav_ai import business_process_orchestrator as module
    from nav_ai import agent_contract
    observed = []
    def reader(name, args):
        if name == "get_object_source":
            observed.append(args["target"])
            return {"status": "success", "result": {"source": "1: OBJECT " + args["target"]}}
        return {"status": "unresolved", "result": {"processes": []}}
    monkeypatch.setattr(agent_contract, "call_tool", reader)
    monkeypatch.setattr(module, "retrieve_business_evidence",
                        lambda *a, **kw: {"status": "unresolved", "evidence": []})
    result = module.orchestrate_business_process(
        "Bandingkan Codeunit 80 vs Codeunit 81", ROOT,
        company="datascrip", max_steps=1, max_source_reads=2)
    assert observed == ["Codeunit 80", "Codeunit 81"]
    assert result["comparison_evidence"]["two_sided_source_retrieved"] is True
    assert result["comparison_evidence"]["semantically_verified"] is False
    assert result["source_reads"] == 2
    limited = module.orchestrate_business_process(
        "Bandingkan Codeunit 80 vs Codeunit 81", ROOT,
        company="datascrip", max_steps=1, max_source_reads=1)
    assert limited["comparison_evidence"]["two_sided_source_retrieved"] is False
    assert limited["answer_gate"]["ready"] is False
    assert "comparison_source_incomplete" in limited["answer_gate"]["unresolved_reasons"]


def test_stateless_continuation_cursor_advances_without_repeating_report_sections():
    query = "jelaskan alur posting order di datascrip"
    first = orchestrate_business_process(query, ROOT, inspect_source=False, max_steps=3)
    cursor = first["continuation"]["cursor"]
    assert cursor and cursor["offset"] > 0
    second = orchestrate_business_process(
        query, ROOT, inspect_source=False, max_steps=3, continuation_cursor=cursor)
    assert second["status"] == "success"
    assert second["continuation"]["resumed"] is True
    assert second["continuation"]["current_offset"] == cursor["offset"]
    first_spans = {(s["artifact_id"], s["report_line_start"], s["report_line_end"])
                   for s in first["steps"]}
    second_spans = {(s["artifact_id"], s["report_line_start"], s["report_line_end"])
                    for s in second["steps"]}
    assert second_spans and not (first_spans & second_spans)
    assert second["runtime_verified"] is False


def test_stateless_continuation_cursor_rejects_wrong_query_and_offset():
    query = "jelaskan alur posting order di datascrip"
    first = orchestrate_business_process(query, ROOT, inspect_source=False, max_steps=3)
    cursor = first["continuation"]["cursor"]
    assert cursor
    wrong = orchestrate_business_process(
        "posting order WMS", ROOT, inspect_source=False,
        max_steps=3, continuation_cursor=cursor)
    assert wrong["status"] == "invalid_continuation_cursor"
    malformed = orchestrate_business_process(
        query, ROOT, inspect_source=False, max_steps=3,
        continuation_cursor={"identity": cursor["identity"], "offset": -1})
    assert malformed["status"] == "invalid_continuation_cursor"


def test_stateless_continuation_cursor_reaches_eof_without_phantom_page():
    query = "jelaskan alur posting order di datascrip"
    cursor = None
    seen = set()
    for _ in range(100):
        result = orchestrate_business_process(
            query, ROOT, inspect_source=False, max_steps=20,
            continuation_cursor=cursor)
        assert result["status"] == "success"
        for step in result["steps"]:
            key = (step["artifact_id"], step["report_line_start"], step["report_line_end"])
            assert key not in seen
            seen.add(key)
        next_cursor = result["continuation"]["cursor"]
        if next_cursor is None:
            assert result["continuation"]["has_more"] is False
            assert result["continuation"]["eligible_total"] == len(seen)
            break
        assert next_cursor["offset"] == len(seen)
        cursor = next_cursor
    else:
        raise AssertionError("cursor did not reach EOF within 100 pages")
    assert len(seen) > 20


def test_stateless_continuation_cursor_does_not_reprobe_posting_dispatch(monkeypatch):
    from nav_ai import agent_contract
    query = "jelaskan alur posting order di datascrip"
    initial = orchestrate_business_process(query, ROOT, inspect_source=False, max_steps=3)
    cursor = initial["continuation"]["cursor"]
    assert cursor
    probes = []

    def fake_tool(name, params):
        if name == "get_object_source":
            probes.append((params.get("target"), params.get("start_line")))
        return {"status": "unavailable"}

    monkeypatch.setattr(agent_contract, "call_tool", fake_tool)
    resumed = orchestrate_business_process(
        query, ROOT, inspect_source=True, max_steps=3,
        max_source_reads=3, continuation_cursor=cursor)
    assert resumed["status"] == "success"
    assert resumed["active_posting_dispatch"]["status"] == "not_reprobed_on_continuation"
    assert resumed["active_posting_dispatch"]["source_static_verified"] is False
    assert resumed["continuation"]["posting_dispatch_reprobe_skipped"] is True
    assert not any(target == "Page 42" and line == 2134 for target, line in probes)
    assert not any(target == "Codeunit 50081" and line in (27, 95)
                   for target, line in probes)


def test_stage17_2_specific_error_and_mutation_diff_require_observed_context():
    error = orchestrate_business_process(
        "Mengapa posting Sales Order gagal error?", ROOT,
        company="datascrip", inspect_source=False, max_steps=1)
    assert error["answer_gate"]["ready"] is False
    assert "specific_error_context_missing" in error["answer_gate"]["unresolved_reasons"]
    mutation = orchestrate_business_process(
        "Apa yang diubah Codeunit 80?", ROOT,
        company="datascrip", inspect_source=False, max_steps=1)
    assert mutation["answer_gate"]["ready"] is False
    assert "source_diff_missing" in mutation["answer_gate"]["unresolved_reasons"]
    generic = orchestrate_business_process(
        "Apa dampak perubahan Codeunit 80?", ROOT,
        company="datascrip", inspect_source=False, max_steps=1)
    assert "source_diff_missing" not in generic["answer_gate"]["unresolved_reasons"]


def test_stage17_grounded_comparison_answer_requires_exact_active_source(monkeypatch):
    from nav_ai import business_process_orchestrator as module, agent_contract
    source81 = "\\n".join((
        "1: OBJECT Codeunit 81 Sales-Post (Yes/No)",
        "34:       SalesPostViaJobQueue@1000 : Codeunit 88;",
        "41:               Selection := STRMENU(Text000,3);",
        "42:               IF Selection = 0 THEN",
        "43:                 EXIT;",
        "44:               Ship := Selection IN [1,3];",
        "45:               Invoice := Selection IN [2,3];",
        '68:         IF SalesSetup."Post with Job Queue" THEN',
        "69:           SalesPostViaJobQueue.EnqueueSalesDoc(SalesHeader)",
        "70:         ELSE",
        '71:           CODEUNIT.RUN(CODEUNIT::"Sales-Post",SalesHeader);',
    ))
    def reader(name, args):
        if name == "get_object_source":
            target = args["target"]
            return {"status": "success", "result": {
                "source": ("1: OBJECT Codeunit 80 Sales-Post" if target == "Codeunit 80" else source81),
                "source_file": "datascrip.zip!/codeunit/Codeunit" + target.split()[-1] + ".txt"}}
        return {"status": "unresolved", "result": {"processes": []}}
    monkeypatch.setattr(agent_contract, "call_tool", reader)
    monkeypatch.setattr(module, "retrieve_business_evidence",
                        lambda *a, **kw: {"status": "unresolved", "evidence": []})
    full = module.orchestrate_business_process("Bandingkan Codeunit 80 vs Codeunit 81",
                                               ROOT, max_steps=1, max_source_reads=2)
    assert full["grounded_answer"]["status"] == "source_static_verified"
    assert len(full["grounded_answer"]["citations"]) == 3
    assert full["grounded_answer"]["source_static_claims_verified"] == 3
    assert len(full["grounded_answer"]["source_static_claims"]) == 3
    assert full["grounded_answer"]["runtime_verified"] is False
    assert full["answer_gate"]["claims_semantically_verified"] == 0
    limited = module.orchestrate_business_process("Bandingkan Codeunit 80 vs Codeunit 81",
                                                  ROOT, max_steps=1, max_source_reads=1)
    assert limited["grounded_answer"] is None
    assert limited["answer_ready"] is False
    # Reuse the same focused regression for the bounded Codeunit80 object answer.
    source80 = "\n".join((
        "1: OBJECT Codeunit 80 Sales-Post",
        "12:     TableNo=36;",
        "13:     Permissions=TableData 37=imd,",
        "81:           BEGIN",
        "83:             GLSetup.GET;",
        "85:             CheckDeptMAS(Rec);",
        '93:             IF PostingDateExists AND (ReplaceDocumentDate OR ("Document Date" = 0D)) THEN',
        '94:               VALIDATE("Document Date",PostingDate);',
        "96:             CLEARALL;",
    ))
    def direct_reader(name, args):
        if name == "get_object_source":
            return {"status": "success", "result": {
                "source": source80,
                "source_file": "datascrip.zip!/codeunit/Codeunit80.txt",
                "truncated": True}}
        return {"status": "unresolved", "result": {"processes": []}}
    monkeypatch.setattr(agent_contract, "call_tool", direct_reader)
    obj = module.orchestrate_business_process("Apa fungsi Codeunit 80?",
                                               ROOT, max_steps=1, max_source_reads=1)
    assert obj["grounded_answer"]["status"] == "source_static_verified"
    assert obj["grounded_answer"]["source_static_claims_verified"] == 3
    assert obj["grounded_answer"]["runtime_verified"] is False
    missing = source80.replace("83:             GLSetup.GET;", "")
    def missing_reader(name, args):
        if name == "get_object_source":
            return {"status": "success", "result": {
                "source": missing,
                "source_file": "datascrip.zip!/codeunit/Codeunit80.txt"}}
        return {"status": "unresolved", "result": {"processes": []}}
    monkeypatch.setattr(agent_contract, "call_tool", missing_reader)
    incomplete = module.orchestrate_business_process("Apa fungsi Codeunit 80?",
                                                      ROOT, max_steps=1, max_source_reads=1)
    assert incomplete["grounded_answer"] is None



def test_posting_process_validation_does_not_route_to_impact():
    from nav_ai.business_process_orchestrator import _classify_query_intent
    assert _classify_query_intent("Jelaskan alur posting sales order, validasi, shipment, invoice dan ledger") == "business_process"
    assert _classify_query_intent("Apa validasi Sales Order?") == "impact"
