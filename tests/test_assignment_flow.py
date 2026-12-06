from nav_ai.analysis.assignment_flow import analyze_assignment_flow
from nav_ai.analysis.control_flow import analyze_control_flow


def run(source):
    tree = analyze_control_flow(source)
    result = analyze_assignment_flow(tree["nodes"], "sample.txt")
    return tree["nodes"], result


def test_literal_assignment_is_attached_to_later_condition():
    nodes, result = run("Status := 'Released';\nIF Status = 'Released' THEN Post;")
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assert context["known_assignments"][0]["target"] == "Status"
    assert context["known_assignments"][0]["expression"] == "'Released'"
    assert context["known_assignments"][0]["evaluated"] is False


def test_record_field_assignment_is_tracked():
    nodes, _ = run('SalesHeader.Status := SalesHeader.Status::Released;\nIF SalesHeader.Status = SalesHeader.Status::Released THEN Post;')
    known = nodes[-1]["assignment_context"]["alternatives"][0]["known_assignments"]
    assert any(x["target"] == "SalesHeader.Status" for x in known)


def test_reassignment_uses_latest_assignment():
    nodes, _ = run("Status := 'Open';\nStatus := 'Released';\nIF Status = 'Released' THEN Post;")
    known = nodes[-1]["assignment_context"]["alternatives"][0]["known_assignments"]
    status = next(x for x in known if x["target"] == "Status")
    assert status["expression"] == "'Released'"
    assert status["line"] == 2


def test_if_else_assignments_remain_separate_after_branch():
    nodes, _ = run("IF Flag THEN Status := 'Open' ELSE Status := 'Released';\nIF Status = 'Open' THEN Post;")
    context = nodes[1]["assignment_context"]
    assert context["state"] == "multiple_incoming_paths"
    values = {a["known_assignments"][0]["expression"] for a in context["alternatives"]}
    assert values == {"'Open'", "'Released'"}


def test_unknown_call_invalidates_known_assignments():
    nodes, result = run("Status := 'Open';\nMutate(Status);\nIF Status = 'Open' THEN Post;")
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assert context["known_assignments"] == []
    assert any(e["kind"] == "unknown_call_invalidation" for e in result["events"])


def test_call_inside_assignment_invalidates_other_tracked_values():
    nodes, result = run("Status := 'Open';\nOther := GetStatus();\nIF Status = 'Open' THEN Post;")
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assert context["known_assignments"] == []
    assert any(e["kind"] == "unknown_call_invalidation" for e in result["events"])


def test_transitive_assignment_provenance_reaches_condition_context():
    nodes, _ = run(
        "Status := 'Released';\n"
        "SalesHeader.Status := Status;\n"
        "IF SalesHeader.Status = SalesHeader.Status::Released THEN Post;"
    )
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    direct = next(x for x in context["known_assignments"]
                  if x["target"] == "SalesHeader.Status")
    upstream = direct["dependency_chain"]
    assert upstream[0]["state"] == "resolved"
    assert upstream[0]["reference"] == "Status"
    assert upstream[0]["assignment"]["expression"] == "'Released'"


def test_assignment_provenance_does_not_treat_string_contents_as_variables():
    nodes, _ = run(
        "Status := 'Released';\n"
        "Description := 'Status is Released';\n"
        "IF Description = 'Status is Released' THEN Post;"
    )
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    description = next(x for x in context["known_assignments"]
                       if x["target"] == "Description")
    assert description["dependency_chain"] == []


def test_builtin_record_filter_call_preserves_scalar_assignment():
    nodes, result = run(
        "TransactionType := 'IN';\n"
        'StocktakeRule.SETRANGE("Jenis Transaksi", TransactionType);\n'
        "IF TransactionType = 'IN' THEN Post;"
    )
    context = nodes[-1]["assignment_context"]["alternatives"][0]
    assignment = next(x for x in context["known_assignments"]
                      if x["target"] == "TransactionType")
    assert assignment["expression"] == "'IN'"
    assert not any(
        event["kind"] == "unknown_call_invalidation"
        for event in result["events"]
    )


def test_condition_context_ignores_record_function_and_quoted_filter_argument():
    nodes, _ = run('IF GETFILTER("Date Filter") <> \'\' THEN Post;')
    context = nodes[0]["assignment_context"]["alternatives"][0]
    assert context["unresolved_references"] == []
    assert context["known_assignments"] == []


def test_condition_context_keeps_qualified_quoted_record_field_as_one_reference():
    nodes, _ = run(
        'IF SalesHeader."Document Type" = SalesHeader."Document Type"::Order THEN Post;'
    )
    context = nodes[0]["assignment_context"]["alternatives"][0]
    assert context["unresolved_references"] == ['SalesHeader."Document Type"']


def test_condition_context_does_not_treat_method_name_as_variable():
    nodes, _ = run(
        "IF NOT PeriodFormMgt.FindDate('+',Calendar,ItemPeriodLength) THEN EXIT;"
    )
    context = nodes[0]["assignment_context"]["alternatives"][0]
    assert "PeriodFormMgt.FindDate" not in context["unresolved_references"]
    assert "NOT" not in context["unresolved_references"]


def test_sequential_branches_are_compacted_at_configured_path_limit():
    source = "\n".join(
        f"IF Flag{i} THEN Value{i} := {i};"
        for i in range(20)
    )
    nodes, result = run(source)
    assert result["retained_path_state_count"] <= 128
    assert result["max_path_states"] == 128
    assert result["path_compaction_count"] > 0
    assert result["final_path_count"] == 2 ** 20
    assert result["compacted_path_count"] > 0
    last_context = nodes[-1]["assignment_context"]
    assert len(last_context["alternatives"]) <= 128
