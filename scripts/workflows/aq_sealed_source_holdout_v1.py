"""Immutable NEW synthetic C/AL semantic holdout, authored before model scoring.

This independent bank is NEVER used to tune source reasoning or model prompts.
It deliberately changes identifier names, numeric literals, operators and VAR
combinations from previously exposed development/regression fixtures.
No production NAV identities, proprietary sources, or expected answers embedded
in the runtime MCP engine.
"""

SEALED_HOLDOUT_SCENARIOS = (
    ("Sales", "ExtendedValue", "RawAmount", "<=", "15", False, ">", "29", "+", "13"),
    ("Inventory", "CommittedUnits", "PendingInput", ">", "47", True, "=", "16", "-", "11"),
    ("Finance", "JournalBase", "OpeningBook", "<>", "64", True, ">=", "92", "+", "21"),
    ("Warehouse", "PalletVolume", "DeclaredSize", "<", "31", False, "<=", "8", "-", "14"),
    ("Transfer", "MovementQty", "RequestedQty", ">=", "33", False, "<", "19", "+", "12"),
    ("Purchase", "NetCost", "EnteredCost", "=", "44", True, ">", "55", "-", "9"),
    ("Warehouse", "PickedQuantity", "SuggestedQty", "<>", "74", True, "=", "3", "+", "20"),
    ("Sales", "OrderValue", "EnteredValue", ">", "81", False, "<=", "40", "-", "27"),
    ("Purchase", "TaxBasis", "InvoiceGross", "<", "68", True, ">=", "99", "+", "16"),
    ("Finance", "LedgerAmount", "StatementValue", "<=", "113", False, "<", "30", "-", "18"),
    ("Inventory", "ActualLevel", "ExpectedLevel", ">=", "77", True, "=", "24", "+", "23"),
    ("Transfer", "TransitWeight", "SourceWeight", "=", "126", False, ">", "129", "-", "31"),
)
