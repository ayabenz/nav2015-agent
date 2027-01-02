"""Independent CFG source-level expected paths: not proof of runtime effects."""
import pytest
from src.nav_history.historical_cfg import (
    compare_historical_cfg, extract_static_paths,
)


def obj(body):
    return ("OBJECT Codeunit 1830 Example\n{\n  CODE\n{\n"
            " PROCEDURE Process();\n BEGIN\n" + body + "\n END;\n}\n}\n")


CASES = [
    ("sales", "IF Approved THEN Shipment.Post();",
     "IF Approved AND Allowed THEN Shipment.Post();", "if_guard"),
    ("purchase", "IF VendorReady THEN Purch.Post();",
     "IF VendorReady AND DateSet THEN Purch.Post();", "if_guard"),
    ("inventory", "IF Quantity > 0 THEN Stock.Apply();",
     "IF Quantity >= 0 THEN Stock.Apply();", "if_guard"),
    ("warehouse", "IF BinOpen THEN Pick.Execute();",
     "IF BinLocked THEN Pick.Execute();", "if_guard"),
    ("transfer", "IF TransferReady THEN Ship.Run();",
     "IF TransferValidated THEN Ship.Run();", "if_guard"),
    ("finance", "IF Balance = 0 THEN Account.Post();",
     "IF Balance <> 0 THEN Account.Post();", "if_guard"),
    ("manufacturing", "IF Capacity > 0 THEN Work.Release();",
     "IF Capacity >= 0 THEN Work.Release();", "if_guard"),
    ("custom", "IF PluginEnabled THEN Plugin.Call();",
     "IF PluginActive THEN Plugin.Call();", "if_guard"),
]


@pytest.mark.parametrize("domain,old,new,expected", CASES)
def test_source_attested_changed_branch_without_runtime_claim(domain, old, new, expected):
    result = compare_historical_cfg(obj(old), obj(new),
                                    before_source_sha256="a"*64,
                                    after_source_sha256="b"*64)
    scope = result["symbols"]["procedure:process"]
    assert any(x["kind"] == expected for x in scope["added_events"]), (domain, scope)
    assert any(x["kind"] == expected for x in scope["removed_events"]), (domain, scope)
    assert not scope["runtime_reachability_verified"]


def test_exit_before_statement_is_statically_unreachable():
    result = extract_static_paths("BEGIN\n EXIT;\n Account.MODIFY();\nEND;")
    assert result["definitely_unreachable"]
    assert not result["runtime_reachability_verified"]


def test_if_without_else_does_not_prove_later_statement_unreachable():
    result = extract_static_paths(
        "BEGIN\n IF Ready THEN EXIT;\n Account.MODIFY();\nEND;")
    assert result["definitely_unreachable"] == []


def test_if_both_terminal_branches_make_later_code_statically_unreachable():
    result = extract_static_paths(
        "BEGIN\n IF Ready THEN EXIT ELSE ERROR('invalid');\n Account.MODIFY();\nEND;")
    assert result["definitely_unreachable"]


def test_case_without_else_cannot_assume_all_labels_exhaustive():
    result = extract_static_paths(
        "BEGIN\n CASE Status OF\n  1: EXIT;\n  2: ERROR('invalid');\n END;\n Account.MODIFY();\nEND;")
    assert result["definitely_unreachable"] == []


def test_loop_does_not_prove_postloop_value_or_reachability():
    result = extract_static_paths(
        "BEGIN\n WHILE Ready DO EXIT;\n Account.MODIFY();\nEND;")
    assert result["partial"]
    assert result["definitely_unreachable"] == []


def test_terminal_keywords_inside_literals_cannot_end_path():
    result = extract_static_paths(
        "BEGIN\n MESSAGE('EXIT; ERROR');\n Account.MODIFY();\nEND;")
    assert result["definitely_unreachable"] == []


def test_exit_inserted_and_removed_carries_source_hash():
    old = obj("Account.MODIFY();")
    new = obj("EXIT;\n Account.MODIFY();")
    result = compare_historical_cfg(old, new,
                                    before_source_sha256="a"*64,
                                    after_source_sha256="b"*64)
    delta = result["symbols"]["procedure:process"]
    assert any(c["kind"] == "terminal_exit_or_error"
               and c["source_sha256"] == "b"*64 for c in delta["added_events"])
    assert delta["after_unreachable"]
    assert not result["business_behavior_verified"]
