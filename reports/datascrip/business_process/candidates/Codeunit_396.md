# NAV Business Process: Codeunit 396

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 396`
- Maximum call depth: `5`
- Procedures discovered: `24`
- CALL edges: `29`
- Procedures with condition analysis: `24`
- Table metadata loaded: `10`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 24 |
| Call edges | 29 |
| Tables referenced | 10 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 3 |
| Table usage READ | 43 |
| Table usage VALIDATE | 2 |
| Table usage VAR | 15 |
| Table usage WRITE | 3 |
| Source effect error | 13 |
| Source effect exit | 13 |
| Source effect message | 2 |
| Source effect record_filter | 18 |
| Source effect record_lookup | 15 |
| Source effect record_validation | 4 |
| Source effect record_write | 4 |

## 3. Procedure call paths

### Codeunit 396.CustomSetSeries

- Depth: 0
- Call path: Codeunit 396.CustomSetSeries
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:551` — `NoSeries.GET(NoSeriesCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:555` — `NoSeries.FIND;`

---

### Codeunit 396.FilterSeries

- Depth: 0
- Call path: Codeunit 396.FilterSeries
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 2 |
| Table 310 | READ | 8 |
| Table 311 | READ | 1 |
| Table 312 | READ | 1 |
| Table 313 | READ | 1 |
| Table 5769 | READ | 1 |
| Table 5911 | READ | 1 |
| Table 7301 | READ | 3 |
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:137` — `NoSeries.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:154` — `NoSeriesTemp.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:160` — `UserSetup.SETRANGE(UserSetup."User ID",USERID);`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:163` — `SalesSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:164` — `PurchaseSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:165` — `ServiceSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:166` — `InvtSetup.GET;`
- **record_lookup** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:168` — `WhseSetup.GET;`
- **record_filter** — IF (UserSetup.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:170` — `NoSeriesRelationship.SETRANGE(Code,NoSeriesCode);`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = SalesSetup."Proforma Invoice Nos.",
         SalesSetup."Order Nos.",
         SalesSetup."Quote Nos.",
         SalesSetup."Invoice Nos.",
         SalesSetup."Return Order Nos.",
         SalesSetup."Nota Kredit Nos.",
         SalesSetup."Credit Memo Nos.",
         SalesSetup."Blanket Order Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:181` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Sales Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = PurchaseSetup."Order Nos.",
         PurchaseSetup."Quote Nos.",
         PurchaseSetup."Invoice Nos.",
         PurchaseSetup."Blanket Order Nos.",
         PurchaseSetup."Return Order Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:188` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Purchase Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = ServiceSetup."Service Order Nos.",
         ServiceSetup."Service Item Nos.",
         ServiceSetup."Loaner Nos.",
         ServiceSetup."Picking Register Nos.",
         ServiceSetup."Service Invoice Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:195` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."Service Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = InvtSetup."P2B Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:197` — `NoSeriesRelationship.SETRANGE(NoSeriesRelationship."Resp. Center",UserSetup."P2B Resp. Ctr. Filter");`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:206` — `tWE.RESET;`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:207` — `tWE.SETRANGE("User ID", USERID);`
- **record_filter** — IF (UserSetup.FIND('-')) THEN → CASE (NoSeriesCode) = WhseSetup."Penerimaan Barang Nos."
          , WhseSetup."Packing List Nos."
          , WhseSetup."STBU Nos." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:214` — `NoSeriesRelationship.SETFILTER(NoSeriesRelationship."Location Code", txtLocationFilter);`

---

### Codeunit 396.GetIntegerPos

- Depth: 0
- Call path: Codeunit 396.GetIntegerPos
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo

- Depth: 0
- Call path: Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 396.GetNextNo1

- Depth: 0
- Call path: Codeunit 396.GetNextNo1
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo2

- Depth: 0
- Call path: Codeunit 396.GetNextNo2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:330` — `EXIT(TryNo);`

---

### Codeunit 396.GetNextNo3

- Depth: 0
- Call path: Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | VALIDATE | 1 |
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

### Codeunit 396.GetNoText

