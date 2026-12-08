# NAV Business Process: XMLport 50098

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `XMLport 50098`
- Maximum call depth: `2`
- Procedures discovered: `32`
- CALL edges: `33`
- Procedures with condition analysis: `32`
- Table metadata loaded: `55`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 32 |
| Call edges | 33 |
| Tables referenced | 63 |
| Unresolved call targets | 0 |
| Table usage READ | 557 |
| Table usage REF | 217 |
| Table usage RELATION | 9 |
| Table usage VAR | 277 |
| Table usage WRITE | 52 |
| Source effect error | 8 |
| Source effect exit | 49 |
| Source effect message | 1 |
| Source effect record_filter | 8 |
| Source effect record_lookup | 6 |
| Source effect record_validation | 17 |
| Source effect record_write | 17 |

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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 22 | 0 |
| Table 14 — Location | READ | 3 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 2000000068 — Record Link | READ | 1 | 1 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 2000000112 — Server Instance | READ | 1 | 1 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 22 | 0 |
| Table 27 — Item | READ | 7 | 0 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 32 — Item Ledger Entry | READ | 18 | 0 |
| Table 337 — Reservation Entry | READ | 169 | 0 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 36 — Sales Header | READ | 2 | 0 |
| Table 37 — Sales Line | READ | 26 | 0 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 23 | 0 |
| Table 402 — Change Log Setup | READ | 3 | 1 |
| Table 403 — Change Log Setup (Table) | READ | 2 | 0 |
| Table 404 — Change Log Setup (Field) | READ | 1 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 1 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 20 | 0 |
| Table 5407 — Prod. Order Component | READ | 21 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 27 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 14 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 21 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 7312 — Warehouse Entry | READ | 8 | 0 |
| Table 83 — Item Journal Line | READ | 10 | 0 |
| Table 900 — Assembly Header | READ | 21 | 0 |
| Table 901 — Assembly Line | READ | 21 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 14 | 0 |
| Table 99000849 — Action Message Entry | READ | 20 | 0 |
| Table 1003 — Job Planning Line | REF | 10 | 0 |
| Table 156 — Resource | REF | 1 | 1 |
| Table 2000000004 — Permission Set | REF | 2 | 0 |
| Table 2000000005 — Permission | REF | 2 | 0 |
| Table 2000000053 — Access Control | REF | 2 | 0 |
| Table 2000000068 — Record Link | REF | 1 | 1 |
| Table 2000000120 — User | REF | 2 | 0 |
| Table 2000000121 — User Property | REF | 3 | 0 |
| Table 210 — Job Journal Line | REF | 6 | 0 |
| Table 246 — Requisition Line | REF | 14 | 0 |
| Table 27 — Item | REF | 1 | 1 |
| Table 32 — Item Ledger Entry | REF | 19 | 0 |
| Table 37 — Sales Line | REF | 18 | 0 |
| Table 39 — Purchase Line | REF | 18 | 0 |
| Table 402 — Change Log Setup | REF | 2 | 0 |
| Table 403 — Change Log Setup (Table) | REF | 2 | 0 |
| Table 404 — Change Log Setup (Field) | REF | 2 | 0 |
| Table 405 — Change Log Entry | REF | 1 | 0 |
| Table 5050 — Contact | REF | 1 | 1 |
| Table 5406 — Prod. Order Line | REF | 18 | 0 |
| Table 5407 — Prod. Order Component | REF | 14 | 0 |
| Table 5741 — Transfer Line | REF | 12 | 0 |
| Table 5902 — Service Line | REF | 13 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 14 | 1 |
| Table 900 — Assembly Header | REF | 14 | 0 |
| Table 901 — Assembly Line | REF | 13 | 0 |
| Table 99000829 — Planning Component | REF | 11 | 0 |
| Table 14 — Location | RELATION | 1 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 3 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 6 | 0 |
| Table 14 — Location | VAR | 3 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 2000000068 — Record Link | VAR | 2 | 1 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 2000000112 — Server Instance | VAR | 1 | 1 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 1 |
| Table 210 — Job Journal Line | VAR | 5 | 0 |
| Table 246 — Requisition Line | VAR | 9 | 0 |
| Table 27 — Item | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 8 | 0 |
| Table 336 — Tracking Specification | VAR | 5 | 0 |
| Table 337 — Reservation Entry | VAR | 98 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 36 — Sales Header | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 8 | 0 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 7 | 0 |
| Table 402 — Change Log Setup | VAR | 2 | 1 |
| Table 403 — Change Log Setup (Table) | VAR | 1 | 0 |
| Table 404 — Change Log Setup (Field) | VAR | 1 | 0 |
| Table 405 — Change Log Entry | VAR | 1 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 1 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 7 | 0 |
| Table 5407 — Prod. Order Component | VAR | 7 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 5 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 7 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 7 | 1 |
| Table 900 — Assembly Header | VAR | 8 | 0 |
| Table 901 — Assembly Line | VAR | 7 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 6 | 0 |
| Table 99000849 — Action Message Entry | VAR | 4 | 0 |
| Table 99008535 — TempBlob | VAR | 3 | 0 |
| Table 2000000068 — Record Link | WRITE | 1 | 1 |
| Table 205 — Resource Unit of Measure | WRITE | 1 | 1 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 337 — Reservation Entry | WRITE | 26 | 0 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 402 — Change Log Setup | WRITE | 2 | 1 |
| Table 405 — Change Log Entry | WRITE | 1 | 0 |
| Table 5404 — Item Unit of Measure | WRITE | 1 | 1 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 11 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.ClearApplFromToItemEntry | MODIFIED_STANDARD |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.UpdateItemTracking | MODIFIED_STANDARD |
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
