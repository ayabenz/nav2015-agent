"""Generic C/AL source-backed conditional cause/effect evidence contracts."""
from nav_ai.analysis.control_flow import analyze_control_flow
from nav_ai.analysis.assignment_flow import analyze_assignment_flow
from nav_ai.analysis.static_causal_evidence import summarize_static_causal_evidence


def _analyze(source):
    cfg = analyze_control_flow(source)
    state = analyze_assignment_flow(cfg["nodes"], "original.txt")
    return summarize_static_causal_evidence(
        state, source_file="original.txt",
        source_sha256="a" * 64,
        cfg_diagnostics=cfg["diagnostics"],
    )


def test_if_guarded_error_is_conditional_static_not_executed():
    result = _analyze(
        "IF DateNotAllowed(PostingDate) THEN\n"
        "  FIELDERROR(PostingDate);"
    )
    assert result["chain_count"] == 1
    chain = result["chains"][0]
    assert chain["claim_status"] == "Conditional"
    assert chain["cause"][0]["condition"] == "DateNotAllowed(PostingDate)"
    assert chain["cause"][0]["outcome"] is True
    assert chain["possible_effect"]["kind"] == "terminal_statement"
    assert chain["execution_verified"] is False
    assert chain["causal_runtime_verified"] is False
    assert chain["source_sha256"] == "a" * 64
    assert chain["source_citation"] == "original.txt:2"


def test_loop_guarded_record_write_is_unknown_when_iteration_unresolved():
    result = _analyze(
        "WHILE More DO\n"
        "  Header.MODIFY;"
    )
    chain = result["chains"][0]
    assert chain["claim_status"] == "Unknown"
    assert "unresolved_loop_iteration" in chain["evidence_gaps"]
    assert chain["possible_effect"]["operation"] == "MODIFY"
    assert chain["database_write_verified"] is False
    assert result["causal_answer_verified"] is False


def test_source_effect_budget_reports_truncation_without_losing_total():
    result = summarize_static_causal_evidence({
        "events": [
            {"kind": "terminal_statement", "line": i + 1,
             "path": [], "operation": "ERROR"}
            for i in range(5)
        ],
    }, source_file="original.txt", source_sha256="b" * 64, max_chains=2)
    assert result["chain_count"] == 2
    assert result["total_effect_candidates"] == 5
    assert result["truncated"] is True
    assert all(x["claim_status"] == "Possible" for x in result["chains"])


def test_unresolved_cfg_parse_prevents_stronger_causal_claim():
    result = summarize_static_causal_evidence({
        "events": [{"kind": "terminal_statement", "line": 7,
                    "path": [{"if": "Approved", "outcome": True}]}],
    }, source_file="original.txt", source_sha256="c" * 64,
       cfg_diagnostics=["Unclosed BEGIN"])
    assert result["chains"][0]["claim_status"] == "Unknown"
    assert "incomplete_cfg_parse" in result["chains"][0]["evidence_gaps"]
