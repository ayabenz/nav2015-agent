# NAV Business Process: Report 50033

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50033`
- Maximum call depth: `2`
- Procedures discovered: `7`
- CALL edges: `6`
- Procedures with condition analysis: `7`
- Table metadata loaded: `6`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 7 |
| Call edges | 6 |
| Tables referenced | 6 |
| Unresolved call targets | 0 |
| Table usage READ | 30 |
| Table usage SOURCE | 1 |
| Table usage VAR | 14 |
| Table usage WRITE | 1 |
| Source effect exit | 10 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 19 |
| Source effect record_lookup | 1 |
| Source effect record_validation | 1 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Report 50033.InitializeRequest

- Depth: 0
- Call path: Report 50033.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7308.InsertWhseWkshLine

- Depth: 1
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951294` — `TempWhseWkshLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951295` — `TempWhseWkshLine.SETFILTER(Quantity,'>0');`
- **record_write** — IF (TempWhseWkshLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951308` — `WhseWkshLine.INSERT;`
- **exit** — IF (TempWhseWkshLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951310` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951312` — `EXIT(FALSE);`

---

### Codeunit 7308.ReplenishBin

- Depth: 1
- Call path: Report 50033 → Codeunit 7308.ReplenishBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — IF (BinBlockedInbound("Location Code","Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951137` — `Bin.FIELDERROR("Block Movement",STRSUBSTNO(Text000,Bin."Block Movement"));`
- **exit** — IF (NOT NeedToReplenish(0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951140` — `EXIT;`
- **exit** — IF (RemainQtyToReplenishBase <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951144` — `EXIT;`

---

### Codeunit 7308.SetWhseWorksheet

- Depth: 1
- Call path: Report 50033 → Codeunit 7308.SetWhseWorksheet
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 7326 | READ | 4 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951356` — `TempWhseWkshLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951357` — `WhseWkshLine.SETRANGE("Worksheet Template Name",WhseWkshTemplateName2);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951358` — `WhseWkshLine.SETRANGE(Name,WhseWkshName2);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951359` — `WhseWkshLine.SETRANGE("Location Code",LocationCode2);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951368` — `Location.GET(LocationCode);`

---

### Codeunit 7308.BinBlockedInbound

- Depth: 2
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.BinBlockedInbound
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951320` — `EXIT(Blocked);`

---

### Codeunit 7308.FindReplenishmtBin

- Depth: 2
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.FindReplenishmtBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951157-2951158` — `WITH ToBinContent DO BEGIN
        FromBinContent.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951159-2951161` — `FromBinContent.SETCURRENTKEY(
          "Location Code","Item No.","Variant Code","Cross-Dock Bin",
          "Qty. per Unit of Measure","Bin Ranking");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951163` — `FromBinContent.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951164` — `FromBinContent.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951165` — `FromBinContent.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951166` — `FromBinContent.SETRANGE("Cross-Dock Bin",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951167` — `FromBinContent.SETRANGE("Qty. per Unit of Measure","Qty. per Unit of Measure");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951168` — `FromBinContent.SETFILTER("Bin Ranking",'<%1',"Bin Ranking");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951171-2951172` — `TempWhseWkshLine.SETCURRENTKEY(
            "Item No.","From Bin Code","Location Code","Variant Code","From Unit of Measure Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951173` — `TempWhseWkshLine.SETRANGE("Item No.",FromBinContent."Item No.");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951174` — `TempWhseWkshLine.SETRANGE("Location Code",FromBinContent."Location Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951175` — `TempWhseWkshLine.SETRANGE("Variant Code",FromBinContent."Variant Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951179` — `TempWhseWkshLine.SETRANGE("From Bin Code",FromBinContent."Bin Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951180` — `TempWhseWkshLine.SETRANGE("From Unit of Measure Code",FromBinContent."Unit of Measure Code");`
- **record_calculation** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951181` — `TempWhseWkshLine.CALCSUMS("Qty. (Base)");`

---

### Codeunit 7308.PickAccordingToFEFO

- Depth: 2
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine → Codeunit 7308.PickAccordingToFEFO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (NOT Location."Pick According to FEFO") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951380` — `EXIT(FALSE);`
- **exit** — IF (NOT (SNRequired OR LNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951384` — `EXIT(FALSE);`
- **exit** — IF (ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951387` — `EXIT(TRUE);`
- **exit** — IF (ItemTrackingMgt.WhseExistingExpirationDate(ItemNo,VariantCode,Location,'','',EntriesExist) <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951390` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951392` — `EXIT(FALSE);`

---

## 4. Condition-to-data lineage

### Codeunit 7308.InsertWhseWkshLine

IF condition: TempWhseWkshLine.FIND('-')
- Source: AllObjects.txt:2951296
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotFillQtytoHandle
- Source: AllObjects.txt:2951300
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseWkshLine.FIND('-')) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PickAccordingToFEFO(TempWhseWkshLine."Item No.",TempWhseWkshLine."Variant Code")
- Source: AllObjects.txt:2951304
- Table field references:
  - TempWhseWkshLine -> Table 7326 (Whse. Worksheet Line).Item No. [Field 16, Code20]
  - TempWhseWkshLine -> Table 7326 (Whse. Worksheet Line).Variant Code [Field 31, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseWkshLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: TempWhseWkshLine."Item No.", TempWhseWkshLine."Variant Code"
  - Incoming path 2: IF (TempWhseWkshLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = False
    - Unresolved incoming values: TempWhseWkshLine."Item No.", TempWhseWkshLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.ReplenishBin

IF condition: BinBlockedInbound("Location Code","Bin Code")
- Source: AllObjects.txt:2951136
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NeedToReplenish(0)
- Source: AllObjects.txt:2951139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinBlockedInbound("Location Code","Bin Code")) = True
  - Incoming path 2: IF (BinBlockedInbound("Location Code","Bin Code")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainQtyToReplenishBase <= 0
- Source: AllObjects.txt:2951143
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinBlockedInbound("Location Code","Bin Code")) = True -> IF (NOT NeedToReplenish(0)) = True
    - RemainQtyToReplenishBase := CalcQtyToReplenish(0) (source line 2951142)
  - Incoming path 2: IF (BinBlockedInbound("Location Code","Bin Code")) = False -> IF (NOT NeedToReplenish(0)) = True
    - RemainQtyToReplenishBase := CalcQtyToReplenish(0) (source line 2951142)
  - Incoming path 3: IF (BinBlockedInbound("Location Code","Bin Code")) = True -> IF (NOT NeedToReplenish(0)) = False
    - RemainQtyToReplenishBase := CalcQtyToReplenish(0) (source line 2951142)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.SetWhseWorksheet

IF condition: WhseWkshLine.FINDLAST
- Source: AllObjects.txt:2951360
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.FindReplenishmtBin

IF condition: FromBinContent.FIND('-')
- Source: AllObjects.txt:2951169
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToTakeBase > 0
- Source: AllObjects.txt:2951184
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromBinContent.FIND('-')) = True
    - QtyAvailToTakeBase := QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" (source line 2951182)
      - Depends on QtyAvailToTakeBase assigned QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" at line 2951182
      - Upstream TempWhseWkshLine."Qty. (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToTakeBase < RemainQtyToReplenishBase
- Source: AllObjects.txt:2951185
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True
    - QtyAvailToTakeBase := QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" (source line 2951182)
      - Depends on QtyAvailToTakeBase assigned QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" at line 2951182
      - Upstream TempWhseWkshLine."Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: RemainQtyToReplenishBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowBreakBulk
- Source: AllObjects.txt:2951198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True -> IF (QtyAvailToTakeBase < RemainQtyToReplenishBase) = True
    - Unresolved incoming values: AllowBreakBulk
  - Incoming path 2: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True -> IF (QtyAvailToTakeBase < RemainQtyToReplenishBase) = False
    - Unresolved incoming values: AllowBreakBulk
  - Incoming path 3: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = False
    - Unresolved incoming values: AllowBreakBulk
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainQtyToReplenishBase > 0
- Source: AllObjects.txt:2951199
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True -> IF (QtyAvailToTakeBase < RemainQtyToReplenishBase) = True -> IF (AllowBreakBulk) = True
    - Unresolved incoming values: RemainQtyToReplenishBase
  - Incoming path 2: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True -> IF (QtyAvailToTakeBase < RemainQtyToReplenishBase) = False -> IF (AllowBreakBulk) = True
    - Unresolved incoming values: RemainQtyToReplenishBase
  - Incoming path 3: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = False -> IF (AllowBreakBulk) = True
    - Unresolved incoming values: RemainQtyToReplenishBase
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.PickAccordingToFEFO

IF condition: NOT Location."Pick According to FEFO"
- Source: AllObjects.txt:2951379
- Table field references:
  - Location -> Table 14 (Location).Pick According to FEFO [Field 7307, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Pick According to FEFO"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired)
- Source: AllObjects.txt:2951383
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Pick According to FEFO") = True
    - Unresolved incoming values: SNRequired, LNRequired
  - Incoming path 2: IF (NOT Location."Pick According to FEFO") = False
    - Unresolved incoming values: SNRequired, LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D
- Source: AllObjects.txt:2951386
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Pick According to FEFO") = True -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: ItemNo, VariantCode, EntriesExist
  - Incoming path 2: IF (NOT Location."Pick According to FEFO") = False -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: ItemNo, VariantCode, EntriesExist
  - Incoming path 3: IF (NOT Location."Pick According to FEFO") = True -> IF (NOT (SNRequired OR LNRequired)) = False
    - Unresolved incoming values: ItemNo, VariantCode, EntriesExist
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.WhseExistingExpirationDate(ItemNo,VariantCode,Location,'','',EntriesExist) <> 0D
- Source: AllObjects.txt:2951389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Pick According to FEFO") = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D) = True
    - Unresolved incoming values: ItemNo, VariantCode, Location, EntriesExist
  - Incoming path 2: IF (NOT Location."Pick According to FEFO") = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D) = True
    - Unresolved incoming values: ItemNo, VariantCode, Location, EntriesExist
  - Incoming path 3: IF (NOT Location."Pick According to FEFO") = True -> IF (NOT (SNRequired OR LNRequired)) = False -> IF (ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D) = True
    - Unresolved incoming values: ItemNo, VariantCode, Location, EntriesExist
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 14 — Location | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 5 | 0 |
| Table 7302 — Bin Content | READ | 18 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 4 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 7302 — Bin Content | SOURCE | 1 | 1 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 8 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 2 | 0 |
| Table 7354 — Bin | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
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
