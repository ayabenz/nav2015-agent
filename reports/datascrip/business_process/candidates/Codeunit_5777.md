# NAV Business Process: Codeunit 5777

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5777`
- Maximum call depth: `2`
- Procedures discovered: `19`
- CALL edges: `18`
- Procedures with condition analysis: `19`
- Table metadata loaded: `26`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 19 |
| Call edges | 18 |
| Tables referenced | 34 |
| Unresolved call targets | 0 |
| Table usage READ | 69 |
| Table usage REF | 36 |
| Table usage RELATION | 25 |
| Table usage VAR | 74 |
| Source effect error | 10 |
| Source effect exit | 10 |
| Source effect record_filter | 27 |
| Source effect record_lookup | 1 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 5777.AssemblyLineDelete

- Depth: 0
- Call path: Codeunit 5777.AssemblyLineDelete
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (AssemblyLine.Type <> AssemblyLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891524` — `EXIT;`
- **error** — IF (WhseLinesExist(
           DATABASE::"Assembly Line",
           AssemblyLine."Document Type",
           AssemblyLine."Document No.",
           AssemblyLine."Line No.",
           0,
           AssemblyLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891534-2891537` — `ERROR(
          Text001,
          AssemblyLine.TABLECAPTION,
          TableCaptionValue);`

---

### Codeunit 5777.AssemblyLineVerifyChange

- Depth: 0
- Call path: Codeunit 5777.AssemblyLineVerifyChange
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891430` — `EXIT;`

---

### Codeunit 5777.CalcNextLevelProdOutput

- Depth: 0
- Call path: Codeunit 5777.CalcNextLevelProdOutput
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5406 | READ | 5 |
| Table 7312 | READ | 9 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891547` — `Item.GET(ProdOrderComp."Item No.");`
- **exit** — IF (Item."Replenishment System" = Item."Replenishment System"::Purchase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891549` — `EXIT(0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891551` — `ProdOrderLine.SETRANGE(Status,ProdOrderComp.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891552` — `ProdOrderLine.SETRANGE("Prod. Order No.",ProdOrderComp."Prod. Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891553` — `ProdOrderLine.SETRANGE("Item No.",ProdOrderComp."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891554` — `ProdOrderLine.SETRANGE("Planning Level Code",ProdOrderComp."Planning Level Code");`
- **record_filter** — IF (ProdOrderLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891557` — `WhseEntry.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — IF (ProdOrderLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891558` — `WhseEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — IF (ProdOrderLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891559` — `WhseEntry.SETRANGE("Source Subtype",5);`
- **record_filter** — IF (ProdOrderLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891560` — `WhseEntry.SETRANGE("Source No.",ProdOrderLine."Prod. Order No.");`
- **record_filter** — IF (ProdOrderLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891561` — `WhseEntry.SETRANGE("Source Line No.",ProdOrderLine."Line No.");`
- **record_filter** — IF (ProdOrderLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891562` — `WhseEntry.SETRANGE("Reference No.",ProdOrderLine."Prod. Order No.");`
- **record_filter** — IF (ProdOrderLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891563` — `WhseEntry.SETRANGE("Item No.",ProdOrderLine."Item No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891571` — `EXIT(OutputBase);`

---

### Codeunit 5777.ItemLineVerifyChange

- Depth: 0
- Call path: Codeunit 5777.ItemLineVerifyChange
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 2 |
| Table 5407 | READ | 1 |
| Table 901 | READ | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") THEN → IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND
                   (Quantity >= 0)) THEN → IF (QtyRemainingToBePicked > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891251` — `ERROR(Text002,"Order No.",QtyRemainingToBePicked);`
- **error** — IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") THEN → IF (ProdOrderComp.GET(
                     ProdOrderComp.Status::Released,
                     "Order No.","Order Line No.","Prod. Order Comp. Line No.") AND
                   (ProdOrderComp."Flushing Method" = ProdOrderComp."Flushing Method"::Manual) AND
                   (Quantity >= 0)) THEN → IF (QtyRemainingToBePicked > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891271` — `ERROR(Text002,"Order No.",QtyRemainingToBePicked);`

---

### Codeunit 5777.ProdComponentDelete

- Depth: 0
- Call path: Codeunit 5777.ProdComponentDelete
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (WhseLinesExist(
           DATABASE::"Prod. Order Component",
           ProdOrderComp.Status,
           ProdOrderComp."Prod. Order No.",
           ProdOrderComp."Prod. Order Line No.",
           ProdOrderComp."Line No.",
           ProdOrderComp.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891225-2891228` — `ERROR(
          Text001,
          ProdOrderComp.TABLECAPTION,
          TableCaptionValue);`

---

### Codeunit 5777.ProdComponentVerifyChange

- Depth: 0
- Call path: Codeunit 5777.ProdComponentVerifyChange
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |

---

### Codeunit 5777.ProdOrderLineDelete

- Depth: 0
- Call path: Codeunit 5777.ProdOrderLineDelete
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | REF | 1 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891410-2891422` — `WITH ProdOrderLine DO
        IF WhseLinesExist(
             DATABASE::"Prod. Order Line",
             Status,
             "Prod. Order No.",
             "Line No.",
             0,
             Quantity)
        THEN
          ERROR(
            Text001,
            TABLECAPTION,
            TableCaptionValue);`

---

### Codeunit 5777.ProdOrderLineVerifyChange

- Depth: 0
- Call path: Codeunit 5777.ProdOrderLineVerifyChange
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | REF | 1 |

---

### Codeunit 5777.PurchaseLineDelete

- Depth: 0
- Call path: Codeunit 5777.PurchaseLineDelete
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (WhseLinesExist(
           DATABASE::"Purchase Line",
           PurchLine."Document Type",
           PurchLine."Document No.",
           PurchLine."Line No.",
           0,
           PurchLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890984-2890987` — `ERROR(
          Text001,
          PurchLine.TABLECAPTION,
          TableCaptionValue);`

---

### Codeunit 5777.PurchaseLineVerifyChange

- Depth: 0
- Call path: Codeunit 5777.PurchaseLineVerifyChange
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

---

### Codeunit 5777.SalesLineDelete

- Depth: 0
- Call path: Codeunit 5777.SalesLineDelete
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (WhseLinesExist(
           DATABASE::"Sales Line",
           SalesLine."Document Type",
           SalesLine."Document No.",
           SalesLine."Line No.",
           0,
           SalesLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890808-2890811` — `ERROR(
          Text001,
          SalesLine.TABLECAPTION,
          TableCaptionValue);`

---

### Codeunit 5777.SalesLineVerifyChange

- Depth: 0
- Call path: Codeunit 5777.SalesLineVerifyChange
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

---

### Codeunit 5777.ServiceLineDelete

- Depth: 0
- Call path: Codeunit 5777.ServiceLineDelete
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (WhseLinesExist(
           DATABASE::"Service Line",
           ServiceLine."Document Type",
           ServiceLine."Document No.",
           ServiceLine."Line No.",
           0,
           ServiceLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890846-2890849` — `ERROR(
          Text001,
          ServiceLine.TABLECAPTION,
          TableCaptionValue);`

---

### Codeunit 5777.ServiceLineVerifyChange

- Depth: 0
- Call path: Codeunit 5777.ServiceLineVerifyChange
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT WhseLinesExist(
           DATABASE::"Service Line",NewServiceLine."Document Type",NewServiceLine."Document No.",NewServiceLine."Line No.",0,
           NewServiceLine.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890823` — `EXIT;`

---

### Codeunit 5777.TransLineDelete

- Depth: 0
- Call path: Codeunit 5777.TransLineDelete
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 2 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891046-2891051` — `WITH NewTransLine DO BEGIN
        IF WhseLinesExist(DATABASE::"Transfer Line",0,"Document No.","Line No.",0,Quantity) THEN
          ERROR(
            Text001,
            TABLECAPTION,
            TableCaptionValue);`
- **error** — IF (WhseLinesExist(DATABASE::"Transfer Line",1,"Document No.","Line No.",0,Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891053-2891056` — `ERROR(
            Text001,
            TABLECAPTION,
            TableCaptionValue);`

---

### Codeunit 5777.TransLineVerifyChange

- Depth: 0
- Call path: Codeunit 5777.TransLineVerifyChange
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 2 |

---

### Codeunit 5777.VerifyFieldNotChanged

- Depth: 0
- Call path: Codeunit 5777.VerifyFieldNotChanged
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (FORMAT(OldFieldRef.VALUE) <> FORMAT(NewFieldRef.VALUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890860` — `NewFieldRef.FIELDERROR(STRSUBSTNO(Text000,TableCaptionValue,NewRecRef.CAPTION));`

---

### Codeunit 5777.WhseLinesExist

- Depth: 0
- Call path: Codeunit 5777.WhseLinesExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 7 |
| Table 7317 | READ | 6 |
| Table 7321 | READ | 6 |
| Table 37 | REF | 4 |
| Table 39 | REF | 4 |
| Table 5741 | REF | 2 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891071-2891072` — `WhseRcptLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891073` — `WhseRcptLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891074` — `WhseRcptLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891075` — `WhseRcptLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891076` — `WhseRcptLine.SETRANGE("Source Line No.",SourceLineNo);`
- **exit** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN → IF (NOT WhseRcptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891079` — `EXIT(TRUE);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891090-2891091` — `WhseShptLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891092` — `WhseShptLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891093` — `WhseShptLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891094` — `WhseShptLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891095` — `WhseShptLine.SETRANGE("Source Line No.",SourceLineNo);`
- **exit** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN → IF (NOT WhseShptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891098` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891102-2891103` — `WhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891104` — `WhseActivLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891105` — `WhseActivLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891106` — `WhseActivLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891107` — `WhseActivLine.SETRANGE("Source Line No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891108` — `WhseActivLine.SETRANGE("Source Subline No.",SourceSublineNo);`
- **exit** — IF (NOT WhseActivLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891111` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891115` — `EXIT(FALSE);`

---

### Table 901.CalcQtyPickedNotConsumed

- Depth: 1
- Call path: Codeunit 5777.ItemLineVerifyChange → Table 901.CalcQtyPickedNotConsumed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:96925` — `EXIT("Qty. Picked" - "Consumed Quantity");`

---

## 4. Condition-to-data lineage

### Codeunit 5777.AssemblyLineDelete

IF condition: AssemblyLine.Type <> AssemblyLine.Type::Item
- Source: AllObjects.txt:2891523
- Table field references:
  - AssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AssemblyLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLinesExist(            DATABASE::"Assembly Line",            AssemblyLine."Document Type",            AssemblyLine."Document No.",            AssemblyLine."Line No.",            0,            AssemblyLine.Quantity)
- Source: AllObjects.txt:2891526
- Table field references:
  - AssemblyLine -> Table 901 (Assembly Line).Document Type [Field 1, Option]
  - AssemblyLine -> Table 901 (Assembly Line).Document No. [Field 2, Code20]
  - AssemblyLine -> Table 901 (Assembly Line).Line No. [Field 3, Integer]
  - AssemblyLine -> Table 901 (Assembly Line).Quantity [Field 40, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyLine.Type <> AssemblyLine.Type::Item) = True
    - Unresolved incoming values: DATABASE, AssemblyLine."Document Type", AssemblyLine."Document No.", AssemblyLine."Line No.", AssemblyLine.Quantity
  - Incoming path 2: IF (AssemblyLine.Type <> AssemblyLine.Type::Item) = False
    - Unresolved incoming values: DATABASE, AssemblyLine."Document Type", AssemblyLine."Document No.", AssemblyLine."Line No.", AssemblyLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.AssemblyLineVerifyChange

IF condition: OldAssemblyLine.Type <> OldAssemblyLine.Type::Item
- Source: AllObjects.txt:2891429
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldAssemblyLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldAssemblyLine."Document No."
- Source: AllObjects.txt:2891448
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Document No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True
  - Incoming path 2: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." <> OldAssemblyLine."Line No."
- Source: AllObjects.txt:2891455
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Line No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = True
  - Incoming path 2: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = False -> IF ("Document No." <> OldAssemblyLine."Document No.") = True
  - Incoming path 3: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "No." <> OldAssemblyLine."No."
- Source: AllObjects.txt:2891462
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True
  - Incoming path 2: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = False -> IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True
  - Incoming path 3: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = False -> IF ("Line No." <> OldAssemblyLine."Line No.") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Variant Code" <> OldAssemblyLine."Variant Code"
- Source: AllObjects.txt:2891469
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Variant Code [Field 12, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True
    - Unresolved incoming values: OldAssemblyLine."Variant Code"
  - Incoming path 2: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = False -> IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True
    - Unresolved incoming values: OldAssemblyLine."Variant Code"
  - Incoming path 3: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = False -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True
    - Unresolved incoming values: OldAssemblyLine."Variant Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> OldAssemblyLine."Location Code"
- Source: AllObjects.txt:2891476
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Location Code [Field 20, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True
    - Unresolved incoming values: OldAssemblyLine."Location Code"
  - Incoming path 2: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = False -> IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True
    - Unresolved incoming values: OldAssemblyLine."Location Code"
  - Incoming path 3: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = False -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True
    - Unresolved incoming values: OldAssemblyLine."Location Code"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit of Measure Code" <> OldAssemblyLine."Unit of Measure Code"
- Source: AllObjects.txt:2891483
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Unit of Measure Code [Field 80, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True -> IF ("Location Code" <> OldAssemblyLine."Location Code") = True
    - Unresolved incoming values: OldAssemblyLine."Unit of Measure Code"
  - Incoming path 2: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = False -> IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True -> IF ("Location Code" <> OldAssemblyLine."Location Code") = True
    - Unresolved incoming values: OldAssemblyLine."Unit of Measure Code"
  - Incoming path 3: IF (OldAssemblyLine.Type <> OldAssemblyLine.Type::Item) = True -> IF ("Document No." <> OldAssemblyLine."Document No.") = False -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True -> IF ("Location Code" <> OldAssemblyLine."Location Code") = True
    - Unresolved incoming values: OldAssemblyLine."Unit of Measure Code"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" <> OldAssemblyLine."Due Date"
- Source: AllObjects.txt:2891490
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Due Date [Field 52, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True -> IF ("Location Code" <> OldAssemblyLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldAssemblyLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldAssemblyLine."Due Date"
  - Incoming path 2: IF ("Document No." <> OldAssemblyLine."Document No.") = True -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True -> IF ("Location Code" <> OldAssemblyLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldAssemblyLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldAssemblyLine."Due Date"
  - Incoming path 3: IF ("Document No." <> OldAssemblyLine."Document No.") = False -> IF ("Line No." <> OldAssemblyLine."Line No.") = True -> IF ("No." <> OldAssemblyLine."No.") = True -> IF ("Variant Code" <> OldAssemblyLine."Variant Code") = True -> IF ("Location Code" <> OldAssemblyLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldAssemblyLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldAssemblyLine."Due Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> OldAssemblyLine.Quantity
- Source: AllObjects.txt:2891497
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Quantity [Field 40, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Quantity, OldAssemblyLine.Quantity
  - Incoming path 2: CASE 
    - Unresolved incoming values: Quantity, OldAssemblyLine.Quantity
  - Incoming path 3: CASE 
    - Unresolved incoming values: Quantity, OldAssemblyLine.Quantity
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity per" <> OldAssemblyLine."Quantity per"
- Source: AllObjects.txt:2891504
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Quantity per [Field 60, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE 
    - Unresolved incoming values: OldAssemblyLine."Quantity per"
  - Incoming path 2: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE 
    - Unresolved incoming values: OldAssemblyLine."Quantity per"
  - Incoming path 3: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE 
    - Unresolved incoming values: OldAssemblyLine."Quantity per"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code") AND NOT Location."Require Shipment"
- Source: AllObjects.txt:2891511
- Table field references:
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldAssemblyLine."Quantity per") = True -> CASE 
    - Unresolved incoming values: Location."Require Shipment"
  - Incoming path 2: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldAssemblyLine."Quantity per") = True -> CASE 
    - Unresolved incoming values: Location."Require Shipment"
  - Incoming path 3: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldAssemblyLine."Quantity per") = True -> CASE 
    - Unresolved incoming values: Location."Require Shipment"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity to Consume" <> OldAssemblyLine."Quantity to Consume"
- Source: AllObjects.txt:2891512
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Quantity to Consume [Field 46, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldAssemblyLine."Quantity per") = True -> CASE  -> IF (Location.GET("Location Code") AND NOT Location."Require Shipment") = True
    - Unresolved incoming values: OldAssemblyLine."Quantity to Consume"
  - Incoming path 2: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldAssemblyLine."Quantity per") = True -> CASE  -> IF (Location.GET("Location Code") AND NOT Location."Require Shipment") = True
    - Unresolved incoming values: OldAssemblyLine."Quantity to Consume"
  - Incoming path 3: CASE  -> IF (Quantity <> OldAssemblyLine.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldAssemblyLine."Quantity per") = True -> CASE  -> IF (Location.GET("Location Code") AND NOT Location."Require Shipment") = True
    - Unresolved incoming values: OldAssemblyLine."Quantity to Consume"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.CalcNextLevelProdOutput

IF condition: Item."Replenishment System" = Item."Replenishment System"::Purchase
- Source: AllObjects.txt:2891548
- Table field references:
  - Item -> Table 27 (Item).Replenishment System [Field 5419, Option]
- Option member: Replenishment System::Purchase - resolved; allowed values: Purchase, Prod. Order, , Assembly
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Replenishment System"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderLine.FINDFIRST
- Source: AllObjects.txt:2891556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Replenishment System" = Item."Replenishment System"::Purchase) = True
    - Unresolved incoming values: ProdOrderLine.FINDFIRST
  - Incoming path 2: IF (Item."Replenishment System" = Item."Replenishment System"::Purchase) = False
    - Unresolved incoming values: ProdOrderLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseEntry.FINDSET
- Source: AllObjects.txt:2891565
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Replenishment System" = Item."Replenishment System"::Purchase) = True -> IF (ProdOrderLine.FINDFIRST) = True
    - Unresolved incoming values: WhseEntry.FINDSET
  - Incoming path 2: IF (Item."Replenishment System" = Item."Replenishment System"::Purchase) = False -> IF (ProdOrderLine.FINDFIRST) = True
    - Unresolved incoming values: WhseEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.ItemLineVerifyChange

IF condition: Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment"
- Source: AllObjects.txt:2891245
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Require Pick", Location."Require Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND                    (Quantity >= 0)
- Source: AllObjects.txt:2891246
- Table field references:
  - AssemblyLine -> Table 901 (Assembly Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, , , Blanket Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True
    - Unresolved incoming values: AssemblyLine."Document Type", Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyRemainingToBePicked > 0
- Source: AllObjects.txt:2891250
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True
    - QtyRemainingToBePicked := Quantity - AssemblyLine.CalcQtyPickedNotConsumed (source line 2891249)
      - Upstream Quantity has no tracked assignment on this path
      - Upstream AssemblyLine.CalcQtyPickedNotConsumed has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment"
- Source: AllObjects.txt:2891260
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = True
    - Unresolved incoming values: Location."Require Pick", Location."Require Shipment"
  - Incoming path 2: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = False
    - Unresolved incoming values: Location."Require Pick", Location."Require Shipment"
  - Incoming path 3: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = False
    - Unresolved incoming values: Location."Require Pick", Location."Require Shipment"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order No.","Order Line No.","Prod. Order Comp. Line No.") AND                    (ProdOrderComp."Flushing Method" = ProdOrderComp."Flushing Metho…
- Source: AllObjects.txt:2891261
- Table field references:
  - ProdOrderComp -> Table 5407 (Prod. Order Component).Status [Field 1, Option]
  - ProdOrderComp -> Table 5407 (Prod. Order Component).Flushing Method [Field 28, Option]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Option member: Flushing Method::Manual - resolved; allowed values: Manual, Forward, Backward, Pick + Forward, Pick + Backward
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True
    - Unresolved incoming values: ProdOrderComp.Status, ProdOrderComp."Flushing Method", Quantity
  - Incoming path 2: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True
    - Unresolved incoming values: ProdOrderComp.Status, ProdOrderComp."Flushing Method", Quantity
  - Incoming path 3: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True
    - Unresolved incoming values: ProdOrderComp.Status, ProdOrderComp."Flushing Method", Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyRemainingToBePicked > 0
- Source: AllObjects.txt:2891270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True
    - QtyRemainingToBePicked := Quantity - CalcNextLevelProdOutput(ProdOrderComp) -                     ProdOrderComp."Qty. Picked" + ProdOrderComp."Expected Quantity" - ProdOrderComp."Remaining Quantity" (source line 2891267)
      - Upstream Quantity has no tracked assignment on this path
      - Upstream ProdOrderComp has no tracked assignment on this path
  - Incoming path 2: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True
    - QtyRemainingToBePicked := Quantity - CalcNextLevelProdOutput(ProdOrderComp) -                     ProdOrderComp."Qty. Picked" + ProdOrderComp."Expected Quantity" - ProdOrderComp."Remaining Quantity" (source line 2891267)
      - Upstream Quantity has no tracked assignment on this path
      - Upstream ProdOrderComp has no tracked assignment on this path
  - Incoming path 3: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True
    - QtyRemainingToBePicked := Quantity - CalcNextLevelProdOutput(ProdOrderComp) -                     ProdOrderComp."Qty. Picked" + ProdOrderComp."Expected Quantity" - ProdOrderComp."Remaining Quantity" (source line 2891267)
      - Upstream Quantity has no tracked assignment on this path
      - Upstream ProdOrderComp has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinesExist
- Source: AllObjects.txt:2891300
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True
    - LinesExist := FALSE (source line 2891297)
  - Incoming path 2: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True
    - LinesExist := FALSE (source line 2891297)
  - Incoming path 3: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True
    - LinesExist := FALSE (source line 2891297)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')
- Source: AllObjects.txt:2891301
- Table field references:
  - OldItemJnlLine -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True
  - Incoming path 2: IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> IF (QtyRemainingToBePicked > 0) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True
  - Incoming path 3: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Variant Code" <> OldItemJnlLine."Variant Code") AND              (OldItemJnlLine."Variant Code" <> '')
- Source: AllObjects.txt:2891310
- Table field references:
  - OldItemJnlLine -> Table 83 (Item Journal Line).Variant Code [Field 5402, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyRemainingToBePicked > 0) = True -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True
    - Unresolved incoming values: OldItemJnlLine."Variant Code"
  - Incoming path 2: IF (QtyRemainingToBePicked > 0) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True
    - Unresolved incoming values: OldItemJnlLine."Variant Code"
  - Incoming path 3: IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = False -> IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True
    - Unresolved incoming values: OldItemJnlLine."Variant Code"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Location Code" <> OldItemJnlLine."Location Code") AND              (OldItemJnlLine."Location Code" <> '')
- Source: AllObjects.txt:2891319
- Table field references:
  - OldItemJnlLine -> Table 83 (Item Journal Line).Location Code [Field 9, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True -> IF (("Variant Code" <> OldItemJnlLine."Variant Code") AND              (OldItemJnlLine."Variant Code" <…) = True
    - Unresolved incoming values: OldItemJnlLine."Location Code"
  - Incoming path 2: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True -> IF (("Variant Code" <> OldItemJnlLine."Variant Code") AND              (OldItemJnlLine."Variant Code" <…) = True
    - Unresolved incoming values: OldItemJnlLine."Location Code"
  - Incoming path 3: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True -> IF (("Variant Code" <> OldItemJnlLine."Variant Code") AND              (OldItemJnlLine."Variant Code" <…) = True
    - Unresolved incoming values: OldItemJnlLine."Location Code"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Unit of Measure Code" <> OldItemJnlLine."Unit of Measure Code") AND              (OldItemJnlLine."Unit of Measure Code" <> '')
- Source: AllObjects.txt:2891328
- Table field references:
  - OldItemJnlLine -> Table 83 (Item Journal Line).Unit of Measure Code [Field 5407, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True -> IF (("Variant Code" <> OldItemJnlLine."Variant Code") AND              (OldItemJnlLine."Variant Code" <…) = True -> IF (("Location Code" <> OldItemJnlLine."Location Code") AND              (OldItemJnlLine."Location Code…) = True
    - Unresolved incoming values: OldItemJnlLine."Unit of Measure Code"
  - Incoming path 2: IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True -> IF (("Variant Code" <> OldItemJnlLine."Variant Code") AND              (OldItemJnlLine."Variant Code" <…) = True -> IF (("Location Code" <> OldItemJnlLine."Location Code") AND              (OldItemJnlLine."Location Code…) = True
    - Unresolved incoming values: OldItemJnlLine."Unit of Measure Code"
  - Incoming path 3: IF (ProdOrderComp.GET(                      ProdOrderComp.Status::Released,                      "Order…) = True -> IF (QtyRemainingToBePicked > 0) = True -> IF (LinesExist) = True -> IF (("Item No." <> OldItemJnlLine."Item No.") AND              (OldItemJnlLine."Item No." <> '')) = True -> IF (("Variant Code" <> OldItemJnlLine."Variant Code") AND              (OldItemJnlLine."Variant Code" <…) = True -> IF (("Location Code" <> OldItemJnlLine."Location Code") AND              (OldItemJnlLine."Location Code…) = True
    - Unresolved incoming values: OldItemJnlLine."Unit of Measure Code"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Quantity <> OldItemJnlLine.Quantity) AND              (OldItemJnlLine.Quantity <> 0) AND              NOT QtyChecked
- Source: AllObjects.txt:2891337
- Table field references:
  - OldItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> CASE 
    - Unresolved incoming values: Quantity, OldItemJnlLine.Quantity, QtyChecked
  - Incoming path 2: CASE 
    - Unresolved incoming values: Quantity, OldItemJnlLine.Quantity, QtyChecked
  - Incoming path 3: IF (Location.GET("Location Code") AND Location."Require Pick" AND Location."Require Shipment") = True -> IF (AssemblyLine.GET(AssemblyLine."Document Type"::Order,"Order No.","Order Line No.") AND             …) = True -> CASE 
    - Unresolved incoming values: Quantity, OldItemJnlLine.Quantity, QtyChecked
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.ProdComponentDelete

IF condition: WhseLinesExist(            DATABASE::"Prod. Order Component",            ProdOrderComp.Status,            ProdOrderComp."Prod. Order No.",            ProdOrderComp."Prod. Order Line No.",            ProdOrderComp."Line No.",            Pro…
- Source: AllObjects.txt:2891217
- Table field references:
  - ProdOrderComp -> Table 5407 (Prod. Order Component).Status [Field 1, Option]
  - ProdOrderComp -> Table 5407 (Prod. Order Component).Prod. Order No. [Field 2, Code20]
  - ProdOrderComp -> Table 5407 (Prod. Order Component).Prod. Order Line No. [Field 3, Integer]
  - ProdOrderComp -> Table 5407 (Prod. Order Component).Line No. [Field 4, Integer]
  - ProdOrderComp -> Table 5407 (Prod. Order Component).Quantity [Field 14, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE, ProdOrderComp.Status, ProdOrderComp."Prod. Order No.", ProdOrderComp."Prod. Order Line No.", ProdOrderComp."Line No.", ProdOrderComp.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.ProdComponentVerifyChange

IF condition: "Prod. Order No." <> OldProdOrderComp."Prod. Order No."
- Source: AllObjects.txt:2891136
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Prod. Order No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No."
- Source: AllObjects.txt:2891143
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Prod. Order Line No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." <> OldProdOrderComp."Line No."
- Source: AllObjects.txt:2891150
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = False -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Item No." <> OldProdOrderComp."Item No."
- Source: AllObjects.txt:2891157
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Item No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = False -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = False -> IF ("Line No." <> OldProdOrderComp."Line No.") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Variant Code" <> OldProdOrderComp."Variant Code"
- Source: AllObjects.txt:2891164
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Variant Code [Field 21, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True
    - Unresolved incoming values: OldProdOrderComp."Variant Code"
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = False -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True
    - Unresolved incoming values: OldProdOrderComp."Variant Code"
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = False -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True
    - Unresolved incoming values: OldProdOrderComp."Variant Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> OldProdOrderComp."Location Code"
- Source: AllObjects.txt:2891171
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Location Code [Field 30, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True
    - Unresolved incoming values: OldProdOrderComp."Location Code"
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = False -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True
    - Unresolved incoming values: OldProdOrderComp."Location Code"
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = False -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True
    - Unresolved incoming values: OldProdOrderComp."Location Code"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit of Measure Code" <> OldProdOrderComp."Unit of Measure Code"
- Source: AllObjects.txt:2891178
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Unit of Measure Code [Field 13, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True -> IF ("Location Code" <> OldProdOrderComp."Location Code") = True
    - Unresolved incoming values: OldProdOrderComp."Unit of Measure Code"
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = False -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True -> IF ("Location Code" <> OldProdOrderComp."Location Code") = True
    - Unresolved incoming values: OldProdOrderComp."Unit of Measure Code"
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderComp."Prod. Order No.") = True -> IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = False -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True -> IF ("Location Code" <> OldProdOrderComp."Location Code") = True
    - Unresolved incoming values: OldProdOrderComp."Unit of Measure Code"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" <> OldProdOrderComp."Due Date"
- Source: AllObjects.txt:2891185
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Due Date [Field 52, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True -> IF ("Location Code" <> OldProdOrderComp."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderComp."Unit of Measure Code") = True
    - Unresolved incoming values: OldProdOrderComp."Due Date"
  - Incoming path 2: IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = True -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True -> IF ("Location Code" <> OldProdOrderComp."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderComp."Unit of Measure Code") = True
    - Unresolved incoming values: OldProdOrderComp."Due Date"
  - Incoming path 3: IF ("Prod. Order Line No." <> OldProdOrderComp."Prod. Order Line No.") = False -> IF ("Line No." <> OldProdOrderComp."Line No.") = True -> IF ("Item No." <> OldProdOrderComp."Item No.") = True -> IF ("Variant Code" <> OldProdOrderComp."Variant Code") = True -> IF ("Location Code" <> OldProdOrderComp."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderComp."Unit of Measure Code") = True
    - Unresolved incoming values: OldProdOrderComp."Due Date"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> OldProdOrderComp.Quantity
- Source: AllObjects.txt:2891192
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Quantity [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Quantity, OldProdOrderComp.Quantity
  - Incoming path 2: CASE 
    - Unresolved incoming values: Quantity, OldProdOrderComp.Quantity
  - Incoming path 3: CASE 
    - Unresolved incoming values: Quantity, OldProdOrderComp.Quantity
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Quantity per" <> OldProdOrderComp."Quantity per"
- Source: AllObjects.txt:2891199
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Quantity per [Field 45, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Quantity <> OldProdOrderComp.Quantity) = True -> CASE 
    - Unresolved incoming values: OldProdOrderComp."Quantity per"
  - Incoming path 2: CASE  -> IF (Quantity <> OldProdOrderComp.Quantity) = True -> CASE 
    - Unresolved incoming values: OldProdOrderComp."Quantity per"
  - Incoming path 3: CASE  -> IF (Quantity <> OldProdOrderComp.Quantity) = True -> CASE 
    - Unresolved incoming values: OldProdOrderComp."Quantity per"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Expected Quantity" <> OldProdOrderComp."Expected Quantity"
- Source: AllObjects.txt:2891206
- Table field references:
  - OldProdOrderComp -> Table 5407 (Prod. Order Component).Expected Quantity [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Quantity <> OldProdOrderComp.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldProdOrderComp."Quantity per") = True -> CASE 
    - Unresolved incoming values: OldProdOrderComp."Expected Quantity"
  - Incoming path 2: CASE  -> IF (Quantity <> OldProdOrderComp.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldProdOrderComp."Quantity per") = True -> CASE 
    - Unresolved incoming values: OldProdOrderComp."Expected Quantity"
  - Incoming path 3: CASE  -> IF (Quantity <> OldProdOrderComp.Quantity) = True -> CASE  -> IF ("Quantity per" <> OldProdOrderComp."Quantity per") = True -> CASE 
    - Unresolved incoming values: OldProdOrderComp."Expected Quantity"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.ProdOrderLineVerifyChange

IF condition: "Prod. Order No." <> OldProdOrderLine."Prod. Order No."
- Source: AllObjects.txt:2891366
- Table field references:
  - OldProdOrderLine -> Table 5406 (Prod. Order Line).Prod. Order No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." <> OldProdOrderLine."Line No."
- Source: AllObjects.txt:2891371
- Table field references:
  - OldProdOrderLine -> Table 5406 (Prod. Order Line).Line No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Item No." <> OldProdOrderLine."Item No."
- Source: AllObjects.txt:2891376
- Table field references:
  - OldProdOrderLine -> Table 5406 (Prod. Order Line).Item No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = True
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = False -> IF ("Line No." <> OldProdOrderLine."Line No.") = True
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Variant Code" <> OldProdOrderLine."Variant Code"
- Source: AllObjects.txt:2891381
- Table field references:
  - OldProdOrderLine -> Table 5406 (Prod. Order Line).Variant Code [Field 12, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True
    - Unresolved incoming values: OldProdOrderLine."Variant Code"
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = False -> IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True
    - Unresolved incoming values: OldProdOrderLine."Variant Code"
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = False -> IF ("Item No." <> OldProdOrderLine."Item No.") = True
    - Unresolved incoming values: OldProdOrderLine."Variant Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> OldProdOrderLine."Location Code"
- Source: AllObjects.txt:2891386
- Table field references:
  - OldProdOrderLine -> Table 5406 (Prod. Order Line).Location Code [Field 20, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True
    - Unresolved incoming values: OldProdOrderLine."Location Code"
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = False -> IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True
    - Unresolved incoming values: OldProdOrderLine."Location Code"
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = False -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True
    - Unresolved incoming values: OldProdOrderLine."Location Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit of Measure Code" <> OldProdOrderLine."Unit of Measure Code"
- Source: AllObjects.txt:2891391
- Table field references:
  - OldProdOrderLine -> Table 5406 (Prod. Order Line).Unit of Measure Code [Field 80, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True
    - Unresolved incoming values: OldProdOrderLine."Unit of Measure Code"
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = False -> IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True
    - Unresolved incoming values: OldProdOrderLine."Unit of Measure Code"
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = False -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True
    - Unresolved incoming values: OldProdOrderLine."Unit of Measure Code"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" <> OldProdOrderLine."Due Date"
- Source: AllObjects.txt:2891396
- Table field references:
  - OldProdOrderLine -> Table 5406 (Prod. Order Line).Due Date [Field 47, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldProdOrderLine."Due Date"
  - Incoming path 2: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = False -> IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldProdOrderLine."Due Date"
  - Incoming path 3: IF ("Prod. Order No." <> OldProdOrderLine."Prod. Order No.") = True -> IF ("Line No." <> OldProdOrderLine."Line No.") = False -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldProdOrderLine."Due Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> OldProdOrderLine.Quantity
- Source: AllObjects.txt:2891401
- Table field references:
  - OldProdOrderLine -> Table 5406 (Prod. Order Line).Quantity [Field 40, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderLine."Unit of Measure Code") = True -> IF ("Due Date" <> OldProdOrderLine."Due Date") = True
    - Unresolved incoming values: Quantity, OldProdOrderLine.Quantity
  - Incoming path 2: IF ("Line No." <> OldProdOrderLine."Line No.") = True -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderLine."Unit of Measure Code") = True -> IF ("Due Date" <> OldProdOrderLine."Due Date") = True
    - Unresolved incoming values: Quantity, OldProdOrderLine.Quantity
  - Incoming path 3: IF ("Line No." <> OldProdOrderLine."Line No.") = False -> IF ("Item No." <> OldProdOrderLine."Item No.") = True -> IF ("Variant Code" <> OldProdOrderLine."Variant Code") = True -> IF ("Location Code" <> OldProdOrderLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldProdOrderLine."Unit of Measure Code") = True -> IF ("Due Date" <> OldProdOrderLine."Due Date") = True
    - Unresolved incoming values: Quantity, OldProdOrderLine.Quantity
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.PurchaseLineDelete

IF condition: WhseLinesExist(            DATABASE::"Purchase Line",            PurchLine."Document Type",            PurchLine."Document No.",            PurchLine."Line No.",            0,            PurchLine.Quantity)
- Source: AllObjects.txt:2890976
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - PurchLine -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE, PurchLine."Document Type", PurchLine."Document No.", PurchLine."Line No.", PurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.PurchaseLineVerifyChange

IF condition: "No." <> OldPurchLine."No."
- Source: AllObjects.txt:2890881
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Variant Code" <> OldPurchLine."Variant Code"
- Source: AllObjects.txt:2890888
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Variant Code [Field 5402, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldPurchLine."No.") = True
    - Unresolved incoming values: OldPurchLine."Variant Code"
  - Incoming path 2: IF ("No." <> OldPurchLine."No.") = False
    - Unresolved incoming values: OldPurchLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> OldPurchLine."Location Code"
- Source: AllObjects.txt:2890895
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Location Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True
    - Unresolved incoming values: OldPurchLine."Location Code"
  - Incoming path 2: IF ("No." <> OldPurchLine."No.") = False -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True
    - Unresolved incoming values: OldPurchLine."Location Code"
  - Incoming path 3: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = False
    - Unresolved incoming values: OldPurchLine."Location Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit of Measure Code" <> OldPurchLine."Unit of Measure Code"
- Source: AllObjects.txt:2890902
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Unit of Measure Code [Field 5407, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True
    - Unresolved incoming values: OldPurchLine."Unit of Measure Code"
  - Incoming path 2: IF ("No." <> OldPurchLine."No.") = False -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True
    - Unresolved incoming values: OldPurchLine."Unit of Measure Code"
  - Incoming path 3: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = False -> IF ("Location Code" <> OldPurchLine."Location Code") = True
    - Unresolved incoming values: OldPurchLine."Unit of Measure Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Drop Shipment" <> OldPurchLine."Drop Shipment"
- Source: AllObjects.txt:2890909
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Drop Shipment [Field 73, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldPurchLine."Drop Shipment"
  - Incoming path 2: IF ("No." <> OldPurchLine."No.") = False -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldPurchLine."Drop Shipment"
  - Incoming path 3: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = False -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldPurchLine."Drop Shipment"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sales Order No." <> OldPurchLine."Sales Order No."
- Source: AllObjects.txt:2890916
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Sales Order No. [Field 71, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True
  - Incoming path 2: IF ("No." <> OldPurchLine."No.") = False -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True
  - Incoming path 3: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = False -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sales Order Line No." <> OldPurchLine."Sales Order Line No."
- Source: AllObjects.txt:2890923
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Sales Order Line No. [Field 72, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True -> IF ("Sales Order No." <> OldPurchLine."Sales Order No.") = True
  - Incoming path 2: IF ("No." <> OldPurchLine."No.") = False -> IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True -> IF ("Sales Order No." <> OldPurchLine."Sales Order No.") = True
  - Incoming path 3: IF ("No." <> OldPurchLine."No.") = True -> IF ("Variant Code" <> OldPurchLine."Variant Code") = False -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True -> IF ("Sales Order No." <> OldPurchLine."Sales Order No.") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Special Order" <> OldPurchLine."Special Order"
- Source: AllObjects.txt:2890930
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Special Order [Field 5713, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True -> IF ("Sales Order No." <> OldPurchLine."Sales Order No.") = True -> IF ("Sales Order Line No." <> OldPurchLine."Sales Order Line No.") = True
    - Unresolved incoming values: OldPurchLine."Special Order"
  - Incoming path 2: IF ("Variant Code" <> OldPurchLine."Variant Code") = True -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True -> IF ("Sales Order No." <> OldPurchLine."Sales Order No.") = True -> IF ("Sales Order Line No." <> OldPurchLine."Sales Order Line No.") = True
    - Unresolved incoming values: OldPurchLine."Special Order"
  - Incoming path 3: IF ("Variant Code" <> OldPurchLine."Variant Code") = False -> IF ("Location Code" <> OldPurchLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldPurchLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldPurchLine."Drop Shipment") = True -> IF ("Sales Order No." <> OldPurchLine."Sales Order No.") = True -> IF ("Sales Order Line No." <> OldPurchLine."Sales Order Line No.") = True
    - Unresolved incoming values: OldPurchLine."Special Order"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Special Order Sales No." <> OldPurchLine."Special Order Sales No."
- Source: AllObjects.txt:2890937
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Special Order Sales No. [Field 5714, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No."
- Source: AllObjects.txt:2890944
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Special Order Sales Line No. [Field 5715, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE 
  - Incoming path 2: CASE  -> IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE 
  - Incoming path 3: CASE  -> IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> OldPurchLine."Job No."
- Source: AllObjects.txt:2890951
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Job No. [Field 45, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE  -> IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE 
  - Incoming path 2: CASE  -> IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE  -> IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE 
  - Incoming path 3: CASE  -> IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE  -> IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> OldPurchLine.Quantity
- Source: AllObjects.txt:2890958
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE  -> IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE  -> IF ("Job No." <> OldPurchLine."Job No.") = True -> CASE 
    - Unresolved incoming values: Quantity, OldPurchLine.Quantity
  - Incoming path 2: IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE  -> IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE  -> IF ("Job No." <> OldPurchLine."Job No.") = True -> CASE 
    - Unresolved incoming values: Quantity, OldPurchLine.Quantity
  - Incoming path 3: IF ("Special Order Sales No." <> OldPurchLine."Special Order Sales No.") = True -> CASE  -> IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE  -> IF ("Job No." <> OldPurchLine."Job No.") = True -> CASE 
    - Unresolved incoming values: Quantity, OldPurchLine.Quantity
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Receive" <> OldPurchLine."Qty. to Receive"
- Source: AllObjects.txt:2890965
- Table field references:
  - OldPurchLine -> Table 39 (Purchase Line).Qty. to Receive [Field 18, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE  -> IF ("Job No." <> OldPurchLine."Job No.") = True -> CASE  -> IF (Quantity <> OldPurchLine.Quantity) = True -> CASE 
    - Unresolved incoming values: OldPurchLine."Qty. to Receive"
  - Incoming path 2: IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE  -> IF ("Job No." <> OldPurchLine."Job No.") = True -> CASE  -> IF (Quantity <> OldPurchLine.Quantity) = True -> CASE 
    - Unresolved incoming values: OldPurchLine."Qty. to Receive"
  - Incoming path 3: IF ("Special Order Sales Line No." <> OldPurchLine."Special Order Sales Line No.") = True -> CASE  -> IF ("Job No." <> OldPurchLine."Job No.") = True -> CASE  -> IF (Quantity <> OldPurchLine.Quantity) = True -> CASE 
    - Unresolved incoming values: OldPurchLine."Qty. to Receive"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.SalesLineDelete

IF condition: WhseLinesExist(            DATABASE::"Sales Line",            SalesLine."Document Type",            SalesLine."Document No.",            SalesLine."Line No.",            0,            SalesLine.Quantity)
- Source: AllObjects.txt:2890800
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE, SalesLine."Document Type", SalesLine."Document No.", SalesLine."Line No.", SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.SalesLineVerifyChange

IF condition: "No." <> OldSalesLine."No."
- Source: AllObjects.txt:2890718
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Variant Code" <> OldSalesLine."Variant Code"
- Source: AllObjects.txt:2890725
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Variant Code [Field 5402, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldSalesLine."No.") = True
    - Unresolved incoming values: OldSalesLine."Variant Code"
  - Incoming path 2: IF ("No." <> OldSalesLine."No.") = False
    - Unresolved incoming values: OldSalesLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> OldSalesLine."Location Code"
- Source: AllObjects.txt:2890732
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True
    - Unresolved incoming values: OldSalesLine."Location Code"
  - Incoming path 2: IF ("No." <> OldSalesLine."No.") = False -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True
    - Unresolved incoming values: OldSalesLine."Location Code"
  - Incoming path 3: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = False
    - Unresolved incoming values: OldSalesLine."Location Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit of Measure Code" <> OldSalesLine."Unit of Measure Code"
- Source: AllObjects.txt:2890739
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Unit of Measure Code [Field 5407, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True
    - Unresolved incoming values: OldSalesLine."Unit of Measure Code"
  - Incoming path 2: IF ("No." <> OldSalesLine."No.") = False -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True
    - Unresolved incoming values: OldSalesLine."Unit of Measure Code"
  - Incoming path 3: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = False -> IF ("Location Code" <> OldSalesLine."Location Code") = True
    - Unresolved incoming values: OldSalesLine."Unit of Measure Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Drop Shipment" <> OldSalesLine."Drop Shipment"
- Source: AllObjects.txt:2890746
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldSalesLine."Drop Shipment"
  - Incoming path 2: IF ("No." <> OldSalesLine."No.") = False -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldSalesLine."Drop Shipment"
  - Incoming path 3: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = False -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True
    - Unresolved incoming values: OldSalesLine."Drop Shipment"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Purchase Order No." <> OldSalesLine."Purchase Order No."
- Source: AllObjects.txt:2890753
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Purchase Order No. [Field 71, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True
  - Incoming path 2: IF ("No." <> OldSalesLine."No.") = False -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True
  - Incoming path 3: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = False -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Purch. Order Line No." <> OldSalesLine."Purch. Order Line No."
- Source: AllObjects.txt:2890760
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Purch. Order Line No. [Field 72, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True -> IF ("Purchase Order No." <> OldSalesLine."Purchase Order No.") = True
  - Incoming path 2: IF ("No." <> OldSalesLine."No.") = False -> IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True -> IF ("Purchase Order No." <> OldSalesLine."Purchase Order No.") = True
  - Incoming path 3: IF ("No." <> OldSalesLine."No.") = True -> IF ("Variant Code" <> OldSalesLine."Variant Code") = False -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True -> IF ("Purchase Order No." <> OldSalesLine."Purchase Order No.") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> OldSalesLine."Job No."
- Source: AllObjects.txt:2890767
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Job No. [Field 45, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True -> IF ("Purchase Order No." <> OldSalesLine."Purchase Order No.") = True -> IF ("Purch. Order Line No." <> OldSalesLine."Purch. Order Line No.") = True
  - Incoming path 2: IF ("Variant Code" <> OldSalesLine."Variant Code") = True -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True -> IF ("Purchase Order No." <> OldSalesLine."Purchase Order No.") = True -> IF ("Purch. Order Line No." <> OldSalesLine."Purch. Order Line No.") = True
  - Incoming path 3: IF ("Variant Code" <> OldSalesLine."Variant Code") = False -> IF ("Location Code" <> OldSalesLine."Location Code") = True -> IF ("Unit of Measure Code" <> OldSalesLine."Unit of Measure Code") = True -> IF ("Drop Shipment" <> OldSalesLine."Drop Shipment") = True -> IF ("Purchase Order No." <> OldSalesLine."Purchase Order No.") = True -> IF ("Purch. Order Line No." <> OldSalesLine."Purch. Order Line No.") = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < "Quantity Shipped" + "Qty. On Whse. Shipment"
- Source: AllObjects.txt:2890775
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 2: CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 3: CASE 
    - Unresolved incoming values: Quantity
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Ship" <> OldSalesLine."Qty. to Ship"
- Source: AllObjects.txt:2890782
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Qty. to Ship [Field 18, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Quantity < "Quantity Shipped" + "Qty. On Whse. Shipment") = True -> CASE 
    - Unresolved incoming values: OldSalesLine."Qty. to Ship"
  - Incoming path 2: CASE  -> IF (Quantity < "Quantity Shipped" + "Qty. On Whse. Shipment") = True -> CASE 
    - Unresolved incoming values: OldSalesLine."Qty. to Ship"
  - Incoming path 3: CASE  -> IF (Quantity < "Quantity Shipped" + "Qty. On Whse. Shipment") = True -> CASE 
    - Unresolved incoming values: OldSalesLine."Qty. to Ship"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Assemble to Order" <> OldSalesLine."Qty. to Assemble to Order"
- Source: AllObjects.txt:2890789
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Quantity < "Quantity Shipped" + "Qty. On Whse. Shipment") = True -> CASE  -> IF ("Qty. to Ship" <> OldSalesLine."Qty. to Ship") = True -> CASE 
    - Unresolved incoming values: OldSalesLine."Qty. to Assemble to Order"
  - Incoming path 2: CASE  -> IF (Quantity < "Quantity Shipped" + "Qty. On Whse. Shipment") = True -> CASE  -> IF ("Qty. to Ship" <> OldSalesLine."Qty. to Ship") = True -> CASE 
    - Unresolved incoming values: OldSalesLine."Qty. to Assemble to Order"
  - Incoming path 3: CASE  -> IF (Quantity < "Quantity Shipped" + "Qty. On Whse. Shipment") = True -> CASE  -> IF ("Qty. to Ship" <> OldSalesLine."Qty. to Ship") = True -> CASE 
    - Unresolved incoming values: OldSalesLine."Qty. to Assemble to Order"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.ServiceLineDelete

IF condition: WhseLinesExist(            DATABASE::"Service Line",            ServiceLine."Document Type",            ServiceLine."Document No.",            ServiceLine."Line No.",            0,            ServiceLine.Quantity)
- Source: AllObjects.txt:2890838
- Table field references:
  - ServiceLine -> Table 5902 (Service Line).Document Type [Field 1, Option]
  - ServiceLine -> Table 5902 (Service Line).Document No. [Field 3, Code20]
  - ServiceLine -> Table 5902 (Service Line).Line No. [Field 4, Integer]
  - ServiceLine -> Table 5902 (Service Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE, ServiceLine."Document Type", ServiceLine."Document No.", ServiceLine."Line No.", ServiceLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.ServiceLineVerifyChange

IF condition: NOT WhseLinesExist(            DATABASE::"Service Line",NewServiceLine."Document Type",NewServiceLine."Document No.",NewServiceLine."Line No.",0,            NewServiceLine.Quantity)
- Source: AllObjects.txt:2890819
- Table field references:
  - NewServiceLine -> Table 5902 (Service Line).Document Type [Field 1, Option]
  - NewServiceLine -> Table 5902 (Service Line).Document No. [Field 3, Code20]
  - NewServiceLine -> Table 5902 (Service Line).Line No. [Field 4, Integer]
  - NewServiceLine -> Table 5902 (Service Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE, NewServiceLine."Document Type", NewServiceLine."Document No.", NewServiceLine."Line No.", NewServiceLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.TransLineDelete

IF condition: WhseLinesExist(DATABASE::"Transfer Line",1,"Document No.","Line No.",0,Quantity)
- Source: AllObjects.txt:2891052
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.TransLineVerifyChange

IF condition: NOT WhseLineFound
- Source: AllObjects.txt:2890996
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseLineFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLineFound
- Source: AllObjects.txt:2890998
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseLineFound) = True
    - WhseLineFound := WhseLinesExist(DATABASE::"Transfer Line",1,"Document No.","Line No.",0,Quantity) (source line 2890997)
      - Upstream DATABASE has no tracked assignment on this path
      - Upstream Quantity has no tracked assignment on this path
  - Incoming path 2: IF (NOT WhseLineFound) = False
    - Unresolved incoming values: WhseLineFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Item No." <> OldTransLine."Item No."
- Source: AllObjects.txt:2890999
- Table field references:
  - OldTransLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True
  - Incoming path 2: IF (NOT WhseLineFound) = False -> IF (WhseLineFound) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Variant Code" <> OldTransLine."Variant Code"
- Source: AllObjects.txt:2891006
- Table field references:
  - OldTransLine -> Table 5741 (Transfer Line).Variant Code [Field 30, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True
    - Unresolved incoming values: OldTransLine."Variant Code"
  - Incoming path 2: IF (NOT WhseLineFound) = False -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True
    - Unresolved incoming values: OldTransLine."Variant Code"
  - Incoming path 3: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = False
    - Unresolved incoming values: OldTransLine."Variant Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit of Measure Code" <> OldTransLine."Unit of Measure Code"
- Source: AllObjects.txt:2891013
- Table field references:
  - OldTransLine -> Table 5741 (Transfer Line).Unit of Measure Code [Field 23, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True -> IF ("Variant Code" <> OldTransLine."Variant Code") = True
    - Unresolved incoming values: OldTransLine."Unit of Measure Code"
  - Incoming path 2: IF (NOT WhseLineFound) = False -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True -> IF ("Variant Code" <> OldTransLine."Variant Code") = True
    - Unresolved incoming values: OldTransLine."Unit of Measure Code"
  - Incoming path 3: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = False -> IF ("Variant Code" <> OldTransLine."Variant Code") = True
    - Unresolved incoming values: OldTransLine."Unit of Measure Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> OldTransLine.Quantity
- Source: AllObjects.txt:2891020
- Table field references:
  - OldTransLine -> Table 5741 (Transfer Line).Quantity [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True
    - Unresolved incoming values: Quantity, OldTransLine.Quantity
  - Incoming path 2: IF (NOT WhseLineFound) = False -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True
    - Unresolved incoming values: Quantity, OldTransLine.Quantity
  - Incoming path 3: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = False -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True
    - Unresolved incoming values: Quantity, OldTransLine.Quantity
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Ship" <> OldTransLine."Qty. to Ship"
- Source: AllObjects.txt:2891027
- Table field references:
  - OldTransLine -> Table 5741 (Transfer Line).Qty. to Ship [Field 6, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True -> IF (Quantity <> OldTransLine.Quantity) = True
    - Unresolved incoming values: OldTransLine."Qty. to Ship"
  - Incoming path 2: IF (NOT WhseLineFound) = False -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True -> IF (Quantity <> OldTransLine.Quantity) = True
    - Unresolved incoming values: OldTransLine."Qty. to Ship"
  - Incoming path 3: IF (NOT WhseLineFound) = True -> IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = False -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True -> IF (Quantity <> OldTransLine.Quantity) = True
    - Unresolved incoming values: OldTransLine."Qty. to Ship"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Receive" <> OldTransLine."Qty. to Receive"
- Source: AllObjects.txt:2891034
- Table field references:
  - OldTransLine -> Table 5741 (Transfer Line).Qty. to Receive [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True -> IF (Quantity <> OldTransLine.Quantity) = True -> IF ("Qty. to Ship" <> OldTransLine."Qty. to Ship") = True
    - Unresolved incoming values: OldTransLine."Qty. to Receive"
  - Incoming path 2: IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = True -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True -> IF (Quantity <> OldTransLine.Quantity) = True -> IF ("Qty. to Ship" <> OldTransLine."Qty. to Ship") = True
    - Unresolved incoming values: OldTransLine."Qty. to Receive"
  - Incoming path 3: IF (WhseLineFound) = True -> IF ("Item No." <> OldTransLine."Item No.") = False -> IF ("Variant Code" <> OldTransLine."Variant Code") = True -> IF ("Unit of Measure Code" <> OldTransLine."Unit of Measure Code") = True -> IF (Quantity <> OldTransLine.Quantity) = True -> IF ("Qty. to Ship" <> OldTransLine."Qty. to Ship") = True
    - Unresolved incoming values: OldTransLine."Qty. to Receive"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.VerifyFieldNotChanged

IF condition: FORMAT(OldFieldRef.VALUE) <> FORMAT(NewFieldRef.VALUE)
- Source: AllObjects.txt:2890859
- Table field references:
  - OldFieldRef.VALUE: unresolved (record_variable_not_found)
  - NewFieldRef.VALUE: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldFieldRef.VALUE, NewFieldRef.VALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.WhseLinesExist

IF condition: ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR          ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR          ((SourceType = DATABASE::"Sales Line") A…
- Source: AllObjects.txt:2891065
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseRcptLine.ISEMPTY
- Source: AllObjects.txt:2891077
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True
    - Unresolved incoming values: WhseRcptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR          ((SourceType = DATABASE::"Sales Line") A…
- Source: AllObjects.txt:2891083
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.ISEMPTY
- Source: AllObjects.txt:2891096
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseActivLine.ISEMPTY
- Source: AllObjects.txt:2891109
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 14 — Location | READ | 4 | 0 |
| Table 156 — Resource | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 7 | 0 |
| Table 32 — Item Ledger Entry | READ | 10 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5406 — Prod. Order Line | READ | 5 | 0 |
| Table 5407 — Prod. Order Component | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 7 | 0 |
| Table 7302 — Bin Content | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 9 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 6 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 6 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 901 — Assembly Line | READ | 2 | 0 |
| Table 905 — Assembly Setup | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 156 — Resource | REF | 2 | 0 |
| Table 27 — Item | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 6 | 0 |
| Table 39 — Purchase Line | REF | 6 | 0 |
| Table 5406 — Prod. Order Line | REF | 3 | 0 |
| Table 5407 — Prod. Order Component | REF | 3 | 0 |
| Table 5741 — Transfer Line | REF | 6 | 0 |
| Table 5902 — Service Line | REF | 3 | 0 |
| Table 83 — Item Journal Line | REF | 1 | 0 |
| Table 901 — Assembly Line | REF | 4 | 0 |
| Table 14 — Location | RELATION | 3 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 6 | 0 |
| Table 348 — Dimension | RELATION | 2 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 14 — Location | VAR | 6 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 9 | 0 |
| Table 32 — Item Ledger Entry | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 3 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 4 | 0 |
| Table 5407 — Prod. Order Component | VAR | 5 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 3 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 7302 — Bin Content | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 90 — BOM Component | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 4 | 0 |
| Table 901 — Assembly Line | VAR | 12 | 0 |
| Table 905 — Assembly Setup | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5777.ItemLineVerifyChange | MODIFIED_STANDARD | Table 901.CalcQtyPickedNotConsumed | STANDARD_UNCHANGED |
| Codeunit 5777.SalesLineVerifyChange | CHANGED | Codeunit 5777.WhseLinesExist | MODIFIED_STANDARD |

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
