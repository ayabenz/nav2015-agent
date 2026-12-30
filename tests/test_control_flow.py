from nav_ai.analysis.control_flow import analyze_control_flow, tokenize


def test_nested_if_else_preserves_true_false_paths():
    source = """IF Header.Status = Header.Status::Released THEN BEGIN
  Post();
END ELSE
  ERROR('Not released');"""
    result = analyze_control_flow(source, procedure="PostHeader")
    outer = result["nodes"][0]
    assert outer["type"] == "if"
    assert outer["condition"] == "Header.Status = Header.Status::Released"
    assert outer["true_branch"]["type"] == "block"
    assert outer["true_branch"]["children"][0]["source"] == "Post();"
    assert outer["false_branch"]["source"] == "ERROR('Not released');"
    assert result["runtime_evaluated"] is False


def test_nested_if_is_attached_to_true_branch():
    source = """IF A = 1 THEN
 IF B = 2 THEN X := 1 ELSE X := 2
ELSE X := 3;"""
    outer = analyze_control_flow(source)["nodes"][0]
    assert outer["condition"] == "A = 1"
    assert outer["true_branch"]["type"] == "if"
    assert outer["false_branch"]["source"] == "X := 3;"


def test_case_arms_and_default():
    source = """CASE Header.Status OF
  Header.Status::Open: OpenProc();
  Header.Status::Released: ReleaseProc();
ELSE
  ERROR('Invalid');
END;"""
    node = analyze_control_flow(source)["nodes"][0]
    assert node["type"] == "case"
    assert len(node["arms"]) == 2
    assert node["arms"][0]["labels"] == "Header.Status::Open"
    assert node["default"]["source"] == "ERROR('Invalid');"


def test_tokenizer_ignores_control_keywords_inside_comments_and_strings():
    tokens = tokenize("MESSAGE('IF A = 1 THEN'); // ELSE\nIF A THEN X := 1;")
    values = [x["upper"] for x in tokens]
    assert values.count("IF") == 1
    assert "ELSE" not in values


def test_condition_source_lines_are_retained():
    result = analyze_control_flow("\nIF X = 1 THEN\n  DoIt;\nELSE\n  Stop;\n")
    node = result["nodes"][0]
    assert node["condition_span"]["line_start"] == 2
    assert node["line_start"] == 2


def test_absolute_source_line_offset_is_applied_recursively():
    result = analyze_control_flow(
        "IF X = 1 THEN\n  DoIt;\nELSE\n  Stop;",
        line_offset=120,
    )
    node = result["nodes"][0]
    assert node["line_start"] == 121
    assert node["condition_span"]["line_start"] == 121
    assert node["true_branch"]["line_start"] == 122
    assert node["false_branch"]["line_start"] == 124


def test_case_parser_accepts_more_than_128_arms():
    arms = "\n".join(f"  {index}: Handle{index}();" for index in range(130))
    result = analyze_control_flow(f"CASE Status OF\n{arms}\nEND;")
    node = result["nodes"][0]

    assert node["type"] == "case"
    assert len(node["arms"]) == 130
    assert result["diagnostics"] == []


def test_else_if_parser_accepts_more_than_20_nested_branches():
    source = " ELSE ".join(
        f"IF Condition{index} THEN Handle{index}();" for index in range(130)
    ) + " ELSE Fallback();"
    result = analyze_control_flow(source)
    node = result["nodes"][0]
    branch_count = 0
    while node and node["type"] == "if":
        branch_count += 1
        node = node["false_branch"]

    assert branch_count == 130
    assert node["source"] == "Fallback();"
    assert result["diagnostics"] == []


def test_with_record_scope_exposes_nested_if_and_effects_without_claiming_resolution():
    source = '''WITH OrderHeader DO BEGIN
  IF "Posting Date" = 0D THEN
    FIELDERROR("Posting Date");
  IF Status = Status::Released THEN BEGIN
    Entry."Document No." := "No.";
    Entry.INSERT;
  END;
END;'''
    result = analyze_control_flow(source, line_offset=200)
    scope = result["nodes"][0]
    assert scope["type"] == "block"
    assert scope["with_record"] == "OrderHeader"
    assert scope["with_record_resolved"] is False
    body = scope["children"][0]
    assert [node["type"] for node in body["children"]] == ["if", "if"]
    assert body["children"][0]["true_branch"]["source"].startswith("FIELDERROR")
    assert body["children"][1]["true_branch"]["children"][1]["source"] == "Entry.INSERT;"
    assert body["children"][0]["condition_span"]["line_start"] == 202
    assert result["diagnostics"] == []


def test_with_receiver_expression_ignores_do_keywords_inside_quoted_source():
    source = '''WITH "A DO Field" DO
  IF Flag THEN
    ERROR('DO and IF in message');'''
    result = analyze_control_flow(source)
    scope = result["nodes"][0]
    assert scope["with_record"] == '"A DO Field"'
    assert scope["children"][0]["type"] == "if"
    assert scope["children"][0]["true_branch"]["source"] == "ERROR('DO and IF in message');"


def test_unclosed_with_is_explicitly_unresolved_not_false_cfg():
    result = analyze_control_flow("WITH Header")
    assert result["nodes"][0]["type"] == "unresolved"
    assert "Unresolved WITH scope" in result["diagnostics"][0]


def test_repeat_until_exposes_nested_conditions_and_unknown_iteration_count():
    source = '''REPEAT
  IF Line.Quantity <> 0 THEN BEGIN
    Line."Qty. to Ship" := Line.Quantity;
    Line.MODIFY;
  END;
UNTIL Line.NEXT = 0;'''
    tree = analyze_control_flow(source)
    loop = tree["nodes"][0]
    assert loop["type"] == "loop"
    assert loop["loop_kind"] == "repeat_until"
    assert loop["condition"] == "Line.NEXT = 0"
    assert loop["body"]["children"][0]["type"] == "if"
    assert loop["body"]["children"][0]["true_branch"]["children"][0]["source"].startswith('Line."Qty. to Ship"')
    assert loop["iteration_count_verified"] is False
    assert tree["diagnostics"] == []


def test_for_and_while_are_not_falsely_reported_as_unconditional_statements():
    source = '''FOR Index := 1 TO Limit DO BEGIN
  IF Enabled THEN Total += Index;
END;
WHILE Item.FINDSET DO BEGIN
  IF Qty > 0 THEN Qty -= 1;
END;'''
    tree = analyze_control_flow(source)
    assert [x["loop_kind"] for x in tree["nodes"]] == ["for_do", "while_do"]
    assert all(x["body"]["children"][0]["type"] == "if" for x in tree["nodes"])
    assert all(x["iteration_count_verified"] is False for x in tree["nodes"])
    assert tree["diagnostics"] == []


def test_missing_loop_boundary_remains_unresolved_instead_of_inventing_conditions():
    tree = analyze_control_flow("REPEAT Value := Value + 1;")
    assert tree["nodes"][0]["type"] == "unresolved"
    assert "REPEAT without UNTIL" in tree["diagnostics"][0]
