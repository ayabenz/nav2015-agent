# NAV Business Process: Codeunit 7311

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 7311`
- Maximum call depth: `5`
- Procedures discovered: `27`
- CALL edges: `43`
- Procedures with condition analysis: `27`
- Table metadata loaded: `136`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 27 |
| Call edges | 43 |
| Tables referenced | 136 |
| Unresolved call targets | 0 |
| Table usage DELETE | 6 |
| Table usage DELETEALL | 33 |
| Table usage INSERT | 23 |
| Table usage MODIFY | 21 |
| Table usage MODIFYALL | 2 |
| Table usage READ | 860 |
| Table usage REF | 163 |
| Table usage RELATION | 105 |
| Table usage VALIDATE | 34 |
| Table usage VAR | 354 |
| Table usage WRITE | 85 |
| Source effect error | 2 |
| Source effect exit | 46 |
| Source effect record_calculation | 2 |
| Source effect record_filter | 100 |
| Source effect record_lookup | 11 |
| Source effect record_validation | 15 |
| Source effect record_write | 10 |

## 3. Procedure call paths

### Codeunit 7311.CreateWhseWkshLine

- Depth: 0
- Call path: Codeunit 7311.CreateWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7311.FindLastWhseWkshLine

- Depth: 0
- Call path: Codeunit 7311.FindLastWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:382` — `WhseWkshLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:386` — `WhseWkshLine.SETRANGE("Worksheet Template Name",WkshTemplateName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:387` — `WhseWkshLine.SETRANGE(Name,WkshName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:388` — `WhseWkshLine.SETRANGE("Location Code",LocationCode);`

---

### Codeunit 7311.FromAssemblyLine

- Depth: 0
- Call path: Codeunit 7311.FromAssemblyLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:179-181` — `WITH AssemblyLine DO BEGIN
        IF WhseWkshLineForAsmLineExists(AssemblyLine) THEN
          EXIT;`
- **exit** — IF (CreateWhseWkshLine(WhseWkshLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:192` — `EXIT(TRUE);`

---

### Codeunit 7311.FromAssemblyLineInATOWhseShpt

