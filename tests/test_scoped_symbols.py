"""Cross-domain symbol-scope regression; no known NAV object or question map."""
from nav_ai.scoped_symbols import scoped_declarations, resolve_receiver
from nav_ai.source_navigation import source_edges


def test_local_variables_do_not_leak_across_procedures():
    lines = [
        "PROCEDURE Acquire()",
        "VAR",
        "  Doc@1 : Record 901;",
        "BEGIN",
        "  Doc.TESTFIELD(Status);",
        "END;",
        "PROCEDURE Release()",
        "VAR",
        "  Doc@2 : Record 902;",
        "BEGIN",
        "  Doc.TESTFIELD(Status);",
        "END;",
    ]
    result = source_edges("codeunit/Codeunit920.txt", lines, "a"*64)
    hits = [e for e in result["edges"] if e["kind"] == "typed_member_access"]
    assert [(e["caller_procedure"], e["target_object"]) for e in hits] == [
        ("Acquire", "Table901"), ("Release", "Table902")]
    assert all(e["resolution"] == "scope_resolved_local" for e in hits)


def test_parameter_scope_and_local_shadow_global():
    lines = [
        "Doc@1 : Record 900;",
        "PROCEDURE Send(Doc@11 : Record 918)",
        "BEGIN",
        "  Doc.VALIDATE(Status);",
        "END;",
        "PROCEDURE Other()",
        "BEGIN",
        "  Doc.VALIDATE(Status);",
        "END;",
    ]
    result = source_edges("codeunit/Codeunit919.txt", lines, "b"*64)
    hits = [e for e in result["edges"] if e["kind"] == "typed_member_access"]
    assert hits[0]["target_object"] == "Table918"
    assert hits[0]["resolution"] == "scope_resolved_parameter"
    assert hits[1]["target_object"] == "Table900"
    assert hits[1]["resolution"] == "scope_resolved_global"


def test_ambiguous_in_one_procedure_does_not_contaminate_another():
    lines = [
        "PROCEDURE Ambiguous()",
        "VAR",
        "  Link@1 : Codeunit 800;",
        "  Link@2 : Codeunit 801;",
        "BEGIN",
        "  Link.Execute;",
        "END;",
        "PROCEDURE Independent()",
        "VAR",
        "  Link@3 : Codeunit 802;",
        "BEGIN",
        "  Link.Execute;",
        "END;",
    ]
    result = source_edges("codeunit/Codeunit818.txt", lines, "c"*64)
    bad = [e for e in result["edges"] if e["caller_procedure"] == "Ambiguous"]
    good = [e for e in result["edges"] if e["caller_procedure"] == "Independent"]
    assert len(bad) == 1 and bad[0]["kind"] == "ambiguous_symbol"
    assert good[0]["target_object"] == "Codeunit802"
    assert good[0]["resolution"] == "scope_resolved_local"


def test_missing_local_receiver_does_not_borrow_different_procedure_local():
    lines = [
        "PROCEDURE Build()",
        "VAR",
        "  Writer@1 : Codeunit 806;",
        "BEGIN",
        "  Writer.Write;",
        "END;",
        "PROCEDURE Validate()",
        "BEGIN",
        "  Writer.Write;",
        "END;",
    ]
    result = source_edges("codeunit/Codeunit805.txt", lines, "d"*64)
    hits = [e for e in result["edges"] if e["kind"] == "typed_member_access"]
    assert len(hits) == 1
    assert hits[0]["caller_procedure"] == "Build"
    scope = scoped_declarations(lines)
    assert resolve_receiver(scope, "Writer", 8)["status"] == "unresolved_in_scope"
