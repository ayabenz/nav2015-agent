"""New untouched P2 independent evaluation after the earlier 2/25 failures.

Do not use these cases to tune the implementation. Fixed 24 source-level
expectations, written independently of analyzer output. ACCEPT only at 24/24,
with zero runtime/deployment assertions, and no missing context provenance.
"""
import pytest
from src.nav_history.logic_deltas import compare_logic_events

# ID, before, after, expected removed (category, substring), expected added.
CHANGES = [
 ("S1", "BEGIN\n IF ShipmentAllowed THEN ShipNow.Post();\nEND;",
        "BEGIN\n IF ShipmentAllowed = TRUE THEN ShipNow.Post();\nEND;",
        ("condition", "ShipmentAllowed"), ("condition", "= TRUE")),
 ("S2", "BEGIN\n Header.Amount := Gross;\nEND;",
        "BEGIN\n Header.Amount := Net;\nEND;",
        ("assignment", "Gross"), ("assignment", "Net")),
 ("P1", "BEGIN\n IF InvoiceBlocked THEN ERROR('blocked');\nEND;",
        "BEGIN\n IF InvoiceBlocked AND DateMissing THEN ERROR('blocked');\nEND;",
        ("condition", "InvoiceBlocked"), ("condition", "DateMissing")),
 ("P2", "BEGIN\n Order.TESTFIELD(Approved);\nEND;",
        "BEGIN\n Order.TESTFIELD(Approved);\n Order.TESTFIELD(PostingDate);\nEND;",
        None, ("validation_or_effect", "PostingDate")),
 ("I1", "BEGIN\n CASE StockState OF\n  0: MESSAGE('unavailable');\n  2: ERROR('mismatch');\n END;\nEND;",
        "BEGIN\n CASE StockState OF\n  1: MESSAGE('unavailable');\n  2: ERROR('mismatch');\n END;\nEND;",
        ("case_arm", "0"), ("case_arm", "1")),
 ("I2", "BEGIN\n Qty := Available - Reserve;\nEND;",
        "BEGIN\n Qty := Available;\nEND;",
        ("assignment", "Reserve"), ("assignment", "Available")),
 ("W1", "BEGIN\n IF WarehouseOpen THEN Storer.Accept() ELSE Storer.Refuse();\nEND;",
        "BEGIN\n IF WarehouseOpen THEN Storer.Refuse() ELSE Storer.Accept();\nEND;",
        ("qualified_call", "Storer.Accept"), ("qualified_call", "Storer.Accept")),
 ("W2", "BEGIN\n IF CanPick THEN IF NeedReview THEN Scan.Flag() ELSE Scan.Pass();\nEND;",
        "BEGIN\n IF CanPick THEN IF Reviewed THEN Scan.Flag() ELSE Scan.Pass();\nEND;",
        ("condition", "NeedReview"), ("condition", "Reviewed")),
 ("T1", "BEGIN\n TransferRoute.Plan(OldRoute);\nEND;",
        "BEGIN\n TransferRoute.Plan(NewRoute);\nEND;",
        ("qualified_call", "OldRoute"), ("qualified_call", "NewRoute")),
 ("T2", "BEGIN\n IF TransferQty > 0 THEN TransferShip.Confirm();\nEND;",
        "BEGIN\n IF TransferQty >= 0 THEN TransferShip.Confirm();\nEND;",
        ("condition", "> 0"), ("condition", ">= 0")),
 ("F1", "BEGIN\n Account.VALIDATE(DueDate);\nEND;",
        "BEGIN\n Account.VALIDATE(PostingDate);\nEND;",
        ("validation_or_effect", "DueDate"), ("validation_or_effect", "PostingDate")),
 ("F2", "BEGIN\n Balance := Amount - Credit;\nEND;",
        "BEGIN\n Balance := Amount - Debit;\nEND;",
        ("assignment", "Credit"), ("assignment", "Debit")),
 ("M1", "BEGIN\n CASE MachineState OF\n  5: MESSAGE('run');\n  7: ERROR('stop');\n END;\nEND;",
        "BEGIN\n CASE MachineState OF\n  6: MESSAGE('run');\n  7: ERROR('stop');\n END;\nEND;",
        ("case_arm", "5"), ("case_arm", "6")),
 ("M2", "BEGIN\n IF CapacityLow THEN ERROR('capacity');\nEND;",
        "BEGIN\n IF CapacityLow THEN EXIT;\nEND;",
        ("validation_or_effect", "ERROR"), ("validation_or_effect", "EXIT")),
 ("C1", "BEGIN\n Adapter.Submit(Transaction);\nEND;",
        "BEGIN\n Adapter.Cancel(Transaction);\nEND;",
        ("qualified_call", "Adapter.Submit"), ("qualified_call", "Adapter.Cancel")),
 ("C2", "BEGIN\n IF PluginEnabled THEN Connect.Open() ELSE Connect.Close();\nEND;",
        "BEGIN\n IF PluginEnabled THEN Connect.Close() ELSE Connect.Open();\nEND;",
        ("qualified_call", "Connect.Open"), ("qualified_call", "Connect.Open")),
 ("S3", "BEGIN\n SalesRecord.MODIFY();\nEND;",
        "BEGIN\n SalesRecord.MODIFY();\n COMMIT;\nEND;",
        None, ("validation_or_effect", "COMMIT")),
 ("P3", "BEGIN\n MESSAGE('ready');\nEND;",
        "BEGIN\n PurchaseLine.INSERT();\n MESSAGE('ready');\nEND;",
        None, ("validation_or_effect", "PurchaseLine.INSERT")),
 ("I3", "BEGIN\n InventoryLedger.MODIFY();\nEND;",
        "BEGIN\n MESSAGE('not committed');\nEND;",
        ("validation_or_effect", "InventoryLedger.MODIFY"), ("statement", "MESSAGE")),
 ("W3", "BEGIN\n First := Source.One;\n Second := First;\nEND;",
        "BEGIN\n Second := First;\n First := Source.One;\nEND;",
        ("assignment", ""), ("assignment", "")),
 ("T3", "BEGIN\n ERROR('invalid transfer');\nEND;",
        "BEGIN\n ERROR('transfer denied');\nEND;",
        ("validation_or_effect", "invalid transfer"), ("validation_or_effect", "transfer denied")),
 ("F3", "BEGIN\n Reconcile.POSTING();\nEND;",
        "BEGIN\n Reconcile.POSTING();\n Ledger.CALCFIELDS(Balance);\nEND;",
        None, ("qualified_call", "Ledger.CALCFIELDS")),
]

