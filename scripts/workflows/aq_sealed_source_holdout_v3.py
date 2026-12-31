"""Locked BEFORE first candidate run. Synthetic multi-domain independent test.

These questions do not contain proprietary Datascrip code. The gold is
computed from fixtures without access to model outputs and sealed by SHA.
No human independently reviewed these cases: only synthetic source truth.
Once first run is observed this set becomes regression, not untouched.
"""
SEALED_HOLDOUT_SCENARIOS = (
    ("Finance", "RevalueDelta", "BookedInput", "<=", "218", True, ">", "245", "+", "57"),
    ("Sales", "ShippedGross", "EnteredGross", ">", "233", False, "=", "26", "-", "46"),
    ("Purchase", "ClaimedTax", "VendorTax", "<>", "148", True, "<=", "19", "+", "63"),
    ("Inventory", "RecountVariance", "LastCount", "<", "309", False, ">=", "405", "-", "58"),
    ("Warehouse", "ShipmentBoxes", "CalculatedBoxes", ">=", "217", True, "<", "12", "+", "67"),
    ("Transfer", "PendingMovement", "OrderedMovement", "=", "334", False, ">", "335", "-", "49"),
    ("Manufacturing", "RemainingOutput", "ExpectedOutput", "<=", "390", True, "<>", "310", "+", "78"),
    ("Custom", "IntegrationCharge", "OriginalCharge", "<>", "183", False, ">=", "570", "-", "84"),
    ("Finance", "JournalAmount", "PostingAmount", ">", "199", True, "=", "204", "-", "91"),
    ("Sales", "GoodsReleased", "PendingRelease", "<", "415", False, "<=", "62", "+", "85"),
    ("Warehouse", "ActualPallets", "ProposedPallets", ">=", "424", False, ">", "487", "-", "76"),
    ("Purchase", "ReceiptPrice", "UnitEntered", "=", "306", True, "<", "90", "+", "53"),
)
