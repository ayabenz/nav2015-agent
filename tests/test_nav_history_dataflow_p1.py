"""Independent expected source-level lineage changes across C/AL domains."""
import pytest
from src.nav_history.historical_dataflow import compare_historical_dataflow


def obj(body):
    return ("OBJECT Codeunit 1844 Source\n{\n  CODE\n  {\n"
            " PROCEDURE Execute();\n BEGIN\n" + body + "\n END;\n }\n}\n")


CASES = [
    ("sales", "Total := Header.Amount;", "Total := Line.Amount;", "Total", "Line.Amount"),
    ("purchase", "Qty := Order.Quantity;", "Qty := Receipt.Quantity;", "Qty", "Receipt.Quantity"),
    ("inventory", "Reserved := Available;", "Reserved := Actual;", "Reserved", "Actual"),
    ("warehouse", "BinQty := Requested;", "BinQty := Picked;", "BinQty", "Picked"),
    ("transfer", "Balance := SentQty;", "Balance := ReceivedQty;", "Balance", "ReceivedQty"),
    ("finance", "Net := Gross - Tax;", "Net := Gross - Discount;", "Net", "Discount"),
    ("manufacturing", "Output := Planned;", "Output := Realized;", "Output", "Realized"),
    ("custom", "Payload := Document.Payload;", "Payload := Event.Payload;", "Payload", "Event.Payload"),
]


@pytest.mark.parametrize("domain,old,new,target,origin", CASES)
def test_unseen_origin_delta_with_original_sha(domain, old, new, target, origin):
    result = compare_historical_dataflow(
        obj(old), obj(new), before_source_sha256="a"*64,
        after_source_sha256="b"*64)
    changes = result["symbols"]["procedure:execute"]
    assert changes["added_total"] > 0, (domain, changes)
    assert changes["removed_total"] > 0, (domain, changes)
    assert any(e["target"] == target and origin in e["expression"]
               and e["source_sha256"] == "b"*64 for e in changes["added"])
    assert not result["runtime_value_verified"]
    assert not result["database_mutation_verified"]


def test_same_assignment_on_different_if_branch_detected():
    old = "IF Ready THEN\n X := A\n ELSE\n X := B;"
    new = "IF Ready THEN\n X := B\n ELSE\n X := A;"
    result = compare_historical_dataflow(obj(old), obj(new))
    changed = result["symbols"]["procedure:execute"]
    assert changed["removed_total"] > 0 and changed["added_total"] > 0
    assert any(e["guard_context"] for e in changed["added"])


def test_comment_only_never_changes_lineage():
    initial = obj("X := Line.Amount;")
    updated = initial.replace("X := Line.Amount;", "// X := Wrong.Source;\n X := Line.Amount;")
    result = compare_historical_dataflow(initial, updated)
    changed = result["symbols"]["procedure:execute"]
    assert changed["removed_total"] == changed["added_total"] == 0


def test_unknown_call_invalidates_previous_origin():
    old = "X := Header.Amount;\n Y := X;"
    new = "X := Header.Amount;\n Plugin.Execute();\n Y := X;"
    result = compare_historical_dataflow(obj(old), obj(new))
    changed = result["symbols"]["procedure:execute"]
    assert changed["added_total"] > 0
    assert any(e["kind"] == "unknown_call_invalidation"
               for e in changed["added"])
    assert not result["interprocedural_value_verified"]


def test_record_mutation_is_candidate_not_verified_database_write():
    before = obj("Rec.VALIDATE(Amount);")
    after = obj("Rec.MODIFY();")
    changed = compare_historical_dataflow(before, after)["symbols"]["procedure:execute"]
    assert any(e["kind"] == "record_mutation_candidate"
               and e["operation"] == "MODIFY"
               and not e["database_mutation_verified"] for e in changed["added"])


def test_bounded_symbols_are_explicitly_partial():
    many = "OBJECT Codeunit 123 Multi\n{\n  CODE\n{\n" + "\n".join(
        f"PROCEDURE Process{i}();\n BEGIN\n X := {i};\n END;"
        for i in range(6)) + "\n}\n}"
    result = compare_historical_dataflow(many, many.replace("X :=", "Y :="), max_symbols=2)
    assert result["partial"]
    assert result["omitted_symbols"] >= 4
