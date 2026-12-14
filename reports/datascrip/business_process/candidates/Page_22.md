# NAV Business Process: Page 22

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 22`
- Maximum call depth: `5`
- Procedures discovered: `10`
- CALL edges: `8`
- Procedures with condition analysis: `10`
- Table metadata loaded: `95`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 10 |
| Call edges | 8 |
| Tables referenced | 95 |
| Unresolved call targets | 0 |
| Table usage DELETE | 3 |
| Table usage DELETEALL | 7 |
| Table usage INSERT | 16 |
| Table usage MODIFY | 15 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 499 |
| Table usage REF | 135 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 20 |
| Table usage VAR | 239 |
| Table usage WRITE | 42 |
| Source effect exit | 4 |
| Source effect object_run | 1 |
| Source effect record_filter | 11 |
| Source effect record_lookup | 4 |
| Source effect record_validation | 1 |
| Source effect record_write | 4 |

## 3. Procedure call paths

### Page 22.GetSelectionFilter

- Depth: 0
- Call path: Page 22.GetSelectionFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page22.txt:825` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCustomer(Cust));`

---

### Page 22.SetSelection

- Depth: 0
- Call path: Page 22.SetSelection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 22.SetSocialListeningFactboxVisibility

- Depth: 0
- Call path: Page 22.SetSocialListeningFactboxVisibility
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 46.GetSelectionFilterForCustomer

- Depth: 1
- Call path: Page 22.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCustomer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:129` — `EXIT(GetSelectionFilter(RecRef,Customer.FIELDNO("No.")));`

---

### Codeunit 6500.CallItemTrackingEntryForm

