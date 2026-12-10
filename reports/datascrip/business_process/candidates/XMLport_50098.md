# NAV Business Process: XMLport 50098

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `XMLport 50098`
- Maximum call depth: `6`
- Procedures discovered: `111`
- CALL edges: `187`
- Procedures with condition analysis: `111`
- Table metadata loaded: `97`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 111 |
| Call edges | 187 |
| Tables referenced | 97 |
| Unresolved call targets | 0 |
| Table usage READ | 1147 |
| Table usage REF | 384 |
| Table usage RELATION | 18 |
| Table usage VAR | 557 |
| Table usage WRITE | 129 |
| Source effect error | 15 |
| Source effect exit | 154 |
| Source effect message | 1 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 115 |
| Source effect record_lookup | 33 |
| Source effect record_validation | 39 |
| Source effect record_write | 60 |

## 3. Procedure call paths

### XMLport 50098.addItemTracking

- Depth: 0
- Call path: XMLport 50098.addItemTracking
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 2 |

**Source-level effects by branch**

- **exit** — IF (nTableID<>DATABASE::"Item Journal Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1306` — `EXIT;`

---

### XMLport 50098.clearFields

- Depth: 0
- Call path: XMLport 50098.clearFields
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50098.doAfterImportRecord

- Depth: 0
- Call path: XMLport 50098.doAfterImportRecord
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_write** — IF (NOT bGotHeadings) ELSE → IF (bAllowInserts) THEN → IF (NOT bAllowUpdates) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1005` — `rrRecRef.INSERT(bRunOnInsert);`
- **record_write** — IF (NOT bGotHeadings) ELSE → IF (bAllowInserts) THEN → IF (NOT bAllowUpdates) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1008` — `lbDidInsert := rrRecRef.INSERT(bRunOnInsert);`
- **record_write** — IF (NOT bGotHeadings) ELSE → IF (bAllowUpdates AND NOT lbDidInsert) THEN → IF (rrRecRef.FIND('=')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1019` — `rrRecRef.MODIFY(bRunOnModify);`

---

### XMLport 50098.doBlobImport

- Depth: 0
- Call path: XMLport 50098.doBlobImport
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000068 | REF | 1 |

**Source-level effects by branch**

- **error** — CASE (nTableID) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1373` — `ERROR(ltcErrNoBlob, nTableID);`

---

### XMLport 50098.doInternalPreProcessing

- Depth: 0
- Call path: XMLport 50098.doInternalPreProcessing
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | REF | 1 |
| Table 27 | REF | 1 |
| Table 5050 | REF | 1 |
| Table 205 | WRITE | 1 |
| Table 5404 | WRITE | 1 |

---

### XMLport 50098.formatFileFields

- Depth: 0
- Call path: XMLport 50098.formatFileFields
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### XMLport 50098.getBoolFromText

- Depth: 0
- Call path: XMLport 50098.getBoolFromText
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1203` — `EXIT(UPPERCASE(COPYSTR(ptxtValue,1,1)) IN ['1','Y','T']);`

---

### XMLport 50098.getContactNo

- Depth: 0
- Call path: XMLport 50098.getContactNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5079 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1270` — `lrecMktngSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1271` — `EXIT(lcNoSeriesMgmt.GetNextNo(lrecMktngSetup."Contact Nos.", TODAY, TRUE));`

---

### XMLport 50098.getFieldNames

- Depth: 0
- Call path: XMLport 50098.getFieldNames
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (anFieldRefIDs[lnFileFldIndex]=0) THEN → IF (NOT CONFIRM(ltcMisingField, TRUE, atxtFieldData[lnFileFldIndex], txtTableName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1075` — `ERROR('');`

---

### XMLport 50098.getOptionFromText

- Depth: 0
- Call path: XMLport 50098.getOptionFromText
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT EVALUATE(rnOptionVal, ptxtValue)) THEN → IF (lnStrPos = 0) THEN → IF (NOT CONFIRM(ltcBadOption, TRUE, ptxtValue, nRecNum, pfrFieldRef.NAME)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1223` — `ERROR('')`
- **exit** — IF (NOT EVALUATE(rnOptionVal, ptxtValue)) THEN → IF (lnStrPos = 0) THEN → IF (NOT CONFIRM(ltcBadOption, TRUE, ptxtValue, nRecNum, pfrFieldRef.NAME)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1225` — `EXIT(0);`

---

### XMLport 50098.getTableName

- Depth: 0
- Call path: XMLport 50098.getTableName
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:983` — `lrecObject.SETRANGE(Type, lrecObject.Type::Table);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:984` — `lrecObject.SETRANGE(ID, pnTableID);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:985` — `lrecObject.FIND('-');`

---

### XMLport 50098.insertRecordLink

- Depth: 0
- Call path: XMLport 50098.insertRecordLink
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000068 | READ | 1 |
| Table 2000000068 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1391` — `lrecRecLink.GET(rrRecRef.ADDLINK(txtLinkURL));`
- **record_write** — IF ((txtLinkDesc<>'') OR (txtNoteValue<>'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1402` — `lrecRecLink.MODIFY;`

---

### XMLport 50098.populateFields

- Depth: 0
- Call path: XMLport 50098.populateFields
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Option' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1135` — `lfrField.VALIDATE(getOptionFromText(ltxtValue, lfrField))`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Code', 'Text' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1140` — `lfrField.VALIDATE(ltxtValue)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Date' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1147` — `lfrField.VALIDATE(ldtDateValue)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'DateTime' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1155` — `lfrField.VALIDATE(ldtDateTimeValue)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Time' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1163` — `lfrField.VALIDATE(ltmTimeValue)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'DateFormula' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1171` — `lfrField.VALIDATE(ldfDateFormula)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Boolean' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1178` — `lfrField.VALIDATE(getBoolFromText(ltxtValue))`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) ELSE → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `XMLPort50098.txt:1188` — `lfrField.VALIDATE(ldDecValue)`

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: XMLport 50098.getContactNo → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 419.OpenFileDialog

- Depth: 1
- Call path: XMLport 50098 → Codeunit 419.OpenFileDialog
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (DialagResult.CompareTo(DialagResult.OK) = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:563` — `EXIT(OpenFileDialog.FileName);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:564` — `EXIT('');`

---

### Codeunit 423.InitChangeLog

- Depth: 1
- Call path: XMLport 50098 → Codeunit 423.InitChangeLog
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit423.txt:364` — `TempChangeLogSetupField.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit423.txt:365` — `TempChangeLogSetupTable.DELETEALL;`

---

### Codeunit 99000830.CreateEntry

- Depth: 1
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:39` — `TempTrkgSpec1.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:40` — `TempTrkgSpec2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:41` — `TempTrkgSpec1.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:42` — `TempTrkgSpec2.DELETEALL;`
- **exit** — IF (Status < Status::Surplus) THEN → IF (InsertReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:48` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:50` — `InsertReservEntry.TESTFIELD("Source Type");`
- **record_validation** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:72` — `InsertReservEntry2.TESTFIELD("Source Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:124` — `ReservEntry.INSERT;`
- **record_write** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:128` — `ReservEntry2.INSERT;`

---

### Codeunit 99000830.CreateReservEntryFor

- Depth: 1
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateReservEntryFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:162` — `InsertReservEntry.TESTFIELD("Qty. per Unit of Measure");`

---

### Codeunit 99000830.SetDates

- Depth: 1
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.SetDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: XMLport 50098.getContactNo → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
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
  - Evidence: `Codeunit396.txt:247` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:251` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:252` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:254-256` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:257-259` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:266` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:267-269` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:274` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:275` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:286` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:287-289` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:298` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:300-302` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:304` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:307` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:310` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 419.GetDirectoryName

- Depth: 2
- Call path: XMLport 50098 → Codeunit 419.OpenFileDialog → Codeunit 419.GetDirectoryName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FileName = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:430` — `EXIT(FileName);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:433` — `EXIT(PathHelper.GetDirectoryName(FileName));`

---

### Codeunit 419.GetFileName

- Depth: 2
- Call path: XMLport 50098 → Codeunit 419.OpenFileDialog → Codeunit 419.GetFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:419` — `EXIT(PathHelper.GetFileName(FilePath));`

---

### Codeunit 419.GetToFilterText

- Depth: 2
- Call path: XMLport 50098 → Codeunit 419.OpenFileDialog → Codeunit 419.GetToFilterText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (FilterString <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:506` — `EXIT(FilterString);`
- **exit** — IF (OutExt = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:533` — `EXIT(AllFilesDescriptionTxt);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:534` — `EXIT(OutExt + '|' + AllFilesDescriptionTxt);`

---

### Codeunit 99000830.AdjustDateIfItemLedgerEntry

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000830.AdjustDateIfItemLedgerEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 1 |

---

### Codeunit 99000830.CheckValidity

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000830.CheckValidity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:483` — `EXIT;`
- **error** — IF (IsError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:511` — `ERROR(Text000);`

---

### Codeunit 99000830.SetupSplitReservEntry

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000830.SetupSplitReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 2 |

**Source-level effects by branch**

- **record_validation** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:555` — `TempTrkgSpec1.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:560` — `TempTrkgSpec1.INSERT;`
- **exit** — IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:564` — `EXIT;`
- **record_validation** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:575` — `TempTrkgSpec2.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:580` — `TempTrkgSpec2.INSERT;`

---

### Codeunit 99000830.SignFactor

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateReservEntryFor → Codeunit 99000830.SignFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:428` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:430` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:433` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:435` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:438` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:440` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:443` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:446` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:448` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:450` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:452` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:454` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:456` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:458` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:460` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:462` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:465` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:467` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:470` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:472` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:474` — `EXIT(-1);`

---

### Codeunit 99000830.SplitReservEntry

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000830.SplitReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT TrackingSpecificationExists) THEN → IF (NOT FirstSplit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:723` — `EXIT(FALSE)`
- **exit** — IF (NOT TrackingSpecificationExists) THEN → IF (NOT FirstSplit) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:726` — `EXIT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:729` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:730` — `TempTrkgSpec1.RESET;`
- **exit** — IF (NOT TempTrkgSpec1.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:732` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:739` — `ReservEntry.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:742` — `TempTrkgSpec1.DELETE;`
- **record_lookup** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:745` — `TempTrkgSpec2.GET(TempTrkgSpec1."Entry No.");`
- **record_validation** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:751` — `ReservEntry2.VALIDATE("Quantity (Base)",TempTrkgSpec2."Quantity (Base)");`
- **record_write** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:756` — `TempTrkgSpec2.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:759` — `EXIT(TRUE);`

---

### Codeunit 99000845.CollectTrackingSpecification

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.CollectTrackingSpecification
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2767` — `TempTrackingSpecification.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2768` — `TargetTrackingSpecification.RESET;`
- **exit** — IF (NOT TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2771` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2775` — `TargetTrackingSpecification.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2778` — `TempTrackingSpecification.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2780` — `EXIT(TRUE);`

---

### Codeunit 99000845.MakeRoomForReservation

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.ClearApplFromToItemEntry

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Table 337.ClearApplFromToItemEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.UpdateItemTracking

- Depth: 2
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Table 337.UpdateItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.IncrementNoText

- Depth: 3
- Call path: XMLport 50098.getContactNo → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 3
- Call path: XMLport 50098.getContactNo → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:343` — `NoSeriesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:344` — `NoSeriesLine.SETCURRENTKEY("Series Code","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:345` — `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:346` — `NoSeriesLine.SETRANGE("Starting Date",0D,StartDate);`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:348` — `NoSeriesLine.SETRANGE("Starting Date",NoSeriesLine."Starting Date");`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:349` — `NoSeriesLine.SETRANGE(Open,TRUE);`

---

### Codeunit 419.GetExtension

- Depth: 3
- Call path: XMLport 50098 → Codeunit 419.OpenFileDialog → Codeunit 419.GetToFilterText → Codeunit 419.GetExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:546` — `EXIT(FileExtension);`

---

### Codeunit 6500.ItemTrackingOption

- Depth: 3
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Table 337.UpdateItemTracking → Codeunit 6500.ItemTrackingOption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.BalanceLists

- Depth: 3
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000830.SetupSplitReservEntry → Codeunit 99000830.BalanceLists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 39

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:593` — `TempTrkgSpec1.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:594` — `TempTrkgSpec2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:595` — `TempTrkgSpec1.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:596` — `TempTrkgSpec2.SETCURRENTKEY("Lot No.","Serial No.");`
- **exit** — IF (NOT TempTrkgSpec1.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:599` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:601-605` — `REPEAT
        CASE NextState OF
          NextState::SetFilter1:
            BEGIN
              TempTrkgSpec1.SETRANGE("Serial No.",TempTrkgSpec2."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:606` — `TempTrkgSpec1.SETRANGE("Lot No.",TempTrkgSpec2."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:612-615` — `NextState::LoosenFilter1:
            BEGIN
              IF TempTrkgSpec2."Quantity (Base)" > 0 THEN BEGIN
                TempTrkgSpec1.SETRANGE("Serial No.",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:616` — `TempTrkgSpec1.SETRANGE("Lot No.",'');`
- **record_filter** — IF (TempTrkgSpec2."Serial No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:619` — `TempTrkgSpec1.SETRANGE("Serial No.");`
- **record_filter** — IF (TempTrkgSpec2."Lot No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:621` — `TempTrkgSpec1.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:628-630` — `NextState::SetFilter2:
            BEGIN
              TempTrkgSpec2.SETRANGE("Serial No.",TempTrkgSpec1."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:631` — `TempTrkgSpec2.SETRANGE("Lot No.",TempTrkgSpec1."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:637-640` — `NextState::LoosenFilter2:
            BEGIN
              IF TempTrkgSpec1."Quantity (Base)" > 0 THEN BEGIN
                TempTrkgSpec2.SETRANGE("Serial No.",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:641` — `TempTrkgSpec2.SETRANGE("Lot No.",'');`
- **record_filter** — IF (TempTrkgSpec1."Serial No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:644` — `TempTrkgSpec2.SETRANGE("Serial No.");`
- **record_filter** — IF (TempTrkgSpec1."Lot No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:646` — `TempTrkgSpec2.SETRANGE("Lot No.");`
- **record_write** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:658` — `TempTrkgSpec1.DELETE;`
- **record_write** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:659` — `TempTrkgSpec2.DELETE;`
- **record_filter** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:660` — `TempTrkgSpec1.SETRANGE("Serial No.");`
- **record_filter** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:661` — `TempTrkgSpec1.SETRANGE("Lot No.");`
- **record_filter** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) THEN → IF (TempTrkgSpec1.FINDLAST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:665` — `TempTrkgSpec2.RESET;`
- **record_validation** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) ELSE → IF (ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:673-674` — `TempTrkgSpec2.VALIDATE("Quantity (Base)",TempTrkgSpec2."Quantity (Base)" +
                    TempTrkgSpec1."Quantity (Base)");`
- **record_validation** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) ELSE → IF (ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:675` — `TempTrkgSpec4.VALIDATE("Quantity (Base)",-TempTrkgSpec1."Quantity (Base)");`
- **record_write** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) ELSE → IF (ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:676` — `TempTrkgSpec1.DELETE;`
- **record_write** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) ELSE → IF (ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:677` — `TempTrkgSpec2.MODIFY;`
- **record_validation** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) ELSE → IF (ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:680-681` — `TempTrkgSpec1.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)" +
                    TempTrkgSpec2."Quantity (Base)");`
- **record_validation** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) ELSE → IF (ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:682` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",-TempTrkgSpec2."Quantity (Base)");`
- **record_write** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) ELSE → IF (ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:683` — `TempTrkgSpec2.DELETE;`
- **record_write** — IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) ELSE → IF (ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:684` — `TempTrkgSpec1.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:689` — `TempTrkgSpec3.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:690` — `TempTrkgSpec4.INSERT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:693-694` — `NextState::Error:
            ERROR(Text001);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:698` — `TempTrkgSpec1.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:699` — `TempTrkgSpec2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:700` — `TempTrkgSpec3.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:701` — `TempTrkgSpec4.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:706` — `TempTrkgSpec1.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:712` — `TempTrkgSpec2.INSERT;`

---

### Codeunit 99000845.DeleteReservEntries2

- Depth: 3
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |
| Table 337 | READ | 15 |
| Table 99000849 | READ | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 337 | WRITE | 6 |
| Table 99000849 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1913` — `ReservEntry.SETRANGE("Reservation Status");`
- **exit** — IF (ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1915` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1921` — `ReservEntry.TESTFIELD("Source Type");`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1938` — `ReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1939` — `ReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1948` — `ReservEntry.SETRANGE("Serial No.",CurrentSerialNo);`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1949` — `ReservEntry.SETRANGE("Lot No.",CurrentLotNo);`
- **exit** — IF (SignFactor * QtyTracked * DownToQuantity < 0) ELSE → IF (ABS(QtyTracked) < ABS(DownToQuantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1960` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1964-1965` — `FOR Status := Status::Prospect DOWNTO Status::Reservation DO BEGIN
        ReservEntry.SETRANGE("Reservation Status",Status);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) THEN → CASE (Status) = Status::Prospect (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1969-1971` — `REPEAT
                IF (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll THEN BEGIN
                  ReservEntry.DELETE;`
- **record_validation** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1975` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1976` — `ReservEntry.MODIFY;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) THEN → IF (NOT DeleteAll AND
                     ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1993` — `CalcReservEntry4.INSERT;`
- **record_validation** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1997` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1998` — `ReservEntry.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2004-2008` — `Status::Tracking,Status::Reservation:
              FOR Release := Release::"Non-Inventory" TO Release::Inventory DO BEGIN
                // Release non-inventory reservations in first cycle
                REPEAT
                  CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2015` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2016` — `ReservEntry.MODIFY;`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE → IF (NOT QuantityIsValidated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2043` — `CalcReservEntry4.VALIDATE("Quantity (Base)",-ReservEntry."Quantity (Base)");`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2045` — `CalcReservEntry4.MODIFY;`

---

### Codeunit 99000845.SetPointerFilter

- Depth: 3
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SetPointerFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2499-2502` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2503` — `ReservEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2504` — `ReservEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2505` — `ReservEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2506` — `ReservEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2507` — `ReservEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2508` — `ReservEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`

---

### Codeunit 99000845.SourceQuantity

- Depth: 3
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2785` — `EXIT(GetSourceRecordValue(ReservEntry,SetAsCurrent,0));`

---

### Codeunit 396.GetIntegerPos

- Depth: 4
- Call path: XMLport 50098.getContactNo → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.GetIntegerPos
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.ReplaceNoText

- Depth: 4
- Call path: XMLport 50098.getContactNo → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText → Codeunit 396.ReplaceNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:445-447` — `ERROR(
          Text010,
          No);`

---

### Codeunit 99000830.GetLastEntry

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000830.GetLastEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.CloseReservEntry

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |
| Table 337 | WRITE | 5 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:156` — `ReservEntry.DELETE;`
- **exit** — IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:158` — `EXIT;`
- **record_lookup** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:164` — `ReservEntry2.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:171` — `ReservEntry2.DELETE`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:182` — `ReservEntry2.MODIFY;`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:187` — `ReservEntry2.DELETE(TRUE);`
- **record_validation** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:189` — `ReservEntry2.VALIDATE("Quantity (Base)");`
- **record_write** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) THEN → IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND
           (NOT TransferLineWithItemTracking(ReservEntry2)) AND
           (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) OR
            (ReservEntry2."Source Type" = DATABASE::"Item Ledger Entry") OR
            ((ReservEntry2."Serial No." = '') AND (ReservEntry2."Lot No." = '')))) ELSE → IF (ReservEntry2."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:190` — `ReservEntry2.MODIFY;`

---

### Codeunit 99000845.CalcDownToQtySyncingToAssembly

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CalcDownToQtySyncingToAssembly
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReservEntry."Source Type" = DATABASE::"Sales Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3886` — `SynchronizingSalesLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — IF (ReservEntry."Source Type" = DATABASE::"Sales Line") THEN → IF ((Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) AND
           (Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND
           (Item."Replenishment System" = Item."Replenishment System"::Assembly) AND
           (SynchronizingSalesLine."Quantity (Base)" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3892` — `EXIT(ReservEntry."Quantity (Base)" * CreateReservEntry.SignFactor(ReservEntry));`

---

### Codeunit 99000845.CheckQuantityIsCompletelyReleased

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CheckQuantityIsCompletelyReleased
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (QtyToRelease = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3939` — `EXIT;`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN → IF (DeleteAll) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3943` — `ERROR(Text010,ReservEntry."Item No.",ReservEntry.TextCaption);`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN → IF (NOT ProdJnlLineEntry(ReservEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3945` — `ERROR(Text008,ReservEntry."Item No.",ReservEntry.TextCaption);`
- **error** — IF (ItemTrackingHandling = ItemTrackingHandling::Match) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3949` — `ERROR(Text009,CurrentSerialNo,CurrentLotNo,ABS(QtyToRelease));`

---

### Codeunit 99000845.GetItemSetup

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.GetItemSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3044` — `Item.GET(ReservEntry."Item No.");`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN → IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3046` — `ItemTrackingCode.GET(Item."Item Tracking Code")`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3051` — `MfgSetup.GET;`

---

### Codeunit 99000845.GetSourceRecordValue

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2790-2793` — `WITH ReservEntry DO
        CASE "Source Type" OF
          DATABASE::"Item Ledger Entry":
            EXIT(GetSourceItemLedgEntryValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2794-2795` — `DATABASE::"Sales Line":
            EXIT(GetSourceSalesLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2796-2797` — `DATABASE::"Requisition Line":
            EXIT(GetSourceReqLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2798-2799` — `DATABASE::"Purchase Line":
            EXIT(GetSourcePurchLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2800-2801` — `DATABASE::"Item Journal Line":
            EXIT(GetSourceItemJnlLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2802-2803` — `DATABASE::"Job Journal Line":
            EXIT(GetSourceJobJnlLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2804-2805` — `DATABASE::"Prod. Order Line":
            EXIT(GetSourceProdOrderLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2806-2807` — `DATABASE::"Prod. Order Component":
            EXIT(GetSourceProdOrderCompValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2808-2809` — `DATABASE::"Assembly Header":
            EXIT(GetSourceAsmHeaderValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2810-2811` — `DATABASE::"Assembly Line":
            EXIT(GetSourceAsmLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2812-2813` — `DATABASE::"Planning Component":
            EXIT(GetSourcePlanningCompValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2814-2815` — `DATABASE::"Transfer Line":
            EXIT(GetSourceTransLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2816-2817` — `DATABASE::"Service Line":
            EXIT(GetSourceServLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2818-2819` — `DATABASE::"Job Planning Line":
            EXIT(GetSourceJobPlanningLineValue(ReservEntry,SetAsCurrent,ReturnOption));`

---

### Codeunit 99000845.IssueActionMessage

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.IssueActionMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 33

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 22 |
| Table 99000849 | READ | 9 |
| Table 32 | REF | 1 |
| Table 39 | REF | 3 |
| Table 5406 | REF | 3 |
| Table 5741 | REF | 1 |
| Table 900 | REF | 1 |
| Table 99000849 | WRITE | 3 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3093` — `SurplusEntry.TESTFIELD("Quantity (Base)");`
- **record_validation** — IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3095` — `SurplusEntry.FIELDERROR("Reservation Status");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3096` — `SurplusEntry.CALCFIELDS("Action Message Adjustment");`
- **exit** — IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3098` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3100` — `ActionMessageEntry.RESET;`
- **exit** — IF (SurplusEntry."Quantity (Base)" > 0) THEN → IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3112` — `EXIT;`
- **exit** — IF (SurplusEntry."Quantity (Base)" > 0) THEN → IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3115` — `EXIT;`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3127` — `ReservEntry.SETRANGE("Reservation Status");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3131-3133` — `ReservEntry.SETCURRENTKEY(
                  "Item No.","Variant Code","Location Code","Reservation Status",
                  "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3134` — `ReservEntry.SETRANGE("Item No.",SurplusEntry."Item No.");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3135` — `ReservEntry.SETRANGE("Variant Code",SurplusEntry."Variant Code");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3136` — `ReservEntry.SETRANGE("Location Code",SurplusEntry."Location Code");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3137` — `ReservEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter(SurplusEntry."Shipment Date"));`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE → IF (FieldFilterNeeded(SurplusEntry,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3139` — `ReservEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE → IF (FieldFilterNeeded(SurplusEntry,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3141` — `ReservEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " → IF (UseGlobalSettings) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3142` — `ReservEntry.SETRANGE(Positive,TRUE);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3144` — `ReservEntry.SETRANGE(Binding,ReservEntry.Binding::" ");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3145` — `ReservEntry.SETRANGE("Planning Flexibility",ReservEntry."Planning Flexibility"::Unlimited);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3146` — `ReservEntry.SETFILTER("Source Type",'=%1|=%2',DATABASE::"Purchase Line",DATABASE::"Prod. Order Line");`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3152-3153` — `ReservEntry3.SETRANGE(
                "Reservation Status",ReservEntry3."Reservation Status"::Reservation,ReservEntry3."Reservation Status"::Tracking);`
- **record_filter** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3154` — `ReservEntry3.SETRANGE(Binding,ReservEntry3.Binding::"Order-to-Order");`
- **record_lookup** — IF (SurplusEntry."Quantity (Base)" > 0) ELSE → CASE (SurplusEntry.Binding) = SurplusEntry.Binding::"Order-to-Order" → IF (ReservEntry3.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3156` — `ReservEntry3.GET(ReservEntry3."Entry No.",NOT ReservEntry3.Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3213-3214` — `ReservEntry2.SETRANGE(
        "Reservation Status",ReservEntry2."Reservation Status"::Reservation,ReservEntry2."Reservation Status"::Tracking);`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3228-3229` — `ActionMessageEntry2.SETCURRENTKEY(
                "Source Type","Source Subtype","Source ID","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3230` — `ActionMessageEntry2.SETRANGE("Source Type",ActionMessageEntry."Source Type");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3231` — `ActionMessageEntry2.SETRANGE("Source Subtype",ActionMessageEntry."Source Subtype");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3232` — `ActionMessageEntry2.SETRANGE("Source ID",ActionMessageEntry."Source ID");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3233` — `ActionMessageEntry2.SETRANGE("Source Batch Name",ActionMessageEntry."Source Batch Name");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3234` — `ActionMessageEntry2.SETRANGE("Source Prod. Order Line",ActionMessageEntry."Source Prod. Order Line");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3235` — `ActionMessageEntry2.SETRANGE("Source Ref. No.",ActionMessageEntry."Source Ref. No.");`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3236` — `ActionMessageEntry2.SETRANGE(Quantity,0);`
- **record_write** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3237` — `ActionMessageEntry2.DELETEALL;`
- **record_filter** — IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") THEN → IF (ReservEntry2.FINDFIRST) THEN → IF (FirstDate <> 0D) THEN → IF (CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3238` — `ActionMessageEntry2.RESET;`

---

### Codeunit 99000845.MakeConnection

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MakeConnection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.MatchSurplus

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MatchSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 13 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2641` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2644-2646` — `SurplusEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status",
        "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2647` — `SurplusEntry.SETRANGE("Item No.",ReservEntry."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2648` — `SurplusEntry.SETRANGE("Variant Code",ReservEntry."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2649` — `SurplusEntry.SETRANGE("Location Code",ReservEntry."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2650` — `SurplusEntry.SETRANGE("Reservation Status",SurplusEntry."Reservation Status"::Surplus);`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2655` — `SurplusEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2656` — `SurplusEntry.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2661` — `SurplusEntry.SETFILTER("Shipment Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2662` — `SurplusEntry.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2665` — `SurplusEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2667` — `SurplusEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2677` — `SurplusEntry.DELETE;`
- **record_validation** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2681` — `SurplusEntry.VALIDATE("Quantity (Base)",SurplusEntry."Quantity (Base)" + QtyToTrack);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2682` — `SurplusEntry.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2690` — `EXIT(QtyToTrack);`

---

### Codeunit 99000845.ModifyActionMessage

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.ModifyActionMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000849 | READ | 4 |
| Table 99000849 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3257` — `ActionMessageEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3258` — `ActionMessageEntry.SETCURRENTKEY("Reservation Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3259` — `ActionMessageEntry.SETRANGE("Reservation Entry",RelatedToEntryNo);`
- **record_write** — IF (Delete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3262` — `ActionMessageEntry.DELETEALL;`
- **exit** — IF (Delete) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3263` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3265` — `ActionMessageEntry.SETRANGE("New Date",0D);`
- **record_write** — IF (ActionMessageEntry.FINDFIRST) THEN → IF (ActionMessageEntry.Quantity = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3270` — `ActionMessageEntry.DELETE`
- **record_write** — IF (ActionMessageEntry.FINDFIRST) THEN → IF (ActionMessageEntry.Quantity = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3272` — `ActionMessageEntry.MODIFY;`

---

### Codeunit 99000845.QuantityTracked

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.QuantityTracked
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (ReservEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2560` — `ReservEntry2.CALCSUMS("Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2563` — `EXIT(QtyTracked);`

---

### Codeunit 99000845.QuantityTracked2

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.QuantityTracked2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2573` — `ReservEntry2.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2574` — `ReservEntry2.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2575-2576` — `ReservEntry2.SETRANGE("Reservation Status",
        ReservEntry2."Reservation Status"::Tracking,ReservEntry2."Reservation Status"::Prospect);`
- **record_calculation** — IF (NOT ReservEntry2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2578` — `ReservEntry2.CALCSUMS("Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2581` — `EXIT(QtyTracked);`

---

### Codeunit 99000845.SaveItemTrackingAsSurplus

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveItemTrackingAsSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyToSaveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3774` — `EXIT;`
- **exit** — IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3777` — `EXIT;`
- **exit** — IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3780` — `EXIT;`
- **record_validation** — IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3783` — `ReservEntry.FIELDERROR("Quantity (Base)");`
- **record_validation** — IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3788` — `ReservEntry.FIELDERROR("Quantity (Base)");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3793` — `ReservEntry.VALIDATE("Quantity (Base)",NewQtyBase);`
- **record_validation** — IF (SignFactor * QtyToHandleThisLine < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3796` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",ReservEntry."Qty. to Handle (Base)" + QtyToHandleThisLine);`
- **record_validation** — IF (SignFactor * QtyToInvoiceThisLine < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3801` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",ReservEntry."Qty. to Invoice (Base)" + QtyToInvoiceThisLine);`

---

### Codeunit 99000845.SaveTrackingSpecification

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveTrackingSpecification
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Source-level effects by branch**

- **exit** — IF (ItemTrackingHandling = ItemTrackingHandling::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2747` — `EXIT;`
- **exit** — IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2749` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2750` — `TempTrackingSpecification.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2751` — `TempTrackingSpecification.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_validation** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2753-2754` — `TempTrackingSpecification.VALIDATE("Quantity (Base)",
          TempTrackingSpecification."Quantity (Base)" + QtyReleased);`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2755` — `TempTrackingSpecification.MODIFY;`
- **record_validation** — IF (TempTrackingSpecification.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2758` — `TempTrackingSpecification.VALIDATE("Quantity (Base)",QtyReleased);`
- **record_write** — IF (TempTrackingSpecification.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2759` — `TempTrackingSpecification.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2761` — `TempTrackingSpecification.RESET;`

---

### Table 337.Lock

- Depth: 4
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Table 337.Lock
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table337.txt:259` — `Rec2.SETCURRENTKEY("Item No.");`
- **record_filter** — IF ("Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:261` — `Rec2.SETRANGE("Item No.","Item No.");`

---

### Codeunit 99000830.CreateRemainingReservEntry

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveItemTrackingAsSurplus → Codeunit 99000830.CreateRemainingReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |

---

### Codeunit 99000830.CreateReservEntryFrom

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MakeConnection → Codeunit 99000830.CreateReservEntryFrom
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:177` — `InsertReservEntry2.TESTFIELD("Qty. per Unit of Measure");`

---

### Codeunit 99000830.SetApplyFromEntryNo

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetApplyFromEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetApplyToEntryNo

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetApplyToEntryNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetBinding

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetBinding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetPlanningFlexibility

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MakeConnection → Codeunit 99000830.SetPlanningFlexibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetQtyToHandleAndInvoice

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.SaveItemTrackingAsSurplus → Codeunit 99000830.SetQtyToHandleAndInvoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.GetItem

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000831.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:884` — `Item.GET(ItemNo);`

---

### Codeunit 99000831.ModifyActionMessage

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000831.ModifyActionMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000831.ModifyActionMessageDating

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000831.ModifyActionMessageDating
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 99000765 | READ | 1 |
| Table 99000849 | READ | 9 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 99000849 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",
                                            DATABASE::"Purchase Line"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:495` — `EXIT;`
- **exit** — IF (NOT ReservEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:498` — `EXIT;`
- **exit** — IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:502` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:504-505` — `ActionMessageEntry.SETCURRENTKEY(
        "Source Type","Source Subtype","Source ID","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:506` — `ActionMessageEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:507` — `ActionMessageEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:508` — `ActionMessageEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:509` — `ActionMessageEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:510` — `ActionMessageEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:511` — `ActionMessageEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:512` — `ActionMessageEntry.SETRANGE(Quantity,0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:516-517` — `ReservEntry2.SETRANGE(
        "Reservation Status",ReservEntry2."Reservation Status"::Reservation,ReservEntry2."Reservation Status"::Tracking);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:520` — `ManufacturingSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:527` — `ActionMessageEntry.DELETEALL;`
- **exit** — IF (FirstDate = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:530` — `EXIT;`
- **exit** — IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:534` — `EXIT;`
- **exit** — IF (ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:537` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:539` — `ActionMessageEntry.RESET;`

---

### Codeunit 99000831.TransferLineWithItemTracking

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000831.TransferLineWithItemTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:1299-1300` — `EXIT((ReservEntry."Source Type" = DATABASE::"Transfer Line") AND
        ((ReservEntry."Serial No." <> '') OR (ReservEntry."Lot No." <> '')));`

---

### Codeunit 99000845.AutoTrack

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000845.AutoTrack
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2591` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (CalcReservEntry."Item No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2593` — `EXIT;`
- **exit** — IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2597` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]) THEN → IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2601` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) THEN → IF (CalcReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2606` — `EXIT;`
- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2614` — `EXIT;`

---

### Codeunit 99000845.FieldFilterNeeded

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.FieldFilterNeeded
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2155` — `EXIT(FieldFilterNeeded2(ReservEntry,Positive,Field));`

---

### Codeunit 99000845.FieldFilterNeeded2

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MatchSurplus → Codeunit 99000845.FieldFilterNeeded2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **exit** — CASE (Field) = 0 → IF (NOT ItemTrackingCode."Lot Specific Tracking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2171` — `EXIT(FALSE);`
- **exit** — CASE (Field) = 1 → IF (NOT ItemTrackingCode."SN Specific Tracking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2177` — `EXIT(FALSE);`
- **error** — CASE (Field) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2181` — `ERROR(Text004);`
- **record_filter** — IF (FieldValue <> '') THEN → IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2188` — `ReservEntry2.SETRANGE("Lot No.",FieldValue)`
- **record_filter** — IF (FieldValue <> '') THEN → IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2190` — `ReservEntry2.SETFILTER("Lot No.",'%1|%2',FieldValue,'');`
- **exit** — IF (FieldValue <> '') ELSE → IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2194` — `EXIT(FALSE)`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2198` — `EXIT(TRUE);`

---

### Codeunit 99000845.FindDate

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.FindDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT ReservEntry2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3284` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3310` — `EXIT(LastDate);`

---

### Codeunit 99000845.GetAvailabilityFilter

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.GetAvailabilityFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2208` — `EXIT(GetAvailabilityFilter2(AvailabilityDate,Positive));`

---

### Codeunit 99000845.GetAvailabilityFilter2

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.MatchSurplus → Codeunit 99000845.GetAvailabilityFilter2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2216` — `ReservEntry2.SETFILTER("Expected Receipt Date",'..%1',AvailabilityDate)`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2218` — `ReservEntry2.SETFILTER("Expected Receipt Date",'>=%1',AvailabilityDate);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2220` — `EXIT(ReservEntry2.GETFILTER("Expected Receipt Date"));`

---

### Codeunit 99000845.GetFieldFilter

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.IssueActionMessage → Codeunit 99000845.GetFieldFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2203` — `EXIT(FieldFilter);`

---

### Codeunit 99000845.GetSourceAsmHeaderValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceAsmHeaderValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2951` — `AssemblyHeader.GET(ReservEntry."Source Subtype",ReservEntry."Source ID");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2956` — `EXIT(AssemblyHeader."Remaining Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2958` — `EXIT(AssemblyHeader."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceAsmLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceAsmLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2966` — `AssemblyLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2971` — `EXIT(AssemblyLine."Remaining Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2973` — `EXIT(AssemblyLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceItemJnlLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceItemJnlLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2887` — `ItemJnlLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2892` — `EXIT(ItemJnlLine."Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2894` — `EXIT(ItemJnlLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceItemLedgEntryValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceItemLedgEntryValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2827` — `ItemLedgEntry.GET(ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2832` — `EXIT(ItemLedgEntry."Remaining Quantity");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2834` — `EXIT(ItemLedgEntry.Quantity);`

---

### Codeunit 99000845.GetSourceJobJnlLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceJobJnlLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2902` — `JobJnlLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2907` — `EXIT(JobJnlLine."Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2909` — `EXIT(JobJnlLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceJobPlanningLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceJobPlanningLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3028` — `JobPlanningLine.SETCURRENTKEY("Job Contract Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3029` — `JobPlanningLine.SETRANGE("Job Contract Entry No.",ReservEntry."Source Ref. No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3030` — `JobPlanningLine.FINDFIRST;`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3035` — `EXIT(JobPlanningLine."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3037` — `EXIT(JobPlanningLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourcePlanningCompValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourcePlanningCompValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000829 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2981-2983` — `PlanningComponent.GET(
        ReservEntry."Source ID",ReservEntry."Source Batch Name",
        ReservEntry."Source Prod. Order Line",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2988` — `EXIT(PlanningComponent."Net Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2990` — `EXIT(PlanningComponent."Expected Quantity (Base)");`

---

### Codeunit 99000845.GetSourceProdOrderCompValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceProdOrderCompValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2932-2936` — `ProdOrderComp.GET(
        ReservEntry."Source Subtype",
        ReservEntry."Source ID",
        ReservEntry."Source Prod. Order Line",
        ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2941` — `EXIT(ProdOrderComp."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2943` — `EXIT(ProdOrderComp."Expected Qty. (Base)");`

---

### Codeunit 99000845.GetSourceProdOrderLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceProdOrderLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2917` — `ProdOrderLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Prod. Order Line");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2922` — `EXIT(ProdOrderLine."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2924` — `EXIT(ProdOrderLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourcePurchLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourcePurchLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2872` — `PurchLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2877` — `EXIT(PurchLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2879` — `EXIT(PurchLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceReqLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceReqLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2857` — `ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2862` — `EXIT(ReqLine."Net Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2864` — `EXIT(ReqLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceSalesLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceSalesLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2842` — `SalesLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2847` — `EXIT(SalesLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2849` — `EXIT(SalesLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceServLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceServLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3013` — `ServLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3018` — `EXIT(ServLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3020` — `EXIT(ServLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceTransLineValue

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceTransLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2998` — `TransLine.GET(ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3003` — `EXIT(TransLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3005` — `EXIT(TransLine."Quantity (Base)");`

---

### Codeunit 99000845.ProdJnlLineEntry

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CheckQuantityIsCompletelyReleased → Codeunit 99000845.ProdJnlLineEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3877-3878` — `WITH ReservationEntry DO
        EXIT(("Source Type" = DATABASE::"Item Journal Line") AND ("Source Subtype" = 6));`

---

### Codeunit 99000855.AtSKU

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.TextCaption

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.CheckQuantityIsCompletelyReleased → Table 337.TextCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE ("Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:181` — `EXIT(ItemLedgEntry.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:183` — `EXIT(SalesLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Requisition Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:185` — `EXIT(ReqLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:187` — `EXIT(PurchLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Item Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:189` — `EXIT(ItemJnlLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:191` — `EXIT(JobJnlLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:193` — `EXIT(ProdOrderLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:195` — `EXIT(ProdOrderComp.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:197` — `EXIT(AssemblyHeader.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:199` — `EXIT(AssemblyLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:201` — `EXIT(TransLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:203` — `EXIT(ServLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:205` — `EXIT(Text001);`

---

### Table 99000849.TransferFromReservEntry

- Depth: 5
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.IssueActionMessage → Table 99000849.TransferFromReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.SetAssemblyHeader

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceAsmHeaderValue → Codeunit 99000845.SetAssemblyHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:333` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetAssemblyLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceAsmLineValue → Codeunit 99000845.SetAssemblyLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:366` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetItemJnlLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceItemJnlLineValue → Codeunit 99000845.SetItemJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:230` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetItemLedgEntry

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceItemLedgEntryValue → Codeunit 99000845.SetItemLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:435` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetJobJnlLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceJobJnlLineValue → Codeunit 99000845.SetJobJnlLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |

---

### Codeunit 99000845.SetJobPlanningLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceJobPlanningLineValue → Codeunit 99000845.SetJobPlanningLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:584` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetPlanningComponent

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourcePlanningCompValue → Codeunit 99000845.SetPlanningComponent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:401` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetProdOrderComponent

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceProdOrderCompValue → Codeunit 99000845.SetProdOrderComponent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:299` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetProdOrderLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceProdOrderLineValue → Codeunit 99000845.SetProdOrderLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:265` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetPurchLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourcePurchLineValue → Codeunit 99000845.SetPurchLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:194` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetReqLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceReqLineValue → Codeunit 99000845.SetReqLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:159` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetSalesLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceSalesLineValue → Codeunit 99000845.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:125` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetServLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceServLineValue → Codeunit 99000845.SetServLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:516` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetTransferLine

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.SourceQuantity → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceTransLineValue → Codeunit 99000845.SetTransferLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:471` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.UpdateDating

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000831.CloseReservEntry → Codeunit 99000845.AutoTrack → Codeunit 99000845.UpdateDating
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |
| Table 246 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3319` — `EXIT;`
- **exit** — IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3322` — `EXIT;`
- **exit** — IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") THEN → IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3326` — `EXIT;`
- **exit** — IF (NOT FilterReservEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3332` — `EXIT;`
- **exit** — IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) ELSE → IF (FilterReservEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3339` — `EXIT;`
- **record_filter** — IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3340-3341` — `FilterReservEntry.SETRANGE("Reservation Status",FilterReservEntry."Reservation Status"::Reservation,
          FilterReservEntry."Reservation Status"::Tracking);`
- **exit** — IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) ELSE → IF (NOT FilterReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3343` — `EXIT;`
- **record_lookup** — IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3344-3346` — `REPEAT
          IF ReservEntry2.GET(FilterReservEntry."Entry No.",NOT FilterReservEntry.Positive) THEN
            ReservEngineMgt.ModifyActionMessageDating(ReservEntry2);`

---

### Codeunit 99000855.AdjustInvalidSettings

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.AdjustInvalidSettings
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000855.GetItem

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000855.txt:85` — `Item.GET(ItemNo);`

---

### Codeunit 99000855.GetMfgSetUp

- Depth: 6
- Call path: XMLport 50098.addItemTracking → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation → Codeunit 99000845.DeleteReservEntries2 → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.GetMfgSetUp
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotMfgSetUp) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000855.txt:91` — `HasGotMfgSetUp := MfgSetup.GET;`

---

## 4. Condition-to-data lineage

### XMLport 50098.addItemTracking

IF condition: nTableID<>DATABASE::"Item Journal Line"
- Source: XMLPort50098.txt:1305
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: nTableID, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50098.doAfterImportRecord

IF condition: NOT bGotHeadings
- Source: XMLPort50098.txt:998
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: bGotHeadings
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: bAllowInserts
- Source: XMLPort50098.txt:1003
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT bGotHeadings) = False
    - Unresolved incoming values: bAllowInserts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT bAllowUpdates
- Source: XMLPort50098.txt:1004
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True
    - Unresolved incoming values: bAllowUpdates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lbDidInsert AND (nTableID = 83)
- Source: XMLPort50098.txt:1010
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = True
    - lbDidInsert := TRUE (source line 1006)
    - Unresolved incoming values: nTableID
  - Incoming path 2: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = False
    - lbDidInsert := rrRecRef.INSERT(bRunOnInsert) (source line 1008)
      - Upstream bRunOnInsert has no tracked assignment on this path
    - Unresolved incoming values: nTableID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: bAllowUpdates AND NOT lbDidInsert
- Source: XMLPort50098.txt:1015
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = True -> IF (lbDidInsert AND (nTableID = 83)) = True
    - Unresolved incoming values: bAllowUpdates, lbDidInsert
  - Incoming path 2: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = False -> IF (lbDidInsert AND (nTableID = 83)) = True
    - Unresolved incoming values: bAllowUpdates, lbDidInsert
  - Incoming path 3: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = True -> IF (lbDidInsert AND (nTableID = 83)) = False
    - lbDidInsert := TRUE (source line 1006)
    - Unresolved incoming values: bAllowUpdates
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: rrRecRef.FIND('=')
- Source: XMLPort50098.txt:1016
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = True -> IF (lbDidInsert AND (nTableID = 83)) = True -> IF (bAllowUpdates AND NOT lbDidInsert) = True
  - Incoming path 2: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = False -> IF (lbDidInsert AND (nTableID = 83)) = True -> IF (bAllowUpdates AND NOT lbDidInsert) = True
  - Incoming path 3: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = True -> IF (lbDidInsert AND (nTableID = 83)) = False -> IF (bAllowUpdates AND NOT lbDidInsert) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (txtNoteValue <> '') OR (txtLinkURL <> '')
- Source: XMLPort50098.txt:1023
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = True -> IF (lbDidInsert AND (nTableID = 83)) = True -> IF (bAllowUpdates AND NOT lbDidInsert) = True -> IF (rrRecRef.FIND('=')) = True
    - Unresolved incoming values: txtNoteValue, txtLinkURL
  - Incoming path 2: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = False -> IF (lbDidInsert AND (nTableID = 83)) = True -> IF (bAllowUpdates AND NOT lbDidInsert) = True -> IF (rrRecRef.FIND('=')) = True
    - Unresolved incoming values: txtNoteValue, txtLinkURL
  - Incoming path 3: IF (NOT bGotHeadings) = False -> IF (bAllowInserts) = True -> IF (NOT bAllowUpdates) = True -> IF (lbDidInsert AND (nTableID = 83)) = False -> IF (bAllowUpdates AND NOT lbDidInsert) = True -> IF (rrRecRef.FIND('=')) = True
    - Unresolved incoming values: txtNoteValue, txtLinkURL
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50098.doBlobImport

CASE condition: nTableID
- Source: XMLPort50098.txt:1363
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50098.doInternalPreProcessing

IF condition: (nTableID=DATABASE::Item) AND (pfrField.NUMBER=8)
- Source: XMLPort50098.txt:1245
- Table field references:
  - pfrField.NUMBER: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: nTableID, DATABASE, pfrField.NUMBER
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lrecItemUOM.INSERT
- Source: XMLPort50098.txt:1249
- Table field references:
  - lrecItemUOM.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((nTableID=DATABASE::Item) AND (pfrField.NUMBER=8)) = True
    - Unresolved incoming values: lrecItemUOM.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (nTableID=DATABASE::Resource) AND (pfrField.NUMBER=18)
- Source: XMLPort50098.txt:1251
- Table field references:
  - pfrField.NUMBER: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((nTableID=DATABASE::Item) AND (pfrField.NUMBER=8)) = False
    - Unresolved incoming values: nTableID, DATABASE, pfrField.NUMBER
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lrecResourceUOM.INSERT
- Source: XMLPort50098.txt:1255
- Table field references:
  - lrecResourceUOM.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((nTableID=DATABASE::Item) AND (pfrField.NUMBER=8)) = False -> IF ((nTableID=DATABASE::Resource) AND (pfrField.NUMBER=18)) = True
    - Unresolved incoming values: lrecResourceUOM.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (nTableID=DATABASE::Contact) AND (pfrField.NUMBER=1) AND (ptxtValue='')
- Source: XMLPort50098.txt:1257
- Table field references:
  - pfrField.NUMBER: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((nTableID=DATABASE::Item) AND (pfrField.NUMBER=8)) = False -> IF ((nTableID=DATABASE::Resource) AND (pfrField.NUMBER=18)) = False
    - Unresolved incoming values: nTableID, DATABASE, pfrField.NUMBER, ptxtValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50098.formatFileFields

IF condition: COPYSTR(atxtFieldData[nFileFldCount], 1, 1)='*'
- Source: XMLPort50098.txt:1091
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: atxtFieldData, nFileFldCount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50098.getFieldNames

IF condition: atxtFieldData[lnFileFldIndex] = 'RECORDLINK'
- Source: XMLPort50098.txt:1053
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: atxtFieldData, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: atxtFieldData[lnFileFldIndex] = 'RECORDLINK DESCRIPTION'
- Source: XMLPort50098.txt:1055
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK') = False
    - Unresolved incoming values: atxtFieldData, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (atxtFieldData[lnFileFldIndex] = ltxtFieldName) OR                (atxtFieldData[lnFileFldIndex] = ltxtSQLFieldName)
- Source: XMLPort50098.txt:1064
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK') = False -> IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK DESCRIPTION') = False
    - ltxtSQLFieldName := UPPERCASE(CONVERTSTR(lfrField.NAME, '."\/''', '_____')) (source line 1063)
      - Upstream lfrField.NAME has no tracked assignment on this path
    - Unresolved incoming values: atxtFieldData, lnFileFldIndex, ltxtFieldName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: anFieldRefIDs[lnFileFldIndex]=0
- Source: XMLPort50098.txt:1073
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK') = True
    - Unresolved incoming values: anFieldRefIDs, lnFileFldIndex
  - Incoming path 2: IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK') = False -> IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK DESCRIPTION') = True
    - Unresolved incoming values: anFieldRefIDs, lnFileFldIndex
  - Incoming path 3: IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK') = False -> IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK DESCRIPTION') = False -> IF ((atxtFieldData[lnFileFldIndex] = ltxtFieldName) OR                (atxtFieldData[lnFileFldIndex] = …) = True
    - Unresolved incoming values: anFieldRefIDs, lnFileFldIndex
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(ltcMisingField, TRUE, atxtFieldData[lnFileFldIndex], txtTableName)
- Source: XMLPort50098.txt:1074
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK') = True -> IF (anFieldRefIDs[lnFileFldIndex]=0) = True
    - Unresolved incoming values: ltcMisingField, atxtFieldData, lnFileFldIndex, txtTableName
  - Incoming path 2: IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK') = False -> IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK DESCRIPTION') = True -> IF (anFieldRefIDs[lnFileFldIndex]=0) = True
    - Unresolved incoming values: ltcMisingField, atxtFieldData, lnFileFldIndex, txtTableName
  - Incoming path 3: IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK') = False -> IF (atxtFieldData[lnFileFldIndex] = 'RECORDLINK DESCRIPTION') = False -> IF ((atxtFieldData[lnFileFldIndex] = ltxtFieldName) OR                (atxtFieldData[lnFileFldIndex] = …) = True -> IF (anFieldRefIDs[lnFileFldIndex]=0) = True
    - Unresolved incoming values: ltcMisingField, atxtFieldData, lnFileFldIndex, txtTableName
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50098.getOptionFromText

IF condition: NOT EVALUATE(rnOptionVal, ptxtValue)
- Source: XMLPort50098.txt:1218
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: rnOptionVal, ptxtValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lnStrPos = 0
- Source: XMLPort50098.txt:1221
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT EVALUATE(rnOptionVal, ptxtValue)) = True
    - lnStrPos := STRPOS(ltxtOptionStr, UPPERCASE(ptxtValue)+',') (source line 1220)
      - Upstream ltxtOptionStr has no tracked assignment on this path
      - Upstream ptxtValue has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(ltcBadOption, TRUE, ptxtValue, nRecNum, pfrFieldRef.NAME)
- Source: XMLPort50098.txt:1222
- Table field references:
  - pfrFieldRef.NAME: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT EVALUATE(rnOptionVal, ptxtValue)) = True -> IF (lnStrPos = 0) = True
    - Unresolved incoming values: ltcBadOption, ptxtValue, nRecNum, pfrFieldRef.NAME
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ltxtOptionStr[lnCharPos]=','
- Source: XMLPort50098.txt:1229
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT EVALUATE(rnOptionVal, ptxtValue)) = True -> IF (lnStrPos = 0) = True -> IF (NOT CONFIRM(ltcBadOption, TRUE, ptxtValue, nRecNum, pfrFieldRef.NAME)) = True
    - Unresolved incoming values: ltxtOptionStr, lnCharPos
  - Incoming path 2: IF (NOT EVALUATE(rnOptionVal, ptxtValue)) = True -> IF (lnStrPos = 0) = True -> IF (NOT CONFIRM(ltcBadOption, TRUE, ptxtValue, nRecNum, pfrFieldRef.NAME)) = False
    - Unresolved incoming values: ltxtOptionStr, lnCharPos
  - Incoming path 3: IF (NOT EVALUATE(rnOptionVal, ptxtValue)) = True -> IF (lnStrPos = 0) = False
    - Unresolved incoming values: ltxtOptionStr, lnCharPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50098.insertRecordLink

IF condition: txtNoteValue<>''
- Source: XMLPort50098.txt:1392
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: txtNoteValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (txtLinkDesc<>'') OR (txtNoteValue<>'')
- Source: XMLPort50098.txt:1401
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (txtNoteValue<>'') = True
    - Unresolved incoming values: txtLinkDesc, txtNoteValue
  - Incoming path 2: IF (txtNoteValue<>'') = False
    - Unresolved incoming values: txtLinkDesc, txtNoteValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### XMLport 50098.populateFields

CASE condition: anFieldRefIDs[lnFileFldIndex]
- Source: XMLPort50098.txt:1122
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FORMAT(lfrField.TYPE)
- Source: XMLPort50098.txt:1132
- Table field references:
  - lfrField.TYPE: unresolved (record_variable_not_found)
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: abFieldValidate[lnFileFldIndex]
- Source: XMLPort50098.txt:1134
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) IN ('Option')
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: abFieldValidate[lnFileFldIndex]
- Source: XMLPort50098.txt:1139
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) IN ('Code', 'Text')
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: abFieldValidate[lnFileFldIndex]
- Source: XMLPort50098.txt:1146
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) IN ('Date')
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: abFieldValidate[lnFileFldIndex]
- Source: XMLPort50098.txt:1154
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) IN ('DateTime')
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: abFieldValidate[lnFileFldIndex]
- Source: XMLPort50098.txt:1162
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) IN ('Time')
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: abFieldValidate[lnFileFldIndex]
- Source: XMLPort50098.txt:1170
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) IN ('DateFormula')
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: abFieldValidate[lnFileFldIndex]
- Source: XMLPort50098.txt:1177
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) IN ('Boolean')
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ltxtValue<>''
- Source: XMLPort50098.txt:1185
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) unmatched
    - Unresolved incoming values: ltxtValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: abFieldValidate[lnFileFldIndex]
- Source: XMLPort50098.txt:1187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) unmatched -> IF (ltxtValue<>'') = True
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
  - Incoming path 2: CASE anFieldRefIDs[lnFileFldIndex] unmatched -> CASE FORMAT(lfrField.TYPE) unmatched -> IF (ltxtValue<>'') = False
    - Unresolved incoming values: abFieldValidate, lnFileFldIndex
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.OpenFileDialog

IF condition: DialagResult.CompareTo(DialagResult.OK) = 0
- Source: Codeunit419.txt:562
- Table field references:
  - DialagResult.OK: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DialagResult.OK
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CreateEntry

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:46
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertReservEntry."Quantity (Base)" = 0
- Source: Codeunit99000830.txt:47
- Table field references:
  - InsertReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True
    - Unresolved incoming values: InsertReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)
- Source: Codeunit99000830.txt:64
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
  - ReservEntry -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
  - Incoming path 3: IF (Status < Status::Surplus) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QtyToHandleAndInvoiceIsSet
- Source: Codeunit99000830.txt:66
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:71
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QtyToHandleAndInvoiceIsSet
- Source: Codeunit99000830.txt:89
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Reservation
- Source: Codeunit99000830.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferredFromEntryNo = 0
- Source: Codeunit99000830.txt:97
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 2: IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Reservation
- Source: Codeunit99000830.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferredFromEntryNo = 0
- Source: Codeunit99000830.txt:111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 2: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 3: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecificationExists
- Source: Codeunit99000830.txt:117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - Incoming path 2: CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TrackingSpecificationExists) = True -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE 
    - Unresolved incoming values: Status
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:244
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: Codeunit396.txt:249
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
- Source: Codeunit396.txt:250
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
- Source: Codeunit396.txt:253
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
- Source: Codeunit396.txt:264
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
- Source: Codeunit396.txt:265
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
- Source: Codeunit396.txt:272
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
- Source: Codeunit396.txt:273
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
- Source: Codeunit396.txt:278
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
- Source: Codeunit396.txt:282
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:285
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
- Source: Codeunit396.txt:291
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
- Source: Codeunit396.txt:297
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
- Source: Codeunit396.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.GetDirectoryName

IF condition: FileName = ''
- Source: Codeunit419.txt:429
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.GetToFilterText

IF condition: FilterString <> ''
- Source: Codeunit419.txt:505
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilterString
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: UPPERCASE(GetExtension(FileName))
- Source: Codeunit419.txt:508
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutExt = ''
- Source: Codeunit419.txt:532
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FilterString <> '') = True -> CASE UPPERCASE(GetExtension(FileName)) IN ('DOC')
    - OutExt := WordFileType (source line 510)
      - Upstream WordFileType has no tracked assignment on this path
  - Incoming path 2: IF (FilterString <> '') = True -> CASE UPPERCASE(GetExtension(FileName)) IN ('DOCX')
    - OutExt := Word2007FileType (source line 512)
      - Upstream Word2007FileType has no tracked assignment on this path
  - Incoming path 3: IF (FilterString <> '') = True -> CASE UPPERCASE(GetExtension(FileName)) IN ('XLS')
    - OutExt := ExcelFileType (source line 514)
      - Upstream ExcelFileType has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.AdjustDateIfItemLedgerEntry

IF condition: ReservEntry."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:532
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" > 0
- Source: Codeunit99000830.txt:533
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CheckValidity

IF condition: ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation
- Source: Codeunit99000830.txt:482
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReservEntry."Source Type"
- Source: Codeunit99000830.txt:485
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsError
- Source: Codeunit99000830.txt:510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - IsError := NOT (ReservEntry."Source Subtype" IN [1,5]) (source line 487)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
  - Incoming path 2: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - IsError := NOT (ReservEntry."Source Subtype" IN [1,5]) (source line 489)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
  - Incoming path 3: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Prod. Order Line",         DATABASE::"Prod. Order Componen…
    - IsError := (ReservEntry."Source Subtype" = 4) OR             ((ReservEntry."Source Subtype" = 1) AND (ReservEntry.Binding = ReservEntry.Binding::" ")) (source line 492)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
      - Upstream ReservEntry.Binding has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SetupSplitReservEntry

IF condition: TempTrkgSpec1.FINDSET
- Source: Codeunit99000830.txt:547
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonReleasedQty <> 0
- Source: Codeunit99000830.txt:552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False
    - NonReleasedQty := ReservEntry."Quantity (Base)" (source line 546)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:556
- Table field references:
  - TempTrkgSpec1 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec1."Source Type", DATABASE
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec1."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)
- Source: Codeunit99000830.txt:563
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDSET
- Source: Codeunit99000830.txt:567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonReleasedQty <> 0
- Source: Codeunit99000830.txt:572
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:576
- Table field references:
  - TempTrkgSpec2 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SignFactor

CASE condition: ReservEntry."Source Type"
- Source: Codeunit99000830.txt:425
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:427
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 1
- Source: Codeunit99000830.txt:432
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:437
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Subtype" = 4) AND Inbound
- Source: Codeunit99000830.txt:442
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line")
    - Unresolved incoming values: ReservEntry."Source Subtype", Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [1,3,4,5]
- Source: Codeunit99000830.txt:445
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line") -> IF ((ReservEntry."Source Subtype" = 4) AND Inbound) = False
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 0
- Source: Codeunit99000830.txt:464
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3]
- Source: Codeunit99000830.txt:469
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Service Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SplitReservEntry

IF condition: NOT TrackingSpecificationExists
- Source: Codeunit99000830.txt:721
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FirstSplit
- Source: Codeunit99000830.txt:722
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True
    - Unresolved incoming values: FirstSplit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrkgSpec1.FINDFIRST
- Source: Codeunit99000830.txt:731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001
- Source: Codeunit99000830.txt:740
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000830.txt:744
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001
- Source: Codeunit99000830.txt:752
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.Positive AND SalesSetup."Exact Cost Reversing Mandatory"
- Source: Codeunit99000830.txt:754
- Table field references:
  - ReservEntry2.Positive AND SalesSetup: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CollectTrackingSpecification

IF condition: NOT TempTrackingSpecification.FINDSET
- Source: Codeunit99000845.txt:2770
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.ClearApplFromToItemEntry

IF condition: Positive
- Source: Table337.txt:332
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SetNoSeriesLineFilter

IF condition: StartDate = 0D
- Source: Codeunit396.txt:341
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FINDLAST
- Source: Codeunit396.txt:347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate = 0D) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 2: IF (StartDate = 0D) = False
    - Unresolved incoming values: NoSeriesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.GetExtension

IF condition: FileExtension <> ''
- Source: Codeunit419.txt:543
- Assignment provenance: path_specific; symbolic only, not evaluated
    - FileExtension := PathHelper.GetExtension(Name) (source line 541)
      - Upstream Name has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrackingOption

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.BalanceLists

IF condition: NOT TempTrkgSpec1.FINDLAST
- Source: Codeunit99000830.txt:598
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1.FINDLAST
- Source: Codeunit99000830.txt:607
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempTrkgSpec1.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
  - Incoming path 2: IF (NOT TempTrkgSpec1.FINDLAST) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2."Serial No." = ''
- Source: Codeunit99000830.txt:618
- Table field references:
  - TempTrkgSpec2 -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec2."Serial No."
  - Incoming path 2: IF (NOT TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec1.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec2."Serial No."
  - Incoming path 3: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = False
    - Unresolved incoming values: TempTrkgSpec2."Serial No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2."Lot No." = ''
- Source: Codeunit99000830.txt:620
- Table field references:
  - TempTrkgSpec2 -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True
    - Unresolved incoming values: TempTrkgSpec2."Lot No."
  - Incoming path 2: IF (NOT TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True
    - Unresolved incoming values: TempTrkgSpec2."Lot No."
  - Incoming path 3: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec2."Serial No." = '') = True
    - Unresolved incoming values: TempTrkgSpec2."Lot No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1.FINDLAST
- Source: Codeunit99000830.txt:623
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
  - Incoming path 2: IF (NOT TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
  - Incoming path 3: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDLAST
- Source: Codeunit99000830.txt:632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - Incoming path 2: IF (NOT TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - Incoming path 3: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1."Serial No." = ''
- Source: Codeunit99000830.txt:643
- Table field references:
  - TempTrkgSpec1 -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec1."Serial No."
  - Incoming path 2: IF (NOT TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec1."Serial No."
  - Incoming path 3: IF (NOT TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2.FINDLAST) = True
    - Unresolved incoming values: TempTrkgSpec1."Serial No."
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1."Lot No." = ''
- Source: Codeunit99000830.txt:645
- Table field references:
  - TempTrkgSpec1 -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2.FINDLAST) = True -> IF (TempTrkgSpec1."Serial No." = '') = True
    - Unresolved incoming values: TempTrkgSpec1."Lot No."
  - Incoming path 2: IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2.FINDLAST) = True -> IF (TempTrkgSpec1."Serial No." = '') = True
    - Unresolved incoming values: TempTrkgSpec1."Lot No."
  - Incoming path 3: IF (TempTrkgSpec1.FINDLAST) = False -> IF (TempTrkgSpec2."Serial No." = '') = True -> IF (TempTrkgSpec2."Lot No." = '') = True -> IF (TempTrkgSpec1.FINDLAST) = True -> IF (TempTrkgSpec2.FINDLAST) = True -> IF (TempTrkgSpec1."Serial No." = '') = True
    - Unresolved incoming values: TempTrkgSpec1."Lot No."
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDLAST
- Source: Codeunit99000830.txt:648
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")
- Source: Codeunit99000830.txt:657
- Table field references:
  - TempTrkgSpec1.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE 
    - Unresolved incoming values: TempTrkgSpec1."Quantity (Base)", TempTrkgSpec2."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE 
    - Unresolved incoming values: TempTrkgSpec1."Quantity (Base)", TempTrkgSpec2."Quantity (Base)"
  - Incoming path 3: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE 
    - Unresolved incoming values: TempTrkgSpec1."Quantity (Base)", TempTrkgSpec2."Quantity (Base)"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1.FINDLAST
- Source: Codeunit99000830.txt:662
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
  - Incoming path 2: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
  - Incoming path 3: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDLAST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDLAST
- Source: Codeunit99000830.txt:666
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = False
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - Incoming path 2: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = False
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - Incoming path 3: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = False
    - Unresolved incoming values: TempTrkgSpec2.FINDLAST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TempTrkgSpec1."Quantity (Base)") < ABS(TempTrkgSpec2."Quantity (Base)")
- Source: Codeunit99000830.txt:672
- Table field references:
  - TempTrkgSpec1.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = False
    - Unresolved incoming values: TempTrkgSpec1."Quantity (Base)", TempTrkgSpec2."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = False
    - Unresolved incoming values: TempTrkgSpec1."Quantity (Base)", TempTrkgSpec2."Quantity (Base)"
  - Incoming path 3: CASE  -> IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = False
    - Unresolved incoming values: TempTrkgSpec1."Quantity (Base)", TempTrkgSpec2."Quantity (Base)"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec3.FINDSET
- Source: Codeunit99000830.txt:703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3.FINDSET
  - Incoming path 2: IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3.FINDSET
  - Incoming path 3: IF (TempTrkgSpec2.FINDLAST) = True -> CASE  -> IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec4.FINDSET
- Source: Codeunit99000830.txt:709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> CASE  -> CASE  -> IF (TempTrkgSpec3.FINDSET) = True -> CASE 
    - Unresolved incoming values: TempTrkgSpec4.FINDSET
  - Incoming path 2: IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> CASE  -> CASE  -> IF (TempTrkgSpec3.FINDSET) = True -> CASE 
    - Unresolved incoming values: TempTrkgSpec4.FINDSET
  - Incoming path 3: IF (ABS(TempTrkgSpec1."Quantity (Base)") = ABS(TempTrkgSpec2."Quantity (Base)")) = True -> IF (TempTrkgSpec1.FINDLAST) = True -> CASE  -> CASE  -> IF (TempTrkgSpec3.FINDSET) = True -> CASE 
    - Unresolved incoming values: TempTrkgSpec4.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries2

IF condition: ReservEntry.ISEMPTY
- Source: Codeunit99000845.txt:1914
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)
- Source: Codeunit99000845.txt:1928
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")
- Source: Codeunit99000845.txt:1929
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Source Batch Name [Field 13, Code10]
  - ReservEntry -> Table 337 (Reservation Entry).Source Ref. No. [Field 15, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit99000845.txt:1933
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemTrackingHandling
- Source: Codeunit99000845.txt:1935
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))
- Source: Codeunit99000845.txt:1943
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match)
    - Unresolved incoming values: CurrentSerialNo, CurrentLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)
- Source: Codeunit99000845.txt:1945
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True
    - QtyToReleaseForLotSN := QuantityTracked2(ReservEntry) (source line 1944)
      - Upstream ReservEntry has no tracked assignment on this path
    - Unresolved incoming values: CurrentQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyTracked * DownToQuantity < 0
- Source: Codeunit99000845.txt:1956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None)
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: SignFactor, QtyTracked
  - Incoming path 3: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: SignFactor, QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyTracked) < ABS(DownToQuantity)
- Source: Codeunit99000845.txt:1959
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: QtyTracked
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET AND (QtyToRelease <> 0)
- Source: Codeunit99000845.txt:1966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Depends on QtyTracked assigned QuantityTracked(ReservEntry) at line 1924
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: Codeunit99000845.txt:1967
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:1985
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DeleteAll AND                      ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))
- Source: Codeunit99000845.txt:1989
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 3: CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")
- Source: Codeunit99000845.txt:2009
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 3: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:2010
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None
- Source: Codeunit99000845.txt:2019
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4."Quantity (Base)" > 0
- Source: Codeunit99000845.txt:2020
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRelease <> 0
- Source: Codeunit99000845.txt:2029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2032
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:2038
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QuantityIsValidated
- Source: Codeunit99000845.txt:2042
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 2: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 3: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.FINDFIRST
- Source: Codeunit99000845.txt:2051
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleItemTracking2
- Source: Codeunit99000845.txt:2057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 2: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 3: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RunThroughActionMsg
- Source: Codeunit99000845.txt:2060
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 2: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 3: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.GET(ActionMessageEntry."Reservation Entry",FALSE)
- Source: Codeunit99000845.txt:2063
- Table field references:
  - ActionMessageEntry -> Table 99000849 (Action Message Entry).Reservation Entry [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetIntegerPos

IF condition: No <> ''
- Source: Codeunit396.txt:468
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsDigit
- Source: Codeunit396.txt:472
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True
    - Unresolved incoming values: IsDigit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos = 0
- Source: Codeunit396.txt:473
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True -> IF (IsDigit) = True
    - Unresolved incoming values: EndPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.ReplaceNoText

IF condition: StartPos > 1
- Source: Codeunit396.txt:434
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartPos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EndPos < STRLEN(No)
- Source: Codeunit396.txt:436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True
    - Unresolved incoming values: EndPos, No
  - Incoming path 2: IF (StartPos > 1) = False
    - Unresolved incoming values: EndPos, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FixedLength > OldLength
- Source: Codeunit396.txt:440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False
    - OldLength := EndPos - StartPos + 1 (source line 439)
      - Upstream EndPos has no tracked assignment on this path
      - Upstream StartPos has no tracked assignment on this path
    - Unresolved incoming values: FixedLength
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLength > NewLength
- Source: Codeunit396.txt:442
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True
    - OldLength := FixedLength (source line 441)
      - Upstream FixedLength has no tracked assignment on this path
    - NewLength := STRLEN(NewNo) (source line 438)
      - Upstream NewNo has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRLEN(StartNo) + STRLEN(ZeroNo) + STRLEN(NewNo) + STRLEN(EndNo) > 20
- Source: Codeunit396.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 2: IF (StartPos > 1) = False -> IF (EndPos < STRLEN(No)) = True -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - Incoming path 3: IF (StartPos > 1) = True -> IF (EndPos < STRLEN(No)) = False -> IF (FixedLength > OldLength) = True -> IF (OldLength > NewLength) = True
    - ZeroNo := PADSTR('',OldLength - NewLength,'0') (source line 443)
      - Upstream OldLength has no tracked assignment on this path
      - Upstream NewLength has no tracked assignment on this path
    - Unresolved incoming values: StartNo, NewNo, EndNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.CloseReservEntry

IF condition: ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect
- Source: Codeunit99000831.txt:157
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Prospect - unverified; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000831.txt:162
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLineWithItemTracking(ReservEntry2)) AND            (((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND ReservEntry2.Positive ) …
- Source: Codeunit99000831.txt:165
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - ReservEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
  - ReservEntry2 -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
  - ReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservEntry2 -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
  - ReservEntry2 -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: Item."Order Tracking Policy", ReservEntry2, ReservEntry.Binding, ReservEntry2.Positive, ReservEntry2."Source Type", DATABASE, ReservEntry2."Serial No.", ReservEntry2."Lot No."
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: Item."Order Tracking Policy", ReservEntry2, ReservEntry.Binding, ReservEntry2.Positive, ReservEntry2."Source Type", DATABASE, ReservEntry2."Serial No.", ReservEntry2."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.Positive
- Source: Codeunit99000831.txt:175
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False
    - Unresolved incoming values: ReservEntry2.Positive
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False
    - Unresolved incoming values: ReservEntry2.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Quantity (Base)" = 0
- Source: Codeunit99000831.txt:186
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 183)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 183)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = False
    - ReservEntry2."Quantity (Base)" := ReservMgt.MatchSurplus(ReservEntry2,SurplusReservEntry,ReservEntry2."Quantity (Base)",NOT ReservEntry2.Positive,               AvailabilityDate,Item."Order Tracking Policy") (source line 183)
      - Upstream ReservEntry2 has no tracked assignment on this path
      - Upstream SurplusReservEntry has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000831.txt:192
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = False -> IF (ReservEntry2."Quantity (Base)" = 0) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: Codeunit99000831.txt:194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = False -> IF (ReservEntry2."Quantity (Base)" = 0) = False -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: DeleteAll
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReTrack
- Source: Codeunit99000831.txt:203
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = True
    - Unresolved incoming values: ReTrack
  - Incoming path 2: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = False -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = True
    - Unresolved incoming values: ReTrack
  - Incoming path 3: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Prospect) = True -> IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Surplus) = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) AND            (NOT TransferLin…) = False -> IF (ReservEntry2.Positive) = True -> IF (ReservEntry2."Quantity (Base)" = 0) = True
    - Unresolved incoming values: ReTrack
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CalcDownToQtySyncingToAssembly

IF condition: ReservEntry."Source Type" = DATABASE::"Sales Line"
- Source: Codeunit99000845.txt:3885
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) AND            (Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND            (Item."Replenishment System" = Item."Replenishment System"::Assembly)…
- Source: Codeunit99000845.txt:3887
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - Item -> Table 27 (Item).Assembly Policy [Field 910, Option]
  - Item -> Table 27 (Item).Replenishment System [Field 5419, Option]
  - SynchronizingSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Option member: Assembly Policy::Assemble-to-Order - resolved; allowed values: Assemble-to-Stock, Assemble-to-Order
- Option member: Replenishment System::Assembly - resolved; allowed values: Purchase, Prod. Order, , Assembly
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: Item."Order Tracking Policy", Item."Assembly Policy", Item."Replenishment System", SynchronizingSalesLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CheckQuantityIsCompletelyReleased

IF condition: QtyToRelease = 0
- Source: Codeunit99000845.txt:3938
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToRelease
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:3941
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: IF (QtyToRelease = 0) = False
    - Unresolved incoming values: ItemTrackingHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: Codeunit99000845.txt:3942
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (QtyToRelease = 0) = False -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ProdJnlLineEntry(ReservEntry)
- Source: Codeunit99000845.txt:3944
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = True
    - Unresolved incoming values: ReservEntry
  - Incoming path 2: IF (QtyToRelease = 0) = False -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = True
    - Unresolved incoming values: ReservEntry
  - Incoming path 3: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = False
    - Unresolved incoming values: ReservEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::Match
- Source: Codeunit99000845.txt:3948
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = True -> IF (NOT ProdJnlLineEntry(ReservEntry)) = True
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: IF (QtyToRelease = 0) = False -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = True -> IF (NOT ProdJnlLineEntry(ReservEntry)) = True
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 3: IF (QtyToRelease = 0) = True -> IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF (DeleteAll) = False -> IF (NOT ProdJnlLineEntry(ReservEntry)) = True
    - Unresolved incoming values: ItemTrackingHandling
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetItemSetup

IF condition: ReservEntry."Item No." <> Item."No."
- Source: Codeunit99000845.txt:3043
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Item No.", Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit99000845.txt:3045
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item No." <> Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.IssueActionMessage

IF condition: SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus
- Source: Codeunit99000845.txt:3094
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SurplusEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0
- Source: Codeunit99000845.txt:3097
- Table field references:
  - SurplusEntry.Quantity (Base) Action Message Adjustment: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", SurplusEntry."Action Message Adjustment"
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", SurplusEntry."Action Message Adjustment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.FINDLAST
- Source: Codeunit99000845.txt:3102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Quantity (Base)" > 0
- Source: Codeunit99000845.txt:3110
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)"
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)"
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None
- Source: Codeunit99000845.txt:3111
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Planning Flexibility [Field 34, Option]
- Option member: Planning Flexibility::None - resolved; allowed values: Unlimited, None
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True
    - Unresolved incoming values: SurplusEntry."Planning Flexibility"
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True
    - Unresolved incoming values: SurplusEntry."Planning Flexibility"
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True
    - Unresolved incoming values: SurplusEntry."Planning Flexibility"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])
- Source: Codeunit99000845.txt:3113
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: SurplusEntry."Source Type", DATABASE
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: SurplusEntry."Source Type", DATABASE
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: SurplusEntry."Source Type", DATABASE
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SurplusEntry.Binding
- Source: Codeunit99000845.txt:3122
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseGlobalSettings
- Source: Codeunit99000845.txt:3125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ")
    - Unresolved incoming values: UseGlobalSettings
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded(SurplusEntry,0)
- Source: Codeunit99000845.txt:3138
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False
    - Unresolved incoming values: SurplusEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded(SurplusEntry,1)
- Source: Codeunit99000845.txt:3140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True
    - Unresolved incoming values: SurplusEntry
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False
    - Unresolved incoming values: SurplusEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry3.FINDFIRST
- Source: Codeunit99000845.txt:3155
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = False -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::"Order-to-Order")
    - Unresolved incoming values: ReservEntry3.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FreeBinding
- Source: Codeunit99000845.txt:3169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True
    - Unresolved incoming values: FreeBinding
  - Incoming path 2: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True
    - Unresolved incoming values: FreeBinding
  - Incoming path 3: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True
    - Unresolved incoming values: FreeBinding
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('+')
- Source: Codeunit99000845.txt:3170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True -> IF (NOT FreeBinding) = True
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True
  - Incoming path 3: IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllDeletedEntry."Entry No." > 0
- Source: Codeunit99000845.txt:3171
- Table field references:
  - AllDeletedEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True
    - Unresolved incoming values: AllDeletedEntry."Entry No."
  - Incoming path 2: CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True
    - Unresolved incoming values: AllDeletedEntry."Entry No."
  - Incoming path 3: CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True
    - Unresolved incoming values: AllDeletedEntry."Entry No."
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit99000845.txt:3180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE SurplusEntry.Binding IN (SurplusEntry.Binding::" ") -> IF (UseGlobalSettings) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True -> IF (AllDeletedEntry."Entry No." > 0) = True
    - Unresolved incoming values: Found
  - Incoming path 2: IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = True -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True -> IF (AllDeletedEntry."Entry No." > 0) = True
    - Unresolved incoming values: Found
  - Incoming path 3: IF (UseGlobalSettings) = False -> IF (FieldFilterNeeded(SurplusEntry,0)) = False -> IF (FieldFilterNeeded(SurplusEntry,1)) = True -> IF (NOT FreeBinding) = True -> IF (ReservEntry.FIND('+')) = True -> IF (AllDeletedEntry."Entry No." > 0) = True
    - Unresolved incoming values: Found
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Codeunit99000845.txt:3187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3184)
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3184)
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = False -> CASE 
    - Found := TRUE (source line 3184)
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SKU."Replenishment System"
- Source: Codeunit99000845.txt:3196
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Replenishment System [Field 5419, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit99000845.txt:3216
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - Incoming path 2: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - Incoming path 3: IF (SurplusEntry."Reservation Status" < SurplusEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True
    - Unresolved incoming values: ReservEntry2."Source Type", DATABASE
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FINDFIRST
- Source: Codeunit99000845.txt:3217
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry2.FINDFIRST
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = True -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry2.FINDFIRST
  - Incoming path 3: IF (SurplusEntry."Quantity (Base)" + SurplusEntry."Action Message Adjustment" = 0) = False -> IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry2.FINDFIRST
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstDate <> 0D
- Source: Codeunit99000845.txt:3219
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3218)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - Incoming path 2: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3218)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - Incoming path 3: IF (ActionMessageEntry.FINDLAST) = True -> IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True
    - FirstDate := FindDate(ReservEntry2,0,TRUE) (source line 3218)
      - Upstream ReservEntry2 has no tracked assignment on this path
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FORMAT(MfgSetup."Default Dampener Period") = '') OR                ((ReservEntry2.Binding = ReservEntry2.Binding::"Order-to-Order") AND                 (ReservEntry2."Reservation Status" = ReservEntry2."Reservation Status"::Reservation))
- Source: Codeunit99000845.txt:3220
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Default Dampener Period [Field 40, DateFormula]
  - ReservEntry2 -> Table 337 (Reservation Entry).Binding [Field 32, Option]
  - ReservEntry2 -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True -> IF (FirstDate <> 0D) = True
    - Unresolved incoming values: MfgSetup."Default Dampener Period", ReservEntry2.Binding, ReservEntry2."Reservation Status"
  - Incoming path 2: IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True -> IF (FirstDate <> 0D) = True
    - Unresolved incoming values: MfgSetup."Default Dampener Period", ReservEntry2.Binding, ReservEntry2."Reservation Status"
  - Incoming path 3: IF (SurplusEntry."Quantity (Base)" > 0) = True -> IF (SurplusEntry."Planning Flexibility" = SurplusEntry."Planning Flexibility"::None) = True -> IF (NOT (SurplusEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"])) = True -> IF (ReservEntry2."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (ReservEntry2.FINDFIRST) = True -> IF (FirstDate <> 0D) = True
    - Unresolved incoming values: MfgSetup."Default Dampener Period", ReservEntry2.Binding, ReservEntry2."Reservation Status"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE(DateFormula,FirstDate) > ReservEntry2."Expected Receipt Date"
- Source: Codeunit99000845.txt:3227
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Expected Receipt Date [Field 22, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry2."Expected Receipt Date"
  - Incoming path 2: CASE 
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry2."Expected Receipt Date"
  - Incoming path 3: CASE 
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry2."Expected Receipt Date"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.MakeConnection

IF condition: Quantity < 0
- Source: Codeunit99000845.txt:2697
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry."Planning Flexibility" <> FromReservEntry."Planning Flexibility"::Unlimited
- Source: Codeunit99000845.txt:2704
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Planning Flexibility [Field 34, Option]
- Option member: Planning Flexibility::Unlimited - resolved; allowed values: Unlimited, None
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity < 0) = True
    - Unresolved incoming values: FromReservEntry."Planning Flexibility"
  - Incoming path 2: IF (Quantity < 0) = False
    - Unresolved incoming values: FromReservEntry."Planning Flexibility"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.MatchSurplus

IF condition: QtyToTrack = 0
- Source: Codeunit99000845.txt:2640
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToTrack
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False
    - Unresolved incoming values: SearchForSupply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,0)
- Source: Codeunit99000845.txt:2664
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,1)
- Source: Codeunit99000845.txt:2666
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.FIND(Search)
- Source: Codeunit99000845.txt:2668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 2653)
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 2653)
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '-' (source line 2659)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)
- Source: Codeunit99000845.txt:2671
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingPolicy = TrackingPolicy::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingPolicy = TrackingPolicy::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.ModifyActionMessage

IF condition: Delete
- Source: Codeunit99000845.txt:3261
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Delete
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.FINDFIRST
- Source: Codeunit99000845.txt:3267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Delete) = True
    - Unresolved incoming values: ActionMessageEntry.FINDFIRST
  - Incoming path 2: IF (Delete) = False
    - Unresolved incoming values: ActionMessageEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ActionMessageEntry.Quantity = 0
- Source: Codeunit99000845.txt:3269
- Table field references:
  - ActionMessageEntry -> Table 99000849 (Action Message Entry).Quantity [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Delete) = True -> IF (ActionMessageEntry.FINDFIRST) = True
    - Unresolved incoming values: ActionMessageEntry.Quantity
  - Incoming path 2: IF (Delete) = False -> IF (ActionMessageEntry.FINDFIRST) = True
    - Unresolved incoming values: ActionMessageEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.QuantityTracked

IF condition: ReservEntry2.FINDFIRST
- Source: Codeunit99000845.txt:2558
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.QuantityTracked2

IF condition: NOT ReservEntry2.ISEMPTY
- Source: Codeunit99000845.txt:2577
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SaveItemTrackingAsSurplus

IF condition: QtyToSaveBase = 0
- Source: Codeunit99000845.txt:3773
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3771)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None
- Source: Codeunit99000845.txt:3776
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item Tracking [Field 6510, Option]
- Option member: Item Tracking::None - resolved; allowed values: None, Lot No., Lot and Serial No., Serial No.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True
    - Unresolved incoming values: ReservEntry."Item Tracking"
  - Incoming path 2: IF (QtyToSaveBase = 0) = False
    - Unresolved incoming values: ReservEntry."Item Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit99000845.txt:3779
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToSaveBase * ReservEntry."Quantity (Base)" < 0
- Source: Codeunit99000845.txt:3782
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3771)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3771)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - QtyToSaveBase := ReservEntry."Quantity (Base)" - NewQtyBase (source line 3771)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
      - Upstream NewQtyBase has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)"
- Source: Codeunit99000845.txt:3787
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3785)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3785)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True
    - SignFactor := ReservEntry."Quantity (Base)" / ABS(ReservEntry."Quantity (Base)") (source line 3785)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: QtyToSaveBase, ReservEntry."Quantity (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyToHandleThisLine < 0
- Source: Codeunit99000845.txt:3795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True
    - Unresolved incoming values: SignFactor, QtyToHandleThisLine
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True
    - Unresolved incoming values: SignFactor, QtyToHandleThisLine
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True
    - Unresolved incoming values: SignFactor, QtyToHandleThisLine
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyToInvoiceThisLine < 0
- Source: Codeunit99000845.txt:3800
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True
    - Unresolved incoming values: SignFactor, QtyToInvoiceThisLine
  - Incoming path 2: IF (QtyToSaveBase = 0) = False -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True
    - Unresolved incoming values: SignFactor, QtyToInvoiceThisLine
  - Incoming path 3: IF (QtyToSaveBase = 0) = True -> IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True
    - Unresolved incoming values: SignFactor, QtyToInvoiceThisLine
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.Positive
- Source: Codeunit99000845.txt:3809
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True -> IF (SignFactor * QtyToInvoiceThisLine < 0) = True
    - Unresolved incoming values: SurplusEntry.Positive
  - Incoming path 2: IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = True -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True -> IF (SignFactor * QtyToInvoiceThisLine < 0) = True
    - Unresolved incoming values: SurplusEntry.Positive
  - Incoming path 3: IF (ReservEntry."Item Tracking" = ReservEntry."Item Tracking"::None) = False -> IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True -> IF (QtyToSaveBase * ReservEntry."Quantity (Base)" < 0) = True -> IF (SignFactor * QtyToSaveBase > SignFactor * ReservEntry."Quantity (Base)") = True -> IF (SignFactor * QtyToHandleThisLine < 0) = True -> IF (SignFactor * QtyToInvoiceThisLine < 0) = True
    - Unresolved incoming values: SurplusEntry.Positive
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SaveTrackingSpecification

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: Codeunit99000845.txt:2746
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')
- Source: Codeunit99000845.txt:2748
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True
    - Unresolved incoming values: ReservEntry."Serial No.", ReservEntry."Lot No."
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False
    - Unresolved incoming values: ReservEntry."Serial No.", ReservEntry."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDSET
- Source: Codeunit99000845.txt:2752
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 2: IF (ItemTrackingHandling = ItemTrackingHandling::None) = False -> IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 3: IF (ItemTrackingHandling = ItemTrackingHandling::None) = True -> IF ((ReservEntry."Serial No." = '') AND (ReservEntry."Lot No." = '')) = False
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.Lock

IF condition: "Item No." <> ''
- Source: Table337.txt:260
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec2.FINDLAST
- Source: Table337.txt:263
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item No." <> '') = True
    - Unresolved incoming values: Rec2.FINDLAST
  - Incoming path 2: IF ("Item No." <> '') = False
    - Unresolved incoming values: Rec2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CreateRemainingReservEntry

IF condition: OldReservEntry."Reservation Status" < OldReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000830.txt:234
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldReservEntry2.GET(OldReservEntry."Entry No.",NOT OldReservEntry.Positive)
- Source: Codeunit99000830.txt:235
- Table field references:
  - OldReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - OldReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldReservEntry."Reservation Status" < OldReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: OldReservEntry."Entry No.", OldReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000831.txt:883
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.ModifyActionMessage

IF condition: ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000831.txt:409
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000831.txt:410
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order"
- Source: Codeunit99000831.txt:413
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False
    - Unresolved incoming values: ReservEntry.Binding
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000831.txt:414
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") = True
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.ModifyActionMessageDating

IF condition: NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                             DATABASE::"Purchase Line"])
- Source: Codeunit99000831.txt:492
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.Positive
- Source: Codeunit99000831.txt:497
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True
    - Unresolved incoming values: ReservEntry.Positive
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False
    - Unresolved incoming values: ReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000831.txt:501
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = ReservEntry.Binding::"Order-to-Order") AND           (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Reservation))
- Source: Codeunit99000831.txt:521
- Table field references:
  - ManufacturingSetup -> Table 99000765 (Manufacturing Setup).Default Dampener Period [Field 40, DateFormula]
  - ReservEntry -> Table 337 (Reservation Entry).Binding [Field 32, Option]
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Binding::Order-to-Order - unverified; allowed values: [, Order-to-Order]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ManufacturingSetup."Default Dampener Period", ReservEntry.Binding, ReservEntry."Reservation Status"
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ManufacturingSetup."Default Dampener Period", ReservEntry.Binding, ReservEntry."Reservation Status"
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: ManufacturingSetup."Default Dampener Period", ReservEntry.Binding, ReservEntry."Reservation Status"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstDate = 0D
- Source: Codeunit99000831.txt:529
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True
    - Unresolved incoming values: FirstDate
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True
    - Unresolved incoming values: FirstDate
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True
    - Unresolved incoming values: FirstDate
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date"
- Source: Codeunit99000831.txt:533
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Expected Receipt Date [Field 22, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry."Expected Receipt Date"
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry."Expected Receipt Date"
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True
    - Unresolved incoming values: DateFormula, FirstDate, ReservEntry."Expected Receipt Date"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None
- Source: Codeunit99000831.txt:536
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Planning Flexibility [Field 34, Option]
- Option member: Planning Flexibility::None - resolved; allowed values: Unlimited, None
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True
    - Unresolved incoming values: ReservEntry."Planning Flexibility"
  - Incoming path 2: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = False -> IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True
    - Unresolved incoming values: ReservEntry."Planning Flexibility"
  - Incoming path 3: IF (NOT (ReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",                                   …) = True -> IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True
    - Unresolved incoming values: ReservEntry."Planning Flexibility"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ActionMessageEntry.FINDLAST
- Source: Codeunit99000831.txt:540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True -> IF (ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - Incoming path 2: IF (NOT ReservEntry.Positive) = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True -> IF (ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - Incoming path 3: IF (NOT ReservEntry.Positive) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF ((FORMAT(ManufacturingSetup."Default Dampener Period") = '') OR          ((ReservEntry.Binding = Res…) = True -> IF (FirstDate = 0D) = True -> IF (CALCDATE(DateFormula,FirstDate) <= ReservEntry."Expected Receipt Date") = True -> IF (ReservEntry."Planning Flexibility" = ReservEntry."Planning Flexibility"::None) = True
    - Unresolved incoming values: ActionMessageEntry.FINDLAST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoTrack

IF condition: CalcReservEntry."Item No." = ''
- Source: Codeunit99000845.txt:2592
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment"
- Source: Codeunit99000845.txt:2596
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - ForSalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]
- Source: Codeunit99000845.txt:2599
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (CalcReservEntry."Source Subtype" IN [1,5])
- Source: Codeunit99000845.txt:2600
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]
- Source: Codeunit99000845.txt:2603
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Subtype" = 0
- Source: Codeunit99000845.txt:2605
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack = 0
- Source: Codeunit99000845.txt:2612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack <> 0
- Source: Codeunit99000845.txt:2620
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentBindingIsSet
- Source: Codeunit99000845.txt:2621
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2625
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.FieldFilterNeeded2

CASE condition: Field
- Source: Codeunit99000845.txt:2167
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit99000845.txt:2170
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (0)
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingCode."SN Specific Tracking"
- Source: Codeunit99000845.txt:2176
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (1)
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldValue <> ''
- Source: Codeunit99000845.txt:2186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = True
    - FieldValue := ReservEntry."Lot No." (source line 2172)
      - Upstream ReservEntry."Lot No." has no tracked assignment on this path
  - Incoming path 2: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = False
    - FieldValue := ReservEntry."Lot No." (source line 2172)
      - Upstream ReservEntry."Lot No." has no tracked assignment on this path
  - Incoming path 3: CASE Field IN (1) -> IF (NOT ItemTrackingCode."SN Specific Tracking") = True
    - FieldValue := ReservEntry."Serial No." (source line 2178)
      - Upstream ReservEntry."Serial No." has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = True -> IF (FieldValue <> '') = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = False -> IF (FieldValue <> '') = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 3: CASE Field IN (1) -> IF (NOT ItemTrackingCode."SN Specific Tracking") = True -> IF (FieldValue <> '') = True
    - Unresolved incoming values: SearchForSupply
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = True -> IF (FieldValue <> '') = False
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: CASE Field IN (0) -> IF (NOT ItemTrackingCode."Lot Specific Tracking") = False -> IF (FieldValue <> '') = False
    - Unresolved incoming values: SearchForSupply
  - Incoming path 3: CASE Field IN (1) -> IF (NOT ItemTrackingCode."SN Specific Tracking") = True -> IF (FieldValue <> '') = False
    - Unresolved incoming values: SearchForSupply
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.FindDate

IF condition: NOT ReservEntry2.FINDSET
- Source: Codeunit99000845.txt:3283
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Which
- Source: Codeunit99000845.txt:3286
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnRecord
- Source: Codeunit99000845.txt:3293
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReservEntry2.FINDSET) = False -> CASE Which IN (0)
    - Unresolved incoming values: ReturnRecord
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnRecord
- Source: Codeunit99000845.txt:3304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReservEntry2.FINDSET) = True -> CASE Which IN (0) -> IF (ReturnRecord) = True
    - Unresolved incoming values: ReturnRecord
  - Incoming path 2: IF (NOT ReservEntry2.FINDSET) = True -> CASE Which IN (0) -> IF (ReturnRecord) = False
    - Unresolved incoming values: ReturnRecord
  - Incoming path 3: IF (NOT ReservEntry2.FINDSET) = True -> CASE Which unmatched
    - Unresolved incoming values: ReturnRecord
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetAvailabilityFilter2

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2215
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SearchForSupply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceAsmHeaderValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2952
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2954
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceAsmLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2967
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2969
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceItemJnlLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2890
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceItemLedgEntryValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2828
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2830
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceJobJnlLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2903
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2905
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceJobPlanningLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:3031
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3033
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourcePlanningCompValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2984
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2986
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceProdOrderCompValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2937
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2939
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceProdOrderLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2918
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2920
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourcePurchLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2873
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2875
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceReqLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2858
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2860
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceSalesLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2843
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2845
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceServLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:3014
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3016
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceTransLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2999
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3001
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.AtSKU

IF condition: NOT FINDFIRST
- Source: Codeunit99000855.txt:35
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Components at Location" = ''
- Source: Codeunit99000855.txt:65
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
  - Incoming path 2: IF (NOT FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MfgSetup."Components at Location" <> ''
- Source: Codeunit99000855.txt:66
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Components at Location [Field 39, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True
    - Unresolved incoming values: MfgSetup."Components at Location"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True
    - Unresolved incoming values: MfgSetup."Components at Location"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT("Safety Lead Time") = ''
- Source: Codeunit99000855.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(MfgSetup."Default Safety Lead Time") <> ''
- Source: Codeunit99000855.txt:73
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Default Safety Lead Time [Field 42, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = False -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.TextCaption

CASE condition: "Source Type"
- Source: Table337.txt:179
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetAssemblyLine

IF condition: NewAssemblyLine.Type = NewAssemblyLine.Type::Item
- Source: Codeunit99000845.txt:375
- Table field references:
  - NewAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewAssemblyLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetItemLedgEntry

IF condition: Positive
- Source: Codeunit99000845.txt:451
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Positive := ForItemLedgEntry."Remaining Quantity" <= 0 (source line 449)
      - Upstream ForItemLedgEntry."Remaining Quantity" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetJobPlanningLine

IF condition: NewJobPlanningLine.Type = NewJobPlanningLine.Type::Item
- Source: Codeunit99000845.txt:593
- Table field references:
  - NewJobPlanningLine -> Table 1003 (Job Planning Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: Resource, Item, G/L Account, Tex
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewJobPlanningLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetPurchLine

IF condition: NewPurchLine.Type = NewPurchLine.Type::Item
- Source: Codeunit99000845.txt:203
- Table field references:
  - NewPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewPurchLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetReqLine

IF condition: NewReqLine.Type = NewReqLine.Type::Item
- Source: Codeunit99000845.txt:168
- Table field references:
  - NewReqLine -> Table 246 (Requisition Line).Type [Field 4, Option]
- Option member: Type::Item - unverified; allowed values: [, G/L Account, Item]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewReqLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetSalesLine

IF condition: NewSalesLine.Type = NewSalesLine.Type::Item
- Source: Codeunit99000845.txt:134
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetServLine

IF condition: NewServiceLine.Type = NewServiceLine.Type::Item
- Source: Codeunit99000845.txt:525
- Table field references:
  - NewServiceLine -> Table 5902 (Service Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource, Cost, G/L Account]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewServiceLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetTransferLine

CASE condition: Direction
- Source: Codeunit99000845.txt:483
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.UpdateDating

IF condition: CalcReservEntry2."Source Type" = DATABASE::"Planning Component"
- Source: Codeunit99000845.txt:3318
- Table field references:
  - CalcReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:3321
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry2."Source Type" = DATABASE::"Requisition Line"
- Source: Codeunit99000845.txt:3324
- Table field references:
  - CalcReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" "
- Source: Codeunit99000845.txt:3325
- Table field references:
  - ForReqLine -> Table 246 (Requisition Line).Planning Line Origin [Field 99000915, Option]
- Option member: Planning Line Origin:: - unverified; allowed values: [, Action Message, Planning, Order Planning]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True
    - Unresolved incoming values: ForReqLine."Planning Line Origin"
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True
    - Unresolved incoming values: ForReqLine."Planning Line Origin"
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True
    - Unresolved incoming values: ForReqLine."Planning Line Origin"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReservEntry.FINDFIRST
- Source: Codeunit99000845.txt:3331
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True
    - Unresolved incoming values: FilterReservEntry.FINDFIRST
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True
    - Unresolved incoming values: FilterReservEntry.FINDFIRST
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True
    - Unresolved incoming values: FilterReservEntry.FINDFIRST
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]
- Source: Codeunit99000845.txt:3334
- Table field references:
  - CalcReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry2."Source Type", DATABASE
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterReservEntry.Positive
- Source: Codeunit99000845.txt:3338
- Table field references:
  - FilterReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False
    - Unresolved incoming values: FilterReservEntry.Positive
  - Incoming path 2: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False
    - Unresolved incoming values: FilterReservEntry.Positive
  - Incoming path 3: IF (CalcReservEntry2."Source Type" = DATABASE::"Planning Component") = True -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False
    - Unresolved incoming values: FilterReservEntry.Positive
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReservEntry.FINDSET
- Source: Codeunit99000845.txt:3342
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False -> IF (FilterReservEntry.Positive) = True
    - Unresolved incoming values: FilterReservEntry.FINDSET
  - Incoming path 2: IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = True -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False -> IF (FilterReservEntry.Positive) = True
    - Unresolved incoming values: FilterReservEntry.FINDSET
  - Incoming path 3: IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::"Tracking & Action Msg.") = False -> IF (CalcReservEntry2."Source Type" = DATABASE::"Requisition Line") = True -> IF (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ") = True -> IF (NOT FilterReservEntry.FINDFIRST) = True -> IF (CalcReservEntry2."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Purchase Line"]) = False -> IF (FilterReservEntry.Positive) = True
    - Unresolved incoming values: FilterReservEntry.FINDSET
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.AdjustInvalidSettings

IF condition: NOT TimebucketEnabled
- Source: Codeunit99000855.txt:172
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TimebucketEnabled
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SafetyLeadTimeEnabled
- Source: Codeunit99000855.txt:174
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True
    - Unresolved incoming values: SafetyLeadTimeEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False
    - Unresolved incoming values: SafetyLeadTimeEnabled
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SafetyStockQtyEnabled
- Source: Codeunit99000855.txt:176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True
    - Unresolved incoming values: SafetyStockQtyEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True
    - Unresolved incoming values: SafetyStockQtyEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False
    - Unresolved incoming values: SafetyStockQtyEnabled
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReorderPointEnabled
- Source: Codeunit99000855.txt:178
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReorderQuantityEnabled
- Source: Codeunit99000855.txt:180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MaximumInventoryEnabled
- Source: Codeunit99000855.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MinimumOrderQtyEnabled
- Source: Codeunit99000855.txt:184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MaximumOrderQtyEnabled
- Source: Codeunit99000855.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - Incoming path 2: IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - Incoming path 3: IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OrderMultipleEnabled
- Source: Codeunit99000855.txt:188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - Incoming path 2: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - Incoming path 3: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReschedulingPeriodEnabled
- Source: Codeunit99000855.txt:190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - Incoming path 2: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - Incoming path 3: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LotAccumulationPeriodEnabled
- Source: Codeunit99000855.txt:192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - Incoming path 2: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - Incoming path 3: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DampenerPeriodEnabled
- Source: Codeunit99000855.txt:194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - Incoming path 2: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - Incoming path 3: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DampenerQuantityEnabled
- Source: Codeunit99000855.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - Incoming path 2: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - Incoming path 3: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OverflowLevelEnabled
- Source: Codeunit99000855.txt:198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - Incoming path 2: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - Incoming path 3: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000855.txt:84
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.GetMfgSetUp

IF condition: NOT HasGotMfgSetUp
- Source: Codeunit99000855.txt:90
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotMfgSetUp
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 22 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 14 — Location | READ | 3 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 2000000068 — Record Link | READ | 1 | 1 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 2000000112 — Server Instance | READ | 1 | 1 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 22 | 0 |
| Table 27 — Item | READ | 21 | 1 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 32 — Item Ledger Entry | READ | 74 | 0 |
| Table 336 — Tracking Specification | READ | 35 | 0 |
| Table 337 — Reservation Entry | READ | 349 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 3 | 1 |
| Table 37 — Sales Line | READ | 34 | 0 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 29 | 0 |
| Table 402 — Change Log Setup | READ | 3 | 1 |
| Table 403 — Change Log Setup (Table) | READ | 2 | 0 |
| Table 404 — Change Log Setup (Field) | READ | 1 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 1 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 21 | 0 |
| Table 5407 — Prod. Order Component | READ | 23 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 30 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 22 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 27 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 5 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 7312 — Warehouse Entry | READ | 8 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 10 | 0 |
| Table 900 — Assembly Header | READ | 21 | 0 |
| Table 901 — Assembly Line | READ | 21 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 3 | 0 |
| Table 99000829 — Planning Component | READ | 15 | 0 |
| Table 99000849 — Action Message Entry | READ | 35 | 0 |
| Table 1003 — Job Planning Line | REF | 12 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 156 — Resource | REF | 1 | 1 |
| Table 2000000004 — Permission Set | REF | 2 | 0 |
| Table 2000000005 — Permission | REF | 2 | 0 |
| Table 2000000053 — Access Control | REF | 2 | 0 |
| Table 2000000068 — Record Link | REF | 1 | 1 |
| Table 2000000120 — User | REF | 2 | 0 |
| Table 2000000121 — User Property | REF | 3 | 0 |
| Table 210 — Job Journal Line | REF | 9 | 0 |
| Table 246 — Requisition Line | REF | 16 | 0 |
| Table 27 — Item | REF | 1 | 1 |
| Table 32 — Item Ledger Entry | REF | 29 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 31 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 29 | 0 |
| Table 402 — Change Log Setup | REF | 2 | 0 |
| Table 403 — Change Log Setup (Table) | REF | 2 | 0 |
| Table 404 — Change Log Setup (Field) | REF | 2 | 0 |
| Table 405 — Change Log Entry | REF | 1 | 0 |
| Table 5050 — Contact | REF | 1 | 1 |
| Table 5406 — Prod. Order Line | REF | 30 | 0 |
| Table 5407 — Prod. Order Component | REF | 36 | 0 |
| Table 5741 — Transfer Line | REF | 27 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 20 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 6 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 18 | 1 |
| Table 900 — Assembly Header | REF | 20 | 0 |
| Table 901 — Assembly Line | REF | 22 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 15 | 0 |
| Table 14 — Location | RELATION | 4 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 6 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 337 — Reservation Entry | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 6 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 14 — Location | VAR | 8 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 2000000068 — Record Link | VAR | 2 | 1 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 2000000112 — Server Instance | VAR | 1 | 1 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 1 |
| Table 210 — Job Journal Line | VAR | 6 | 0 |
| Table 246 — Requisition Line | VAR | 9 | 0 |
| Table 27 — Item | VAR | 18 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 27 | 0 |
| Table 336 — Tracking Specification | VAR | 30 | 0 |
| Table 337 — Reservation Entry | VAR | 190 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 3 | 1 |
| Table 37 — Sales Line | VAR | 17 | 0 |
| Table 38 — Purchase Header | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 13 | 0 |
| Table 402 — Change Log Setup | VAR | 2 | 1 |
| Table 403 — Change Log Setup (Table) | VAR | 1 | 0 |
| Table 404 — Change Log Setup (Field) | VAR | 1 | 0 |
| Table 405 — Change Log Entry | VAR | 1 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 1 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 9 | 0 |
| Table 5407 — Prod. Order Component | VAR | 9 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 9 | 0 |
| Table 5740 — Transfer Header | VAR | 3 | 0 |
| Table 5741 — Transfer Line | VAR | 9 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 8 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 11 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 5 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 3 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 9 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 11 | 1 |
| Table 900 — Assembly Header | VAR | 10 | 0 |
| Table 901 — Assembly Line | VAR | 8 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 3 | 0 |
| Table 99000829 — Planning Component | VAR | 7 | 0 |
| Table 99000849 — Action Message Entry | VAR | 9 | 0 |
| Table 99008535 — TempBlob | VAR | 3 | 0 |
| Table 2000000068 — Record Link | WRITE | 1 | 1 |
| Table 205 — Resource Unit of Measure | WRITE | 1 | 1 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 74 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 402 — Change Log Setup | WRITE | 2 | 1 |
| Table 405 — Change Log Entry | WRITE | 1 | 0 |
| Table 5404 — Item Unit of Measure | WRITE | 1 | 1 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 15 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.ClearApplFromToItemEntry | MODIFIED_STANDARD |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.UpdateItemTracking | MODIFIED_STANDARD |
| Codeunit 99000845.AutoTrack | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.CheckQuantityIsCompletelyReleased | STANDARD_UNCHANGED | Table 337.TextCaption | MODIFIED_STANDARD |
| Codeunit 99000845.DeleteReservEntries2 | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.MatchSurplus | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| XMLport 50098.addItemTracking | CUSTOM | Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED |
| XMLport 50098.addItemTracking | CUSTOM | Codeunit 99000830.CreateReservEntryFor | STANDARD_UNCHANGED |
| XMLport 50098.addItemTracking | CUSTOM | Codeunit 99000830.SetDates | STANDARD_UNCHANGED |
| XMLport 50098.getContactNo | CUSTOM | Codeunit 396.GetNextNo | CHANGED |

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
