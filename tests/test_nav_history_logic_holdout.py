"""P2 static logic regression after initial independent holdout revealed shared-line CALL bug.

Expected differences were authored independently before initial evaluation.
Two failures in the first run exposed a general CALL-to-branch binding defect.
The entire set is now regression-only, never evidence of untouched generalization.
"""
import pytest

from src.nav_history.logic_deltas import compare_logic_events

# domain, old C/AL, changed C/AL, expected removed, expected added
# Each expected member is a (source evidence category, substring) pair.
CASES = [
    ("Sales",
     "BEGIN\n IF SalesStatus = Open THEN Posting.Run();\nEND;",
     "BEGIN\n IF SalesStatus <> Open THEN Posting.Run();\nEND;",
     ("condition", "SalesStatus = Open"), ("condition", "SalesStatus <> Open")),
    ("Sales",
     "BEGIN\n Total := Header.Amount;\nEND;",
     "BEGIN\n Total := Line.Amount;\nEND;",
     ("assignment", "Header.Amount"), ("assignment", "Line.Amount")),
    ("Purchase",
     "BEGIN\n Supplier.TESTFIELD(Blocked);\nEND;",
     "BEGIN\n Supplier.TESTFIELD(PostingDate);\nEND;",
     ("validation_or_effect", "Blocked"), ("validation_or_effect", "PostingDate")),
    ("Purchase",
     "BEGIN\n PurchasePost.CommitReceipt();\nEND;",
     "BEGIN\n ReceiptGate.CommitReceipt();\nEND;",
     ("qualified_call", "PurchasePost.CommitReceipt"), ("qualified_call", "ReceiptGate.CommitReceipt")),
    ("Inventory",
     "BEGIN\n CASE LedgerStatus OF\n  1: ERROR('missing');\n  2: MESSAGE('ok');\n END;\nEND;",
     "BEGIN\n CASE LedgerStatus OF\n  1: ERROR('missing');\n  3: MESSAGE('ok');\n END;\nEND;",
     ("case_arm", "2"), ("case_arm", "3")),
    ("Inventory",
     "BEGIN\n Quantity := ReservedQuantity;\nEND;",
     "BEGIN\n Quantity := AvailableQuantity;\nEND;",
     ("assignment", "ReservedQuantity"), ("assignment", "AvailableQuantity")),
    ("Warehouse",
     "BEGIN\n IF Bin.Available THEN Pick.Apply();\nEND;",
     "BEGIN\n IF Bin.Available THEN Pick.Reject();\nEND;",
     ("qualified_call", "Pick.Apply"), ("qualified_call", "Pick.Reject")),
    ("Warehouse",
     "BEGIN\n IF Bin.Available THEN Pick.Apply() ELSE Pick.Reject();\nEND;",
     "BEGIN\n IF Bin.Available THEN Pick.Reject() ELSE Pick.Apply();\nEND;",
     ("qualified_call", "Pick.Apply"), ("qualified_call", "Pick.Apply")),
    ("Transfer",
     "BEGIN\n IF Quantity > 0 THEN Transfer.Post();\nEND;",
     "BEGIN\n IF Quantity >= 0 THEN Transfer.Post();\nEND;",
     ("condition", "Quantity > 0"), ("condition", "Quantity >= 0")),
    ("Transfer",
     "BEGIN\n TransferHeader.ValidateTransfer();\nEND;",
     "BEGIN\n TransferLine.ValidateTransfer();\nEND;",
     ("qualified_call", "TransferHeader.ValidateTransfer"), ("qualified_call", "TransferLine.ValidateTransfer")),
    ("Finance",
     "BEGIN\n IF Balance <> 0 THEN ERROR('balance');\nEND;",
     "BEGIN\n IF Balance = 0 THEN ERROR('balance');\nEND;",
     ("condition", "Balance <> 0"), ("condition", "Balance = 0")),
    ("Finance",
     "BEGIN\n Rec.VALIDATE(Currency);\nEND;",
     "BEGIN\n Rec.VALIDATE(Currency);\n Ledger.MODIFY();\nEND;",
     None, ("validation_or_effect", "Ledger.MODIFY")),
    ("Manufacturing",
     "BEGIN\n Requirement := Planned * Factor;\nEND;",
     "BEGIN\n Requirement := Actual * Factor;\nEND;",
     ("assignment", "Planned"), ("assignment", "Actual")),
    ("Manufacturing",
     "BEGIN\n IF Capacity < 0 THEN ERROR('capacity');\nEND;",
     "BEGIN\n IF Capacity < 0 THEN EXIT;\nEND;",
     ("validation_or_effect", "ERROR"), ("validation_or_effect", "EXIT")),
    ("Custom",
     "BEGIN\n ExtAdapter.Execute(Param);\nEND;",
     "BEGIN\n ExtAdapter.Execute(Other);\nEND;",
     ("qualified_call", "Param"), ("qualified_call", "Other")),
    ("Custom",
     "BEGIN\n IF Enabled THEN ExtAdapter.Execute() ELSE ExtAdapter.Skip();\nEND;",
     "BEGIN\n IF Enabled THEN ExtAdapter.Skip() ELSE ExtAdapter.Execute();\nEND;",
     ("qualified_call", "ExtAdapter.Execute"), ("qualified_call", "ExtAdapter.Execute")),
]

assert len(CASES) == 16 and len({entry[0] for entry in CASES}) == 8


@pytest.mark.parametrize("domain,old,new,removed,added", CASES)
def test_p2_independently_expected_new_source_changes(domain, old, new, removed, added):
    report = compare_logic_events(old, new)
    assert not report["partial"], (domain, report["diagnostics_before"], report["diagnostics_after"])
    assert report["runtime_verified"] is False
    assert report["dynamic_dispatch_resolved"] is False
    assert report["data_value_executed"] is False
    if removed is not None:
        assert any(x["kind"] == removed[0] and removed[1] in x["statement"]
                   for x in report["removed"]), (domain, removed, report)
    assert any(x["kind"] == added[0] and added[1] in x["statement"]
               for x in report["added"]), (domain, added, report)


@pytest.mark.parametrize("domain,original", [
    ("Sales", CASES[0][1]),
    ("Purchase", CASES[2][1]),
    ("Inventory", CASES[4][1]),
    ("Warehouse", CASES[6][1]),
    ("Transfer", CASES[8][1]),
    ("Finance", CASES[10][1]),
    ("Manufacturing", CASES[12][1]),
    ("Custom", CASES[14][1]),
])
def test_p2_comment_only_does_not_create_causal_claim(domain, original):
    new = original.replace("BEGIN\n", "BEGIN\n // documentation update only\n", 1)
    report = compare_logic_events(original, new)
    assert report["added_total"] == 0, (domain, report)
    assert report["removed_total"] == 0, (domain, report)
    assert report["runtime_verified"] is False