- Depth: 0
- Call path: Codeunit 396.GetNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (StartPos <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:458` — `EXIT(COPYSTR(No,StartPos,EndPos - StartPos + 1));`

---

### Codeunit 396.IncrementNoText

- Depth: 0
- Call path: Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.InitSeries

- Depth: 0
- Call path: Codeunit 396.InitSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — IF (NewNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:56` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (NewNo = '') THEN → IF (NOT NoSeries."Default Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:58-61` — `ERROR(
            Text002 +
            Text003,
            NoSeries.FIELDCAPTION("Default Nos."),NoSeries.TABLECAPTION,NoSeries.Code);`
- **record_lookup** — IF (NewNo = '') THEN → IF (OldNoSeriesCode <> '') THEN → IF (NOT NoSeries.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:67` — `NoSeries.GET(DefaultNoSeriesCode);`

---

### Codeunit 396.LookupSeries

- Depth: 0
- Call path: Codeunit 396.LookupSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:101` — `EXIT(SelectSeries(DefaultNoSeriesCode,NewNoSeriesCode,NewNoSeriesCode));`

---

### Codeunit 396.ReplaceNoText

- Depth: 0
- Call path: Codeunit 396.ReplaceNoText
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

### Codeunit 396.ReverseGetNextNo

- Depth: 0
- Call path: Codeunit 396.ReverseGetNextNo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | VALIDATE | 1 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:493` — `NoSeries.GET(NoSeriesCode);`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:496` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FIND('-')) THEN → IF (NoSeriesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:498-500` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:501-503` — `ERROR(
            Text005,
            NoSeriesCode);`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:509-511` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:514` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:521-523` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:531-533` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:535` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:538` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:541` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 396.SaveNoSeries

- Depth: 0
- Call path: Codeunit 396.SaveNoSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (LastNoSeriesLine."Series Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:336` — `LastNoSeriesLine.MODIFY;`

---

### Codeunit 396.SelectSeries

- Depth: 0
- Call path: Codeunit 396.SelectSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (PAGE.RUNMODAL(0,NoSeries) = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:95` — `EXIT(TRUE);`

---

### Codeunit 396.SetDefaultSeries

- Depth: 0
- Call path: Codeunit 396.SetDefaultSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NoSeriesCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:78` — `NoSeries.GET(NoSeriesCode);`

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 0
- Call path: Codeunit 396.SetNoSeriesLineFilter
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

### Codeunit 396.SetSeries

- Depth: 0
- Call path: Codeunit 396.SetSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:119` — `NoSeries.FIND;`

---

### Codeunit 396.TestManual

- Depth: 0
- Call path: Codeunit 396.TestManual
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DefaultNoSeriesCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:44` — `NoSeries.GET(DefaultNoSeriesCode);`
- **error** — IF (DefaultNoSeriesCode <> '') THEN → IF (NOT NoSeries."Manual Nos.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:46-49` — `ERROR(
            Text000 +
            Text001,
            NoSeries.FIELDCAPTION("Manual Nos."),NoSeries.TABLECAPTION,NoSeries.Code);`

---

### Codeunit 396.TestSeries

- Depth: 0
- Call path: Codeunit 396.TestSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:109` — `NoSeries.FIND;`

---

### Codeunit 396.TryGetNextNo

- Depth: 0
- Call path: Codeunit 396.TryGetNextNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NoSeriesMgt.RUN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:319` — `EXIT(NoSeriesMgt.GetNextNo2);`

---

### Codeunit 396.UpdateLength

- Depth: 0
- Call path: Codeunit 396.UpdateLength
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.UpdateNo

- Depth: 0
- Call path: Codeunit 396.UpdateNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.UpdateNoSeriesLine

- Depth: 0
- Call path: Codeunit 396.UpdateNoSeriesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NewNo <> '') THEN → IF (INCSTR(NewNo) = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:373` — `ERROR(Text008,NewFieldName);`
- **error** — IF (NewNo <> '') THEN → IF ((NewFieldName <> NoSeriesLine.FIELDCAPTION("Last No. Used")) AND
           (NoSeriesLine."Last No. Used" <> NoSeriesLine2."Last No. Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:391-393` — `ERROR(
            Text009,
            NewFieldName,NoSeriesLine.FIELDCAPTION("Last No. Used"));`

---

## 4. Condition-to-data lineage

### Codeunit 396.FilterSeries

IF condition: NoSeries.FIND('-')
- Source: Codeunit396.txt:151
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries.Code = NoSeriesCode
- Source: Codeunit396.txt:155
- Table field references:
  - NoSeries -> Table 308 (No. Series).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True
    - Unresolved incoming values: NoSeries.Code, NoSeriesCode
  - Incoming path 2: IF (NoSeries.FIND('-')) = False
    - Unresolved incoming values: NoSeries.Code, NoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FIND('-')
- Source: Codeunit396.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True
  - Incoming path 2: IF (NoSeries.FIND('-')) = False -> IF (NoSeries.Code = NoSeriesCode) = True
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: NoSeriesCode
- Source: Codeunit396.txt:172
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tWE.FIND('-')
- Source: Codeunit396.txt:208
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = False -> IF (NoSeries.Code = NoSeriesCode) = False -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (WhseSetup."Penerimaan Barang Nos."           , WhseSetup."Packing List Nos."      …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesRelationship.FIND('-')
- Source: Codeunit396.txt:218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (SalesSetup."Proforma Invoice Nos.",          SalesSetup."Order Nos.",          Sal…
  - Incoming path 2: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (PurchaseSetup."Order Nos.",          PurchaseSetup."Quote Nos.",          Purchase…
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (ServiceSetup."Service Order Nos.",          ServiceSetup."Service Item Nos.",     …
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesTemp.GET(NoSeriesRelationship."Series Code")
- Source: Codeunit396.txt:221
- Table field references:
  - NoSeriesRelationship -> Table 310 (No. Series Relationship).Series Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (SalesSetup."Proforma Invoice Nos.",          SalesSetup."Order Nos.",          Sal… -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - Incoming path 2: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (PurchaseSetup."Order Nos.",          PurchaseSetup."Quote Nos.",          Purchase… -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - Incoming path 3: IF (NoSeries.FIND('-')) = True -> IF (NoSeries.Code = NoSeriesCode) = True -> IF (UserSetup.FIND('-')) = True -> CASE NoSeriesCode IN (ServiceSetup."Service Order Nos.",          ServiceSetup."Service Item Nos.",     … -> IF (NoSeriesRelationship.FIND('-')) = True
    - Unresolved incoming values: NoSeriesRelationship."Series Code"
  - 53 additional incoming paths omitted.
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

### Codeunit 396.GetNoText

IF condition: StartPos <> 0
- Source: Codeunit396.txt:457
- Assignment provenance: path_specific; symbolic only, not evaluated
    - StartPos := 0 (source line 456)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.InitSeries

IF condition: NewNo = ''
- Source: Codeunit396.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Default Nos."
- Source: Codeunit396.txt:57
- Table field references:
  - NoSeries -> Table 308 (No. Series).Default Nos. [Field 3, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True
    - Unresolved incoming values: NoSeries."Default Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldNoSeriesCode <> ''
- Source: Codeunit396.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True
    - Unresolved incoming values: OldNoSeriesCode
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False
    - Unresolved incoming values: OldNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.FIND
- Source: Codeunit396.txt:66
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = True -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
  - Incoming path 2: IF (NewNo = '') = True -> IF (NOT NoSeries."Default Nos.") = False -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries.FIND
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

### Codeunit 396.ReverseGetNextNo

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:490
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:491
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FIND('-')
- Source: Codeunit396.txt:495
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FIND('-')
- Source: Codeunit396.txt:497
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FIND('-')) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: Codeunit396.txt:508
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: Codeunit396.txt:513
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: Codeunit396.txt:518
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 515)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 515)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 515)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: Codeunit396.txt:524
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoSeriesLine."Last No. Used" = '') = True -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoSeriesLine."Last No. Used" = '') = True -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FIND('-')) = True -> IF (NoSeriesLine.FIND('-')) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoSeriesLine."Last No. Used" = '') = True -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:537
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE 
    - Unresolved incoming values: ModifySeries
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SaveNoSeries

IF condition: LastNoSeriesLine."Series Code" <> ''
- Source: Codeunit396.txt:335
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SelectSeries

IF condition: NewNoSeriesCode = ''
- Source: Codeunit396.txt:88
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldNoSeriesCode <> ''
- Source: Codeunit396.txt:89
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewNoSeriesCode = '') = True
    - Unresolved incoming values: OldNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,NoSeries) = ACTION::LookupOK
- Source: Codeunit396.txt:93
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNoSeriesCode = '') = True -> IF (OldNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries, ACTION
  - Incoming path 2: IF (NewNoSeriesCode = '') = True -> IF (OldNoSeriesCode <> '') = False
    - Unresolved incoming values: NoSeries, ACTION
  - Incoming path 3: IF (NewNoSeriesCode = '') = False
    - Unresolved incoming values: NoSeries, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SetDefaultSeries

IF condition: NoSeriesCode <> ''
- Source: Codeunit396.txt:77
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Default Nos."
- Source: Codeunit396.txt:79
- Table field references:
  - NoSeries -> Table 308 (No. Series).Default Nos. [Field 3, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries."Default Nos."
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

### Codeunit 396.TestManual

IF condition: DefaultNoSeriesCode <> ''
- Source: Codeunit396.txt:43
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DefaultNoSeriesCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries."Manual Nos."
- Source: Codeunit396.txt:45
- Table field references:
  - NoSeries -> Table 308 (No. Series).Manual Nos. [Field 4, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultNoSeriesCode <> '') = True
    - Unresolved incoming values: NoSeries."Manual Nos."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TryGetNextNo

IF condition: NoSeriesMgt.RUN
- Source: Codeunit396.txt:318
- Table field references:
  - NoSeriesMgt.RUN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesMgt.RUN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.UpdateLength

IF condition: No <> ''
- Source: Codeunit396.txt:401
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Length > MaxLength
- Source: Codeunit396.txt:403
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True
    - Length := STRLEN(DELCHR(GetNoText(No),'<','0')) (source line 402)
      - Upstream No has no tracked assignment on this path
    - Unresolved incoming values: MaxLength
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.UpdateNo

IF condition: No <> ''
- Source: Codeunit396.txt:414
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Length <> 0
- Source: Codeunit396.txt:415
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (No <> '') = True
    - Unresolved incoming values: Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.UpdateNoSeriesLine

IF condition: NewNo <> ''
- Source: Codeunit396.txt:371
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: INCSTR(NewNo) = ''
- Source: Codeunit396.txt:372
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo <> '') = True
    - Unresolved incoming values: NewNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewNo = GetNoText(NewNo)
- Source: Codeunit396.txt:375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo <> '') = True -> IF (INCSTR(NewNo) = '') = True
    - Unresolved incoming values: NewNo
  - Incoming path 2: IF (NewNo <> '') = True -> IF (INCSTR(NewNo) = '') = False
    - Unresolved incoming values: NewNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewFieldName <> NoSeriesLine.FIELDCAPTION("Last No. Used")) AND            (NoSeriesLine."Last No. Used" <> NoSeriesLine2."Last No. Used")
- Source: Codeunit396.txt:388
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
  - NoSeriesLine2 -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewNo <> '') = True -> IF (INCSTR(NewNo) = '') = True -> IF (NewNo = GetNoText(NewNo)) = True
    - Unresolved incoming values: NewFieldName, NoSeriesLine."Last No. Used", NoSeriesLine2."Last No. Used"
  - Incoming path 2: IF (NewNo <> '') = True -> IF (INCSTR(NewNo) = '') = False -> IF (NewNo = GetNoText(NewNo)) = True
    - Unresolved incoming values: NewFieldName, NoSeriesLine."Last No. Used", NoSeriesLine2."Last No. Used"
  - Incoming path 3: IF (NewNo <> '') = True -> IF (INCSTR(NewNo) = '') = True -> IF (NewNo = GetNoText(NewNo)) = False
    - Unresolved incoming values: NewFieldName, NoSeriesLine."Last No. Used", NoSeriesLine2."Last No. Used"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 1 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.CustomSetSeries | ADDED | Codeunit 396.FilterSeries | CHANGED |
| Codeunit 396.CustomSetSeries | ADDED | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 396.InitSeries | MODIFIED_STANDARD | Codeunit 396.FilterSeries | CHANGED |
| Codeunit 396.InitSeries | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 396.ReverseGetNextNo | ADDED | Codeunit 396.IncrementNoText | MODIFIED_STANDARD |
| Codeunit 396.ReverseGetNextNo | ADDED | Codeunit 396.SetNoSeriesLineFilter | MODIFIED_STANDARD |
| Codeunit 396.SelectSeries | MODIFIED_STANDARD | Codeunit 396.FilterSeries | CHANGED |
| Codeunit 396.SetSeries | MODIFIED_STANDARD | Codeunit 396.FilterSeries | CHANGED |
| Codeunit 396.SetSeries | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 396.TestSeries | MODIFIED_STANDARD | Codeunit 396.FilterSeries | CHANGED |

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