- Depth: 1
- Call path: Page 22 → Codeunit 6500.CallItemTrackingEntryForm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 32 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:687` — `ItemLedgEntry.SETCURRENTKEY("Source Type","Source No.","Item No.","Variant Code");`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:688` — `ItemLedgEntry.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:689` — `ItemLedgEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceNo <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:691` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code");`
- **record_filter** — IF (LocationCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:694` — `ItemLedgEntry.SETRANGE("Location Code",LocationCode);`
- **record_lookup** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:697` — `Item.GET(ItemNo);`
- **record_validation** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:698` — `Item.TESTFIELD("Item Tracking Code");`
- **record_filter** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:699` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — IF (SourceType = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:702` — `ItemLedgEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:704` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:706` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:712` — `TempItemLedgEntry.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:716` — `PAGE.RUNMODAL(PAGE::"Item Tracking Entries",TempItemLedgEntry);`

---

### Codeunit 871.GetCustFactboxVisibility

- Depth: 1
- Call path: Page 22.SetSocialListeningFactboxVisibility → Codeunit 871.GetCustFactboxVisibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 542.SetMultiCust

- Depth: 1
- Call path: Page 22 → Page 542.SetMultiCust
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page542.txt:143` — `TempDefaultDim2.DELETEALL;`

---

### Codeunit 46.GetSelectionFilter

- Depth: 2
- Call path: Page 22.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCustomer → Codeunit 46.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:30` — `TempRecRefCount := TempRecRef.COUNT;`
- **record_lookup** — IF (TempRecRefCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:32` — `TempRecRef.FIND('-');`
- **record_lookup** — IF (TempRecRefCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:36` — `RecRef.FIND;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:67` — `EXIT(SelectionFilter);`

---

### Page 542.CopyDefaultDimToDefaultDim

- Depth: 2
- Call path: Page 22 → Page 542.SetMultiCust → Page 542.CopyDefaultDimToDefaultDim
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 4 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page542.txt:298` — `TempDefaultDim3.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page542.txt:300` — `DefaultDim.SETRANGE("Table ID",TableID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page542.txt:301` — `DefaultDim.SETRANGE("No.",No);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page542.txt:305` — `TempDefaultDim2.INSERT;`

---

### Codeunit 46.AddQuotes

- Depth: 3
- Call path: Page 22.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCustomer → Codeunit 46.GetSelectionFilter → Codeunit 46.AddQuotes
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:73` — `EXIT('''' + inString + '''');`

---

## 4. Condition-to-data lineage

### Codeunit 6500.CallItemTrackingEntryForm

IF condition: SourceNo <> ''
- Source: Codeunit6500.txt:686
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: Codeunit6500.txt:693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (SourceNo <> '') = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: Codeunit6500.txt:696
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True
    - Unresolved incoming values: ItemNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False
    - Unresolved incoming values: ItemNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = 0
- Source: Codeunit6500.txt:701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:705
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: Codeunit6500.txt:708
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 46.GetSelectionFilter

IF condition: TempRecRefCount > 0
- Source: Codeunit46.txt:31
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TempRecRefCount := TempRecRef.COUNT (source line 30)
      - Upstream TempRecRef.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempRecRef.FIND
- Source: Codeunit46.txt:47
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True
    - Unresolved incoming values: TempRecRef.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRecRefCount = 0
- Source: Codeunit46.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False
    - TempRecRefCount := TempRecRefCount - 1 (source line 53)
      - Depends on TempRecRefCount assigned TempRecRefCount - 1 at line 53
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectionFilter <> ''
- Source: Codeunit46.txt:58
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True
    - Unresolved incoming values: SelectionFilter
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True
    - Unresolved incoming values: SelectionFilter
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False
    - Unresolved incoming values: SelectionFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstRecRef = LastRecRef
- Source: Codeunit46.txt:60
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True -> IF (SelectionFilter <> '') = True
    - Unresolved incoming values: FirstRecRef, LastRecRef
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True -> IF (SelectionFilter <> '') = True
    - LastRecRef := FORMAT(FieldRef.VALUE) (source line 52)
      - Upstream FieldRef.VALUE has no tracked assignment on this path
    - Unresolved incoming values: FirstRecRef
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False -> IF (SelectionFilter <> '') = True
    - LastRecRef := FORMAT(FieldRef.VALUE) (source line 52)
      - Upstream FieldRef.VALUE has no tracked assignment on this path
    - Unresolved incoming values: FirstRecRef
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRecRefCount > 0
- Source: Codeunit46.txt:64
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 542.CopyDefaultDimToDefaultDim

IF condition: DefaultDim.FIND('-')
- Source: Page542.txt:302
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 6 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 337 — Reservation Entry | MODIFY | 5 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 27 — Item | READ | 12 | 1 |
| Table 32 — Item Ledger Entry | READ | 55 | 0 |
| Table 336 — Tracking Specification | READ | 35 | 0 |
| Table 337 — Reservation Entry | READ | 108 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 348 — Dimension | READ | 2 | 0 |
| Table 352 — Default Dimension | READ | 6 | 0 |
| Table 36 — Sales Header | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 7 | 0 |
| Table 39 — Purchase Line | READ | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 2 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 8 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 5 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 4 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 870 — Social Listening Setup | READ | 1 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 15 — G/L Account | REF | 1 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 1 | 0 |
| Table 167 — Job | REF | 1 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 27 — Item | REF | 1 | 0 |
| Table 270 — Bank Account | REF | 1 | 0 |
| Table 32 — Item Ledger Entry | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 9 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 6 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 7 | 0 |
| Table 5407 — Prod. Order Component | REF | 18 | 0 |
| Table 5600 — Fixed Asset | REF | 1 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 5741 — Transfer Line | REF | 9 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 2 | 0 |
| Table 900 — Assembly Header | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 7 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 18 — Customer | SOURCE | 1 | 0 |
| Table 352 — Default Dimension | SOURCE | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 13 | 0 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 1103 — Cost Type | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 1110 — Cost Budget Name | VAR | 1 | 0 |
| Table 1112 — Cost Center | VAR | 1 | 0 |
| Table 1113 — Cost Object | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 0 |
| Table 14 — Location | VAR | 6 | 0 |
| Table 15 — G/L Account | VAR | 2 | 0 |
| Table 152 — Resource Group | VAR | 1 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 6 | 0 |
| Table 220 — Business Unit | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 3 | 0 |
| Table 27 — Item | VAR | 14 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 18 | 0 |
| Table 336 — Tracking Specification | VAR | 18 | 0 |
| Table 337 — Reservation Entry | VAR | 34 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 340 — Customer Discount Group | VAR | 1 | 0 |
| Table 341 — Item Discount Group | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 7 | 0 |
| Table 39 — Purchase Line | VAR | 4 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 5071 — Campaign | VAR | 2 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5200 — Employee | VAR | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5628 — Insurance | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 3 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5903 — Service Order Type | VAR | 1 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6 — Customer Price Group | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 4 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 3 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 1 | 0 |
| Table 841 — Cash Flow Account | VAR | 1 | 0 |
| Table 870 — Social Listening Setup | VAR | 5 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 3 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 94 — Inventory Posting Group | VAR | 1 | 0 |
| Table 95 — G/L Budget Name | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 14 | 1 |
| Table 352 — Default Dimension | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 22.GetSelectionFilter | MODIFIED_STANDARD | Codeunit 46.GetSelectionFilterForCustomer | STANDARD_UNCHANGED |
| Page 22.SetSocialListeningFactboxVisibility | MODIFIED_STANDARD | Codeunit 871.GetCustFactboxVisibility | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting indexed object nodes (for example Var.RUN) are reported as object_dispatch_targets and are not expanded into guessed procedures.
- Only CALL targets absent from both the procedure and object indexes are classified as unresolved.
- Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.
- Missing or ambiguous source exports are reported rather than inferred.
- Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.
- Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.
- Branch-effect counts are syntactic source occurrences, not execution counts.
- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.
- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.
- Assignment provenance reports visible symbolic assignments only; unknown calls, VAR side effects, and implicit NAV behavior may make values unresolved.

## 9. Reproducibility

The companion JSON file contains the full trace payload, including source-resolution status,
condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.
