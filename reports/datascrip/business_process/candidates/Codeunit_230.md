# NAV Business Process: Codeunit 230

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 230`
- Maximum call depth: `5`
- Procedures discovered: `12`
- CALL edges: `5`
- Procedures with condition analysis: `12`
- Table metadata loaded: `13`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 12 |
| Call edges | 5 |
| Tables referenced | 13 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 2 |
| Table usage MODIFY | 1 |
| Table usage READ | 71 |
| Table usage RELATION | 12 |
| Table usage VALIDATE | 3 |
| Table usage VAR | 33 |
| Table usage WRITE | 5 |
| Source effect commit | 3 |
| Source effect error | 2 |
| Source effect exit | 2 |
| Source effect object_run | 4 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 21 |
| Source effect record_lookup | 7 |
| Source effect record_validation | 3 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Codeunit 230.CalcBalance

- Depth: 0
- Call path: Codeunit 230.CalcBalance
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 6 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:280` — `ShowTotalBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`
- **record_filter** — IF (GenJnlLine."Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:288` — `TempGenJnlLine.SETRANGE("Line No.",0,GenJnlLine."Line No.");`
- **record_calculation** — IF (GenJnlLine."Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:289` — `ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`
- **record_filter** — IF (GenJnlLine."Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:293` — `TempGenJnlLine.SETRANGE("Line No.",0,LastGenJnlLine."Line No.");`
- **record_calculation** — IF (GenJnlLine."Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:294` — `ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)");`

---

### Codeunit 230.CheckDataJnl

- Depth: 0
- Call path: Codeunit 230.CheckDataJnl
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:311` — `GenJnlLine.SETRANGE("Journal Template Name",GenJnlLine2."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:312` — `GenJnlLine.SETRANGE("Journal Batch Name",GenJnlLine2."Journal Batch Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:313` — `GenJnlLine.FINDFIRST;`
- **error** — IF (cek AND (GenJnlLine."Shortcut Dimension 1 Code" = '105-B')) THEN → IF ((GenJnlLine."Product Group Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:346` — `ERROR('Product Group Code masih kosong di line %1',GenJnlLine."Line No.")`

---

### Codeunit 230.CheckName

- Depth: 0
- Call path: Codeunit 230.CheckName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:182` — `GenJnlBatch.GET(GenJnlLine.GETRANGEMAX("Journal Template Name"),CurrentJnlBatchName);`

---

### Codeunit 230.CheckTemplateName

- Depth: 0
- Call path: Codeunit 230.CheckTemplateName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | INSERT | 1 |
| Table 232 | READ | 3 |
| Table 232 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:163` — `GenJnlBatch.SETRANGE("Journal Template Name",CurrentJnlTemplateName);`
- **record_write** — IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT GenJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:171` — `GenJnlBatch.INSERT(TRUE);`
- **commit** — IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) THEN → IF (NOT GenJnlBatch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:172` — `COMMIT;`

---

### Codeunit 230.GetAccounts

- Depth: 0
- Call path: Codeunit 230.GetAccounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 18 | READ | 2 |
| Table 23 | READ | 2 |
| Table 270 | READ | 2 |
| Table 413 | READ | 2 |
| Table 5600 | READ | 2 |

---

### Codeunit 230.LookupName

- Depth: 0
- Call path: Codeunit 230.LookupName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:197` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:201` — `GenJnlBatch.SETRANGE("Journal Template Name",GenJnlBatch."Journal Template Name");`

---

### Codeunit 230.OpenJnl

- Depth: 0
- Call path: Codeunit 230.OpenJnl
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:101` — `GenJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

---

### Codeunit 230.OpenJnlBatch

- Depth: 0
- Call path: Codeunit 230.OpenJnlBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 232 | READ | 4 |
| Table 80 | READ | 12 |

**Source-level effects by branch**

- **exit** — IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:112` — `EXIT;`
- **exit** — IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:116` — `EXIT;`
- **record_filter** — IF (NOT GenJnlBatch.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:121-122` — `FOR GenJnlTemplate.Type := GenJnlTemplate.Type::General TO GenJnlTemplate.Type::Jobs DO BEGIN
          GenJnlTemplate.SETRANGE(Type,GenJnlTemplate.Type);`
- **record_filter** — IF (GenJnlTemplate.Type = GenJnlTemplate.Type::General) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:128` — `GenJnlTemplate.SETRANGE(Recurring,TRUE);`
- **record_filter** — IF (GenJnlTemplate.Type = GenJnlTemplate.Type::General) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:133` — `GenJnlTemplate.SETRANGE(Recurring);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:137` — `GenJnlBatch.FIND('-');`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:139` — `GenJnlBatch.CALCFIELDS("Template Type",Recurring);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:140` — `GenJnlTemplate.SETRANGE(Recurring,GenJnlBatch.Recurring);`
- **record_filter** — IF (NOT GenJnlBatch.Recurring) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:142` — `GenJnlTemplate.SETRANGE(Type,GenJnlBatch."Template Type");`
- **record_filter** — IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:144` — `GenJnlTemplate.SETRANGE(Name,GenJnlBatch.GETFILTER("Journal Template Name"));`
- **record_lookup** — CASE (GenJnlTemplate.COUNT) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:147` — `GenJnlTemplate.FINDFIRST;`
- **object_run** — CASE (GenJnlTemplate.COUNT) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:149` — `JnlSelected := PAGE.RUNMODAL(0,GenJnlTemplate) = ACTION::LookupOK;`
- **error** — IF (NOT JnlSelected) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:152` — `ERROR('');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:155` — `GenJnlBatch.SETRANGE("Journal Template Name",GenJnlTemplate.Name);`

---

### Codeunit 230.SetName

- Depth: 0
- Call path: Codeunit 230.SetName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 81 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:188` — `GenJnlLine.SETRANGE("Journal Batch Name",CurrentJnlBatchName);`

---

### Codeunit 230.TemplateSelection

- Depth: 0
- Call path: Codeunit 230.TemplateSelection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 80 | INSERT | 1 |
| Table 80 | READ | 5 |
| Table 81 | READ | 1 |
| Table 80 | VALIDATE | 1 |
| Table 80 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:36` — `GenJnlTemplate.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:37` — `GenJnlTemplate.SETRANGE("Page ID",PageID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:38` — `GenJnlTemplate.SETRANGE(Recurring,RecurringJnl);`
- **record_filter** — IF (NOT RecurringJnl) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:40` — `GenJnlTemplate.SETRANGE(Type,PageTemplate);`
- **record_validation** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:58` — `GenJnlTemplate.VALIDATE(Type);`
- **record_write** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:59` — `GenJnlTemplate.INSERT;`
- **commit** — CASE (GenJnlTemplate.COUNT) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:60` — `COMMIT;`
- **record_lookup** — CASE (GenJnlTemplate.COUNT) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:63` — `GenJnlTemplate.FINDFIRST;`
- **object_run** — CASE (GenJnlTemplate.COUNT) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:65` — `JnlSelected := PAGE.RUNMODAL(0,GenJnlTemplate) = ACTION::LookupOK;`
- **record_filter** — IF (JnlSelected) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:69` — `GenJnlLine.SETRANGE("Journal Template Name",GenJnlTemplate.Name);`
- **object_run** — IF (JnlSelected) THEN → IF (OpenFromBatch) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:73` — `PAGE.RUN(GenJnlTemplate."Page ID",GenJnlLine);`

---

### Codeunit 230.TemplateSelectionFromBatch

- Depth: 0
- Call path: Codeunit 230.TemplateSelectionFromBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 80 | READ | 1 |
| Table 81 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:84` — `GenJnlTemplate.GET(GenJnlBatch."Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:85` — `GenJnlTemplate.TESTFIELD("Page ID");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:86` — `GenJnlBatch.TESTFIELD(Name);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:89` — `GenJnlLine.SETRANGE("Journal Template Name",GenJnlTemplate.Name);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit230.txt:94` — `PAGE.RUN(GenJnlTemplate."Page ID",GenJnlLine);`

---

### Table 232.SetupNewBatch

- Depth: 1
- Call path: Codeunit 230.CheckTemplateName → Table 232.SetupNewBatch
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 80 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table232.txt:141` — `GenJnlTemplate.GET("Journal Template Name");`

---

## 4. Condition-to-data lineage

### Codeunit 230.CalcBalance

IF condition: ShowTotalBalance
- Source: Codeunit230.txt:281
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ShowTotalBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 280)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Line No." = 0
- Source: Codeunit230.txt:283
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True
    - Unresolved incoming values: GenJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Line No." <> 0
- Source: Codeunit230.txt:287
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True
    - Unresolved incoming values: GenJnlLine."Line No."
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False
    - Unresolved incoming values: GenJnlLine."Line No."
  - Incoming path 3: IF (ShowTotalBalance) = False
    - Unresolved incoming values: GenJnlLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowBalance
- Source: Codeunit230.txt:290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 289)
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 289)
  - Incoming path 3: IF (ShowTotalBalance) = False -> IF (GenJnlLine."Line No." <> 0) = True
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 289)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowBalance
- Source: Codeunit230.txt:295
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 294)
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 294)
  - Incoming path 3: IF (ShowTotalBalance) = False -> IF (GenJnlLine."Line No." <> 0) = False
    - ShowBalance := TempGenJnlLine.CALCSUMS("Balance (LCY)") (source line 294)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGenJnlLine.NEXT = 0
- Source: Codeunit230.txt:299
- Table field references:
  - TempGenJnlLine.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = True -> IF (GenJnlLine."Line No." <> 0) = False -> IF (ShowBalance) = True
    - Unresolved incoming values: TempGenJnlLine.NEXT
  - Incoming path 2: IF (ShowTotalBalance) = True -> IF (GenJnlLine."Line No." = 0) = False -> IF (GenJnlLine."Line No." <> 0) = False -> IF (ShowBalance) = True
    - Unresolved incoming values: TempGenJnlLine.NEXT
  - Incoming path 3: IF (ShowTotalBalance) = False -> IF (GenJnlLine."Line No." <> 0) = False -> IF (ShowBalance) = True
    - Unresolved incoming values: TempGenJnlLine.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.CheckDataJnl

IF condition: (GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L Account")
- Source: Codeunit230.txt:318
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Option member: Account Type::G/L Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account No.", GenJnlLine."Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '79999'))                      OR                      (GenJnlLine."Account No." IN ['91600','91700','91710'])                    )
- Source: Codeunit230.txt:320
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Account Type"::"G/L Account")
- Source: Codeunit230.txt:330
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Option member: Bal. Account Type::G/L Account - resolved; allowed values: G/L Account, Customer, Vendor, Bank Account, Fixed Asset, IC Partner
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True -> IF ((                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '799…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No.", GenJnlLine."Bal. Account Type"
  - Incoming path 2: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True -> IF ((                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '799…) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account No.", GenJnlLine."Bal. Account Type"
  - Incoming path 3: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account No.", GenJnlLine."Bal. Account Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (                      ((GenJnlLine."Bal. Account No." >= '70000') AND (GenJnlLine."Bal. Account No." <= '79999'))                      OR                      (GenJnlLine."Bal. Account No." IN ['91600','91700','91710'])                   …
- Source: Codeunit230.txt:332
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True -> IF ((                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '799…) = True -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 2: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True -> IF ((                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '799…) = False -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 3: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = False -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: cek AND (GenJnlLine."Shortcut Dimension 1 Code" = '105-B')
- Source: Codeunit230.txt:343
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Shortcut Dimension 1 Code [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True -> IF ((                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '799…) = True -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True -> IF ((                      ((GenJnlLine."Bal. Account No." >= '70000') AND (GenJnlLine."Bal. Account No…) = True
    - cek := TRUE (source line 339)
    - Unresolved incoming values: GenJnlLine."Shortcut Dimension 1 Code"
  - Incoming path 2: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True -> IF ((                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '799…) = False -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True -> IF ((                      ((GenJnlLine."Bal. Account No." >= '70000') AND (GenJnlLine."Bal. Account No…) = True
    - cek := TRUE (source line 339)
    - Unresolved incoming values: GenJnlLine."Shortcut Dimension 1 Code"
  - Incoming path 3: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = False -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True -> IF ((                      ((GenJnlLine."Bal. Account No." >= '70000') AND (GenJnlLine."Bal. Account No…) = True
    - cek := TRUE (source line 339)
    - Unresolved incoming values: GenJnlLine."Shortcut Dimension 1 Code"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Product Group Code" = '')
- Source: Codeunit230.txt:345
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Product Group Code [Field 50067, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True -> IF ((                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '799…) = True -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True -> IF ((                      ((GenJnlLine."Bal. Account No." >= '70000') AND (GenJnlLine."Bal. Account No…) = True -> IF (cek AND (GenJnlLine."Shortcut Dimension 1 Code" = '105-B')) = True
    - Unresolved incoming values: GenJnlLine."Product Group Code"
  - Incoming path 2: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = True -> IF ((                      ((GenJnlLine."Account No." >= '70000') AND (GenJnlLine."Account No." <= '799…) = False -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True -> IF ((                      ((GenJnlLine."Bal. Account No." >= '70000') AND (GenJnlLine."Bal. Account No…) = True -> IF (cek AND (GenJnlLine."Shortcut Dimension 1 Code" = '105-B')) = True
    - Unresolved incoming values: GenJnlLine."Product Group Code"
  - Incoming path 3: IF ((GenJnlLine."Account No." <> '') AND (GenJnlLine."Account Type" = GenJnlLine."Account Type"::"G/L A…) = False -> IF ((GenJnlLine."Bal. Account No." <> '') AND (GenJnlLine."Bal. Account Type" = GenJnlLine."Bal. Accoun…) = True -> IF ((                      ((GenJnlLine."Bal. Account No." >= '70000') AND (GenJnlLine."Bal. Account No…) = True -> IF (cek AND (GenJnlLine."Shortcut Dimension 1 Code" = '105-B')) = True
    - Unresolved incoming values: GenJnlLine."Product Group Code"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.CheckTemplateName

IF condition: NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)
- Source: Codeunit230.txt:164
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentJnlTemplateName, CurrentJnlBatchName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlBatch.FINDFIRST
- Source: Codeunit230.txt:165
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlBatch.GET(CurrentJnlTemplateName,CurrentJnlBatchName)) = True
    - Unresolved incoming values: GenJnlBatch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.GetAccounts

IF condition: (GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." <> LastGenJnlLine."Account No.")
- Source: Codeunit230.txt:218
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlLine."Account Type", LastGenJnlLine."Account Type", GenJnlLine."Account No.", LastGenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Account No." <> ''
- Source: Codeunit230.txt:222
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Account Type"
- Source: Codeunit230.txt:223
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:225
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:228
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:231
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:234
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"Bank Account")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:237
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"Fixed Asset")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IC.GET(GenJnlLine."Account No.")
- Source: Codeunit230.txt:240
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Account No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"IC Partner")
    - Unresolved incoming values: GenJnlLine."Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal. Account No." <> LastGenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:245
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
  - LastGenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GLAcc.GET(GenJnlLine."Account No.")) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account Type", LastGenJnlLine."Bal. Account Type", GenJnlLine."Bal. Account No.", LastGenJnlLine."Bal. Account No."
  - Incoming path 2: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GLAcc.GET(GenJnlLine."Account No.")) = False
    - Unresolved incoming values: GenJnlLine."Bal. Account Type", LastGenJnlLine."Bal. Account Type", GenJnlLine."Bal. Account No.", LastGenJnlLine."Bal. Account No."
  - Incoming path 3: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (Cust.GET(GenJnlLine."Account No.")) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account Type", LastGenJnlLine."Bal. Account Type", GenJnlLine."Bal. Account No.", LastGenJnlLine."Bal. Account No."
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLine."Bal. Account No." <> ''
- Source: Codeunit230.txt:249
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GLAcc.GET(GenJnlLine."Account No.")) = True -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 2: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::"G/L Account") -> IF (GLAcc.GET(GenJnlLine."Account No.")) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - Incoming path 3: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = True -> IF (GenJnlLine."Account No." <> '') = True -> CASE GenJnlLine."Account Type" IN (GenJnlLine."Account Type"::Customer) -> IF (Cust.GET(GenJnlLine."Account No.")) = True -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlLine."Bal. Account Type"
- Source: Codeunit230.txt:250
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account Type [Field 63, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:252
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"G/L Account")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:255
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::Customer)
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:258
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::Vendor)
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BankAcc.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:261
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"Bank Account")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FA.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:264
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"Fixed Asset")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IC.GET(GenJnlLine."Bal. Account No.")
- Source: Codeunit230.txt:267
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Bal. Account No. [Field 11, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GenJnlLine."Account Type" <> LastGenJnlLine."Account Type") OR          (GenJnlLine."Account No." …) = False -> IF ((GenJnlLine."Bal. Account Type" <> LastGenJnlLine."Bal. Account Type") OR          (GenJnlLine."Bal…) = True -> IF (GenJnlLine."Bal. Account No." <> '') = True -> CASE GenJnlLine."Bal. Account Type" IN (GenJnlLine."Bal. Account Type"::"IC Partner")
    - Unresolved incoming values: GenJnlLine."Bal. Account No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.LookupName

IF condition: PAGE.RUNMODAL(0,GenJnlBatch) = ACTION::LookupOK
- Source: Codeunit230.txt:203
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlBatch, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.OpenJnlBatch

IF condition: GenJnlBatch.GETFILTER("Journal Template Name") <> ''
- Source: Codeunit230.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch.GETFILTER("Journal Template Name") <> ''
- Source: Codeunit230.txt:114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True
  - Incoming path 2: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlBatch.FIND('-')
- Source: Codeunit230.txt:120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True
  - Incoming path 2: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True
  - Incoming path 3: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlTemplate.FINDFIRST
- Source: Codeunit230.txt:123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - Incoming path 2: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - Incoming path 3: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (NOT GenJnlBatch.FIND('-')) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.FINDFIRST
- Source: Codeunit230.txt:125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - Incoming path 2: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - Incoming path 3: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.Type = GenJnlTemplate.Type::General
- Source: Codeunit230.txt:127
- Table field references:
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::General - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.Type
  - Incoming path 2: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.Type
  - Incoming path 3: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.Type
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlTemplate.FINDFIRST
- Source: Codeunit230.txt:129
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.Type = GenJnlTemplate.Type::General) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - Incoming path 2: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.Type = GenJnlTemplate.Type::General) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - Incoming path 3: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.Type = GenJnlTemplate.Type::General) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.FINDFIRST
- Source: Codeunit230.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.Type = GenJnlTemplate.Type::General) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - Incoming path 2: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.Type = GenJnlTemplate.Type::General) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - Incoming path 3: IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = False -> IF (NOT GenJnlBatch.FIND('-')) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.FINDFIRST) = True -> IF (GenJnlTemplate.Type = GenJnlTemplate.Type::General) = True -> IF (NOT GenJnlTemplate.FINDFIRST) = True
    - Unresolved incoming values: GenJnlTemplate.FINDFIRST
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlBatch.Recurring
- Source: Codeunit230.txt:141
- Table field references:
  - GenJnlBatch -> Table 232 (Gen. Journal Batch).Recurring [Field 22, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: GenJnlBatch.Recurring
  - Incoming path 2: CASE 
    - Unresolved incoming values: GenJnlBatch.Recurring
  - Incoming path 3: CASE 
    - Unresolved incoming values: GenJnlBatch.Recurring
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlBatch.GETFILTER("Journal Template Name") <> ''
- Source: Codeunit230.txt:143
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT GenJnlBatch.Recurring) = True -> CASE 
  - Incoming path 2: CASE  -> IF (NOT GenJnlBatch.Recurring) = True -> CASE 
  - Incoming path 3: CASE  -> IF (NOT GenJnlBatch.Recurring) = True -> CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlTemplate.COUNT
- Source: Codeunit230.txt:145
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT JnlSelected
- Source: Codeunit230.txt:151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT GenJnlBatch.Recurring) = True -> CASE  -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> CASE  -> CASE 
    - Unresolved incoming values: JnlSelected
  - Incoming path 2: CASE  -> IF (NOT GenJnlBatch.Recurring) = True -> CASE  -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> CASE  -> CASE 
    - Unresolved incoming values: JnlSelected
  - Incoming path 3: CASE  -> IF (NOT GenJnlBatch.Recurring) = True -> CASE  -> IF (GenJnlBatch.GETFILTER("Journal Template Name") <> '') = True -> CASE  -> CASE 
    - Unresolved incoming values: JnlSelected
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.SetName

IF condition: GenJnlLine.FIND('-')
- Source: Codeunit230.txt:190
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 230.TemplateSelection

IF condition: NOT RecurringJnl
- Source: Codeunit230.txt:39
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecurringJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: GenJnlTemplate.COUNT
- Source: Codeunit230.txt:42
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecurringJnl
- Source: Codeunit230.txt:48
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = False -> CASE GenJnlTemplate.COUNT IN (0)
    - Unresolved incoming values: RecurringJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PageTemplate = PageTemplate::Assets
- Source: Codeunit230.txt:50
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = False -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True
    - Unresolved incoming values: PageTemplate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JnlSelected
- Source: Codeunit230.txt:67
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (PageTemplate = PageTemplate::Assets) = True
    - Unresolved incoming values: JnlSelected
  - Incoming path 2: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (PageTemplate = PageTemplate::Assets) = False
    - Unresolved incoming values: JnlSelected
  - Incoming path 3: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False
    - Unresolved incoming values: JnlSelected
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OpenFromBatch
- Source: Codeunit230.txt:71
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (PageTemplate = PageTemplate::Assets) = True -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - Incoming path 2: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = True -> IF (PageTemplate = PageTemplate::Assets) = False -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - Incoming path 3: IF (NOT RecurringJnl) = True -> CASE GenJnlTemplate.COUNT IN (0) -> IF (NOT RecurringJnl) = False -> IF (JnlSelected) = True
    - Unresolved incoming values: OpenFromBatch
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 221 — Gen. Jnl. Allocation | DELETEALL | 1 | 0 |
| Table 81 — Gen. Journal Line | DELETEALL | 1 | 0 |
| Table 232 — Gen. Journal Batch | INSERT | 1 | 0 |
| Table 80 — Gen. Journal Template | INSERT | 1 | 0 |
| Table 81 — Gen. Journal Line | MODIFY | 1 | 0 |
| Table 15 — G/L Account | READ | 3 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 221 — Gen. Jnl. Allocation | READ | 2 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 232 — Gen. Journal Batch | READ | 9 | 0 |
| Table 270 — Bank Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 5600 — Fixed Asset | READ | 2 | 0 |
| Table 80 — Gen. Journal Template | READ | 22 | 0 |
| Table 81 — Gen. Journal Line | READ | 25 | 1 |
| Table 1200 — Bank Export/Import Setup | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 2 | 0 |
| Table 23 — Vendor | RELATION | 2 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 2 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 1 | 0 |
| Table 80 — Gen. Journal Template | VALIDATE | 1 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 2 | 0 |
| Table 15 — G/L Account | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 221 — Gen. Jnl. Allocation | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 5 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 4 | 0 |
| Table 81 — Gen. Journal Line | VAR | 16 | 0 |
| Table 221 — Gen. Jnl. Allocation | WRITE | 1 | 0 |
| Table 232 — Gen. Journal Batch | WRITE | 1 | 0 |
| Table 80 — Gen. Journal Template | WRITE | 1 | 0 |
| Table 81 — Gen. Journal Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 230.CheckTemplateName | MODIFIED_STANDARD | Table 232.SetupNewBatch | STANDARD_UNCHANGED |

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
