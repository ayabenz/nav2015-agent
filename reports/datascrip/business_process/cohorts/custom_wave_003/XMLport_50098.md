# NAV Business Process: XMLport 50098

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `XMLport 50098`
- Maximum call depth: 2
- Procedures discovered: 32
- CALL edges: 33
- Procedures with condition analysis: 32
- Table metadata loaded: 55
- Traversal truncated: False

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
  - Evidence: `AllObjects.txt:3032659` — `EXIT;`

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
  - Evidence: `AllObjects.txt:3032358` — `rrRecRef.INSERT(bRunOnInsert);`
- **record_write** — IF (NOT bGotHeadings) ELSE → IF (bAllowInserts) THEN → IF (NOT bAllowUpdates) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032361` — `lbDidInsert := rrRecRef.INSERT(bRunOnInsert);`
- **record_write** — IF (NOT bGotHeadings) ELSE → IF (bAllowUpdates AND NOT lbDidInsert) THEN → IF (rrRecRef.FIND('=')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032372` — `rrRecRef.MODIFY(bRunOnModify);`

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
  - Evidence: `AllObjects.txt:3032726` — `ERROR(ltcErrNoBlob, nTableID);`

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
  - Evidence: `AllObjects.txt:3032556` — `EXIT(UPPERCASE(COPYSTR(ptxtValue,1,1)) IN ['1','Y','T']);`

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
  - Evidence: `AllObjects.txt:3032623` — `lrecMktngSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032624` — `EXIT(lcNoSeriesMgmt.GetNextNo(lrecMktngSetup."Contact Nos.", TODAY, TRUE));`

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
  - Evidence: `AllObjects.txt:3032428` — `ERROR('');`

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
  - Evidence: `AllObjects.txt:3032576` — `ERROR('')`
- **exit** — IF (NOT EVALUATE(rnOptionVal, ptxtValue)) THEN → IF (lnStrPos = 0) THEN → IF (NOT CONFIRM(ltcBadOption, TRUE, ptxtValue, nRecNum, pfrFieldRef.NAME)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032578` — `EXIT(0);`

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
  - Evidence: `AllObjects.txt:3032336` — `lrecObject.SETRANGE(Type, lrecObject.Type::Table);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032337` — `lrecObject.SETRANGE(ID, pnTableID);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032338` — `lrecObject.FIND('-');`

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
  - Evidence: `AllObjects.txt:3032744` — `lrecRecLink.GET(rrRecRef.ADDLINK(txtLinkURL));`
- **record_write** — IF ((txtLinkDesc<>'') OR (txtNoteValue<>'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032755` — `lrecRecLink.MODIFY;`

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
  - Evidence: `AllObjects.txt:3032488` — `lfrField.VALIDATE(getOptionFromText(ltxtValue, lfrField))`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Code', 'Text' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032493` — `lfrField.VALIDATE(ltxtValue)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Date' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032500` — `lfrField.VALIDATE(ldtDateValue)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'DateTime' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032508` — `lfrField.VALIDATE(ldtDateTimeValue)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Time' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032516` — `lfrField.VALIDATE(ltmTimeValue)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'DateFormula' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032524` — `lfrField.VALIDATE(ldfDateFormula)`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) = 'Boolean' → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032531` — `lfrField.VALIDATE(getBoolFromText(ltxtValue))`
- **record_validation** — CASE (anFieldRefIDs[lnFileFldIndex]) ELSE → CASE (FORMAT(lfrField.TYPE)) ELSE → IF (abFieldValidate[lnFileFldIndex]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3032541` — `lfrField.VALIDATE(ldDecValue)`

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
  - Evidence: `AllObjects.txt:2797038` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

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
  - Evidence: `AllObjects.txt:2804012` — `EXIT(OpenFileDialog.FileName);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2804013` — `EXIT('');`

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
  - Evidence: `AllObjects.txt:2806476` — `TempChangeLogSetupField.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2806477` — `TempChangeLogSetupTable.DELETEALL;`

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
  - Evidence: `AllObjects.txt:3002039` — `TempTrkgSpec1.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002040` — `TempTrkgSpec2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002041` — `TempTrkgSpec1.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002042` — `TempTrkgSpec2.DELETEALL;`
- **exit** — IF (Status < Status::Surplus) THEN → IF (InsertReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002048` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002050` — `InsertReservEntry.TESTFIELD("Source Type");`
- **record_validation** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002072` — `InsertReservEntry2.TESTFIELD("Source Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002124` — `ReservEntry.INSERT;`
- **record_write** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002128` — `ReservEntry2.INSERT;`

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
  - Evidence: `AllObjects.txt:3002162` — `InsertReservEntry.TESTFIELD("Qty. per Unit of Measure");`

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

### Codeunit 419.GetDirectoryName

- Depth: 2
- Call path: XMLport 50098 → Codeunit 419.OpenFileDialog → Codeunit 419.GetDirectoryName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FileName = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803879` — `EXIT(FileName);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803882` — `EXIT(PathHelper.GetDirectoryName(FileName));`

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
  - Evidence: `AllObjects.txt:2803868` — `EXIT(PathHelper.GetFileName(FilePath));`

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
  - Evidence: `AllObjects.txt:2803955` — `EXIT(FilterString);`
- **exit** — IF (OutExt = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803982` — `EXIT(AllFilesDescriptionTxt);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2803983` — `EXIT(OutExt + '|' + AllFilesDescriptionTxt);`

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
  - Evidence: `AllObjects.txt:3002483` — `EXIT;`
- **error** — IF (IsError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002511` — `ERROR(Text000);`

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
  - Evidence: `AllObjects.txt:3002555` — `TempTrkgSpec1.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002560` — `TempTrkgSpec1.INSERT;`
- **exit** — IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002564` — `EXIT;`
- **record_validation** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002575` — `TempTrkgSpec2.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002580` — `TempTrkgSpec2.INSERT;`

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
  - Evidence: `AllObjects.txt:3002428` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002430` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002433` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002435` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002438` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002440` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002443` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002446` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002448` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002450` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002452` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002454` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002456` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002458` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002460` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002462` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002465` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002467` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002470` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002472` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002474` — `EXIT(-1);`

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
  - Evidence: `AllObjects.txt:3002723` — `EXIT(FALSE)`
- **exit** — IF (NOT TrackingSpecificationExists) THEN → IF (NOT FirstSplit) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002726` — `EXIT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002729` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002730` — `TempTrkgSpec1.RESET;`
- **exit** — IF (NOT TempTrkgSpec1.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002732` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002739` — `ReservEntry.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002742` — `TempTrkgSpec1.DELETE;`
- **record_lookup** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002745` — `TempTrkgSpec2.GET(TempTrkgSpec1."Entry No.");`
- **record_validation** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002751` — `ReservEntry2.VALIDATE("Quantity (Base)",TempTrkgSpec2."Quantity (Base)");`
- **record_write** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002756` — `TempTrkgSpec2.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002759` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:3012945` — `TempTrackingSpecification.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012946` — `TargetTrackingSpecification.RESET;`
- **exit** — IF (NOT TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012949` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012953` — `TargetTrackingSpecification.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012956` — `TempTrackingSpecification.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012958` — `EXIT(TRUE);`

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

## 4. Aggregate table usage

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

## 5. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 6. Custom/standard NAV boundaries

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

## 7. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
- Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.
- Missing or ambiguous source exports are reported rather than inferred.
- Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.
- Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.
- Branch-effect counts are syntactic source occurrences, not execution counts.
- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.
- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.

## 8. Reproducibility

The companion JSON file contains the full trace payload, including source-resolution status,
condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.
