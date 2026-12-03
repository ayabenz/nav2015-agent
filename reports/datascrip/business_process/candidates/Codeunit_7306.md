# NAV Business Process: Codeunit 7306

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 7306`
- Maximum call depth: `2`
- Procedures discovered: `12`
- CALL edges: `14`
- Procedures with condition analysis: `12`
- Table metadata loaded: `64`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 12 |
| Call edges | 14 |
| Tables referenced | 65 |
| Unresolved call targets | 1 |
| Table usage READ | 390 |
| Table usage REF | 41 |
| Table usage SOURCE | 2 |
| Table usage VAR | 212 |
| Table usage WRITE | 41 |
| Source effect commit | 1 |
| Source effect error | 3 |
| Source effect exit | 4 |
| Source effect record_filter | 49 |
| Source effect record_lookup | 2 |
| Source effect record_validation | 5 |
| Source effect record_write | 10 |

## 3. Procedure call paths

### Codeunit 7306.CheckAllLineProcessed

- Depth: 0
- Call path: Codeunit 7306.CheckAllLineProcessed
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949144` — `lVar_WhseAvtLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949145` — `lVar_WhseAvtLine.SETRANGE("Activity Type",par_WhseActHeader.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949146` — `lVar_WhseAvtLine.SETRANGE("No.",par_WhseActHeader."No.");`
- **record_filter** — IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949148` — `lVar_WhseAvtLine.SETRANGE("Action Type",lVar_WhseAvtLine."Action Type"::Take)`
- **record_filter** — IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) ELSE → IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949150` — `lVar_WhseAvtLine.SETRANGE("Action Type",lVar_WhseAvtLine."Action Type"::Place);`
- **exit** — IF (lVar_WhseAvtLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949152-2949154` — `REPEAT
          IF NOT lVar_WhseAvtLine.Processed THEN
            EXIT(FALSE);`
- **exit** — IF (gVar_FromHH AND (lVar_WhseAvtLine."Confirmed Item No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949158` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949162` — `EXIT(TRUE);`

---

### Codeunit 7306.Code

- Depth: 0
- Call path: Codeunit 7306.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 3 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949059-2949065` — `WITH WhseActivLine DO BEGIN
        IF ("Activity Type" = "Activity Type"::"Invt. Movement") AND
           NOT ("Source Document" IN ["Source Document"::" ",
                                      "Source Document"::"Prod. Consumption",
                                      "Source Document"::"Assembly Consumption"])
        THEN
          ERROR(Text002,"Source Document");`
- **exit** — IF (GUIALLOWED) THEN → IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949072` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949078` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949079` — `lRec_WhseActHeader.SETRANGE(Type,"Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949080` — `lRec_WhseActHeader.SETRANGE("No.","No.");`

---

### Codeunit 7306.SetAssigned

- Depth: 0
- Call path: Codeunit 7306.SetAssigned
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7306.SetFinish

- Depth: 0
- Call path: Codeunit 7306.SetFinish
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7306.setFromHH

- Depth: 0
- Call path: Codeunit 7306.setFromHH
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7306.UpdateQtyToHandlePlace

- Depth: 0
- Call path: Codeunit 7306.UpdateQtyToHandlePlace
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 15 |
| Table 5767 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949109` — `lRec_WhseActLineTake.RESET;`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949110` — `lRec_WhseActLineTake.SETRANGE("Activity Type",par_CurrWhseActLine."Activity Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949111` — `lRec_WhseActLineTake.SETRANGE("No.",par_CurrWhseActLine."No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949112` — `lRec_WhseActLineTake.SETRANGE("Action Type",par_CurrWhseActLine."Action Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949113` — `lRec_WhseActLineTake.SETRANGE("Whse. Document No.",par_CurrWhseActLine."Whse. Document No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949114` — `lRec_WhseActLineTake.SETRANGE("Whse. Document Type",par_CurrWhseActLine."Whse. Document Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949115` — `lRec_WhseActLineTake.SETRANGE("Whse. Document Line No.",par_CurrWhseActLine."Whse. Document Line No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949122` — `lRec_WhseActLinePlace.RESET;`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949123` — `lRec_WhseActLinePlace.SETCURRENTKEY("Whse. Document No.","Whse. Document Type","Activity Type","Whse. Document Line No.","Action Type","Unit of Measure Code","Original Breakbulk","Breakbulk No.","Lot No.","Serial No.","Assemble to Order");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949124` — `lRec_WhseActLinePlace.SETRANGE("Whse. Document No.",par_CurrWhseActLine."Whse. Document No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949125` — `lRec_WhseActLinePlace.SETRANGE("Whse. Document Type",par_CurrWhseActLine."Whse. Document Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949126` — `lRec_WhseActLinePlace.SETRANGE("Activity Type",par_CurrWhseActLine."Activity Type");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949127` — `lRec_WhseActLinePlace.SETRANGE("Whse. Document Line No.",par_CurrWhseActLine."Whse. Document Line No.");`
- **record_filter** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949128` — `lRec_WhseActLinePlace.SETRANGE("Action Type",par_CurrWhseActLine."Action Type"::Place);`
- **record_validation** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN → IF (lRec_WhseActLinePlace.FINDFIRST) THEN → IF (lRec_WhseActLinePlace."Qty. to Handle (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949131` — `lRec_WhseActLinePlace.VALIDATE("Qty. to Handle (Base)",lVar_TotQtyToHandleTake);`
- **record_write** — IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND
         (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)) THEN → IF (lRec_WhseActLinePlace.FINDFIRST) THEN → IF (lRec_WhseActLinePlace."Qty. to Handle (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949132` — `lRec_WhseActLinePlace.MODIFY;`

---

### Codeunit 7302.CheckBalanceQtyToHandle

- Depth: 1
- Call path: Codeunit 7306.Code → Codeunit 7302.CheckBalanceQtyToHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 10 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947291-2947293` — `REPEAT
            IF NOT TempWhseActivLine.GET("Activity Type","No.","Line No.") THEN BEGIN
              WhseActivLine3.COPY(WhseActivLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947295` — `WhseActivLine3.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947296` — `WhseActivLine3.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947297` — `WhseActivLine3.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947298` — `WhseActivLine3.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947303` — `WhseActivLine3.SETRANGE("Action Type",WhseActivLine3."Action Type"::Take);`
- **record_write** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947308` — `TempWhseActivLine.INSERT;`
- **record_filter** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947315` — `WhseActivLine3.SETRANGE("Action Type",WhseActivLine3."Action Type"::Place);`
- **record_write** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947320` — `TempWhseActivLine.INSERT;`

---

### Codeunit 7307.PickFinished

- Depth: 1
- Call path: Codeunit 7306.Code → Codeunit 7307.PickFinished
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 3 |
| Table 5767 | READ | 6 |
| Table 7320 | READ | 2 |
| Table 5767 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950908` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950909` — `lRec_WhseActHeader.SETRANGE(Type,par_WhseActLine."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950910` — `lRec_WhseActHeader.SETRANGE("No.",par_WhseActLine."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950940` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950941` — `lRec_WhseActLine.SETRANGE("Activity Type", Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950942` — `lRec_WhseActLine.SETRANGE("No.", "No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950943` — `lRec_WhseActLine.SETRANGE("Action Type", lRec_WhseActLine."Action Type"::Take);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950944` — `lRec_WhseActLine.SETRANGE(Processed, FALSE);`
- **record_write** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950947` — `lRec_WhseActLine.MODIFY;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950950` — `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- **record_write** — IF (lRec_WhseActHeader.FINDFIRST) THEN → IF (lRec_WhseShipmHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950958` — `lRec_WhseShipmHeader.MODIFY;`

---

### Codeunit 7307.SetAssigned

- Depth: 1
- Call path: Codeunit 7306.Code → Codeunit 7307.SetAssigned
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951073` — `par_WhseActHeader.MODIFY;`

---

### Codeunit 7307.setFromHH

- Depth: 1
- Call path: Codeunit 7306.Code → Codeunit 7307.setFromHH
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.HandleError

- Depth: 2
- Call path: Codeunit 7306.Code → Codeunit 7302.CheckBalanceQtyToHandle → Codeunit 7302.HandleError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (LogErrors) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947395` — `ERROR(ErrorText);`

---

### Codeunit 7307.Code

- Depth: 2
- Call path: Codeunit 7306.Code → Codeunit 7307.PickFinished → Codeunit 7307.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 5767 | READ | 18 |
| Table 5767 | WRITE | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949281-2949282` — `WITH WhseActivHeader DO BEGIN
        WhseActivLine.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949283` — `WhseActivLine.SETRANGE("No.",WhseActivLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949284` — `WhseActivLine.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **error** — IF (NOT WhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949286` — `ERROR(Text003);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949300` — `SourceCodeSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949315-2949316` — `WhseActivLine.SETCURRENTKEY(
          "Activity Type","No.","Whse. Document Type","Whse. Document No.");`
- **record_write** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949322` — `WhseActivLine.DELETE`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949326` — `WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949329` — `WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE → IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949333` — `WhseActivLine.VALIDATE("Qty. to Handle",0);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949334-2949335` — `WhseActivLine.VALIDATE(
                "Qty. Handled",WhseActivLine.Quantity - WhseActivLine."Qty. Outstanding");`
- **record_write** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949336` — `WhseActivLine.MODIFY;`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949359` — `WhseActivLine.RESET;`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949360-2949361` — `WhseActivLine.SETCURRENTKEY(
            "Activity Type","No.","Whse. Document Type","Whse. Document No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949362` — `WhseActivLine.SETRANGE("Activity Type",Type);`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949363` — `WhseActivLine.SETRANGE("No.","No.");`
- **record_write** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949371` — `OldWhseActivLine.DELETE;`
- **record_write** — IF (LineCount = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949377` — `OldWhseActivLine.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949379` — `WhseActivLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949380` — `WhseActivLine.SETRANGE("Activity Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949381` — `WhseActivLine.SETRANGE("No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949382` — `WhseActivLine.SETFILTER("Qty. Outstanding",'<>%1',0);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949394` — `COMMIT;`

---

## 4. Condition-to-data lineage

### Codeunit 7306.CheckAllLineProcessed

IF condition: par_WhseActHeader.Type = par_WhseActHeader.Type::Pick
- Source: AllObjects.txt:2949147
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Type [Field 1, Option]
- Option member: Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_WhseActHeader.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away"
- Source: AllObjects.txt:2949149
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Type [Field 1, Option]
- Option member: Type::Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False
    - Unresolved incoming values: par_WhseActHeader.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lVar_WhseAvtLine.FINDSET
- Source: AllObjects.txt:2949151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = True
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
  - Incoming path 2: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = True
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
  - Incoming path 3: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = False
    - Unresolved incoming values: lVar_WhseAvtLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gVar_FromHH AND (lVar_WhseAvtLine."Confirmed Item No." = '')
- Source: AllObjects.txt:2949157
- Table field references:
  - lVar_WhseAvtLine -> Table 5767 (Warehouse Activity Line).Confirmed Item No. [Field 50051, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = True -> IF (lVar_WhseAvtLine.FINDSET) = True
    - Unresolved incoming values: gVar_FromHH, lVar_WhseAvtLine."Confirmed Item No."
  - Incoming path 2: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = True -> IF (lVar_WhseAvtLine.FINDSET) = True
    - Unresolved incoming values: gVar_FromHH, lVar_WhseAvtLine."Confirmed Item No."
  - Incoming path 3: IF (par_WhseActHeader.Type = par_WhseActHeader.Type::Pick) = False -> IF (par_WhseActHeader.Type = par_WhseActHeader.Type::"Put-away") = False -> IF (lVar_WhseAvtLine.FINDSET) = True
    - Unresolved incoming values: gVar_FromHH, lVar_WhseAvtLine."Confirmed Item No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7306.Code

IF condition: GUIALLOWED
- Source: AllObjects.txt:2949070
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE,"Activity Type")
- Source: AllObjects.txt:2949071
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True
    - Unresolved incoming values: Text001
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gVar_Finish
- Source: AllObjects.txt:2949074
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = True
    - Unresolved incoming values: gVar_Finish
  - Incoming path 2: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = False
    - Unresolved incoming values: gVar_Finish
  - Incoming path 3: IF (GUIALLOWED) = False
    - Unresolved incoming values: gVar_Finish
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2949081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = True -> IF (gVar_Finish) = True
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
  - Incoming path 2: IF (GUIALLOWED) = True -> IF (NOT CONFIRM(Text001,FALSE,"Activity Type")) = False -> IF (gVar_Finish) = True
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
  - Incoming path 3: IF (GUIALLOWED) = False -> IF (gVar_Finish) = True
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7306.SetAssigned

IF condition: gVar_FromHH
- Source: AllObjects.txt:2949173
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: gVar_FromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7306.UpdateQtyToHandlePlace

IF condition: (par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par_CurrWhseActLine."Action Type" = par_CurrWhseActLine."Action Type"::Take) AND (par_CurrWhseActLine."From Handheld" = TRUE)
- Source: AllObjects.txt:2949104
- Table field references:
  - par_CurrWhseActLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - par_CurrWhseActLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
  - par_CurrWhseActLine -> Table 5767 (Warehouse Activity Line).From Handheld [Field 50056, Boolean]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_CurrWhseActLine."Activity Type", par_CurrWhseActLine."Action Type", par_CurrWhseActLine."From Handheld"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLineTake.FINDSET
- Source: AllObjects.txt:2949116
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True
    - Unresolved incoming values: lRec_WhseActLineTake.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLinePlace.FINDFIRST
- Source: AllObjects.txt:2949129
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True -> IF (lRec_WhseActLineTake.FINDSET) = True
    - Unresolved incoming values: lRec_WhseActLinePlace.FINDFIRST
  - Incoming path 2: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True -> IF (lRec_WhseActLineTake.FINDSET) = False
    - Unresolved incoming values: lRec_WhseActLinePlace.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLinePlace."Qty. to Handle (Base)" = 0
- Source: AllObjects.txt:2949130
- Table field references:
  - lRec_WhseActLinePlace -> Table 5767 (Warehouse Activity Line).Qty. to Handle (Base) [Field 27, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True -> IF (lRec_WhseActLineTake.FINDSET) = True -> IF (lRec_WhseActLinePlace.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLinePlace."Qty. to Handle (Base)"
  - Incoming path 2: IF ((par_CurrWhseActLine."Activity Type" = par_CurrWhseActLine."Activity Type"::Pick) AND          (par…) = True -> IF (lRec_WhseActLineTake.FINDSET) = False -> IF (lRec_WhseActLinePlace.FINDFIRST) = True
    - Unresolved incoming values: lRec_WhseActLinePlace."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckBalanceQtyToHandle

IF condition: FINDSET
- Source: AllObjects.txt:2947290
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivLine2.GETFILTER("Action Type") = '')
- Source: AllObjects.txt:2947300
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: WhseActivLine2."Action Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FINDSET
- Source: AllObjects.txt:2947304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActivLine2.GETFILTER("Action Type") = '')
- Source: AllObjects.txt:2947312
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Place - unverified; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FINDSET
- Source: AllObjects.txt:2947316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPick <> QtyToPutAway
- Source: AllObjects.txt:2947324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine3.GETFILTER("Serial No.") <> '') OR                    (WhseActivLine3.GETFILTER("Lot No.") <> '')
- Source: AllObjects.txt:2947325
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.PickFinished

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2950911
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_fromHH
- Source: AllObjects.txt:2950917
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: par_fromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FIND('-')
- Source: AllObjects.txt:2950945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseShipmHeader.FIND('-')
- Source: AllObjects.txt:2950951
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = True
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False -> IF (lRec_WhseActLine.FIND('-')) = True
  - Incoming path 3: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_fromHH
- Source: AllObjects.txt:2950954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = True -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False -> IF (lRec_WhseActLine.FIND('-')) = True -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - Incoming path 3: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = False -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.SetAssigned

IF condition: par_FromHH
- Source: AllObjects.txt:2951050
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_FromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assigned User ID" = ''
- Source: AllObjects.txt:2951053
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assigned User ID [Field 4, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True
    - Unresolved incoming values: par_WhseActHeader."Assigned User ID"
  - Incoming path 2: IF (par_FromHH) = False
    - Unresolved incoming values: par_WhseActHeader."Assigned User ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assignment Date" = 0D
- Source: AllObjects.txt:2951055
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assignment Date [Field 5, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - Incoming path 2: IF (par_FromHH) = False -> IF (par_WhseActHeader."Assigned User ID" = '') = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - Incoming path 3: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = False
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assignment Time" = 0T
- Source: AllObjects.txt:2951057
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assignment Time [Field 6, Time]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = True -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - Incoming path 2: IF (par_FromHH) = False -> IF (par_WhseActHeader."Assigned User ID" = '') = True -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - Incoming path 3: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = False -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.HandleError

IF condition: LogErrors
- Source: AllObjects.txt:2947381
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LogErrors
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position = 0
- Source: AllObjects.txt:2947383
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LogErrors) = True
    - Position := STRPOS(ErrorText,'\') (source line 2947382)
      - Upstream ErrorText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.Code

IF condition: NOT WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949285
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2949309
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle"
- Source: AllObjects.txt:2949321
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. Outstanding [Field 24, Decimal]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. to Handle [Field 26, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff
- Source: AllObjects.txt:2949327
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. Outstanding (Base) [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff
- Source: AllObjects.txt:2949330
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. to Handle (Base) [Field 27, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HideDialog
- Source: AllObjects.txt:2949332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLine OR                (OldWhseActivLine."Whse. Document Type" <> WhseActivLine."Whse. Document Type") OR                (OldWhseActivLine."Whse. Document No." <> WhseActivLine."Whse. Document No.") OR                (OldWhseActivLine.…
- Source: AllObjects.txt:2949343
- Table field references:
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take
- Source: AllObjects.txt:2949350
- Table field references:
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2949356
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineCount = 1
- Source: AllObjects.txt:2949376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - Incoming path 2: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - Incoming path 3: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949383
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2949389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2949392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 2: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 3: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 3 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 27 — Item | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 10 | 0 |
| Table 337 — Reservation Entry | READ | 37 | 0 |
| Table 36 — Sales Header | READ | 6 | 0 |
| Table 37 — Sales Line | READ | 4 | 0 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 2 | 0 |
| Table 5405 — Production Order | READ | 4 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 10 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 6 | 1 |
| Table 5767 — Warehouse Activity Line | READ | 84 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 1 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6504 — Serial No. Information | READ | 1 | 0 |
| Table 6505 — Lot No. Information | READ | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 14 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 8 | 0 |
| Table 7302 — Bin Content | READ | 46 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 11 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | READ | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 6 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 7 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 6 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7324 — Whse. Put-away Request | READ | 2 | 0 |
| Table 7325 — Whse. Pick Request | READ | 4 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 1 | 0 |
| Table 7330 — Bin Content Buffer | READ | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 6 | 0 |
| Table 7333 — Whse. Internal Pick Header | READ | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 6 | 0 |
| Table 7354 — Bin | READ | 13 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 11 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 7 | 0 |
| Table 39 — Purchase Line | REF | 3 | 0 |
| Table 5406 — Prod. Order Line | REF | 1 | 0 |
| Table 5407 — Prod. Order Component | REF | 10 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 5 | 0 |
| Table 5767 — Warehouse Activity Line | SOURCE | 2 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 5 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 27 — Item | VAR | 4 | 0 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 5 | 0 |
| Table 37 — Sales Line | VAR | 7 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 6 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 9 | 1 |
| Table 5767 — Warehouse Activity Line | VAR | 38 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 0 |
| Table 5772 — Registered Whse. Activity Hdr. | VAR | 3 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 4 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 8 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 4 | 0 |
| Table 7302 — Bin Content | VAR | 10 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 9 | 0 |
| Table 7312 — Warehouse Entry | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 6 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 1 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 7330 — Bin Content Buffer | VAR | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 3 | 0 |
| Table 7333 — Whse. Internal Pick Header | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 3 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | VAR | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 10 | 0 |
| Table 900 — Assembly Header | VAR | 2 | 0 |
| Table 901 — Assembly Line | VAR | 5 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 1 |
| Table 5767 — Warehouse Activity Line | WRITE | 6 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 1 | 0 |
| Table 5772 — Registered Whse. Activity Hdr. | WRITE | 1 | 0 |
| Table 5773 — Registered Whse. Activity Line | WRITE | 3 | 1 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | WRITE | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | WRITE | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 4 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 1 | 0 |
| Table 7324 — Whse. Put-away Request | WRITE | 1 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 2 | 0 |
| Table 7330 — Bin Content Buffer | WRITE | 3 | 0 |
| Table 7331 — Whse. Internal Put-away Header | WRITE | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | WRITE | 2 | 0 |
| Table 7333 — Whse. Internal Pick Header | WRITE | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | WRITE | 2 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | WRITE | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | WRITE | 1 | 0 |
| Table 901 — Assembly Line | WRITE | 1 | 0 |

## 6. Unresolved call targets

- `Codeunit 7306.Code` → `Codeunit 7307`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 7306.Code | CHANGED | Codeunit 7302.CheckBalanceQtyToHandle | MODIFIED_STANDARD |
| Codeunit 7306.Code | CHANGED | Codeunit 7306.UpdateQtyToHandlePlace | ADDED |
| Codeunit 7306.Code | CHANGED | Codeunit 7307.PickFinished | ADDED |
| Codeunit 7306.Code | CHANGED | Codeunit 7307.SetAssigned | ADDED |
| Codeunit 7306.Code | CHANGED | Codeunit 7307.setFromHH | ADDED |
| Codeunit 7306.SetAssigned | ADDED | Codeunit 7306.Code | CHANGED |
| Codeunit 7306.SetFinish | ADDED | Codeunit 7306.Code | CHANGED |
| Codeunit 7306.setFromHH | ADDED | Codeunit 7306.Code | CHANGED |
| Codeunit 7307.PickFinished | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.SetAssigned | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.setFromHH | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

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
