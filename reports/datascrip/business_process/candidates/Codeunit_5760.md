# NAV Business Process: Codeunit 5760

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5760`
- Maximum call depth: `2`
- Procedures discovered: `67`
- CALL edges: `80`
- Procedures with condition analysis: `67`
- Table metadata loaded: `176`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 67 |
| Call edges | 80 |
| Tables referenced | 209 |
| Unresolved call targets | 7 |
| Table usage READ | 3199 |
| Table usage REF | 353 |
| Table usage RELATION | 350 |
| Table usage SOURCE | 15 |
| Table usage VAR | 1554 |
| Table usage WRITE | 337 |
| Source effect commit | 2 |
| Source effect confirmation | 1 |
| Source effect error | 14 |
| Source effect exit | 41 |
| Source effect message | 2 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 109 |
| Source effect record_lookup | 32 |
| Source effect record_validation | 26 |
| Source effect record_write | 46 |

## 3. Procedure call paths

### Codeunit 5760.Code

- Depth: 0
- Call path: Codeunit 5760.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5765 | READ | 1 |
| Table 7316 | READ | 1 |
| Table 7316 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887141-2887142` — `WhseRqst.GET(
              WhseRqst.Type::Inbound,"Location Code","Source Type","Source Subtype","Source No.");`
- **error** — IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887144` — `ERROR(Text000,"Source Document","Source No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887146` — `Rec_Loc.GET("Location Code");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887152` — `ERROR(Text001);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887159` — `WhseRcptHeader.GET("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887160` — `WhseRcptHeader.TESTFIELD("Posting Date");`
- **record_validation** — IF (WhseRcptHeader."Receiving No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887163` — `WhseRcptHeader.TESTFIELD("Receiving No. Series");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887169` — `WhseRcptHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887170` — `COMMIT;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887182` — `COMMIT;`

---

### Codeunit 5760.CreatePostedRcptHeader

- Depth: 0
- Call path: Codeunit 5760.CreatePostedRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | READ | 5 |
| Table 7318 | READ | 1 |
| Table 5770 | WRITE | 1 |
| Table 7318 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT WhseRcptHeader."Create Posted Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887560` — `PostedWhseRcptHeader.GET(WhseRcptHeader."Last Receiving No.");`
- **exit** — IF (NOT WhseRcptHeader."Create Posted Header") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887561` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887574` — `PostedWhseRcptHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887576` — `WhseComment.SETRANGE("Table Name",WhseComment."Table Name"::"Whse. Receipt");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887577` — `WhseComment.SETRANGE(Type,WhseComment.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887578` — `WhseComment.SETRANGE("No.",WhseRcptHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887585` — `WhseComment2.INSERT;`

---

### Codeunit 5760.CreatePostedRcptLine

- Depth: 0
- Call path: Codeunit 5760.CreatePostedRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5760.CreatePutAwayDoc

- Depth: 0
- Call path: Codeunit 5760.CreatePutAwayDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7319 | READ | 4 |
| Table 7319 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887811` — `PostedWhseRcptLine.SETRANGE("No.",WhseRcptHeader."Receiving No.");`
- **exit** — IF (NOT PostedWhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887813` — `EXIT;`

---

### Codeunit 5760.GetFirstPutAwayDocument

- Depth: 0
- Call path: Codeunit 5760.GetFirstPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887702` — `EXIT(CreatePutAway.GetFirstPutAwayDocument(WhseActivHeader));`

---

### Codeunit 5760.GetItemUnitOfMeasure2

- Depth: 0
- Call path: Codeunit 5760.GetItemUnitOfMeasure2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 5760.GetLocation

- Depth: 0
- Call path: Codeunit 5760.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 5760.GetNextPutAwayDocument

- Depth: 0
- Call path: Codeunit 5760.GetNextPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887707` — `EXIT(CreatePutAway.GetNextPutAwayDocument(WhseActivHeader));`

---

### Codeunit 5760.GetResultMessage

- Depth: 0
- Call path: Codeunit 5760.GetResultMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887496` — `MESSAGE(MessageText,CounterSourceDocOK,CounterSourceDocTotal,CounterPutAways);`

---

### Codeunit 5760.GetSourceDocument

- Depth: 0
- Call path: Codeunit 5760.GetSourceDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 38 | READ | 1 |
| Table 5740 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887205-2887208` — `WITH WhseRcptLine DO
        CASE "Source Type" OF
          DATABASE::"Purchase Line":
            PurchHeader.GET("Source Subtype","Source No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887209-2887210` — `DATABASE::"Sales Line": // Return Order
            SalesHeader.GET("Source Subtype","Source No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887211-2887212` — `DATABASE::"Transfer Line":
            TransHeader.GET("Source No.");`

---

### Codeunit 5760.InitSourceDocumentHeader

- Depth: 0
- Call path: Codeunit 5760.InitSourceDocumentHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 36 | WRITE | 1 |
| Table 38 | WRITE | 1 |
| Table 5740 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887241` — `PurchHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- **record_write** — IF (ModifyHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887251` — `PurchHeader.MODIFY;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887260` — `SalesHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- **record_write** — IF (ModifyHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887269` — `SalesHeader.MODIFY;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887277` — `TransHeader.VALIDATE("Posting Date",WhseRcptHeader."Posting Date");`
- **record_write** — IF (ModifyHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887285` — `TransHeader.MODIFY;`

---

### Codeunit 5760.InitSourceDocumentLines

- Depth: 0
- Call path: Codeunit 5760.InitSourceDocumentLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |
| Table 39 | READ | 4 |
| Table 5741 | READ | 4 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 37 | WRITE | 1 |
| Table 39 | WRITE | 1 |
| Table 5741 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887299-2887303` — `WITH WhseRcptLine2 DO BEGIN
        CASE "Source Type" OF
          DATABASE::"Purchase Line":
            BEGIN
              PurchLine.SETRANGE("Document Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887304` — `PurchLine.SETRANGE("Document No.","Source No.");`
- **record_validation** — IF (FINDFIRST) THEN → IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887312` — `PurchLine.VALIDATE("Qty. to Receive","Qty. to Receive")`
- **record_validation** — IF (FINDFIRST) THEN → IF ("Source Document" = "Source Document"::"Purchase Order") ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887316` — `PurchLine.VALIDATE("Return Qty. to Ship",-"Qty. to Receive");`
- **record_validation** — IF (FINDFIRST) ELSE → IF ("Source Document" = "Source Document"::"Purchase Order") THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887326` — `PurchLine.VALIDATE("Qty. to Receive",0);`
- **record_validation** — IF (FINDFIRST) ELSE → IF ("Source Document" = "Source Document"::"Purchase Order") ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887330` — `PurchLine.VALIDATE("Return Qty. to Ship",0);`
- **record_write** — IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887333` — `PurchLine.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887336-2887338` — `DATABASE::"Sales Line": // Return Order
            BEGIN
              SalesLine.SETRANGE("Document Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887339` — `SalesLine.SETRANGE("Document No.","Source No.");`
- **record_validation** — IF (FINDFIRST) THEN → IF ("Source Document" = "Source Document"::"Sales Order") THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887347` — `SalesLine.VALIDATE("Qty. to Ship",-"Qty. to Receive");`
- **record_validation** — IF (FINDFIRST) THEN → IF ("Source Document" = "Source Document"::"Sales Order") ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887351` — `SalesLine.VALIDATE("Return Qty. to Receive","Qty. to Receive");`
- **record_validation** — IF (FINDFIRST) ELSE → IF ("Source Document" = "Source Document"::"Sales Order") THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887361` — `SalesLine.VALIDATE("Qty. to Ship",0);`
- **record_validation** — IF (FINDFIRST) ELSE → IF ("Source Document" = "Source Document"::"Sales Order") ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887365` — `SalesLine.VALIDATE("Return Qty. to Receive",0);`
- **record_write** — IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887368` — `SalesLine.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887371-2887373` — `DATABASE::"Transfer Line":
            BEGIN
              TransLine.SETRANGE("Document No.","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887374` — `TransLine.SETRANGE("Derived From Line No.",0);`
- **record_validation** — IF (FINDFIRST) THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887381` — `TransLine.VALIDATE("Qty. to Receive","Qty. to Receive");`
- **record_validation** — IF (FINDFIRST) ELSE → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887389` — `TransLine.VALIDATE("Qty. to Receive",0);`
- **record_write** — IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887392` — `TransLine.MODIFY;`

---

### Codeunit 5760.InsertTempWhseJnlLine

- Depth: 0
- Call path: Codeunit 5760.InsertTempWhseJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 7317 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887749` — `WhseRcptLineRec.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887750` — `WhseRcptLineRec.SETFILTER(WhseRcptLineRec."No.",PostedWhseRcptLine."Whse. Receipt No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887751` — `WhseRcptLineRec.SETRANGE(WhseRcptLineRec."Line No.",PostedWhseRcptLine."Whse Receipt Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887755` — `SourceCodeSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887794` — `TempWhseJnlLine.INSERT;`

---

### Codeunit 5760.InsertWhseItemEntryRelation

- Depth: 0
- Call path: Codeunit 5760.InsertWhseItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7319 | REF | 2 |
| Table 6509 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (ItemEntryRelationCreated) THEN → IF (TempWhseItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887680` — `WhseItemEntryRelation.INSERT;`
- **exit** — IF (ItemEntryRelationCreated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887684` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887686` — `TempWhseSplitSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887696` — `WhseItemEntryRelation.INSERT;`

---

### Codeunit 5760.MakePreliminaryChecks

- Depth: 0
- Call path: Codeunit 5760.MakePreliminaryChecks
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5760.PostSourceDocument

- Depth: 0
- Call path: Codeunit 5760.PostSourceDocument
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5769 | READ | 1 |
| Table 7316 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887408` — `WhseSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887409-2887410` — `WITH WhseRcptLine DO BEGIN
        WhseRcptHeader.GET("No.");`

---

### Codeunit 5760.PostUpdatePenerimaan

- Depth: 0
- Call path: Codeunit 5760.PostUpdatePenerimaan
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50032 | READ | 3 |
| Table 50033 | READ | 4 |
| Table 50032 | WRITE | 1 |
| Table 50033 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887890` — `PenerimaanBrgApply.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887891` — `PenerimaanBrgApply.SETFILTER(PenerimaanBrgApply."Whse. Receipt No.", DocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887892` — `PenerimaanBrgApply.SETRANGE(PenerimaanBrgApply."Whse. Receipt Line No.", LineNo);`
- **record_filter** — IF (PenerimaanBrgApply.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887894-2887895` — `REPEAT
        PenerimaanBrgLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887896` — `PenerimaanBrgLine.SETFILTER(PenerimaanBrgLine."No.", PenerimaanBrgApply."Penerimaan No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887897` — `PenerimaanBrgLine.SETRANGE(PenerimaanBrgLine."Line No.", PenerimaanBrgApply."Penerimaan Line No.");`
- **record_validation** — IF (PenerimaanBrgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887900` — `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. Applied", PenerimaanBrgLine."Qty. Applied" + PenerimaanBrgApply."Qty. to Apply");`
- **record_validation** — IF (PenerimaanBrgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887901` — `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. On Apply", PenerimaanBrgLine."Qty. On Apply" - PenerimaanBrgApply."Qty. to Apply");`
- **record_write** — IF (PenerimaanBrgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887902` — `PenerimaanBrgLine.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887908` — `PenerimaanBrgApply.MODIFY;`

---

### Codeunit 5760.PostUpdateWhseDocuments

- Depth: 0
- Call path: Codeunit 5760.PostUpdateWhseDocuments
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7317 | READ | 3 |
| Table 7316 | WRITE | 2 |
| Table 7317 | WRITE | 2 |
| Table 7324 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887510` — `WhseRcptLine2.GET("No.","Line No.");`
- **record_write** — IF ("Qty. Outstanding" = "Qty. to Receive") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887512` — `WhseRcptLine2.DELETE`
- **record_validation** — IF ("Qty. Outstanding" = "Qty. to Receive") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887514` — `WhseRcptLine2.VALIDATE("Qty. Received","Qty. Received" + "Qty. to Receive");`
- **record_validation** — IF ("Qty. Outstanding" = "Qty. to Receive") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887515` — `WhseRcptLine2.VALIDATE("Qty. Outstanding","Qty. Outstanding" - "Qty. to Receive");`
- **record_write** — IF ("Qty. Outstanding" = "Qty. to Receive") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887519` — `WhseRcptLine2.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887531` — `WhseRcptLine2.SETRANGE("No.",WhseRcptHeader."No.");`
- **record_write** — IF (WhseRcptLine2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887534` — `WhseRcptHeader.MODIFY;`
- **record_write** — IF (WhseRcptLine2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887537` — `WhseRcptHeader.DELETE;`

---

### Codeunit 5760.PostWhseJnlLine

- Depth: 0
- Call path: Codeunit 5760.PostWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887651` — `TempWhseJnlLine.GET('','',"Location Code","Line No.");`

---

### Codeunit 5760.SetHideValidationDialog

- Depth: 0
- Call path: Codeunit 5760.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5760.SetItemEntryRelation

- Depth: 0
- Call path: Codeunit 5760.SetItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | READ | 2 |
| Table 7319 | REF | 1 |

**Source-level effects by branch**

- **record_write** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887871` — `TempWhseItemEntryRelation.DELETEALL;`
- **record_write** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887878` — `TempWhseItemEntryRelation.INSERT;`

---

### Codeunit 5760.UpdateWhseRcptLineBuf

- Depth: 0
- Call path: Codeunit 5760.UpdateWhseRcptLineBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (NOT WhseRcptLineBuf.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2887635` — `WhseRcptLineBuf.INSERT;`

---

### Codeunit 11.DateNotAllowed

- Depth: 1
- Call path: Codeunit 5760.MakePreliminaryChecks → Codeunit 11.DateNotAllowed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN → IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747745` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2747752` — `EXIT((PostingDate < AllowPostingFrom) OR (PostingDate > AllowPostingTo));`

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: Codeunit 5760.Code → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797038` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 414.Reopen

- Depth: 1
- Call path: Codeunit 5760.InitSourceDocumentHeader → Codeunit 414.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802361-2802363` — `WITH SalesHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`

---

### Codeunit 415.IsFromWHSReceipt

- Depth: 1
- Call path: Codeunit 5760.InitSourceDocumentHeader → Codeunit 415.IsFromWHSReceipt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 415.Reopen

- Depth: 1
- Call path: Codeunit 5760.InitSourceDocumentHeader → Codeunit 415.Reopen
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802799-2802801` — `WITH PurchHeader DO BEGIN
        IF Status = Status::Open THEN
          EXIT;`
- **error** — IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802805` — `ERROR('Untuk reopen PO ini silakan terlebih dahulu minta reject kepada %1',PurchHeader."Approval Now" );`

---

### Codeunit 5705.SetHideValidationDialog

- Depth: 1
- Call path: Codeunit 5760.PostSourceDocument → Codeunit 5705.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5705.SetWhseRcptHeader

- Depth: 1
- Call path: Codeunit 5760.PostSourceDocument → Codeunit 5705.SetWhseRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2884751` — `TempWhseRcptHeader.INSERT;`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 1
- Call path: Codeunit 5760.CreatePutAwayDoc → Codeunit 6500.CheckWhseItemTrkgSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924848` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924851` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **error** — IF (NOT (SNRequired OR LNRequired) AND ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924856` — `ERROR(Text005,Item.FIELDCAPTION("No."),ItemNo);`

---

### Codeunit 6500.InitItemTrkgForTempWkshLine

- Depth: 1
- Call path: Codeunit 5760.CreatePutAwayDoc → Codeunit 6500.InitItemTrkgForTempWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SplitPostedWhseRcptLine

- Depth: 1
- Call path: Codeunit 5760.CreatePutAwayDoc → Codeunit 6500.SplitPostedWhseRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6509 | READ | 7 |
| Table 7319 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924185` — `TempPostedWhseRcptlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924186` — `TempPostedWhseRcptlLine.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924191` — `TempPostedWhseRcptlLine.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924192` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924195` — `WhseItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924196-2924197` — `WhseItemEntryRelation.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924198` — `WhseItemEntryRelation.SETRANGE("Source ID",PostedWhseRcptLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924199` — `WhseItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Whse. Receipt Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924200` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924201` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.",PostedWhseRcptLine."Line No.");`
- **record_lookup** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924203-2924204` — `REPEAT
          ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924205` — `TempPostedWhseRcptlLine.SETRANGE("Serial No.",ItemLedgEntry."Serial No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924206` — `TempPostedWhseRcptlLine.SETRANGE("Lot No.",ItemLedgEntry."Lot No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924207` — `TempPostedWhseRcptlLine.SETRANGE("Warranty Date",ItemLedgEntry."Warranty Date");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924208` — `TempPostedWhseRcptlLine.SETRANGE("Expiration Date",ItemLedgEntry."Expiration Date");`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924213` — `TempPostedWhseRcptlLine.MODIFY;`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924219` — `TempPostedWhseRcptlLine.RESET;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924229` — `TempPostedWhseRcptlLine.INSERT;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924260` — `TempPostedWhseRcptlLine.MODIFY;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924264` — `TempPostedWhseRcptlLine.INSERT;`

---

### Codeunit 6500.SplitWhseJnlLine

- Depth: 1
- Call path: Codeunit 5760.PostWhseJnlLine → Codeunit 6500.SplitWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 7311 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924082` — `TempWhseJnlLine2.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924087` — `TempWhseJnlLine2.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924088` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924166` — `TempWhseJnlLine2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924170` — `TempWhseJnlLine2.INSERT;`

---

### Codeunit 7302.CheckWhseJnlLine

- Depth: 1
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |
| Table 7302 | READ | 5 |

**Source-level effects by branch**

- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946807-2946811` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("To Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946813-2946817` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("From Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946827-2946831` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("From Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946833-2946837` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::" ",SourceJnl::ItemJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946853-2946855` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::OutputJnl,SourceJnl::ConsumpJnl → IF (("From Bin Code" <> '') AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946887-2946889` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::WhseJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN → IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946916-2946918` — `BinContent.GET(
                    "Location Code","From Bin Code",
                    "Item No.","Variant Code","Unit of Measure Code");`

---

### Codeunit 7302.GetBaseUOM

- Depth: 1
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.GetBaseUOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947471` — `EXIT(Item."Base Unit of Measure");`

---

### Codeunit 7313.GetFirstPutAwayDocument

- Depth: 1
- Call path: Codeunit 5760.GetFirstPutAwayDocument → Codeunit 7313.GetFirstPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955835` — `Found := TempWhseActivHeader.FIND('-');`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955838` — `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955839` — `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_lookup** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955840` — `Found := WhseActivLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955842` — `EXIT(Found);`

---

### Codeunit 7313.GetNextPutAwayDocument

- Depth: 1
- Call path: Codeunit 5760.GetNextPutAwayDocument → Codeunit 7313.GetNextPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955853` — `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955854` — `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_lookup** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955855` — `Found := WhseActivLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955857` — `EXIT(Found);`

---

### Codeunit 7313.SetCrossDockValues

- Depth: 1
- Call path: Codeunit 5760.CreatePutAwayDoc → Codeunit 7313.SetCrossDockValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SetWhseRcptHeader

- Depth: 1
- Call path: Codeunit 5760.PostSourceDocument → Codeunit 80.SetWhseRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770309` — `TempWhseRcptHeader.INSERT;`

---

### Codeunit 90.SetWhseRcptHeader

- Depth: 1
- Call path: Codeunit 5760.PostSourceDocument → Codeunit 90.SetWhseRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779215` — `TempWhseRcptHeader.INSERT;`

---

### Report 7305.SetQuantity

- Depth: 1
- Call path: Codeunit 5760.CreatePutAwayDoc → Report 7305.SetQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 14.RequirePutaway

- Depth: 1
- Call path: Codeunit 5760.Code → Table 14.RequirePutaway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1661` — `EXIT(Location."Require Put-away");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1662` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1663` — `EXIT(WhseSetup."Require Put-away");`

---

### Table 36.SetHideValidationDialog

- Depth: 1
- Call path: Codeunit 5760.InitSourceDocumentHeader → Table 36.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 38.SetHideValidationDialog

- Depth: 1
- Call path: Codeunit 5760.InitSourceDocumentHeader → Table 38.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5740.CalledFromWarehouse

- Depth: 1
- Call path: Codeunit 5760.InitSourceDocumentHeader → Table 5740.CalledFromWarehouse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7316.DeleteRelatedLines

- Depth: 1
- Call path: Codeunit 5760.PostUpdateWhseDocuments → Table 7316.DeleteRelatedLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 31

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |
| Table 50032 | READ | 3 |
| Table 50033 | READ | 5 |
| Table 5768 | READ | 2 |
| Table 5770 | READ | 3 |
| Table 7317 | READ | 3 |
| Table 7318 | READ | 2 |
| Table 337 | WRITE | 1 |
| Table 50032 | WRITE | 1 |
| Table 50033 | WRITE | 1 |
| Table 5768 | WRITE | 1 |
| Table 5770 | WRITE | 1 |
| Table 7317 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193795` — `WhseRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193796` — `WhseRcptLine.SETRANGE("No.","No.");`
- **error** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193799-193804` — `REPEAT
            IF (WhseRcptLine.Quantity <> WhseRcptLine."Qty. Outstanding") AND
               (WhseRcptLine."Qty. Outstanding" <> 0)
            THEN
              IF NOT CONFIRM(Text008,FALSE) THEN
                ERROR(Text009)`
- **confirmation** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193799-193804` — `REPEAT
            IF (WhseRcptLine.Quantity <> WhseRcptLine."Qty. Outstanding") AND
               (WhseRcptLine."Qty. Outstanding" <> 0)
            THEN
              IF NOT CONFIRM(Text008,FALSE) THEN
                ERROR(Text009)`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193811` — `PostedWhseRcptHdr.RESET;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193812` — `PostedWhseRcptHdr.SETFILTER(PostedWhseRcptHdr."Whse. Receipt No.",WhseRcptLine."No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193815` — `PenerimaanBrgApp.RESET;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193816` — `PenerimaanBrgApp.SETFILTER(PenerimaanBrgApp."Whse. Receipt No.", WhseRcptLine."No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193817` — `PenerimaanBrgApp.SETRANGE(PenerimaanBrgApp."Whse. Receipt Line No.", WhseRcptLine."Line No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193818` — `PenerimaanBrgApp.SETFILTER(PenerimaanBrgApp."Penerimaan No.", "No. Penerimaan");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN → IF (PenerimaanBrgApp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193820-193821` — `REPEAT
                    PenerimaanBrgLine.RESET;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193822` — `PenerimaanBrgLine.SETFILTER(PenerimaanBrgLine."No.", PenerimaanBrgApp."Penerimaan No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193823` — `PenerimaanBrgLine.SETRANGE(PenerimaanBrgLine."Line No.", PenerimaanBrgApp."Penerimaan Line No.");`
- **record_validation** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN → IF (PenerimaanBrgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193826` — `PenerimaanBrgLine.VALIDATE(PenerimaanBrgLine."Qty. On Apply", (PenerimaanBrgLine."Qty. On Apply" - PenerimaanBrgApp."Qty. to Apply"));`
- **record_write** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN → IF (PenerimaanBrgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193827` — `PenerimaanBrgLine.MODIFY;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193830` — `ReservEntry.RESET;`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193831` — `ReservEntry.SETFILTER(ReservEntry."Source ID",WhseRcptLine."Source No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193832` — `ReservEntry.SETRANGE(ReservEntry."Source Ref. No.",WhseRcptLine."Source Line No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193833` — `ReservEntry.SETFILTER(ReservEntry."Lot No.",PenerimaanBrgApp."Lot No.");`
- **record_filter** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193834` — `ReservEntry.SETRANGE(ReservEntry."Quantity (Base)",PenerimaanBrgApp."Qty. to Apply");`
- **record_write** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN → IF (ReservEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193836` — `ReservEntry.DELETE;`
- **record_write** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN → IF (WhseRcptLine."Qty. to Receive" <> 0) THEN → IF (NOT PostedWhseRcptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193838` — `PenerimaanBrgApp.DELETE(TRUE);`
- **record_write** — IF (UseTableTrigger) THEN → IF (WhseRcptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193845` — `WhseRcptLine.DELETEALL;`
- **record_write** — IF (UseTableTrigger) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193848` — `WhseRcptLine.DELETEALL(UseTableTrigger);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193850` — `CrossDockOpp.SETRANGE("Source Template Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193851` — `CrossDockOpp.SETRANGE("Source Name/No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193852` — `CrossDockOpp.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193854` — `WhseCommentLine.SETRANGE("Table Name",WhseCommentLine."Table Name"::"Whse. Receipt");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193855` — `WhseCommentLine.SETRANGE(Type,WhseCommentLine.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193856` — `WhseCommentLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193857` — `WhseCommentLine.DELETEALL;`

---

### Table 7316.GetHeaderStatus

- Depth: 1
- Call path: Codeunit 5760.PostUpdateWhseDocuments → Table 7316.GetHeaderStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7317 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193865` — `WhseReceiptLine2.SETRANGE("No.","No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:193880` — `EXIT(OrderStatus);`

---

### Table 7317.GetLineStatus

- Depth: 1
- Call path: Codeunit 5760.PostUpdateWhseDocuments → Table 7317.GetLineStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:194424` — `EXIT(Status);`

---

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: Codeunit 5760.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797051` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797055` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797056` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797058-2797060` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797061-2797063` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797070` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797071-2797073` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797078` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797079` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797090` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797091-2797093` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797102` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797104-2797106` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797108` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797111` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797114` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 414.ReopenATOs

- Depth: 2
- Call path: Codeunit 5760.InitSourceDocumentHeader → Codeunit 414.Reopen → Codeunit 414.ReopenATOs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802521` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2802522` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

---

### Codeunit 5771.Reopen

- Depth: 2
- Call path: Codeunit 5760.InitSourceDocumentHeader → Codeunit 414.Reopen → Codeunit 5771.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 8 |
| Table 37 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889698` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889699` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889700` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889701` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889702` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889703` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889704` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889709` — `WhseRqst.MODIFY;`

---

### Codeunit 5772.Reopen

- Depth: 2
- Call path: Codeunit 5760.InitSourceDocumentHeader → Codeunit 415.Reopen → Codeunit 5772.Reopen
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 8 |
| Table 39 | REF | 1 |
| Table 5765 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889848` — `WhseRqst.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889849` — `WhseRqst.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889850` — `WhseRqst.SETRANGE(Type,WhseRqst.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889851` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889852` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889853` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889854` — `WhseRqst.SETRANGE("Document Status",Status::Released);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2889858` — `WhseRqst.MODIFY;`

---

### Codeunit 6500.InitTrackingSpecification

- Depth: 2
- Call path: Codeunit 5760.CreatePutAwayDoc → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 11 |
| Table 7319 | READ | 3 |
| Table 5407 | REF | 3 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 901 | REF | 2 |
| Table 6550 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924391-2924393` — `WITH WhseWkshLine DO BEGIN
        IF "Whse. Document Type" = "Whse. Document Type"::Receipt THEN BEGIN
          PostedWhseReceiptLine.SETRANGE("No.","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924400-2924401` — `WhseItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924403` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924405` — `WhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924406` — `WhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924407` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924408` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924410` — `WhseItemTrkgLine.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924411` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924418` — `WhseItemTrkgLine.MODIFY;`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN → IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924421` — `TempWhseItemTrkgLine.INSERT;`

---

### Codeunit 6500.InitWhseWkshLine

- Depth: 2
- Call path: Codeunit 5760.CreatePutAwayDoc → Codeunit 6500.InitItemTrkgForTempWkshLine → Codeunit 6500.InitWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetWhseSerialLotNo

- Depth: 2
- Call path: Codeunit 5760.PostWhseJnlLine → Codeunit 6500.SplitWhseJnlLine → Codeunit 6500.SetWhseSerialLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.CalcReservEntryQuantity

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CalcReservEntryQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 12 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948092-2948095` — `WITH WhseJnlLine DO BEGIN
        ReservEntry.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948096` — `ReservEntry.SETRANGE("Source ID","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948097` — `ReservEntry.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948098` — `ReservEntry.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948099` — `ReservEntry.SETRANGE("Source Batch Name","Journal Batch Name");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948101` — `ReservEntry.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948102` — `ReservEntry.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948104` — `ReservEntry.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948105` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948107` — `ReservEntry.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948108` — `ReservEntry.SETRANGE("Lot No.","Lot No.");`
- **exit** — IF (ReservEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948110` — `EXIT(ReservEntry."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2948111` — `EXIT("Qty. (Base)");`

---

### Codeunit 7302.CheckAdjBinCode

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckAdjBinCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946943-2946945` — `WITH WhseJnlLine DO BEGIN
        IF "Entry Type" = "Entry Type"::Movement THEN
          EXIT;`
- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946949` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946951` — `WarehouseJournalTemplate.GET("Journal Template Name");`
- **exit** — IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946953` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946955` — `Location.TESTFIELD("Adjustment Bin Code");`
- **error** — IF (FieldCapTxt <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2946965-2946970` — `ERROR(
            Text006,
            STRSUBSTNO('%1 = ''%2''',FieldCapTxt,Location."Adjustment Bin Code"),
            "Whse. Document Type",
            FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
            FIELDCAPTION("Line No."),"Line No.");`

---

### Codeunit 7302.CheckLotNo

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947880` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947881` — `BinContent.SETRANGE("Lot No. Filter",LotNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947882` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947884-2947885` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,BinContent."Quantity (Base)" - ABS(QuantityBase)));`

---

### Codeunit 7302.CheckSerialNo

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckSerialNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947868` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947869` — `BinContent.SETRANGE("Serial No. Filter",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947870` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947872-2947873` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,ABS(QuantityBase) - 1));`

---

### Codeunit 7302.GetBin

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((Bin."Location Code" <> LocationCode) OR
         (Bin.Code <> BinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947452` — `Bin.GET(LocationCode,BinCode);`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947456` — `Bin.TESTFIELD("Zone Code");`

---

### Codeunit 7302.GetItem

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (ItemNo = Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947477` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947479` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947481` — `ItemTrackingCode.GET(Item."Item Tracking Code")`

---

### Codeunit 7302.GetLocation

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947444` — `Location.GET(LocationCode);`

---

### Report 7305.GetBinContentAvailableQtyBase

- Depth: 2
- Call path: Codeunit 5760.CreatePutAwayDoc → Report 7305.SetQuantity → Report 7305.GetBinContentAvailableQtyBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1753452-1753454` — `WITH PostedWhseRcptLine DO
        IF BinContent.GET("Location Code","Bin Code","Item No.","Variant Code",GetUOMCode(PostedWhseRcptLine)) THEN BEGIN
          ItemTrackingManagement.CheckWhseItemTrkgSetup("Item No.",WhseSNRequired,WhseLNRequired,FALSE);`
- **record_filter** — IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1753456` — `BinContent.SETRANGE("Serial No. Filter","Serial No.");`
- **record_filter** — IF (WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1753458` — `BinContent.SETRANGE("Lot No. Filter","Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1753459` — `EXIT(BinContent.CalcQtyAvailToTake(0));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1753462` — `EXIT(0);`

---

### Table 7302.CheckDecreaseBinContent

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 10 |

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191309` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191311-191314` — `WhseActivLine.SETCURRENTKEY(
        "Item No.","Bin Code","Location Code","Action Type",
        "Variant Code","Unit of Measure Code","Breakbulk No.",
        "Activity Type","Lot No.","Serial No.","Original Breakbulk");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191315` — `WhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191316` — `WhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191317` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191318` — `WhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191319` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191322` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191323` — `WhseActivLine.SETRANGE("Original Breakbulk",TRUE);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191324` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_calculation** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191325` — `WhseActivLine.CALCSUMS("Qty. (Base)");`

---

### Table 7302.CheckIncreaseBinContent

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191354` — `EXIT;`
- **exit** — IF (NOT CheckWhseClass(IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191357` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191392` — `EXIT(TRUE);`

---

### Table 7354.CheckIncreaseBin

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7354.CheckIncreaseBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Code = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203538` — `EXIT;`
- **exit** — IF (ItemNo <> '') THEN → IF (NOT CheckWhseClass(ItemNo,IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203542` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203567` — `EXIT(TRUE);`

---

### Table 7354.CheckWhseClass

- Depth: 2
- Call path: Codeunit 5760.InsertTempWhseJnlLine → Codeunit 7302.CheckWhseJnlLine → Table 7354.CheckWhseClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (IgnoreError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203456` — `EXIT("Warehouse Class Code" = ProductGroup."Warehouse Class Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203458` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 5760.Code

IF condition: FIND('-')
- Source: AllObjects.txt:2887138
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRqst."Document Status" <> WhseRqst."Document Status"::Released
- Source: AllObjects.txt:2887143
- Table field references:
  - WhseRqst -> Table 5765 (Warehouse Request).Document Status [Field 5, Option]
- Option member: Document Status::Released - resolved; allowed values: Open, Released
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: WhseRqst."Document Status"
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: WhseRqst."Document Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_Loc.Ownership
- Source: AllObjects.txt:2887147
- Table field references:
  - Rec_Loc -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True
    - Unresolved incoming values: Rec_Loc.Ownership
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True
    - Unresolved incoming values: Rec_Loc.Ownership
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = False
    - Unresolved incoming values: Rec_Loc.Ownership
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptHeader."Receiving No." = ''
- Source: AllObjects.txt:2887162
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Receiving No. [Field 51, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True
    - Unresolved incoming values: WhseRcptHeader."Receiving No."
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True
    - Unresolved incoming values: WhseRcptHeader."Receiving No."
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = False -> IF (Rec_Loc.Ownership) = True
    - Unresolved incoming values: WhseRcptHeader."Receiving No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDLAST
- Source: AllObjects.txt:2887187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True
    - Unresolved incoming values: FINDLAST
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = False -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True
    - Unresolved incoming values: FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PutAwayRequired AND NOT Location."Use Put-away Worksheet"
- Source: AllObjects.txt:2887195
- Table field references:
  - Location -> Table 14 (Location).Use Put-away Worksheet [Field 7306, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True -> IF (FINDLAST) = True
    - PutAwayRequired := Location.RequirePutaway("Location Code") (source line 2887194)
    - Unresolved incoming values: Location."Use Put-away Worksheet"
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = True -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True -> IF (FINDLAST) = True
    - PutAwayRequired := Location.RequirePutaway("Location Code") (source line 2887194)
    - Unresolved incoming values: Location."Use Put-away Worksheet"
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseRqst."Document Status" <> WhseRqst."Document Status"::Released) = False -> IF (Rec_Loc.Ownership) = True -> IF (WhseRcptHeader."Receiving No." = '') = True -> IF (FINDLAST) = True
    - PutAwayRequired := Location.RequirePutaway("Location Code") (source line 2887194)
    - Unresolved incoming values: Location."Use Put-away Worksheet"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.CreatePostedRcptHeader

IF condition: NOT WhseRcptHeader."Create Posted Header"
- Source: AllObjects.txt:2887559
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Create Posted Header [Field 50, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRcptHeader."Create Posted Header"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Require Put-away"
- Source: AllObjects.txt:2887571
- Table field references:
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseRcptHeader."Create Posted Header") = True
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 2: IF (NOT WhseRcptHeader."Create Posted Header") = False
    - Unresolved incoming values: Location."Require Put-away"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseComment.FIND('-')
- Source: AllObjects.txt:2887579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseRcptHeader."Create Posted Header") = True -> IF (NOT Location."Require Put-away") = True
  - Incoming path 2: IF (NOT WhseRcptHeader."Create Posted Header") = False -> IF (NOT Location."Require Put-away") = True
  - Incoming path 3: IF (NOT WhseRcptHeader."Create Posted Header") = True -> IF (NOT Location."Require Put-away") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.CreatePostedRcptLine

CASE condition: WhseRcptLine."Source Document"
- Source: AllObjects.txt:2887598
- Table field references:
  - WhseRcptLine -> Table 7317 (Warehouse Receipt Line).Source Document [Field 9, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Require Put-away"
- Source: AllObjects.txt:2887612
- Table field references:
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseRcptLine."Source Document" IN (WhseRcptLine."Source Document"::"Purchase Order")
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 2: CASE WhseRcptLine."Source Document" IN (WhseRcptLine."Source Document"::"Sales Order")
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 3: CASE WhseRcptLine."Source Document" IN (WhseRcptLine."Source Document"::"Purchase Return Order")
    - Unresolved incoming values: Location."Require Put-away"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.CreatePutAwayDoc

IF condition: NOT PostedWhseRcptLine.FIND('-')
- Source: AllObjects.txt:2887812
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedWhseRcptLine.FIND('-')
- Source: AllObjects.txt:2887815
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PostedWhseRcptLine.FIND('-')) = True
  - Incoming path 2: IF (NOT PostedWhseRcptLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired OR WhseLNRequired
- Source: AllObjects.txt:2887821
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PostedWhseRcptLine.FIND('-')) = True -> IF (PostedWhseRcptLine.FIND('-')) = True
    - WhseSNRequired := FALSE (source line 2887820)
    - WhseLNRequired := FALSE (source line 2887820)
  - Incoming path 2: IF (NOT PostedWhseRcptLine.FIND('-')) = False -> IF (PostedWhseRcptLine.FIND('-')) = True
    - WhseSNRequired := FALSE (source line 2887820)
    - WhseLNRequired := FALSE (source line 2887820)
  - Incoming path 3: IF (NOT PostedWhseRcptLine.FIND('-')) = True -> IF (PostedWhseRcptLine.FIND('-')) = False
    - WhseSNRequired := FALSE (source line 2887820)
    - WhseLNRequired := FALSE (source line 2887820)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPostedWhseRcptLine.FIND('-')
- Source: AllObjects.txt:2887833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PostedWhseRcptLine.FIND('-')) = True -> IF (PostedWhseRcptLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
  - Incoming path 2: IF (NOT PostedWhseRcptLine.FIND('-')) = False -> IF (PostedWhseRcptLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
  - Incoming path 3: IF (NOT PostedWhseRcptLine.FIND('-')) = True -> IF (PostedWhseRcptLine.FIND('-')) = False -> IF (WhseSNRequired OR WhseLNRequired) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetFirstPutAwayDocument(WhseActivHeader)
- Source: AllObjects.txt:2887842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PostedWhseRcptLine.FIND('-')) = True -> IF (PostedWhseRcptLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (TempPostedWhseRcptLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivHeader
  - Incoming path 2: IF (NOT PostedWhseRcptLine.FIND('-')) = False -> IF (PostedWhseRcptLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (TempPostedWhseRcptLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivHeader
  - Incoming path 3: IF (NOT PostedWhseRcptLine.FIND('-')) = True -> IF (PostedWhseRcptLine.FIND('-')) = False -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (TempPostedWhseRcptLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivHeader
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.GetItemUnitOfMeasure2

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: AllObjects.txt:2887861
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: AllObjects.txt:2887864
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.GetLocation

IF condition: LocationCode <> Location.Code
- Source: AllObjects.txt:2887850
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode, Location.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location.GET(LocationCode)
- Source: AllObjects.txt:2887851
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode <> Location.Code) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.GetResultMessage

IF condition: CounterPutAways > 0
- Source: AllObjects.txt:2887494
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CounterPutAways
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.InitSourceDocumentHeader

IF condition: WhseRcptHeader."Vendor Shipment No." <> ''
- Source: AllObjects.txt:2887246
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Vendor Shipment No. [Field 13, Code35]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRcptHeader."Vendor Shipment No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyHeader
- Source: AllObjects.txt:2887250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True
    - ModifyHeader := TRUE (source line 2887248)
  - Incoming path 2: IF (WhseRcptHeader."Vendor Shipment No." <> '') = False
    - ModifyHeader := TRUE (source line 2887244)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptHeader."Vendor Shipment No." <> ''
- Source: AllObjects.txt:2887264
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Vendor Shipment No. [Field 13, Code35]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True
    - Unresolved incoming values: WhseRcptHeader."Vendor Shipment No."
  - Incoming path 2: IF (WhseRcptHeader."Vendor Shipment No." <> '') = False -> IF (ModifyHeader) = True
    - Unresolved incoming values: WhseRcptHeader."Vendor Shipment No."
  - Incoming path 3: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = False
    - Unresolved incoming values: WhseRcptHeader."Vendor Shipment No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyHeader
- Source: AllObjects.txt:2887268
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True
    - ModifyHeader := TRUE (source line 2887266)
  - Incoming path 2: IF (WhseRcptHeader."Vendor Shipment No." <> '') = False -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True
    - ModifyHeader := TRUE (source line 2887266)
  - Incoming path 3: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = False -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True
    - ModifyHeader := TRUE (source line 2887266)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptHeader."Vendor Shipment No." <> ''
- Source: AllObjects.txt:2887280
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Vendor Shipment No. [Field 13, Code35]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True
    - Unresolved incoming values: WhseRcptHeader."Vendor Shipment No."
  - Incoming path 2: IF (WhseRcptHeader."Vendor Shipment No." <> '') = False -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True
    - Unresolved incoming values: WhseRcptHeader."Vendor Shipment No."
  - Incoming path 3: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = False -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True
    - Unresolved incoming values: WhseRcptHeader."Vendor Shipment No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyHeader
- Source: AllObjects.txt:2887284
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True
    - ModifyHeader := TRUE (source line 2887282)
  - Incoming path 2: IF (WhseRcptHeader."Vendor Shipment No." <> '') = False -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True
    - ModifyHeader := TRUE (source line 2887282)
  - Incoming path 3: IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = False -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True -> IF (ModifyHeader) = True -> IF (WhseRcptHeader."Vendor Shipment No." <> '') = True
    - ModifyHeader := TRUE (source line 2887282)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.InitSourceDocumentLines

IF condition: PurchLine.FIND('-')
- Source: AllObjects.txt:2887305
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:2887308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (PurchLine.FIND('-')) = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Order"
- Source: AllObjects.txt:2887309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887311
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
    - ModifyLine := PurchLine."Qty. to Receive" <> "Qty. to Receive" (source line 2887310)
      - Upstream PurchLine."Qty. to Receive" has no tracked assignment on this path
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
    - ModifyLine := PurchLine."Qty. to Receive" <> "Qty. to Receive" (source line 2887310)
      - Upstream PurchLine."Qty. to Receive" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887315
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = False
    - ModifyLine := PurchLine."Return Qty. to Ship" <> -"Qty. to Receive" (source line 2887314)
      - Upstream PurchLine."Return Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = False
    - ModifyLine := PurchLine."Return Qty. to Ship" <> -"Qty. to Receive" (source line 2887314)
      - Upstream PurchLine."Return Qty. to Ship" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Bin Code" <> "Bin Code"
- Source: AllObjects.txt:2887318
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Bin Code [Field 5403, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True
    - Unresolved incoming values: PurchLine."Bin Code"
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True
    - Unresolved incoming values: PurchLine."Bin Code"
  - Incoming path 3: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = False
    - Unresolved incoming values: PurchLine."Bin Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Order"
- Source: AllObjects.txt:2887323
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = False
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887325
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
    - ModifyLine := PurchLine."Qty. to Receive" <> 0 (source line 2887324)
      - Upstream PurchLine."Qty. to Receive" has no tracked assignment on this path
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = True
    - ModifyLine := PurchLine."Qty. to Receive" <> 0 (source line 2887324)
      - Upstream PurchLine."Qty. to Receive" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887329
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = False
    - ModifyLine := PurchLine."Return Qty. to Ship" <> 0 (source line 2887328)
      - Upstream PurchLine."Return Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Purchase Order") = False
    - ModifyLine := PurchLine."Return Qty. to Ship" <> 0 (source line 2887328)
      - Upstream PurchLine."Return Qty. to Ship" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 2887320)
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 2887320)
  - Incoming path 3: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True
    - ModifyLine := TRUE (source line 2887320)
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2887340
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True
  - Incoming path 3: IF (PurchLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:2887343
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: FINDFIRST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Sales Order"
- Source: AllObjects.txt:2887344
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True
  - Incoming path 2: IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True
  - Incoming path 3: IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887346
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - ModifyLine := SalesLine."Qty. to Ship" <> -"Qty. to Receive" (source line 2887345)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - ModifyLine := SalesLine."Qty. to Ship" <> -"Qty. to Receive" (source line 2887345)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
  - Incoming path 3: IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - ModifyLine := SalesLine."Qty. to Ship" <> -"Qty. to Receive" (source line 2887345)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = False
    - ModifyLine := SalesLine."Return Qty. to Receive" <> "Qty. to Receive" (source line 2887349)
      - Upstream SalesLine."Return Qty. to Receive" has no tracked assignment on this path
  - Incoming path 2: IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = False
    - ModifyLine := SalesLine."Return Qty. to Receive" <> "Qty. to Receive" (source line 2887349)
      - Upstream SalesLine."Return Qty. to Receive" has no tracked assignment on this path
  - Incoming path 3: IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = True -> IF ("Source Document" = "Source Document"::"Sales Order") = False
    - ModifyLine := SalesLine."Return Qty. to Receive" <> "Qty. to Receive" (source line 2887349)
      - Upstream SalesLine."Return Qty. to Receive" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Bin Code" <> "Bin Code"
- Source: AllObjects.txt:2887353
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Bin Code [Field 5403, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: SalesLine."Bin Code"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: SalesLine."Bin Code"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: SalesLine."Bin Code"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Sales Order"
- Source: AllObjects.txt:2887358
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False
  - Incoming path 2: IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False
  - Incoming path 3: IF ("Source Document" = "Source Document"::"Purchase Order") = True -> IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887360
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - ModifyLine := SalesLine."Qty. to Ship" <> 0 (source line 2887359)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
  - Incoming path 2: IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - ModifyLine := SalesLine."Qty. to Ship" <> 0 (source line 2887359)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
  - Incoming path 3: IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Sales Order") = True
    - ModifyLine := SalesLine."Qty. to Ship" <> 0 (source line 2887359)
      - Upstream SalesLine."Qty. to Ship" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Sales Order") = False
    - ModifyLine := SalesLine."Return Qty. to Receive" <> 0 (source line 2887363)
      - Upstream SalesLine."Return Qty. to Receive" has no tracked assignment on this path
  - Incoming path 2: IF (ModifyLine) = True -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Sales Order") = False
    - ModifyLine := SalesLine."Return Qty. to Receive" <> 0 (source line 2887363)
      - Upstream SalesLine."Return Qty. to Receive" has no tracked assignment on this path
  - Incoming path 3: IF (ModifyLine) = False -> IF (PurchLine."Bin Code" <> "Bin Code") = True -> IF (ModifyLine) = True -> IF (SalesLine.FIND('-')) = True -> IF (FINDFIRST) = False -> IF ("Source Document" = "Source Document"::"Sales Order") = False
    - ModifyLine := SalesLine."Return Qty. to Receive" <> 0 (source line 2887363)
      - Upstream SalesLine."Return Qty. to Receive" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> CASE  -> CASE 
    - ModifyLine := TRUE (source line 2887355)
  - Incoming path 2: CASE  -> CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> CASE  -> CASE 
    - ModifyLine := TRUE (source line 2887355)
  - Incoming path 3: CASE  -> CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> CASE  -> CASE 
    - ModifyLine := TRUE (source line 2887355)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: AllObjects.txt:2887375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> CASE  -> CASE  -> IF (ModifyLine) = True -> CASE 
  - Incoming path 2: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> CASE  -> CASE  -> IF (ModifyLine) = True -> CASE 
  - Incoming path 3: CASE  -> IF (SalesLine."Bin Code" <> "Bin Code") = True -> CASE  -> CASE  -> IF (ModifyLine) = True -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:2887378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: CASE  -> CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: CASE  -> CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: FINDFIRST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887380
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = True
    - ModifyLine := TransLine."Qty. to Receive" <> "Qty. to Receive" (source line 2887379)
      - Upstream TransLine."Qty. to Receive" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = True
    - ModifyLine := TransLine."Qty. to Receive" <> "Qty. to Receive" (source line 2887379)
      - Upstream TransLine."Qty. to Receive" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = True
    - ModifyLine := TransLine."Qty. to Receive" <> "Qty. to Receive" (source line 2887379)
      - Upstream TransLine."Qty. to Receive" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine."Transfer-To Bin Code" <> "Bin Code"
- Source: AllObjects.txt:2887382
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Transfer-To Bin Code [Field 7301, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = True -> IF (ModifyLine) = True -> CASE 
    - Unresolved incoming values: TransLine."Transfer-To Bin Code"
  - Incoming path 2: CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = True -> IF (ModifyLine) = True -> CASE 
    - Unresolved incoming values: TransLine."Transfer-To Bin Code"
  - Incoming path 3: CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = True -> IF (ModifyLine) = True -> CASE 
    - Unresolved incoming values: TransLine."Transfer-To Bin Code"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887388
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = False
    - ModifyLine := TransLine."Qty. to Receive" <> 0 (source line 2887387)
      - Upstream TransLine."Qty. to Receive" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = False
    - ModifyLine := TransLine."Qty. to Receive" <> 0 (source line 2887387)
      - Upstream TransLine."Qty. to Receive" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (ModifyLine) = True -> CASE  -> IF (TransLine.FIND('-')) = True -> CASE  -> IF (FINDFIRST) = False
    - ModifyLine := TransLine."Qty. to Receive" <> 0 (source line 2887387)
      - Upstream TransLine."Qty. to Receive" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2887391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
    - ModifyLine := TRUE (source line 2887384)
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - ModifyLine := TRUE (source line 2887384)
  - Incoming path 3: IF (FINDFIRST) = True -> IF (ModifyLine) = True -> CASE  -> IF (TransLine."Transfer-To Bin Code" <> "Bin Code") = True -> CASE  -> CASE 
    - ModifyLine := TRUE (source line 2887384)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.InsertTempWhseJnlLine

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2887727
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLineRec.FIND('-')
- Source: AllObjects.txt:2887752
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Source Document"
- Source: AllObjects.txt:2887756
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: AllObjects.txt:2887790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (WhseRcptLineRec.FIND('-')) = True -> CASE "Source Document" IN ("Source Document"::"Purchase Order")
    - SNRequired := FALSE (source line 2887789)
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (WhseRcptLineRec.FIND('-')) = True -> CASE "Source Document" IN ("Source Document"::"Sales Order")
    - SNRequired := FALSE (source line 2887789)
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (WhseRcptLineRec.FIND('-')) = True -> CASE "Source Document" IN ("Source Document"::"Purchase Return Order")
    - SNRequired := FALSE (source line 2887789)
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.InsertWhseItemEntryRelation

IF condition: ItemEntryRelationCreated
- Source: AllObjects.txt:2887673
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemEntryRelationCreated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemEntryRelation.FIND('-')
- Source: AllObjects.txt:2887674
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemEntryRelationCreated) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseSplitSpecification.FIND('-')
- Source: AllObjects.txt:2887687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemEntryRelationCreated) = True -> IF (TempWhseItemEntryRelation.FIND('-')) = True
  - Incoming path 2: IF (ItemEntryRelationCreated) = True -> IF (TempWhseItemEntryRelation.FIND('-')) = False
  - Incoming path 3: IF (ItemEntryRelationCreated) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.PostSourceDocument

CASE condition: "Source Type"
- Source: AllObjects.txt:2887411
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Purchase Order"
- Source: AllObjects.txt:2887414
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Purchase Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSetup."Receipt Posting Policy"
- Source: AllObjects.txt:2887429
- Table field references:
  - WhseSetup -> Table 5769 (Warehouse Setup).Receipt Posting Policy [Field 18, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchPost.RUN(PurchHeader)
- Source: AllObjects.txt:2887432
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Purchase Line") -> IF ("Source Document" = "Source Document"::"Purchase Order") = False -> CASE WhseSetup."Receipt Posting Policy" IN (WhseSetup."Receipt Posting Policy"::"Posting errors are not …
    - Unresolved incoming values: PurchHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Document" = "Source Document"::"Sales Order"
- Source: AllObjects.txt:2887445
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Sales Line")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSetup."Receipt Posting Policy"
- Source: AllObjects.txt:2887452
- Table field references:
  - WhseSetup -> Table 5769 (Warehouse Setup).Receipt Posting Policy [Field 18, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesPost.RUN(SalesHeader)
- Source: AllObjects.txt:2887455
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Sales Line") -> IF ("Source Document" = "Source Document"::"Sales Order") = False -> CASE WhseSetup."Receipt Posting Policy" IN (WhseSetup."Receipt Posting Policy"::"Posting errors are not …
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HideValidationDialog
- Source: AllObjects.txt:2887468
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: HideValidationDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseSetup."Receipt Posting Policy"
- Source: AllObjects.txt:2887471
- Table field references:
  - WhseSetup -> Table 5769 (Warehouse Setup).Receipt Posting Policy [Field 18, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferPostReceipt.RUN(TransHeader)
- Source: AllObjects.txt:2887474
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE "Source Type" IN (DATABASE::"Transfer Line") -> IF (HideValidationDialog) = False -> CASE WhseSetup."Receipt Posting Policy" IN (WhseSetup."Receipt Posting Policy"::"Posting errors are not …
    - Unresolved incoming values: TransHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.PostUpdatePenerimaan

IF condition: PenerimaanBrgApply.FIND('-')
- Source: AllObjects.txt:2887893
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PenerimaanBrgLine.FIND('-')
- Source: AllObjects.txt:2887898
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PenerimaanBrgApply.FIND('-')) = True
  - Incoming path 2: IF (PenerimaanBrgApply.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.PostUpdateWhseDocuments

IF condition: "Qty. Outstanding" = "Qty. to Receive"
- Source: AllObjects.txt:2887511
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptHeader."Create Posted Header"
- Source: AllObjects.txt:2887525
- Table field references:
  - WhseRcptHeader -> Table 7316 (Warehouse Receipt Header).Create Posted Header [Field 50, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Receive") = True
    - Unresolved incoming values: WhseRcptHeader."Create Posted Header"
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Receive") = False
    - Unresolved incoming values: WhseRcptHeader."Create Posted Header"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLine2.FINDFIRST
- Source: AllObjects.txt:2887532
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = True
    - Unresolved incoming values: WhseRcptLine2.FINDFIRST
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Receive") = False -> IF (WhseRcptHeader."Create Posted Header") = True
    - Unresolved incoming values: WhseRcptLine2.FINDFIRST
  - Incoming path 3: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = False
    - Unresolved incoming values: WhseRcptLine2.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Put-away"
- Source: AllObjects.txt:2887541
- Table field references:
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = True -> IF (WhseRcptLine2.FINDFIRST) = True
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Receive") = False -> IF (WhseRcptHeader."Create Posted Header") = True -> IF (WhseRcptLine2.FINDFIRST) = True
    - Unresolved incoming values: Location."Require Put-away"
  - Incoming path 3: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = False -> IF (WhseRcptLine2.FINDFIRST) = True
    - Unresolved incoming values: Location."Require Put-away"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePutawayRequest.INSERT
- Source: AllObjects.txt:2887547
- Table field references:
  - WhsePutawayRequest.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = True -> IF (WhseRcptLine2.FINDFIRST) = True -> IF (Location."Require Put-away") = True
    - Unresolved incoming values: WhsePutawayRequest.INSERT
  - Incoming path 2: IF ("Qty. Outstanding" = "Qty. to Receive") = False -> IF (WhseRcptHeader."Create Posted Header") = True -> IF (WhseRcptLine2.FINDFIRST) = True -> IF (Location."Require Put-away") = True
    - Unresolved incoming values: WhsePutawayRequest.INSERT
  - Incoming path 3: IF ("Qty. Outstanding" = "Qty. to Receive") = True -> IF (WhseRcptHeader."Create Posted Header") = False -> IF (WhseRcptLine2.FINDFIRST) = True -> IF (Location."Require Put-away") = True
    - Unresolved incoming values: WhsePutawayRequest.INSERT
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.PostWhseJnlLine

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2887648
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine2.FIND('-')
- Source: AllObjects.txt:2887661
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.SetItemEntryRelation

IF condition: ItemEntryRelation.FIND('-')
- Source: AllObjects.txt:2887870
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5760.UpdateWhseRcptLineBuf

IF condition: NOT WhseRcptLineBuf.FIND
- Source: AllObjects.txt:2887632
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRcptLineBuf.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.DateNotAllowed

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: AllObjects.txt:2747738
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID <> ''
- Source: AllObjects.txt:2747739
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: AllObjects.txt:2747740
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: AllObjects.txt:2747744
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - AllowPostingFrom := UserSetup."Allow Posting From" (source line 2747741)
      - Upstream UserSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := UserSetup."Allow Posting To" (source line 2747742)
      - Upstream UserSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowPostingTo = 0D
- Source: AllObjects.txt:2747749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2747747)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2747747)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2747747)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.Reopen

IF condition: "Document Type" <> "Document Type"::Order
- Source: AllObjects.txt:2802366
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: AllObjects.txt:2802374
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" <> "Document Type"::Order) = True
  - Incoming path 2: IF ("Document Type" <> "Document Type"::Order) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 415.Reopen

IF condition: (PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')
- Source: AllObjects.txt:2802804
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Approval Now [Field 50056, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Approval Now"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::Order,"Document Type"::"Return Order"]
- Source: AllObjects.txt:2802808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = True
  - Incoming path 2: IF ((PurchHeader."Approval Now" <> '') AND (PurchHeader."Approval Now" <> 'COMPLETED APPROVAL')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CheckWhseItemTrkgSetup

IF condition: Item."No." <> ItemNo
- Source: AllObjects.txt:2924847
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2924849
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: AllObjects.txt:2924850
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired) AND ShowError
- Source: AllObjects.txt:2924855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 3: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = False
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SplitPostedWhseRcptLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2924189
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 2924188)
    - WhseLNRequired := FALSE (source line 2924188)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: AllObjects.txt:2924202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPostedWhseRcptlLine.FINDFIRST
- Source: AllObjects.txt:2924209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.FINDFIRST
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: AllObjects.txt:2924232
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True
    - Unresolved incoming values: WhseSNRequired
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True
    - Unresolved incoming values: WhseSNRequired
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False
    - Unresolved incoming values: WhseSNRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CrossDockQty < PostedWhseRcptLine."Qty. Cross-Docked"
- Source: AllObjects.txt:2924233
- Table field references:
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedWhseRcptLine."Qty. Cross-Docked" > 0
- Source: AllObjects.txt:2924242
- Table field references:
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = False
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPostedWhseRcptlLine.Quantity <=                  PostedWhseRcptLine."Qty. Cross-Docked" - CrossDockQty
- Source: AllObjects.txt:2924243
- Table field references:
  - TempPostedWhseRcptlLine -> Table 7319 (Posted Whse. Receipt Line).Quantity [Field 15, Decimal]
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.Quantity, PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.Quantity, PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - TempPostedWhseRcptlLine.Quantity := ROUND(TempPostedWhseRcptlLine."Qty. (Base)" / TempPostedWhseRcptlLine."Qty. per Unit of Measure",0.00001) (source line 2924227)
      - Upstream TempPostedWhseRcptlLine."Qty. (Base)" has no tracked assignment on this path
      - Upstream TempPostedWhseRcptlLine."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CrossDockQty >= PostedWhseRcptLine."Qty. Cross-Docked"
- Source: AllObjects.txt:2924255
- Table field references:
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True -> IF (TempPostedWhseRcptlLine.Quantity <=                  PostedWhseRcptLine."Qty. Cross-Docked" - Cross…) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True -> IF (TempPostedWhseRcptlLine.Quantity <=                  PostedWhseRcptLine."Qty. Cross-Docked" - Cross…) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True -> IF (TempPostedWhseRcptlLine.Quantity <=                  PostedWhseRcptLine."Qty. Cross-Docked" - Cross…) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SplitWhseJnlLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2924085
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 2924084)
    - WhseLNRequired := FALSE (source line 2924084)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempWhseJnlLine."Source Type"
- Source: AllObjects.txt:2924097
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Source Type [Field 20, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2924121
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L…
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0)
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched
    - Unresolved incoming values: FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: AllObjects.txt:2924127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Quantity (Base)") <> 1
- Source: AllObjects.txt:2924128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: AllObjects.txt:2924131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "New Expiration Date" <> 0D
- Source: AllObjects.txt:2924134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine.Quantity > 0
- Source: AllObjects.txt:2924148
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Quantity [Field 10, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - Incoming path 2: CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - Incoming path 3: CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitFactor < 1
- Source: AllObjects.txt:2924156
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 2924155)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 2: CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 2924155)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 2924155)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckWhseJnlLine

IF condition: SourceJnl = SourceJnl::WhseJnl
- Source: AllObjects.txt:2946773
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.GET(Item."Item Tracking Code")
- Source: AllObjects.txt:2946776
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" …
- Source: AllObjects.txt:2946777
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" <>…
- Source: AllObjects.txt:2946790
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]
- Source: AllObjects.txt:2946804
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: AllObjects.txt:2946805
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" AND ("To Zone Code" = '')
- Source: AllObjects.txt:2946806
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" = ''
- Source: AllObjects.txt:2946812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR ToTransfer
- Source: AllObjects.txt:2946819
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946820
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]
- Source: AllObjects.txt:2946824
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 2: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 3: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: AllObjects.txt:2946825
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 2: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 3: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" AND ("From Zone Code" = '')
- Source: AllObjects.txt:2946826
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" = ''
- Source: AllObjects.txt:2946832
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer
- Source: AllObjects.txt:2946839
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946840
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceJnl
- Source: AllObjects.txt:2946846
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946849
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946859
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: AllObjects.txt:2946863
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Reference Document" = "Reference Document"::"Posted Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted Rtrn. Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted T. Rece…
- Source: AllObjects.txt:2946867
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946884
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946893
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: AllObjects.txt:2946896
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946910
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2946915
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - WhseSNRequired := FALSE (source line 2946914)
    - WhseLNRequired := FALSE (source line 2946914)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946922
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAbsBase <> "Qty. (Absolute, Base)"
- Source: AllObjects.txt:2946931
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 2: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 3: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetFirstPutAwayDocument

IF condition: Found
- Source: AllObjects.txt:2955836
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Found := TempWhseActivHeader.FIND('-') (source line 2955835)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetNextPutAwayDocument

IF condition: Found
- Source: AllObjects.txt:2955851
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Found := TempWhseActivHeader.NEXT <> 0 (source line 2955850)
      - Upstream TempWhseActivHeader.NEXT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 7305.SetQuantity

IF condition: FINDFIRST
- Source: AllObjects.txt:1753328
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAvailableQty
- Source: AllObjects.txt:1753329
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDFIRST) = True
    - Unresolved incoming values: CalcAvailableQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToHandleBase < AvailableQtyToHandle
- Source: AllObjects.txt:1753333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDFIRST) = True -> IF (CalcAvailableQty) = True
    - AvailableQtyToHandle := GetBinContentAvailableQtyBase(PostedWhseRcptLine) (source line 1753330)
      - Upstream PostedWhseRcptLine has no tracked assignment on this path
    - Unresolved incoming values: QtyToHandleBase
  - Incoming path 2: IF (FINDFIRST) = True -> IF (CalcAvailableQty) = False
    - AvailableQtyToHandle := "Qty. to Handle (Base)" (source line 1753332)
    - Unresolved incoming values: QtyToHandleBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePutaway

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1660
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7316.DeleteRelatedLines

IF condition: UseTableTrigger
- Source: AllObjects.txt:193797
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseTableTrigger
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLine.FIND('-')
- Source: AllObjects.txt:193798
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRcptLine."Qty. to Receive" <> 0
- Source: AllObjects.txt:193809
- Table field references:
  - WhseRcptLine -> Table 7317 (Warehouse Receipt Line).Qty. to Receive [Field 21, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True
    - Unresolved incoming values: WhseRcptLine."Qty. to Receive"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PostedWhseRcptHdr.FIND('-')
- Source: AllObjects.txt:193813
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PenerimaanBrgApp.FIND('-')
- Source: AllObjects.txt:193819
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PenerimaanBrgLine.FINDFIRST
- Source: AllObjects.txt:193824
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = True
    - Unresolved incoming values: PenerimaanBrgLine.FINDFIRST
  - Incoming path 2: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = False
    - Unresolved incoming values: PenerimaanBrgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('-')
- Source: AllObjects.txt:193835
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = True -> IF (PenerimaanBrgLine.FINDFIRST) = True
  - Incoming path 2: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = False -> IF (PenerimaanBrgLine.FINDFIRST) = True
  - Incoming path 3: IF (UseTableTrigger) = True -> IF (WhseRcptLine.FIND('-')) = True -> IF (WhseRcptLine."Qty. to Receive" <> 0) = True -> IF (NOT PostedWhseRcptHdr.FIND('-')) = True -> IF (PenerimaanBrgApp.FIND('-')) = True -> IF (PenerimaanBrgLine.FINDFIRST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7316.GetHeaderStatus

IF condition: FIND('-')
- Source: AllObjects.txt:193869
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7317.GetLineStatus

IF condition: "Qty. Outstanding" = 0
- Source: AllObjects.txt:194416
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity = "Qty. Outstanding"
- Source: AllObjects.txt:194419
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Outstanding" = 0) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: AllObjects.txt:2797045
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: AllObjects.txt:2797048
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: AllObjects.txt:2797049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: AllObjects.txt:2797053
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.ISEMPTY
- Source: AllObjects.txt:2797057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: AllObjects.txt:2797068
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797069
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: AllObjects.txt:2797076
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')
- Source: AllObjects.txt:2797077
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Starting No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: AllObjects.txt:2797082
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: AllObjects.txt:2797086
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797089
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: AllObjects.txt:2797095
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797101
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: AllObjects.txt:2797110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 414.ReopenATOs

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2802523
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5771.Reopen

IF condition: WhseRqst.FINDSET
- Source: AllObjects.txt:2889706
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5772.Reopen

IF condition: WhseRqst.FIND('-')
- Source: AllObjects.txt:2889855
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InitTrackingSpecification

IF condition: PostedWhseReceiptLine.FINDSET
- Source: AllObjects.txt:2924394
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedWhseReceiptLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2924404
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False
    - SourceType := WhseManagement.GetSourceType(WhseWkshLine) (source line 2924390)
      - Upstream WhseWkshLine has no tracked assignment on this path
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FINDSET
- Source: AllObjects.txt:2924415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]
- Source: AllObjects.txt:2924419
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempWhseItemTrkgLine.ISEMPTY
- Source: AllObjects.txt:2924424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceType
- Source: AllObjects.txt:2924427
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SetWhseSerialLotNo

IF condition: NoRequired
- Source: AllObjects.txt:2926625
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CalcReservEntryQuantity

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2948100
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDFIRST
- Source: AllObjects.txt:2948109
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: ReservEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckAdjBinCode

IF condition: NOT Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2946948
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item
- Source: AllObjects.txt:2946952
- Table field references:
  - WarehouseJournalTemplate -> Table 7309 (Warehouse Journal Template).Type [Field 9, Option]
- Option member: Type::Item - resolved; allowed values: Item, Physical Inventory, Reclassification
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: WarehouseJournalTemplate.Type
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: WarehouseJournalTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: AllObjects.txt:2946956
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" <> Location."Adjustment Bin Code"
- Source: AllObjects.txt:2946958
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" <> Location."Adjustment Bin Code"
- Source: AllObjects.txt:2946961
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldCapTxt <> ''
- Source: AllObjects.txt:2946964
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("From Bin Code") (source line 2946959)
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = False
    - Unresolved incoming values: FieldCapTxt
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.") -> IF ("To Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("To Bin Code") (source line 2946962)
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckLotNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: AllObjects.txt:2947883
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckSerialNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: AllObjects.txt:2947871
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: AllObjects.txt:2947449
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2947455
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetItem

IF condition: ItemNo = Item."No."
- Source: AllObjects.txt:2947476
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2947480
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (ItemNo = Item."No.") = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:2947440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2947443
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 7305.GetBinContentAvailableQtyBase

IF condition: WhseSNRequired
- Source: AllObjects.txt:1753455
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseSNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: AllObjects.txt:1753457
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseLNRequired
  - Incoming path 2: IF (WhseSNRequired) = False
    - Unresolved incoming values: WhseLNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckDecreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]
- Source: AllObjects.txt:191304
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: AllObjects.txt:191308
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Allow Breakbulk"
- Source: AllObjects.txt:191321
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False
    - Unresolved incoming values: Location."Allow Breakbulk"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPickBase < QtyBase
- Source: AllObjects.txt:191330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 191329)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 191329)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 191329)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPick = Qty
- Source: AllObjects.txt:191333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 191332)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 191332)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 191332)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckIncreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: AllObjects.txt:191348
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StockProposal
- Source: AllObjects.txt:191349
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: StockProposal
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: AllObjects.txt:191353
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckWhseClass(IgnoreError)
- Source: AllObjects.txt:191356
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyBase <> 0
- Source: AllObjects.txt:191359
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max. Capacity",             Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."]
- Source: AllObjects.txt:191360
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Allow More Than Max. Capacity - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Max. Qty." <> 0
- Source: AllObjects.txt:191364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)
- Source: AllObjects.txt:191372
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
  - Bin -> Table 7354 (Bin).Maximum Weight [Field 23, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - Incoming path 2: IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: AllObjects.txt:191374
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 2: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 3: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)
- Source: AllObjects.txt:191379
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 191375)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 191375
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 2: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 191375)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 191375
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 3: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 191375)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 191375
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: AllObjects.txt:191385
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Weight [Field 23, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - Incoming path 2: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - Incoming path 3: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckIncreaseBin

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: AllObjects.txt:203533
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Code = Location."Adjustment Bin Code"
- Source: AllObjects.txt:203537
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: AllObjects.txt:203540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: ItemNo
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False
    - Unresolved incoming values: ItemNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckWhseClass(ItemNo,IgnoreError)
- Source: AllObjects.txt:203541
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))
- Source: AllObjects.txt:203544
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max. Capacity",             Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."]
- Source: AllObjects.txt:203545
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Allow More Than Max. Capacity - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: AllObjects.txt:203550
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)
- Source: AllObjects.txt:203555
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 203551)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 203551
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 2: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 203551)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 203551
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 3: IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 203551)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 203551
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: AllObjects.txt:203561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 2: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 3: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckWhseClass

IF condition: ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")
- Source: AllObjects.txt:203454
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Category Code", Item."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IgnoreError
- Source: AllObjects.txt:203455
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = False
    - Unresolved incoming values: IgnoreError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 7 | 1 |
| Table 1108 — Cost Accounting Setup | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 23 | 0 |
| Table 112 — Sales Invoice Header | READ | 8 | 1 |
| Table 113 — Sales Invoice Line | READ | 14 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 5 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 15 | 0 |
| Table 122 — Purch. Inv. Header | READ | 6 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 4 | 1 |
| Table 14 — Location | READ | 55 | 1 |
| Table 15 — G/L Account | READ | 6 | 0 |
| Table 156 — Resource | READ | 1 | 1 |
| Table 167 — Job | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 18 | 1 |
| Table 18 — Customer | READ | 29 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 32 | 0 |
| Table 222 — Ship-to Address | READ | 6 | 1 |
| Table 224 — Order Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 2 | 1 |
| Table 23 — Vendor | READ | 19 | 1 |
| Table 230 — Source Code | READ | 2 | 0 |
| Table 233 — Item Journal Batch | READ | 3 | 1 |
| Table 242 — Source Code Setup | READ | 9 | 0 |
| Table 246 — Requisition Line | READ | 5 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 39 | 0 |
| Table 252 — General Posting Setup | READ | 6 | 0 |
| Table 27 — Item | READ | 43 | 1 |
| Table 270 — Bank Account | READ | 2 | 0 |
| Table 289 — Payment Method | READ | 2 | 0 |
| Table 3 — Payment Terms | READ | 7 | 0 |
| Table 308 — No. Series | READ | 21 | 1 |
| Table 309 — No. Series Line | READ | 21 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 35 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 25 | 1 |
| Table 313 — Inventory Setup | READ | 14 | 1 |
| Table 32 — Item Ledger Entry | READ | 107 | 1 |
| Table 323 — VAT Business Posting Group | READ | 6 | 1 |
| Table 325 — VAT Posting Setup | READ | 4 | 0 |
| Table 336 — Tracking Specification | READ | 40 | 0 |
| Table 337 — Reservation Entry | READ | 195 | 1 |
| Table 339 — Item Application Entry | READ | 10 | 0 |
| Table 352 — Default Dimension | READ | 10 | 1 |
| Table 36 — Sales Header | READ | 61 | 1 |
| Table 37 — Sales Line | READ | 425 | 1 |
| Table 38 — Purchase Header | READ | 17 | 0 |
| Table 39 — Purchase Line | READ | 317 | 1 |
| Table 4 — Currency | READ | 6 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 3 | 0 |
| Table 413 — IC Partner | READ | 12 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 9 | 0 |
| Table 43 — Purch. Comment Line | READ | 13 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 6 | 0 |
| Table 44 — Sales Comment Line | READ | 13 | 0 |
| Table 454 — Approval Entry | READ | 34 | 0 |
| Table 480 — Dimension Set Entry | READ | 9 | 1 |
| Table 50 — Accounting Period | READ | 1 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 4 | 1 |
| Table 50032 — Penerimaan Barang Line | READ | 9 | 1 |
| Table 50033 — Penerimaan Barang Application | READ | 14 | 1 |
| Table 5050 — Contact | READ | 35 | 0 |
| Table 5054 — Contact Business Relation | READ | 68 | 0 |
| Table 5092 — Opportunity | READ | 10 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5105 — Customer Template | READ | 4 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 9 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 3 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 6 | 1 |
| Table 5723 — Product Group | READ | 3 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 0 |
| Table 5741 — Transfer Line | READ | 51 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 3 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5747 — Transfer Receipt Line | READ | 1 | 0 |
| Table 5748 — Inventory Comment Line | READ | 8 | 0 |
| Table 5765 — Warehouse Request | READ | 61 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 22 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 74 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | READ | 2 | 0 |
| Table 5769 — Warehouse Setup | READ | 16 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 13 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 11 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 46 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 43 | 0 |
| Table 5813 — Inventory Posting Setup | READ | 4 | 0 |
| Table 5902 — Service Line | READ | 5 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 8 | 1 |
| Table 6504 — Serial No. Information | READ | 10 | 0 |
| Table 6505 — Lot No. Information | READ | 10 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 71 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 78 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 12 | 0 |
| Table 6660 — Return Receipt Header | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 14 | 0 |
| Table 7300 — Zone | READ | 2 | 0 |
| Table 7301 — Warehouse Employee | READ | 23 | 1 |
| Table 7302 — Bin Content | READ | 81 | 0 |
| Table 7307 — Put-away Template Header | READ | 6 | 0 |
| Table 7308 — Put-away Template Line | READ | 3 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 4 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 24 | 0 |
| Table 7312 — Warehouse Entry | READ | 39 | 1 |
| Table 7316 — Warehouse Receipt Header | READ | 27 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 84 | 1 |
| Table 7318 — Posted Whse. Receipt Header | READ | 6 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 11 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 17 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 54 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 36 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 6 | 0 |
| Table 7354 — Bin | READ | 24 | 0 |
| Table 7601 — Base Calendar Change | READ | 4 | 1 |
| Table 79 — Company Information | READ | 4 | 0 |
| Table 80 — Gen. Journal Template | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 4 | 0 |
| Table 83 — Item Journal Line | READ | 16 | 1 |
| Table 9 — Country/Region | READ | 2 | 1 |
| Table 900 — Assembly Header | READ | 4 | 0 |
| Table 901 — Assembly Line | READ | 6 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 7 | 0 |
| Table 91 — User Setup | READ | 17 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 7 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 16 | 1 |
| Table 99000754 — Work Center | READ | 4 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 3 | 0 |
| Table 111 — Sales Shipment Line | REF | 7 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 3 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 4 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 14 | 1 |
| Table 14 — Location | REF | 8 | 0 |
| Table 15 — G/L Account | REF | 4 | 0 |
| Table 167 — Job | REF | 5 | 0 |
| Table 18 — Customer | REF | 6 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 23 — Vendor | REF | 5 | 0 |
| Table 27 — Item | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 7 | 0 |
| Table 37 — Sales Line | REF | 48 | 1 |
| Table 38 — Purchase Header | REF | 7 | 0 |
| Table 39 — Purchase Line | REF | 39 | 1 |
| Table 5071 — Campaign | REF | 12 | 0 |
| Table 5105 — Customer Template | REF | 5 | 0 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 8 | 0 |
| Table 5407 — Prod. Order Component | REF | 24 | 0 |
| Table 5714 — Responsibility Center | REF | 13 | 0 |
| Table 5741 — Transfer Line | REF | 27 | 1 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 3 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 3 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7316 — Warehouse Receipt Header | REF | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 3 | 1 |
| Table 7319 — Posted Whse. Receipt Line | REF | 15 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 6 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 2 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 8 | 1 |
| Table 900 — Assembly Header | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 10 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000754 — Work Center | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 4 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 112 — Sales Invoice Header | RELATION | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | RELATION | 1 | 0 |
| Table 122 — Purch. Inv. Header | RELATION | 2 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | RELATION | 1 | 0 |
| Table 130 — Incoming Document | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 63 | 0 |
| Table 15 — G/L Account | RELATION | 2 | 0 |
| Table 18 — Customer | RELATION | 15 | 1 |
| Table 222 — Ship-to Address | RELATION | 3 | 1 |
| Table 224 — Order Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 29 | 0 |
| Table 23 — Vendor | RELATION | 4 | 0 |
| Table 231 — Reason Code | RELATION | 2 | 0 |
| Table 233 — Item Journal Batch | RELATION | 1 | 1 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 1 |
| Table 258 — Transaction Type | RELATION | 3 | 0 |
| Table 259 — Transport Method | RELATION | 3 | 0 |
| Table 27 — Item | RELATION | 17 | 0 |
| Table 270 — Bank Account | RELATION | 2 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 3 | 0 |
| Table 284 — Area | RELATION | 3 | 0 |
| Table 285 — Transaction Specification | RELATION | 3 | 0 |
| Table 289 — Payment Method | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 3 — Payment Terms | RELATION | 4 | 0 |
| Table 308 — No. Series | RELATION | 16 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 15 | 1 |
| Table 349 — Dimension Value | RELATION | 15 | 1 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 4 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 3 | 0 |
| Table 50031 — Penerimaan Barang Header | RELATION | 1 | 1 |
| Table 50071 — General Dimension | RELATION | 1 | 1 |
| Table 5050 — Contact | RELATION | 8 | 0 |
| Table 5071 — Campaign | RELATION | 2 | 0 |
| Table 5092 — Opportunity | RELATION | 2 | 0 |
| Table 5105 — Customer Template | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 3 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 1 |
| Table 5723 — Product Group | RELATION | 1 | 1 |
| Table 5744 — Transfer Shipment Header | RELATION | 1 | 0 |
| Table 5746 — Transfer Receipt Header | RELATION | 1 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 3 | 1 |
| Table 6650 — Return Shipment Header | RELATION | 1 | 0 |
| Table 6660 — Return Receipt Header | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 28 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 2 | 0 |
| Table 7303 — Bin Type | RELATION | 2 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 27 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 2 | 0 |
| Table 82 — Item Journal Template | RELATION | 1 | 1 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 3 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 2 | 0 |
| Table 38 — Purchase Header | SOURCE | 2 | 0 |
| Table 5407 — Prod. Order Component | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | SOURCE | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | SOURCE | 2 | 0 |
| Table 7326 — Whse. Worksheet Line | SOURCE | 2 | 0 |
| Table 7332 — Whse. Internal Put-away Line | SOURCE | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 1 | 0 |
| Table 901 — Assembly Line | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 11 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 18 | 0 |
| Table 112 — Sales Invoice Header | VAR | 13 | 0 |
| Table 113 — Sales Invoice Line | VAR | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 9 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 6 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 9 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 8 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 7 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 1 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 1 |
| Table 130 — Incoming Document | VAR | 4 | 0 |
| Table 14 — Location | VAR | 46 | 0 |
| Table 15 — G/L Account | VAR | 6 | 0 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 5 | 0 |
| Table 18 — Customer | VAR | 19 | 1 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 9 | 0 |
| Table 222 — Ship-to Address | VAR | 5 | 1 |
| Table 224 — Order Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 4 | 0 |
| Table 23 — Vendor | VAR | 14 | 1 |
| Table 230 — Source Code | VAR | 2 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 1 |
| Table 242 — Source Code Setup | VAR | 7 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 7 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 4 | 0 |
| Table 27 — Item | VAR | 33 | 1 |
| Table 270 — Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 2 | 0 |
| Table 3 — Payment Terms | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 7 | 1 |
| Table 309 — No. Series Line | VAR | 10 | 1 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 7 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 5 | 1 |
| Table 313 — Inventory Setup | VAR | 10 | 1 |
| Table 32 — Item Ledger Entry | VAR | 35 | 0 |
| Table 323 — VAT Business Posting Group | VAR | 1 | 1 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 0 |
| Table 336 — Tracking Specification | VAR | 37 | 0 |
| Table 337 — Reservation Entry | VAR | 56 | 1 |
| Table 339 — Item Application Entry | VAR | 4 | 0 |
| Table 352 — Default Dimension | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 76 | 1 |
| Table 37 — Sales Line | VAR | 166 | 0 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 33 | 0 |
| Table 39 — Purchase Line | VAR | 120 | 0 |
| Table 4 — Currency | VAR | 5 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 3 | 0 |
| Table 413 — IC Partner | VAR | 5 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 2 | 0 |
| Table 43 — Purch. Comment Line | VAR | 6 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 7 | 0 |
| Table 454 — Approval Entry | VAR | 6 | 0 |
| Table 46 — Item Register | VAR | 1 | 0 |
| Table 472 — Job Queue Entry | VAR | 2 | 0 |
| Table 480 — Dimension Set Entry | VAR | 1 | 1 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 2 | 1 |
| Table 50032 — Penerimaan Barang Line | VAR | 3 | 1 |
| Table 50033 — Penerimaan Barang Application | VAR | 3 | 1 |
| Table 5050 — Contact | VAR | 16 | 0 |
| Table 5054 — Contact Business Relation | VAR | 17 | 0 |
| Table 5092 — Opportunity | VAR | 5 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 4 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 4 | 0 |
| Table 5405 — Production Order | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 5 | 1 |
| Table 5723 — Product Group | VAR | 3 | 0 |
| Table 5740 — Transfer Header | VAR | 10 | 0 |
| Table 5741 — Transfer Line | VAR | 23 | 0 |
| Table 5742 — Transfer Route | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 7 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 7 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 4 | 0 |
| Table 5765 — Warehouse Request | VAR | 14 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 16 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 26 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 7 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 4 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 4 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 10 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 11 | 0 |
| Table 5813 — Inventory Posting Setup | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 10 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 18 | 0 |
| Table 6508 — Value Entry Relation | VAR | 4 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 5 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 15 | 0 |
| Table 6650 — Return Shipment Header | VAR | 6 | 0 |
| Table 6651 — Return Shipment Line | VAR | 4 | 0 |
| Table 6660 — Return Receipt Header | VAR | 5 | 0 |
| Table 6661 — Return Receipt Line | VAR | 6 | 0 |
| Table 7300 — Zone | VAR | 2 | 0 |
| Table 7301 — Warehouse Employee | VAR | 10 | 1 |
| Table 7302 — Bin Content | VAR | 19 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7307 — Put-away Template Header | VAR | 1 | 0 |
| Table 7308 — Put-away Template Line | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 16 | 0 |
| Table 7312 — Warehouse Entry | VAR | 13 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 23 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 22 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 11 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 30 | 1 |
| Table 7320 — Warehouse Shipment Header | VAR | 8 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 14 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 2 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 3 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 11 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | VAR | 2 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 4 | 0 |
| Table 7354 — Bin | VAR | 12 | 0 |
| Table 7601 — Base Calendar Change | VAR | 1 | 1 |
| Table 780 — Certificate of Supply | VAR | 3 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 80 — Gen. Journal Template | VAR | 1 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 13 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 6 | 0 |
| Table 83 — Item Journal Line | VAR | 35 | 0 |
| Table 9 — Country/Region | VAR | 2 | 1 |
| Table 900 — Assembly Header | VAR | 14 | 0 |
| Table 901 — Assembly Line | VAR | 2 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 7 | 0 |
| Table 91 — User Setup | VAR | 11 | 1 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 99000754 — Work Center | VAR | 2 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 3 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 4 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 7 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 7 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 3 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 4 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 4 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 3 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 1 |
| Table 18 — Customer | WRITE | 1 | 1 |
| Table 246 — Requisition Line | WRITE | 2 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 6 | 0 |
| Table 337 — Reservation Entry | WRITE | 24 | 1 |
| Table 352 — Default Dimension | WRITE | 2 | 1 |
| Table 36 — Sales Header | WRITE | 10 | 1 |
| Table 37 — Sales Line | WRITE | 36 | 1 |
| Table 38 — Purchase Header | WRITE | 3 | 0 |
| Table 39 — Purchase Line | WRITE | 28 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 2 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 4 | 0 |
| Table 44 — Sales Comment Line | WRITE | 5 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 50032 — Penerimaan Barang Line | WRITE | 3 | 1 |
| Table 50033 — Penerimaan Barang Application | WRITE | 3 | 1 |
| Table 5092 — Opportunity | WRITE | 4 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5740 — Transfer Header | WRITE | 2 | 0 |
| Table 5741 — Transfer Line | WRITE | 8 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5746 — Transfer Receipt Header | WRITE | 1 | 0 |
| Table 5747 — Transfer Receipt Line | WRITE | 2 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 3 | 0 |
| Table 5765 — Warehouse Request | WRITE | 14 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 4 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | WRITE | 1 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 10 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 9 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 8 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 3 | 0 |
| Table 6509 — Whse. Item Entry Relation | WRITE | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 6650 — Return Shipment Header | WRITE | 2 | 0 |
| Table 6651 — Return Shipment Line | WRITE | 3 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 10 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | WRITE | 6 | 1 |
| Table 7318 — Posted Whse. Receipt Header | WRITE | 1 | 0 |
| Table 7324 — Whse. Put-away Request | WRITE | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | WRITE | 4 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 83 — Item Journal Line | WRITE | 2 | 1 |
| Table 900 — Assembly Header | WRITE | 2 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 3 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

- `Codeunit 5760.CreatePutAwayDoc` → `Codeunit 7313`: CALL edge targets an object/non-procedure graph node
- `Codeunit 5760.InitSourceDocumentHeader` → `Codeunit 414`: CALL edge targets an object/non-procedure graph node
- `Codeunit 5760.InitSourceDocumentHeader` → `Codeunit 415`: CALL edge targets an object/non-procedure graph node
- `Codeunit 5760.PostSourceDocument` → `Codeunit 5705`: CALL edge targets an object/non-procedure graph node
- `Codeunit 5760.PostSourceDocument` → `Codeunit 80`: CALL edge targets an object/non-procedure graph node
- `Codeunit 5760.PostSourceDocument` → `Codeunit 90`: CALL edge targets an object/non-procedure graph node
- `Codeunit 5760.PostWhseJnlLine` → `Codeunit 7301`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 414.Reopen | CHANGED | Codeunit 414.ReopenATOs | MODIFIED_STANDARD |
| Codeunit 414.Reopen | CHANGED | Codeunit 5771.Reopen | STANDARD_UNCHANGED |
| Codeunit 415.Reopen | CHANGED | Codeunit 5772.Reopen | STANDARD_UNCHANGED |
| Codeunit 5760.Code | CHANGED | Codeunit 5760.CreatePutAwayDoc | MODIFIED_STANDARD |
| Codeunit 5760.Code | CHANGED | Codeunit 5760.GetLocation | MODIFIED_STANDARD |
| Codeunit 5760.Code | CHANGED | Codeunit 5760.GetSourceDocument | MODIFIED_STANDARD |
| Codeunit 5760.Code | CHANGED | Codeunit 5760.InitSourceDocumentLines | MODIFIED_STANDARD |
| Codeunit 5760.Code | CHANGED | Codeunit 5760.MakePreliminaryChecks | MODIFIED_STANDARD |
| Codeunit 5760.Code | CHANGED | Table 14.RequirePutaway | MODIFIED_STANDARD |
| Codeunit 5760.CreatePostedRcptHeader | MODIFIED_STANDARD | Codeunit 5760.Code | CHANGED |
| Codeunit 5760.CreatePutAwayDoc | MODIFIED_STANDARD | Report 7305.SetQuantity | STANDARD_UNCHANGED |
| Codeunit 5760.GetItemUnitOfMeasure2 | MODIFIED_STANDARD | Codeunit 5760.Code | CHANGED |
| Codeunit 5760.GetLocation | MODIFIED_STANDARD | Codeunit 5760.Code | CHANGED |
| Codeunit 5760.InitSourceDocumentHeader | CHANGED | Codeunit 415.IsFromWHSReceipt | ADDED |
| Codeunit 5760.InitSourceDocumentHeader | CHANGED | Table 36.SetHideValidationDialog | MODIFIED_STANDARD |
| Codeunit 5760.InitSourceDocumentHeader | CHANGED | Table 38.SetHideValidationDialog | MODIFIED_STANDARD |
| Codeunit 5760.InitSourceDocumentHeader | CHANGED | Table 5740.CalledFromWarehouse | MODIFIED_STANDARD |
| Codeunit 5760.InsertTempWhseJnlLine | CHANGED | Codeunit 5760.GetItemUnitOfMeasure2 | MODIFIED_STANDARD |
| Codeunit 5760.InsertTempWhseJnlLine | CHANGED | Codeunit 5760.GetLocation | MODIFIED_STANDARD |
| Codeunit 5760.InsertTempWhseJnlLine | CHANGED | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |
| Codeunit 5760.InsertTempWhseJnlLine | CHANGED | Codeunit 7302.CheckWhseJnlLine | MODIFIED_STANDARD |
| Codeunit 5760.InsertTempWhseJnlLine | CHANGED | Codeunit 7302.GetBaseUOM | MODIFIED_STANDARD |
| Codeunit 5760.MakePreliminaryChecks | MODIFIED_STANDARD | Codeunit 11.DateNotAllowed | STANDARD_UNCHANGED |
| Codeunit 5760.PostSourceDocument | CHANGED | Codeunit 5705.SetHideValidationDialog | MODIFIED_STANDARD |
| Codeunit 5760.PostSourceDocument | CHANGED | Codeunit 5705.SetWhseRcptHeader | MODIFIED_STANDARD |
| Codeunit 5760.PostSourceDocument | CHANGED | Codeunit 80.SetWhseRcptHeader | MODIFIED_STANDARD |
| Codeunit 5760.PostSourceDocument | CHANGED | Codeunit 90.SetWhseRcptHeader | MODIFIED_STANDARD |
| Codeunit 5760.PostUpdatePenerimaan | ADDED | Codeunit 5760.Code | CHANGED |
| Codeunit 5760.PostUpdateWhseDocuments | CHANGED | Codeunit 5760.GetLocation | MODIFIED_STANDARD |
| Codeunit 5760.PostUpdateWhseDocuments | CHANGED | Codeunit 5760.PostUpdatePenerimaan | ADDED |
| Codeunit 5760.PostUpdateWhseDocuments | CHANGED | Table 7316.GetHeaderStatus | MODIFIED_STANDARD |
| Codeunit 5760.PostUpdateWhseDocuments | CHANGED | Table 7317.GetLineStatus | MODIFIED_STANDARD |
| Codeunit 5760.PostWhseJnlLine | MODIFIED_STANDARD | Codeunit 5760.InsertTempWhseJnlLine | CHANGED |
| Report 7305.GetBinContentAvailableQtyBase | STANDARD_UNCHANGED | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |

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