NO_CHANGE = [
 ("S_noop", "BEGIN\n IF Complete THEN PostNow.Run();\nEND;"),
 ("T_noop", "BEGIN\n MESSAGE('IF Fake THEN Hidden.Call()');\nEND;"),
]

assert len(CHANGES) == 22 and len(NO_CHANGE) == 2


@pytest.mark.parametrize("identifier,before,after,removed,added", CHANGES)
def test_independent_logic_changed_facts(identifier, before, after, removed, added):
    report = compare_logic_events(before, after)
    assert not report["partial"], (identifier, report)
    assert not report["runtime_verified"]
    assert not report["dynamic_dispatch_resolved"]
    assert not report["data_value_executed"]
    if removed is not None:
        assert any(item["kind"] == removed[0] and removed[1] in item["statement"]
                   for item in report["removed"]), (identifier, "removed", removed, report)
    assert any(item["kind"] == added[0] and added[1] in item["statement"]
               for item in report["added"]), (identifier, "added", added, report)


@pytest.mark.parametrize("identifier,before", NO_CHANGE)
def test_independent_ignorable_comment_and_literal(identifier, before):
    modified = before.replace("BEGIN\n", "BEGIN\n // DO NOT EXECUTE Fake.EXECUTE();\n", 1)
    report = compare_logic_events(before, modified)
    assert report["added_total"] == 0, (identifier, report)
    assert report["removed_total"] == 0, (identifier, report)
    assert report["runtime_verified"] is False