- Depth: 0
- Call path: Codeunit 7311.FromAssemblyLineInATOWhseShpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:199` — `WhseShptLine.TESTFIELD("Assemble to Order",TRUE);`
- **exit** — IF (WhseWkshLineForAsmLineExists(AssemblyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:202` — `EXIT;`
- **exit** — IF (CreateWhseWkshLine(WhseWkshLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:207` — `EXIT(TRUE);`

---

### Codeunit 7311.FromProdOrderCompLine

- Depth: 0
- Call path: Codeunit 7311.FromProdOrderCompLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | READ | 7 |
| Table 7354 | READ | 1 |
| Table 5407 | REF | 2 |
| Table 7326 | VALIDATE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:130-132` — `WITH ProdOrderCompLine DO BEGIN
        WhseWkshLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:133` — `WhseWkshLine.SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:134` — `WhseWkshLine.SETRANGE("Source Subtype",Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:135` — `WhseWkshLine.SETRANGE("Source No.","Prod. Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:136` — `WhseWkshLine.SETRANGE("Source Line No.","Prod. Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:137` — `WhseWkshLine.SETRANGE("Source Subline No.","Line No.");`
- **exit** — IF (WhseWkshLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:139` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:164` — `WhseWkshLine.VALIDATE(Quantity,"Expected Quantity");`
- **record_lookup** — IF (("Location Code" <> '') AND (ToBinCode <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:167` — `Bin.GET(LocationCode,ToBinCode);`
- **exit** — IF (CreateWhseWkshLine(WhseWkshLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:172` — `EXIT(TRUE);`

---

### Codeunit 7311.FromWhseInternalPickLine

- Depth: 0
- Call path: Codeunit 7311.FromWhseInternalPickLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | READ | 5 |
| Table 7326 | VALIDATE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:89-91` — `WITH WhseInternalPickLine DO BEGIN
        WhseWkshLine.SETCURRENTKEY(
          "Whse. Document Type","Whse. Document No.","Whse. Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:92` — `WhseWkshLine.SETRANGE("Whse. Document Type",WhseWkshLine."Whse. Document Type"::"Internal Pick");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:93` — `WhseWkshLine.SETRANGE("Whse. Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:94` — `WhseWkshLine.SETRANGE("Whse. Document Line No.","Line No.");`
- **exit** — IF (WhseWkshLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:96` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:113` — `WhseWkshLine.VALIDATE(Quantity,Quantity);`
- **exit** — IF (CreateWhseWkshLine(WhseWkshLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:122` — `EXIT(TRUE);`

---

### Codeunit 7311.FromWhseInternalPutawayLine

- Depth: 0
- Call path: Codeunit 7311.FromWhseInternalPutawayLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | READ | 5 |
| Table 7326 | VALIDATE | 2 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:318-320` — `WITH WhseInternalPutawayLine DO BEGIN
        IF "Qty. Put Away" = Quantity THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:322-323` — `WhseWkshLine.SETCURRENTKEY(
          "Whse. Document Type","Whse. Document No.","Whse. Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:324-325` — `WhseWkshLine.SETRANGE(
          "Whse. Document Type",WhseWkshLine."Whse. Document Type"::"Internal Put-away");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:326` — `WhseWkshLine.SETRANGE("Whse. Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:327` — `WhseWkshLine.SETRANGE("Whse. Document Line No.","Line No.");`
- **exit** — IF (WhseWkshLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:329` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:343` — `WhseWkshLine.VALIDATE(Quantity,Quantity);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:344` — `WhseWkshLine.VALIDATE("Qty. Handled","Qty. Put Away" + "Put-away Qty.");`
- **exit** — IF (CreateWhseWkshLine(WhseWkshLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:355` — `EXIT(TRUE);`

---

### Codeunit 7311.FromWhseRcptLine

- Depth: 0
- Call path: Codeunit 7311.FromWhseRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | READ | 5 |
| Table 7326 | VALIDATE | 2 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:269-271` — `WITH PostedWhseRcptLine DO BEGIN
        IF "Qty. Put Away" = Quantity THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:273-274` — `WhseWkshLine.SETCURRENTKEY(
          "Whse. Document Type","Whse. Document No.","Whse. Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:275-276` — `WhseWkshLine.SETRANGE(
          "Whse. Document Type",WhseWkshLine."Whse. Document Type"::Receipt);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:277` — `WhseWkshLine.SETRANGE("Whse. Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:278` — `WhseWkshLine.SETRANGE("Whse. Document Line No.","Line No.");`
- **exit** — IF (WhseWkshLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:280` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:299` — `WhseWkshLine.VALIDATE(Quantity,Quantity);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:300` — `WhseWkshLine.VALIDATE("Qty. Handled","Qty. Put Away" + "Put-away Qty.");`
- **exit** — IF (CreateWhseWkshLine(WhseWkshLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:311` — `EXIT(TRUE);`

---

### Codeunit 7311.FromWhseShptLine

- Depth: 0
- Call path: Codeunit 7311.FromWhseShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (CreateWhseWkshLine(WhseWkshLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:27` — `EXIT(TRUE);`

---

### Codeunit 7311.TransferAllButWhseDocDetailsFromAssemblyLine

- Depth: 0
- Call path: Codeunit 7311.TransferAllButWhseDocDetailsFromAssemblyLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 7354 | READ | 1 |
| Table 901 | REF | 1 |
| Table 7326 | VALIDATE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:252` — `Location.GET("Location Code");`
- **record_validation** — IF (Location."Require Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:254` — `WhseWkshLine.VALIDATE(Quantity,Quantity)`
- **record_validation** — IF (Location."Require Shipment") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:256` — `WhseWkshLine.VALIDATE(Quantity,"Quantity to Consume");`
- **record_lookup** — IF (("Location Code" <> '') AND ("Bin Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:259` — `Bin.GET("Location Code","Bin Code");`

---

### Codeunit 7311.TransferFromWhseShptLine

- Depth: 0
- Call path: Codeunit 7311.TransferFromWhseShptLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | READ | 1 |
| Table 7326 | READ | 5 |
| Table 7326 | VALIDATE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:34-36` — `WITH WhseShptLine DO BEGIN
        WhseWkshLine.SETCURRENTKEY(
          "Whse. Document Type","Whse. Document No.","Whse. Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:37` — `WhseWkshLine.SETRANGE("Whse. Document Type",WhseWkshLine."Whse. Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:38` — `WhseWkshLine.SETRANGE("Whse. Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:39` — `WhseWkshLine.SETRANGE("Whse. Document Line No.","Line No.");`
- **exit** — IF (WhseWkshLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:41` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:44` — `WhseShptHeader.GET("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:65` — `WhseWkshLine.VALIDATE(Quantity,Quantity);`

---

### Codeunit 7311.WhseWkshLineForAsmLineExists

- Depth: 0
- Call path: Codeunit 7311.WhseWkshLineForAsmLineExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | READ | 7 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:214-215` — `WhseWkshLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:216` — `WhseWkshLine.SETRANGE("Source Type",DATABASE::"Assembly Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:217` — `WhseWkshLine.SETRANGE("Source Subtype",AssemblyLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:218` — `WhseWkshLine.SETRANGE("Source No.",AssemblyLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:219` — `WhseWkshLine.SETRANGE("Source Line No.",AssemblyLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:220` — `WhseWkshLine.SETRANGE("Source Subline No.",0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7311.txt:221` — `EXIT(NOT WhseWkshLine.ISEMPTY);`

---

### Codeunit 5775.GetSourceDocument

- Depth: 1
- Call path: Codeunit 7311.FromProdOrderCompLine → Codeunit 5775.GetSourceDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:28` — `EXIT(SourceDocument::"S. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:30` — `EXIT(SourceDocument::"S. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:32` — `EXIT(SourceDocument::"S. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:34` — `EXIT(SourceDocument::"S. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:39` — `EXIT(SourceDocument::"P. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:41` — `EXIT(SourceDocument::"P. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:43` — `EXIT(SourceDocument::"P. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:45` — `EXIT(SourceDocument::"P. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:48` — `EXIT(SourceDocument::"Serv. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:50` — `EXIT(SourceDocument::"Prod. Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:52` — `EXIT(SourceDocument::"Assembly Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:54` — `EXIT(SourceDocument::"Assembly Order");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:58` — `EXIT(SourceDocument::"Outb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:60` — `EXIT(SourceDocument::"Inb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:65` — `EXIT(SourceDocument::"Item Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:67` — `EXIT(SourceDocument::"Reclass. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:69` — `EXIT(SourceDocument::"Phys. Invt. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:71` — `EXIT(SourceDocument::"Consumption Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:73` — `EXIT(SourceDocument::"Output Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:76` — `EXIT(SourceDocument::"Job Jnl.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5775.txt:78` — `ERROR(Text000);`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 1
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.CheckWhseItemTrkgSetup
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
  - Evidence: `Codeunit6500.txt:1859` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1862` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **error** — IF (NOT (SNRequired OR LNRequired) AND ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1867` — `ERROR(Text005,Item.FIELDCAPTION("No."),ItemNo);`

---

### Codeunit 6500.InitTrackingSpecification

- Depth: 1
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | INSERT | 1 |
| Table 6550 | MODIFY | 1 |
| Table 6550 | READ | 11 |
| Table 7319 | READ | 3 |
| Table 5407 | REF | 3 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 901 | REF | 2 |
| Table 6550 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1402-1404` — `WITH WhseWkshLine DO BEGIN
        IF "Whse. Document Type" = "Whse. Document Type"::Receipt THEN BEGIN
          PostedWhseReceiptLine.SETRANGE("No.","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1411-1412` — `WhseItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1414` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1416` — `WhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1417` — `WhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1418` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1419` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1421` — `WhseItemTrkgLine.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1422` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1429` — `WhseItemTrkgLine.MODIFY;`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN → IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1432` — `TempWhseItemTrkgLine.INSERT;`

---

### Table 27.ItemSKUGet

- Depth: 1
- Call path: Codeunit 7311.CreateWhseWkshLine → Table 27.ItemSKUGet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

---

### Table 7326.SetHideValidationDialog

- Depth: 1
- Call path: Codeunit 7311.FromProdOrderCompLine → Table 7326.SetHideValidationDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5775.GetSourceType

- Depth: 2
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 5775.GetSourceType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 7332 | REF | 1 |
| Table 7334 | REF | 1 |
| Table 901 | REF | 1 |

---

### Codeunit 6500.CalcWhseItemTrkgLine

- Depth: 2
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CalcWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 7326 | REF | 1 |
| Table 7332 | REF | 1 |
| Table 7334 | REF | 1 |
| Table 901 | REF | 1 |
| Table 6550 | VALIDATE | 3 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1624` — `WhseItemTrkgLine.CALCFIELDS("Put-away Qty. (Base)","Pick Qty. (Base)");`
- **record_validation** — IF (NOT Registering) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1632-1633` — `WhseItemTrkgLine.VALIDATE("Quantity Handled (Base)",
          WhseActivQtyBase + WhseItemTrkgLine."Qty. Registered (Base)")`
- **record_validation** — IF (NOT Registering) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1635-1636` — `WhseItemTrkgLine.VALIDATE("Quantity Handled (Base)",
          WhseItemTrkgLine."Qty. Registered (Base)");`
- **record_validation** — IF (WhseItemTrkgLine."Quantity (Base)" >= WhseItemTrkgLine."Quantity Handled (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1639-1640` — `WhseItemTrkgLine.VALIDATE("Qty. to Handle (Base)",
          WhseItemTrkgLine."Quantity (Base)" - WhseItemTrkgLine."Quantity Handled (Base)");`

---

### Codeunit 6500.CheckWhseItemTrkg

- Depth: 2
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CheckWhseItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | DELETE | 2 |
| Table 6550 | INSERT | 1 |
| Table 337 | READ | 11 |
| Table 6550 | READ | 15 |
| Table 5407 | REF | 3 |
| Table 6550 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2176-2178` — `SourceItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2179` — `SourceItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2180` — `SourceItemTrkgLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2181` — `SourceItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2182` — `SourceItemTrkgLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2184` — `SourceItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2185` — `SourceItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2187` — `SourceItemTrkgLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2188` — `SourceItemTrkgLine.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — IF (SourceItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2191-2196` — `REPEAT
            IF (SourceItemTrkgLine."Serial No." <> '') OR
               (SourceItemTrkgLine."Lot No." <> '')
            THEN BEGIN
              TempWhseItemTrkgLine.SETCURRENTKEY(
                "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2197` — `TempWhseItemTrkgLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2198` — `TempWhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2199` — `TempWhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2200` — `TempWhseItemTrkgLine.SETRANGE("Serial No.",SourceItemTrkgLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2201` — `TempWhseItemTrkgLine.SETRANGE("Lot No.",SourceItemTrkgLine."Lot No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2203` — `TempWhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2204` — `TempWhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2206` — `TempWhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2207` — `TempWhseItemTrkgLine.SETRANGE("Source Prod. Order Line",0);`
- **record_write** — IF (TempWhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2211` — `TempWhseItemTrkgLine.DELETE`
- **record_write** — IF (TempWhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2240` — `WhseItemTrackingLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2245` — `TempWhseItemTrkgLine.RESET;`
- **record_lookup** — IF (TempWhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2247-2252` — `REPEAT
            IF ((TempWhseItemTrkgLine."Serial No." <> '') OR
                (TempWhseItemTrkgLine."Lot No." <> '')) AND
               (TempWhseItemTrkgLine."Quantity Handled (Base)" = 0)
            THEN BEGIN
              WhseItemTrackingLine.GET(TempWhseItemTrkgLine."Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2253` — `WhseItemTrackingLine.DELETE;`

---

### Codeunit 6500.CreateWhseItemTrkgBatch

- Depth: 2
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CreateWhseItemTrkgBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 11 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1505-1508` — `WITH WhseWkshLine DO BEGIN
        SourceItemTrackingLine.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1509` — `SourceItemTrackingLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1510` — `SourceItemTrackingLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1511` — `SourceItemTrackingLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1512` — `SourceItemTrackingLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1516` — `SourceItemTrackingLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1517` — `SourceItemTrackingLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1520` — `SourceItemTrackingLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1521` — `SourceItemTrackingLine.SETRANGE("Source Prod. Order Line",0);`

---

### Codeunit 6500.CreateWhseItemTrkgForReceipt

- Depth: 2
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CreateWhseItemTrkgForReceipt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | INSERT | 1 |
| Table 32 | READ | 1 |
| Table 6509 | READ | 7 |
| Table 6550 | READ | 1 |
| Table 7319 | REF | 2 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1458-1459` — `WITH WhseWkshLine DO BEGIN
        WhseItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1463-1464` — `WhseItemEntryRelation.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1465` — `WhseItemEntryRelation.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1466` — `WhseItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Whse. Receipt Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1467` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1468` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1482` — `ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1492` — `WhseItemTrackingLine.INSERT;`

---

### Codeunit 6500.InsertWhseItemTrkgLines

- Depth: 2
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.InsertWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | DELETEALL | 1 |
| Table 6550 | INSERT | 1 |
| Table 6550 | MODIFY | 1 |
| Table 32 | READ | 1 |
| Table 6509 | READ | 7 |
| Table 6550 | READ | 10 |
| Table 6550 | VALIDATE | 2 |
| Table 6550 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1701-1702` — `WITH PostedWhseReceiptLine DO BEGIN
        WhseItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1703-1704` — `WhseItemEntryRelation.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1705` — `WhseItemEntryRelation.SETRANGE("Source ID","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1706` — `WhseItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1707` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1708` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.","Line No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1710` — `WhseItemTrkgLine.SETCURRENTKEY("Source ID","Source Type","Source Subtype");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1711` — `WhseItemTrkgLine.SETRANGE("Source ID","No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1712` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1713` — `WhseItemTrkgLine.SETRANGE("Source Subtype",0);`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1714` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Line No.");`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1715` — `WhseItemTrkgLine.DELETEALL;`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1716` — `WhseItemTrkgLine.SETCURRENTKEY("Serial No.","Lot No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1717-1718` — `REPEAT
            WhseItemTrkgLine.SETRANGE("Serial No.",WhseItemEntryRelation."Serial No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1719` — `WhseItemTrkgLine.SETRANGE("Lot No.",WhseItemEntryRelation."Lot No.");`
- **record_lookup** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1720` — `ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1744` — `WhseItemTrkgLine.VALIDATE("Quantity (Base)",ItemLedgEntry.Quantity);`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1745` — `WhseItemTrkgLine.INSERT;`
- **record_validation** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1747` — `WhseItemTrkgLine.VALIDATE("Quantity (Base)",WhseItemTrkgLine."Quantity (Base)" + ItemLedgEntry.Quantity);`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1750` — `WhseItemTrkgLine.MODIFY;`

---

### Codeunit 6500.CreateWhseItemTrkgForResEntry

- Depth: 3
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CreateWhseItemTrkgBatch → Codeunit 6500.CreateWhseItemTrkgForResEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | INSERT | 1 |
| Table 6550 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 7319 | REF | 2 |
| Table 7321 | REF | 2 |
| Table 901 | REF | 2 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::Reservation) OR
              IsResEntryReservedAgainstInventory(SourceItemTrackingLine))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1541` — `EXIT;`
- **exit** — IF ((SourceItemTrackingLine."Serial No." = '') AND
         (SourceItemTrackingLine."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1546` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1601` — `WhseItemTrackingLine.INSERT;`

---

### Codeunit 6500.RegisteredPutAwayQtyBase

- Depth: 3
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.InsertWhseItemTrkgLines → Codeunit 6500.RegisteredPutAwayQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5773 | READ | 10 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1761-1762` — `WITH PostedWhseReceiptLine DO BEGIN
        RegisteredWhseActivityLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1763-1765` — `RegisteredWhseActivityLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",
          "Whse. Document No.","Serial No.","Lot No.","Action Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1766` — `RegisteredWhseActivityLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1767` — `RegisteredWhseActivityLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1768` — `RegisteredWhseActivityLine.SETRANGE("Source No.","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1769` — `RegisteredWhseActivityLine.SETRANGE("Source Line No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1770` — `RegisteredWhseActivityLine.SETRANGE("Whse. Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1771` — `RegisteredWhseActivityLine.SETRANGE("Serial No.",WhseItemEntryRelation."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1772` — `RegisteredWhseActivityLine.SETRANGE("Lot No.",WhseItemEntryRelation."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1773` — `RegisteredWhseActivityLine.SETRANGE("Action Type",RegisteredWhseActivityLine."Action Type"::Take);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1774` — `RegisteredWhseActivityLine.CALCSUMS("Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1777` — `EXIT(RegisteredWhseActivityLine."Qty. (Base)");`

---

### Codeunit 6500.IsResEntryReservedAgainstInventory

- Depth: 4
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CreateWhseItemTrkgBatch → Codeunit 6500.CreateWhseItemTrkgForResEntry → Codeunit 6500.IsResEntryReservedAgainstInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF ((ReservationEntry."Reservation Status" <> ReservationEntry."Reservation Status"::Reservation) OR
         ReservationEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:450` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:452` — `ReservationEntry2.GET(ReservationEntry."Entry No.",NOT ReservationEntry.Positive);`
- **exit** — IF (ReservationEntry2."Source Type" = DATABASE::"Item Ledger Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:454` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:456` — `EXIT(IsResEntryReservedAgainstATO(ReservationEntry));`

---

### Codeunit 6500.IsResEntryReservedAgainstATO

- Depth: 5
- Call path: Codeunit 7311.CreateWhseWkshLine → Codeunit 6500.InitTrackingSpecification → Codeunit 6500.CreateWhseItemTrkgBatch → Codeunit 6500.CreateWhseItemTrkgForResEntry → Codeunit 6500.IsResEntryReservedAgainstInventory → Codeunit 6500.IsResEntryReservedAgainstATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |
| Table 900 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF ((ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR
         (ReservationEntry."Source Subtype" <> SalesLine."Document Type"::Order) OR
         (NOT SalesLine.GET(ReservationEntry."Source Subtype",ReservationEntry."Source ID",ReservationEntry."Source Ref. No.")) OR
         (NOT AssembleToOrderLink.AsmExistsForSalesLine(SalesLine))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:470` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:472` — `ReservationEntry2.GET(ReservationEntry."Entry No.",NOT ReservationEntry.Positive);`
- **exit** — IF ((ReservationEntry2."Source Type" <> DATABASE::"Assembly Header") OR
         (ReservationEntry2."Source Subtype" <> AssembleToOrderLink."Assembly Document Type") OR
         (ReservationEntry2."Source ID" <> AssembleToOrderLink."Assembly Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:477` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:479` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 7311.CreateWhseWkshLine

IF condition: INSERT
- Source: Codeunit7311.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired OR LNRequired
- Source: Codeunit7311.txt:374
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (INSERT) = True
    - SNRequired := FALSE (source line 373)
    - LNRequired := FALSE (source line 373)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.FindLastWhseWkshLine

IF condition: WhseWkshLine.FINDLAST
- Source: Codeunit7311.txt:390
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.FromAssemblyLine

IF condition: CreateWhseWkshLine(WhseWkshLine)
- Source: Codeunit7311.txt:191
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.FromAssemblyLineInATOWhseShpt

IF condition: WhseWkshLineForAsmLineExists(AssemblyLine)
- Source: Codeunit7311.txt:201
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AssemblyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseWkshLine(WhseWkshLine)
- Source: Codeunit7311.txt:206
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLineForAsmLineExists(AssemblyLine)) = True
    - Unresolved incoming values: WhseWkshLine
  - Incoming path 2: IF (WhseWkshLineForAsmLineExists(AssemblyLine)) = False
    - Unresolved incoming values: WhseWkshLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.FromProdOrderCompLine

IF condition: WhseWkshLine.FINDFIRST
- Source: Codeunit7311.txt:138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Location Code" <> '') AND (ToBinCode <> '')
- Source: Codeunit7311.txt:166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: ToBinCode
  - Incoming path 2: IF (WhseWkshLine.FINDFIRST) = False
    - Unresolved incoming values: ToBinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseWkshLine(WhseWkshLine)
- Source: Codeunit7311.txt:171
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLine.FINDFIRST) = True -> IF (("Location Code" <> '') AND (ToBinCode <> '')) = True
    - Unresolved incoming values: WhseWkshLine
  - Incoming path 2: IF (WhseWkshLine.FINDFIRST) = False -> IF (("Location Code" <> '') AND (ToBinCode <> '')) = True
    - Unresolved incoming values: WhseWkshLine
  - Incoming path 3: IF (WhseWkshLine.FINDFIRST) = True -> IF (("Location Code" <> '') AND (ToBinCode <> '')) = False
    - Unresolved incoming values: WhseWkshLine
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.FromWhseInternalPickLine

IF condition: WhseWkshLine.FINDFIRST
- Source: Codeunit7311.txt:95
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseWkshLine(WhseWkshLine)
- Source: Codeunit7311.txt:121
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine
  - Incoming path 2: IF (WhseWkshLine.FINDFIRST) = False
    - Unresolved incoming values: WhseWkshLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.FromWhseInternalPutawayLine

IF condition: WhseWkshLine.FINDFIRST
- Source: Codeunit7311.txt:328
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseWkshLine(WhseWkshLine)
- Source: Codeunit7311.txt:354
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine
  - Incoming path 2: IF (WhseWkshLine.FINDFIRST) = False
    - Unresolved incoming values: WhseWkshLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.FromWhseRcptLine

IF condition: WhseWkshLine.FINDFIRST
- Source: Codeunit7311.txt:279
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseWkshLine(WhseWkshLine)
- Source: Codeunit7311.txt:310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine
  - Incoming path 2: IF (WhseWkshLine.FINDFIRST) = False
    - Unresolved incoming values: WhseWkshLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.FromWhseShptLine

IF condition: CreateWhseWkshLine(WhseWkshLine)
- Source: Codeunit7311.txt:26
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.TransferAllButWhseDocDetailsFromAssemblyLine

IF condition: Location."Require Shipment"
- Source: Codeunit7311.txt:253
- Table field references:
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Require Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Location Code" <> '') AND ("Bin Code" <> '')
- Source: Codeunit7311.txt:258
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Require Shipment") = True
  - Incoming path 2: IF (Location."Require Shipment") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7311.TransferFromWhseShptLine

IF condition: WhseWkshLine.FIND('-')
- Source: Codeunit7311.txt:40
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptHeader."Shipment Date" = 0D
- Source: Codeunit7311.txt:71
- Table field references:
  - WhseShptHeader -> Table 7320 (Warehouse Shipment Header).Shipment Date [Field 45, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseWkshLine.FIND('-')) = True
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
  - Incoming path 2: IF (WhseWkshLine.FIND('-')) = False
    - Unresolved incoming values: WhseShptHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5775.GetSourceDocument

CASE condition: SourceType
- Source: Codeunit5775.txt:24
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:26
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:37
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:56
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: Codeunit5775.txt:63
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CheckWhseItemTrkgSetup

IF condition: Item."No." <> ItemNo
- Source: Codeunit6500.txt:1858
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit6500.txt:1860
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: Codeunit6500.txt:1861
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
- Source: Codeunit6500.txt:1866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 3: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = False
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InitTrackingSpecification

IF condition: PostedWhseReceiptLine.FINDSET
- Source: Codeunit6500.txt:1405
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedWhseReceiptLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:1415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False
    - SourceType := WhseManagement.GetSourceType(WhseWkshLine) (source line 1401)
      - Upstream WhseWkshLine has no tracked assignment on this path
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:1426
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
- Source: Codeunit6500.txt:1430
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
- Source: Codeunit6500.txt:1435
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
- Source: Codeunit6500.txt:1438
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 27.ItemSKUGet

IF condition: Item.GET("No.")
- Source: Table27.txt:2194
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU.GET(LocationCode,Item."No.",VariantCode)
- Source: Table27.txt:2195
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET("No.")) = True
    - Unresolved incoming values: LocationCode, Item."No.", VariantCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CalcWhseItemTrkgLine

CASE condition: WhseItemTrkgLine."Source Type"
- Source: Codeunit6500.txt:1608
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Put-away Qty. (Base)" > 0
- Source: Codeunit6500.txt:1626
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Put-away Qty. (Base) [Field 92, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Pick Qty. (Base)" > 0
- Source: Codeunit6500.txt:1628
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Pick Qty. (Base) [Field 93, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Registering
- Source: Codeunit6500.txt:1631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Quantity (Base)" >= WhseItemTrkgLine."Quantity Handled (Base)"
- Source: Codeunit6500.txt:1638
- Table field references:
  - WhseItemTrkgLine.Quantity (Base) Quantity Handled (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CheckWhseItemTrkg

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:2183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:2190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceItemTrkgLine.FINDSET
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: SourceItemTrkgLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:2202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False
    - Unresolved incoming values: DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FINDFIRST
- Source: Codeunit6500.txt:2210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:2224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. (Base)" = "Qty. to Handle (Base)"
- Source: Codeunit6500.txt:2236
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:2246
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgBatch

CASE condition: SourceType
- Source: Codeunit6500.txt:1513
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceItemTrackingLine.FINDSET
- Source: Codeunit6500.txt:1524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: SourceItemTrackingLine.FINDSET
  - Incoming path 2: CASE SourceType unmatched
    - Unresolved incoming values: SourceItemTrackingLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgForReceipt

IF condition: WhseItemTrackingLine.FINDLAST
- Source: Codeunit6500.txt:1460
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:1469
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (WhseItemTrackingLine.FINDLAST) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. (Base)" = "Qty. to Handle (Base)"
- Source: Codeunit6500.txt:1488
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrackingLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = True
  - Incoming path 2: IF (WhseItemTrackingLine.FINDLAST) = False -> IF (WhseItemEntryRelation.FINDSET) = True
  - Incoming path 3: IF (WhseItemTrackingLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InsertWhseItemTrkgLines

IF condition: WhseItemTrkgLine.FINDLAST
- Source: Codeunit6500.txt:1696
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:1709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDLAST) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (WhseItemTrkgLine.FINDLAST) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseItemTrkgLine.FINDFIRST
- Source: Codeunit6500.txt:1723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF (WhseItemTrkgLine.FINDLAST) = False -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgForResEntry

IF condition: NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::Reservation) OR               IsResEntryReservedAgainstInventory(SourceItemTrackingLine))
- Source: Codeunit6500.txt:1538
- Table field references:
  - SourceItemTrackingLine -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceItemTrackingLine."Reservation Status", SourceItemTrackingLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')
- Source: Codeunit6500.txt:1543
- Table field references:
  - SourceItemTrackingLine -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
  - SourceItemTrackingLine -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True
    - Unresolved incoming values: SourceItemTrackingLine."Serial No.", SourceItemTrackingLine."Lot No."
  - Incoming path 2: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = False
    - Unresolved incoming values: SourceItemTrackingLine."Serial No.", SourceItemTrackingLine."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrackingLine.FINDLAST
- Source: Codeunit6500.txt:1550
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = True
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
  - Incoming path 2: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = False -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = True
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
  - Incoming path 3: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = False
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshLine."Qty. (Base)" = WhseWkshLine."Qty. to Handle (Base)"
- Source: Codeunit6500.txt:1597
- Table field references:
  - WhseWkshLine.Qty. (Base) Qty. to Handle (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = True -> IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseWkshLine."Qty. (Base)", WhseWkshLine."Qty. to Handle (Base)"
  - Incoming path 2: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = False -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = True -> IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseWkshLine."Qty. (Base)", WhseWkshLine."Qty. to Handle (Base)"
  - Incoming path 3: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = False -> IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseWkshLine."Qty. (Base)", WhseWkshLine."Qty. to Handle (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsResEntryReservedAgainstInventory

IF condition: (ReservationEntry."Reservation Status" <> ReservationEntry."Reservation Status"::Reservation) OR          ReservationEntry.Positive
- Source: Codeunit6500.txt:447
- Table field references:
  - ReservationEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
  - ReservationEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservationEntry."Reservation Status", ReservationEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry2."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit6500.txt:453
- Table field references:
  - ReservationEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ReservationEntry."Reservation Status" <> ReservationEntry."Reservation Status"::Reservation) OR   …) = True
    - Unresolved incoming values: ReservationEntry2."Source Type", DATABASE
  - Incoming path 2: IF ((ReservationEntry."Reservation Status" <> ReservationEntry."Reservation Status"::Reservation) OR   …) = False
    - Unresolved incoming values: ReservationEntry2."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsResEntryReservedAgainstATO

IF condition: (ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR          (ReservationEntry."Source Subtype" <> SalesLine."Document Type"::Order) OR          (NOT SalesLine.GET(ReservationEntry."Source Subtype",ReservationEntry."Source ID",Re…
- Source: Codeunit6500.txt:465
- Table field references:
  - ReservationEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservationEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - ReservationEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservationEntry -> Table 337 (Reservation Entry).Source Ref. No. [Field 15, Integer]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservationEntry."Source Type", DATABASE, ReservationEntry."Source Subtype", SalesLine."Document Type", ReservationEntry."Source ID", ReservationEntry."Source Ref. No.", SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservationEntry2."Source Type" <> DATABASE::"Assembly Header") OR          (ReservationEntry2."Source Subtype" <> AssembleToOrderLink."Assembly Document Type") OR          (ReservationEntry2."Source ID" <> AssembleToOrderLink."Assembly D…
- Source: Codeunit6500.txt:473
- Table field references:
  - ReservationEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservationEntry2 -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - AssembleToOrderLink -> Table 904 (Assemble-to-Order Link).Assembly Document Type [Field 1, Option]
  - ReservationEntry2 -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - AssembleToOrderLink -> Table 904 (Assemble-to-Order Link).Assembly Document No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR          (ReservationEntry."Source Su…) = True
    - Unresolved incoming values: ReservationEntry2."Source Type", DATABASE, ReservationEntry2."Source Subtype", AssembleToOrderLink."Assembly Document Type", ReservationEntry2."Source ID", AssembleToOrderLink."Assembly Document No."
  - Incoming path 2: IF ((ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR          (ReservationEntry."Source Su…) = False
    - Unresolved incoming values: ReservationEntry2."Source Type", DATABASE, ReservationEntry2."Source Subtype", AssembleToOrderLink."Assembly Document Type", ReservationEntry2."Source ID", AssembleToOrderLink."Assembly Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 337 — Reservation Entry | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 1 |
| Table 50017 — P2B Item | DELETE | 2 | 1 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 279 — Extended Text Header | DELETEALL | 1 | 0 |
| Table 30 — Item Translation | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 460 — Purchase Prepayment % | DELETEALL | 1 | 0 |
| Table 5401 — Item Variant | DELETEALL | 1 | 0 |
| Table 5404 — Item Unit of Measure | DELETEALL | 1 | 0 |
| Table 5700 — Stockkeeping Unit | DELETEALL | 1 | 0 |
| Table 5715 — Item Substitution | DELETEALL | 2 | 0 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5945 — Troubleshooting Setup | DELETEALL | 1 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 7012 — Purchase Price | DELETEALL | 1 | 0 |
| Table 7014 — Purchase Line Discount | DELETEALL | 1 | 0 |
| Table 7134 — Item Budget Entry | DELETEALL | 1 | 0 |
| Table 7154 — Item Analysis View Entry | DELETEALL | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7704 — Item Identifier | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 90 — BOM Component | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 99 — Item Vendor | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 1 | 0 |
| Table 99000850 — Planning Assignment | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 6 | 0 |
| Table 352 — Default Dimension | INSERT | 3 | 1 |
| Table 50017 — P2B Item | INSERT | 2 | 1 |
| Table 5404 — Item Unit of Measure | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 7327 — Whse. Worksheet Name | INSERT | 1 | 0 |
| Table 7328 — Whse. Worksheet Template | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | MODIFY | 6 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 1 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 50017 — P2B Item | MODIFY | 1 | 1 |
| Table 5718 — Nonstock Item | MODIFY | 1 | 0 |
| Table 5767 — Warehouse Activity Line | MODIFY | 1 | 0 |
| Table 5940 — Service Item | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 5941 — Service Item Component | MODIFYALL | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 4 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 14 — Location | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 4 | 0 |
| Table 27 — Item | READ | 23 | 1 |
| Table 279 — Extended Text Header | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 69 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 37 | 0 |
| Table 337 — Reservation Entry | READ | 116 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 348 — Dimension | READ | 3 | 1 |
| Table 352 — Default Dimension | READ | 4 | 1 |
| Table 36 — Sales Header | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 12 | 0 |
| Table 39 — Purchase Line | READ | 15 | 0 |
| Table 459 — Sales Prepayment % | READ | 1 | 0 |
| Table 460 — Purchase Prepayment % | READ | 1 | 0 |
| Table 50017 — P2B Item | READ | 3 | 1 |
| Table 50076 — Brand | READ | 1 | 1 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5404 — Item Unit of Measure | READ | 6 | 0 |
| Table 5406 — Prod. Order Line | READ | 5 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5715 — Item Substitution | READ | 4 | 0 |
| Table 5717 — Item Cross Reference | READ | 1 | 0 |
| Table 5718 — Nonstock Item | READ | 3 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 6 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 27 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5841 — Standard Cost Worksheet | READ | 3 | 0 |
| Table 5902 — Service Line | READ | 10 | 0 |
| Table 5940 — Service Item | READ | 3 | 0 |
| Table 5941 — Service Item Component | READ | 2 | 0 |
| Table 5945 — Troubleshooting Setup | READ | 2 | 0 |
| Table 5964 — Service Contract Line | READ | 2 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 9 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 7002 — Sales Price | READ | 1 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7012 — Purchase Price | READ | 1 | 0 |
| Table 7014 — Purchase Line Discount | READ | 1 | 0 |
| Table 7134 — Item Budget Entry | READ | 2 | 0 |
| Table 7154 — Item Analysis View Entry | READ | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 9 | 0 |
| Table 7302 — Bin Content | READ | 5 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 8 | 0 |
| Table 7312 — Warehouse Entry | READ | 7 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 103 | 0 |
| Table 7327 — Whse. Worksheet Name | READ | 12 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 17 | 0 |
| Table 7354 — Bin | READ | 4 | 0 |
| Table 7381 — Phys. Invt. Counting Period | READ | 1 | 0 |
| Table 7704 — Item Identifier | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 5 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 5 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 1 |
| Table 99 — Item Vendor | READ | 6 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000771 — Production BOM Header | READ | 2 | 0 |
| Table 99000772 — Production BOM Line | READ | 5 | 0 |
| Table 99000829 — Planning Component | READ | 3 | 0 |
| Table 99000849 — Action Message Entry | READ | 2 | 0 |
| Table 99000850 — Planning Assignment | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 32 — Item Ledger Entry | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 11 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 8 | 0 |
| Table 5406 — Prod. Order Line | REF | 8 | 0 |
| Table 5407 — Prod. Order Component | REF | 25 | 0 |
| Table 5741 — Transfer Line | REF | 11 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 6 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 10 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 8 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 5 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 5 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 4 | 0 |
| Table 83 — Item Journal Line | REF | 3 | 0 |
| Table 900 — Assembly Header | REF | 5 | 0 |
| Table 901 — Assembly Line | REF | 14 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 14 | 0 |
| Table 18 — Customer | RELATION | 2 | 0 |
| Table 204 — Unit of Measure | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 260 — Tariff Number | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 15 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 341 — Item Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 50073 — Reffcode DJP Mapping | RELATION | 1 | 1 |
| Table 50076 — Brand | RELATION | 1 | 1 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 5 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5720 — Manufacturer | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5904 — Service Item Group | RELATION | 1 | 0 |
| Table 6502 — Item Tracking Code | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 6 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | RELATION | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | RELATION | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | RELATION | 1 | 0 |
| Table 7328 — Whse. Worksheet Template | RELATION | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | RELATION | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | RELATION | 1 | 0 |
| Table 7333 — Whse. Internal Pick Header | RELATION | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 5 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 901 — Assembly Line | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000771 — Production BOM Header | RELATION | 1 | 0 |
| Table 99000851 — Production Forecast Name | RELATION | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 13 | 0 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 5404 — Item Unit of Measure | VALIDATE | 2 | 0 |
| Table 5940 — Service Item | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | VALIDATE | 9 | 0 |
| Table 7328 — Whse. Worksheet Template | VALIDATE | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 14 — Location | VAR | 7 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 18 | 0 |
| Table 279 — Extended Text Header | VAR | 1 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 2 | 0 |
| Table 32 — Item Ledger Entry | VAR | 22 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 19 | 0 |
| Table 337 — Reservation Entry | VAR | 36 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 1 |
| Table 352 — Default Dimension | VAR | 3 | 1 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 9 | 0 |
| Table 39 — Purchase Line | VAR | 6 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50076 — Brand | VAR | 1 | 1 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 4 | 0 |
| Table 5406 — Prod. Order Line | VAR | 2 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5715 — Item Substitution | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 4 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 10 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5841 — Standard Cost Worksheet | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 5 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5945 — Troubleshooting Setup | VAR | 1 | 0 |
| Table 5956 — Resource Skill | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 7 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7012 — Purchase Price | VAR | 1 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 3 | 0 |
| Table 7302 — Bin Content | VAR | 3 | 0 |
| Table 7303 — Bin Type | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 3 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 6 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 7 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 41 | 0 |
| Table 7327 — Whse. Worksheet Name | VAR | 5 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 8 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 7381 — Phys. Invt. Counting Period | VAR | 1 | 0 |
| Table 7704 — Item Identifier | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 4 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 2 | 0 |
| Table 901 — Assembly Line | VAR | 6 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000771 — Production BOM Header | VAR | 2 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 1 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 279 — Extended Text Header | WRITE | 1 | 0 |
| Table 30 — Item Translation | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 16 | 1 |
| Table 352 — Default Dimension | WRITE | 5 | 1 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 50017 — P2B Item | WRITE | 5 | 1 |
| Table 5401 — Item Variant | WRITE | 1 | 0 |
| Table 5404 — Item Unit of Measure | WRITE | 2 | 0 |
| Table 5700 — Stockkeeping Unit | WRITE | 1 | 0 |
| Table 5715 — Item Substitution | WRITE | 2 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5718 — Nonstock Item | WRITE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 1 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5945 — Troubleshooting Setup | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7012 — Purchase Price | WRITE | 1 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 7134 — Item Budget Entry | WRITE | 1 | 0 |
| Table 7154 — Item Analysis View Entry | WRITE | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | WRITE | 1 | 0 |
| Table 7327 — Whse. Worksheet Name | WRITE | 1 | 0 |
| Table 7328 — Whse. Worksheet Template | WRITE | 1 | 0 |
| Table 7704 — Item Identifier | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 90 — BOM Component | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 1 | 0 |
| Table 99000850 — Planning Assignment | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 6500.CreateWhseItemTrkgBatch | MODIFIED_STANDARD | Codeunit 5775.GetSourceType | STANDARD_UNCHANGED |
| Codeunit 6500.CreateWhseItemTrkgForResEntry | MODIFIED_STANDARD | Codeunit 5775.GetSourceType | STANDARD_UNCHANGED |
| Codeunit 6500.InitTrackingSpecification | MODIFIED_STANDARD | Codeunit 5775.GetSourceType | STANDARD_UNCHANGED |
| Codeunit 7311.FromAssemblyLineInATOWhseShpt | MODIFIED_STANDARD | Codeunit 7311.TransferFromWhseShptLine | CHANGED |
| Codeunit 7311.FromProdOrderCompLine | MODIFIED_STANDARD | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7311.FromWhseRcptLine | MODIFIED_STANDARD | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7311.FromWhseShptLine | MODIFIED_STANDARD | Codeunit 7311.TransferFromWhseShptLine | CHANGED |
| Codeunit 7311.TransferAllButWhseDocDetailsFromAssemblyLine | MODIFIED_STANDARD | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7311.TransferFromWhseShptLine | CHANGED | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 7311.TransferFromWhseShptLine | CHANGED | Codeunit 7311.FindLastWhseWkshLine | MODIFIED_STANDARD |
| Codeunit 7311.TransferFromWhseShptLine | CHANGED | Table 7326.SetHideValidationDialog | MODIFIED_STANDARD |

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
