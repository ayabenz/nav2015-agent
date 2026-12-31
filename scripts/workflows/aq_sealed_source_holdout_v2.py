"""Second independent sealed unseen C/AL source bank; frozen before evaluation.

The source fixture parameters are different from development and holdout v1.
This is an independent synthetic test, NOT private Datascrip acceptance.
Never use these cases to change the candidate evaluator after first scoring.
"""
SEALED_HOLDOUT_SCENARIOS = (
    ("Purchase", "GrossPrice", "PriceEntered", ">", "137", False, "<=", "26", "-", "17"),
    ("Warehouse", "RackCount", "CountExpected", "<>", "58", True, ">=", "72", "+", "32"),
    ("Sales", "ShippedNet", "AvailableNet", "<", "141", True, "=", "43", "-", "25"),
    ("Finance", "OpenBalance", "LedgerInput", "=", "51", False, ">", "116", "+", "36"),
    ("Transfer", "TransitUnits", "AllocationQty", ">=", "95", True, "<", "42", "-", "38"),
    ("Inventory", "FreeCapacity", "PostedCapacity", "<=", "201", False, "<>", "18", "+", "41"),
    ("Sales", "BookedQty", "DemandQty", "<>", "22", False, "=", "113", "+", "29"),
    ("Finance", "ReconciledValue", "CashOpening", ">", "151", True, "<=", "69", "-", "33"),
    ("Warehouse", "ReservedSlots", "FreeSlots", "<", "172", False, ">=", "63", "+", "44"),
    ("Inventory", "ReceivedNet", "GrossReceived", "=", "83", True, ">", "127", "-", "47"),
    ("Transfer", "ApprovedVolume", "RequestedVolume", "<=", "189", False, "<", "54", "+", "52"),
    ("Purchase", "InvoiceAmount", "SourceAmount", ">=", "108", True, "<>", "37", "-", "34"),
)
