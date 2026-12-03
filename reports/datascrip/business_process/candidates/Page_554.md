# NAV Business Process: Page 554

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 554`
- Maximum call depth: `2`
- Procedures discovered: `39`
- CALL edges: `54`
- Procedures with condition analysis: `39`
- Table metadata loaded: `48`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 39 |
| Call edges | 54 |
| Tables referenced | 50 |
| Unresolved call targets | 0 |
| Table usage READ | 228 |
| Table usage REF | 9 |
| Table usage RELATION | 4 |
| Table usage SOURCE | 7 |
| Table usage VAR | 152 |
| Table usage WRITE | 19 |
| Source effect error | 2 |
| Source effect exit | 49 |
| Source effect message | 2 |
| Source effect record_filter | 38 |
| Source effect record_lookup | 11 |

## 3. Procedure call paths

### Page 554.CopyBusUnitToBuf

- Depth: 0
- Call path: Page 554.CopyBusUnitToBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 554.CopyCashFlowToBuf

- Depth: 0
- Call path: Page 554.CopyCashFlowToBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 554.CopyCFAccToBuf

- Depth: 0
- Call path: Page 554.CopyCFAccToBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 554.CopyDimValueToBuf

- Depth: 0
- Call path: Page 554.CopyDimValueToBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 554.CopyGLAccToBuf

- Depth: 0
- Call path: Page 554.CopyGLAccToBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 554.CopyPeriodToBuf

- Depth: 0
- Call path: Page 554.CopyPeriodToBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_filter** — IF (DateFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150000` — `Period2.SETFILTER("Period End",DateFilter);`

---

### Page 554.CreateCaptionSet

- Depth: 0
- Call path: Page 554.CreateCaptionSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — CASE (Step) = Step::First → IF ((ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')) ELSE → IF (NOT FindRec(ColumnDimOption,RecRef,'-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150279` — `EXIT;`
- **exit** — CASE (Step) = Step::Previous → IF (NOT FindRec(ColumnDimOption,RecRef,'=')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150287` — `EXIT;`
- **exit** — CASE (Step) = Step::Same → IF (NOT FindRec(ColumnDimOption,RecRef,'=')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150296` — `EXIT;`
- **exit** — CASE (Step) = Step::Next → IF (NOT FindRec(ColumnDimOption,RecRef,'=')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150304` — `EXIT;`

---

### Page 554.DimCodeToOption

- Depth: 0
- Call path: Page 554.DimCodeToOption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Source-level effects by branch**

- **exit** — CASE (DimCode) = AccountCaption → IF (GLAccountSource) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149723` — `EXIT(0);`
- **exit** — CASE (DimCode) = AccountCaption (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149724` — `EXIT(7);`
- **exit** — CASE (DimCode) = Text000 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149727` — `EXIT(1);`
- **exit** — CASE (DimCode) = UnitCaption → IF (GLAccountSource) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149731` — `EXIT(2);`
- **exit** — CASE (DimCode) = UnitCaption (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149732` — `EXIT(8);`
- **exit** — CASE (DimCode) = AnalysisView."Dimension 1 Code" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149735` — `EXIT(3);`
- **exit** — CASE (DimCode) = AnalysisView."Dimension 2 Code" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149737` — `EXIT(4);`
- **exit** — CASE (DimCode) = AnalysisView."Dimension 3 Code" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149739` — `EXIT(5);`
- **exit** — CASE (DimCode) = AnalysisView."Dimension 4 Code" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149741` — `EXIT(6);`
- **exit** — CASE (DimCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149743` — `EXIT(-1);`

---

### Page 554.FindPeriod

- Depth: 0
- Call path: Page 554.FindPeriod
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 365 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150048` — `Calendar.SETFILTER("Period Start",DateFilter);`
- **record_filter** — IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150051` — `Calendar.SETRANGE("Period Start");`
- **record_filter** — IF (AmountType = AmountType::"Net Change") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150057` — `AnalysisViewEntry.SETRANGE("Posting Date",Calendar."Period Start",Calendar."Period End");`
- **record_filter** — IF (AmountType = AmountType::"Net Change") THEN → IF (AnalysisViewEntry.GETRANGEMIN("Posting Date") = AnalysisViewEntry.GETRANGEMAX("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150059` — `AnalysisViewEntry.SETRANGE("Posting Date",AnalysisViewEntry.GETRANGEMIN("Posting Date"));`
- **record_filter** — IF (AmountType = AmountType::"Net Change") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150061` — `AnalysisViewEntry.SETRANGE("Posting Date",0D,Calendar."Period End");`

---

### Page 554.FindRec

- Depth: 0
- Call path: Page 554.FindRec
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 220 | READ | 2 |
| Table 349 | READ | 12 |
| Table 840 | READ | 2 |
| Table 841 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — CASE (DimOption) = DimOption::"G/L Account" → IF (AccFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149763` — `GLAcc.SETFILTER("No.",AccFilter);`
- **record_lookup** — CASE (DimOption) = DimOption::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149764` — `Found := GLAcc.FIND(Which);`
- **record_filter** — CASE (DimOption) = DimOption::"Cash Flow Account" → IF (AccFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149772` — `CFAccount.SETFILTER("No.",AccFilter);`
- **record_lookup** — CASE (DimOption) = DimOption::"Cash Flow Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149773` — `Found := CFAccount.FIND(Which);`
- **record_filter** — CASE (DimOption) = DimOption::Period → IF (DateFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149784` — `Period.SETFILTER("Period Start",DateFilter)`
- **record_filter** — CASE (DimOption) = DimOption::Period → IF (DateFilter <> '') ELSE → IF (InternalDateFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149787` — `Period.SETFILTER("Period Start",InternalDateFilter);`
- **record_filter** — CASE (DimOption) = DimOption::"Business Unit" → IF (BusUnitFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149796` — `BusUnit.SETFILTER(Code,BusUnitFilter);`
- **record_lookup** — CASE (DimOption) = DimOption::"Business Unit" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149797` — `Found := BusUnit.FIND(Which);`
- **record_filter** — CASE (DimOption) = DimOption::"Cash Flow Forecast" → IF (CashFlowFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149805` — `CashFlowForecast.SETFILTER("No.",CashFlowFilter);`
- **record_lookup** — CASE (DimOption) = DimOption::"Cash Flow Forecast" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149806` — `Found := CashFlowForecast.FIND(Which);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 1" → IF (Dim1Filter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149813` — `DimVal.SETFILTER(Code,Dim1Filter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 1" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149815` — `DimVal.SETRANGE("Dimension Code",DimVal."Dimension Code");`
- **record_lookup** — CASE (DimOption) = DimOption::"Dimension 1" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149817` — `Found := DimVal.FIND(Which);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 2" → IF (Dim2Filter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149824` — `DimVal.SETFILTER(Code,Dim2Filter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 2" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149826` — `DimVal.SETRANGE("Dimension Code",DimVal."Dimension Code");`
- **record_lookup** — CASE (DimOption) = DimOption::"Dimension 2" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149828` — `Found := DimVal.FIND(Which);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 3" → IF (Dim3Filter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149835` — `DimVal.SETFILTER(Code,Dim3Filter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 3" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149837` — `DimVal.SETRANGE("Dimension Code",DimVal."Dimension Code");`
- **record_lookup** — CASE (DimOption) = DimOption::"Dimension 3" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149839` — `Found := DimVal.FIND(Which);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 4" → IF (Dim4Filter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149846` — `DimVal.SETFILTER(Code,Dim4Filter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 4" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149848` — `DimVal.SETRANGE("Dimension Code",DimVal."Dimension Code");`
- **record_lookup** — CASE (DimOption) = DimOption::"Dimension 4" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149850` — `Found := DimVal.FIND(Which);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149855` — `EXIT(Found);`

---

### Page 554.GetAccountCaption

- Depth: 0
- Call path: Page 554.GetAccountCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 554.GetCaptionClass

- Depth: 0
- Call path: Page 554.GetCaptionClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (AnalysisView.Code <> AnalysisViewCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150230` — `AnalysisView.GET(AnalysisViewCode);`
- **exit** — CASE (AnalysisViewDimType) = 1 → IF (AnalysisView."Dimension 1 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150235` — `EXIT('1,6,' + AnalysisView."Dimension 1 Code");`
- **exit** — CASE (AnalysisViewDimType) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150237` — `EXIT(Text005);`
- **exit** — CASE (AnalysisViewDimType) = 2 → IF (AnalysisView."Dimension 2 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150242` — `EXIT('1,6,' + AnalysisView."Dimension 2 Code");`
- **exit** — CASE (AnalysisViewDimType) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150244` — `EXIT(Text006);`
- **exit** — CASE (AnalysisViewDimType) = 3 → IF (AnalysisView."Dimension 3 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150249` — `EXIT('1,6,' + AnalysisView."Dimension 3 Code");`
- **exit** — CASE (AnalysisViewDimType) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150251` — `EXIT(Text007);`
- **exit** — CASE (AnalysisViewDimType) = 4 → IF (AnalysisView."Dimension 4 Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150256` — `EXIT('1,6,' + AnalysisView."Dimension 4 Code");`
- **exit** — CASE (AnalysisViewDimType) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150258` — `EXIT(Text008);`

---

### Page 554.GetDimSelection

- Depth: 0
- Call path: Page 554.GetDimSelection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (DimSelection.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150090` — `EXIT(DimSelection.GetDimSelCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150092` — `EXIT(OldDimSelCode);`

---

### Page 554.LookUpDimFilter

- Depth: 0
- Call path: Page 554.LookUpDimFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 349 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Dim = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150101` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150103` — `DimVal.SETRANGE("Dimension Code",Dim);`
- **exit** — IF (DimValList.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150108` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150110` — `EXIT(FALSE)`

---

### Page 554.NextRec

- Depth: 0
- Call path: Page 554.NextRec
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |
| Table 220 | READ | 2 |
| Table 349 | READ | 12 |
| Table 840 | READ | 2 |
| Table 841 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — CASE (DimOption) = DimOption::"G/L Account" → IF (AccFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149874` — `GLAcc.SETFILTER("No.",AccFilter);`
- **record_filter** — CASE (DimOption) = DimOption::"Cash Flow Account" → IF (AccFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149883` — `CFAccount.SETFILTER("No.",AccFilter);`
- **record_filter** — CASE (DimOption) = DimOption::Period → IF (DateFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149891` — `Period.SETFILTER("Period Start",DateFilter);`
- **record_filter** — CASE (DimOption) = DimOption::"Business Unit" → IF (BusUnitFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149901` — `BusUnit.SETFILTER(Code,BusUnitFilter);`
- **record_filter** — CASE (DimOption) = DimOption::"Cash Flow Forecast" → IF (CashFlowFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149910` — `CashFlowForecast.SETFILTER("No.",CashFlowFilter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 1" → IF (Dim1Filter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149918` — `DimVal.SETFILTER(Code,Dim1Filter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 1" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149920` — `DimVal.SETRANGE("Dimension Code",DimVal."Dimension Code");`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 2" → IF (Dim2Filter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149929` — `DimVal.SETFILTER(Code,Dim2Filter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 2" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149931` — `DimVal.SETRANGE("Dimension Code",DimVal."Dimension Code");`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 3" → IF (Dim3Filter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149940` — `DimVal.SETFILTER(Code,Dim3Filter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 3" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149942` — `DimVal.SETRANGE("Dimension Code",DimVal."Dimension Code");`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 4" → IF (Dim4Filter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149951` — `DimVal.SETFILTER(Code,Dim4Filter);`
- **record_filter** — CASE (DimOption) = DimOption::"Dimension 4" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149953` — `DimVal.SETRANGE("Dimension Code",DimVal."Dimension Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3149960` — `EXIT(ResultSteps);`

---

### Page 554.SetAnalysisViewCode

- Depth: 0
- Call path: Page 554.SetAnalysisViewCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 554.ValidateAnalysisViewCode

- Depth: 0
- Call path: Page 554.ValidateAnalysisViewCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 363 | READ | 1 |
| Table 364 | READ | 4 |

**Source-level effects by branch**

- **error** — IF (NOT AnalysisView.FIND('=<>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150119` — `ERROR(Text002);`
- **error** — CASE (AnalysisView."Account Source") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150166` — `ERROR(Text009,AnalysisView."Account Source");`

---

### Page 554.ValidateColumnDimCode

- Depth: 0
- Call path: Page 554.ValidateColumnDimCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF ((UPPERCASE(ColumnDimCode) <> UPPERCASE(AccountCaption)) AND
         (UPPERCASE(ColumnDimCode) <> UPPERCASE(UnitCaption)) AND
         (UPPERCASE(ColumnDimCode) <> UPPERCASE(Text000)) AND
         (UPPERCASE(ColumnDimCode) <> AnalysisView."Dimension 1 Code") AND
         (UPPERCASE(ColumnDimCode) <> AnalysisView."Dimension 2 Code") AND
         (UPPERCASE(ColumnDimCode) <> AnalysisView."Dimension 3 Code") AND
         (UPPERCASE(ColumnDimCode) <> AnalysisView."Dimension 4 Code") AND
         (ColumnDimCode <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150214` — `MESSAGE(Text004,ColumnDimCode);`

---

### Page 554.ValidateLineDimCode

- Depth: 0
- Call path: Page 554.ValidateLineDimCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF ((UPPERCASE(LineDimCode) <> UPPERCASE(AccountCaption)) AND
         (UPPERCASE(LineDimCode) <> UPPERCASE(UnitCaption)) AND
         (UPPERCASE(LineDimCode) <> UPPERCASE(Text000)) AND
         (UPPERCASE(LineDimCode) <> AnalysisView."Dimension 1 Code") AND
         (UPPERCASE(LineDimCode) <> AnalysisView."Dimension 2 Code") AND
         (UPPERCASE(LineDimCode) <> AnalysisView."Dimension 3 Code") AND
         (UPPERCASE(LineDimCode) <> AnalysisView."Dimension 4 Code") AND
         (LineDimCode <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3150186` — `MESSAGE(Text003,LineDimCode);`

---

### Codeunit 1.MakeDateFilter

- Depth: 1
- Call path: Page 554 → Codeunit 1.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2743879` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

---

### Codeunit 359.FindDate

- Depth: 1
- Call path: Page 554.FindPeriod → Codeunit 359.FindDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791301` — `Calendar.SETRANGE("Period Type",PeriodType);`
- **record_lookup** — IF (PeriodType = PeriodType::"Accounting Period") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791309` — `Found := AccountingPeriod.FIND(SearchString);`
- **record_lookup** — IF (PeriodType = PeriodType::"Accounting Period") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791313` — `Found := Calendar.FIND(SearchString);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791317` — `EXIT(Found);`

---

### Codeunit 359.NextDate

- Depth: 1
- Call path: Page 554.NextRec → Codeunit 359.NextDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791322` — `Calendar.SETRANGE("Period Type",PeriodType);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791334` — `EXIT(NextStep);`

---

### Page 18.GetSelectionFilter

- Depth: 1
- Call path: Page 554 → Page 18.GetSelectionFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3052489` — `EXIT(SelectionFilterManagement.GetSelectionFilterForGLAccount(GLAcc));`

---

### Page 240.GetSelectionFilter

- Depth: 1
- Call path: Page 554 → Page 240.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3101262` — `EXIT(SelectionFilterManagement.GetSelectionFilterForBusinessUnit(BusUnit));`

---

### Page 560.GetSelectionFilter

- Depth: 1
- Call path: Page 554.LookUpDimFilter → Page 560.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3151058` — `EXIT(SelectionFilterManagement.GetSelectionFilterForDimensionValue(DimVal));`

---

### Page 568.GetDimSelCode

- Depth: 1
- Call path: Page 554.GetDimSelection → Page 568.GetDimSelCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3151534` — `EXIT(Code);`

---

### Page 568.InsertDimSelBuf

- Depth: 1
- Call path: Page 554.GetDimSelection → Page 568.InsertDimSelBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 348 | READ | 1 |
| Table 15 | REF | 1 |
| Table 220 | REF | 1 |

---

### Page 855.GetSelectionFilter

- Depth: 1
- Call path: Page 554 → Page 855.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3172385` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCashFlowAccount(CFAccount));`

---

### Page 9249.Load

- Depth: 1
- Call path: Page 554 → Page 9249.Load
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 9249.Load2

- Depth: 1
- Call path: Page 554 → Page 9249.Load2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 359.CopyAccountingPeriod

- Depth: 2
- Call path: Page 554.FindPeriod → Codeunit 359.FindDate → Codeunit 359.CopyAccountingPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 1 |

---

### Codeunit 359.SetAccountingPeriodFilter

- Depth: 2
- Call path: Page 554.FindPeriod → Codeunit 359.FindDate → Codeunit 359.SetAccountingPeriodFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791361` — `AccountingPeriod.SETFILTER("Starting Date",Calendar.GETFILTER("Period Start"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791362` — `AccountingPeriod.SETFILTER(Name,Calendar.GETFILTER("Period Name"));`

---

### Codeunit 41.MakeDateFilter

- Depth: 2
- Call path: Page 554 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (DateFilterText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761351` — `EXIT(0);`
- **exit** — IF (StringPosition = 0) THEN → IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761356` — `EXIT(i);`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761362` — `EXIT(0);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761368` — `EXIT(i);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761377` — `EXIT(StringPosition + i - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761382` — `EXIT(0);`

---

### Codeunit 46.GetSelectionFilterForBusinessUnit

- Depth: 2
- Call path: Page 554 → Page 240.GetSelectionFilter → Codeunit 46.GetSelectionFilterForBusinessUnit
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762417` — `EXIT(GetSelectionFilter(RecRef,BusinessUnit.FIELDNO(Code)));`

---

### Codeunit 46.GetSelectionFilterForCashFlowAccount

- Depth: 2
- Call path: Page 554 → Page 855.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCashFlowAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762441` — `EXIT(GetSelectionFilter(RecRef,CashFlowAccount.FIELDNO("No.")));`

---

### Codeunit 46.GetSelectionFilterForDimensionValue

- Depth: 2
- Call path: Page 554.LookUpDimFilter → Page 560.GetSelectionFilter → Codeunit 46.GetSelectionFilterForDimensionValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762345` — `EXIT(GetSelectionFilter(RecRef,DimVal.FIELDNO(Code)));`

---

### Codeunit 46.GetSelectionFilterForGLAccount

- Depth: 2
- Call path: Page 554 → Page 18.GetSelectionFilter → Codeunit 46.GetSelectionFilterForGLAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762377` — `EXIT(GetSelectionFilter(RecRef,GLAccount.FIELDNO("No.")));`

---

### Codeunit 9200.GetFormatString

- Depth: 2
- Call path: Page 554 → Page 9249.Load2 → Codeunit 9200.GetFormatString
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2972823` — `EXIT(STRSUBSTNO(RoundingFormatTxt,AmountDecimal));`

---

### Table 348.GetMLName

- Depth: 2
- Call path: Page 554.GetDimSelection → Page 568.InsertDimSelBuf → Table 348.GetMLName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:73094` — `EXIT(DimTrans.Name);`

---

## 4. Condition-to-data lineage

### Page 554.CopyPeriodToBuf

IF condition: ClosingEntryFilter = ClosingEntryFilter::Include
- Source: AllObjects.txt:3149995
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ClosingEntryFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateFilter <> ''
- Source: AllObjects.txt:3149999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True
    - Unresolved incoming values: DateFilter
  - Incoming path 2: IF (ClosingEntryFilter = ClosingEntryFilter::Include) = False
    - Unresolved incoming values: DateFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Period2.GETRANGEMAX("Period End") < "Period End"
- Source: AllObjects.txt:3150001
- Table field references:
  - Rec -> Table 367 (Dimension Code Buffer).Period End [Field 5, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True -> IF (DateFilter <> '') = True
  - Incoming path 2: IF (ClosingEntryFilter = ClosingEntryFilter::Include) = False -> IF (DateFilter <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.CreateCaptionSet

CASE condition: Step
- Source: AllObjects.txt:3150272
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')
- Source: AllObjects.txt:3150275
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::First)
    - Unresolved incoming values: ColumnDimOption, DateFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindRec(ColumnDimOption,RecRef,'-')
- Source: AllObjects.txt:3150278
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::First) -> IF ((ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')) = False
    - Unresolved incoming values: ColumnDimOption, RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnDimOption = ColumnDimOption::Period
- Source: AllObjects.txt:3150284
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::Previous)
    - Unresolved incoming values: ColumnDimOption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindRec(ColumnDimOption,RecRef,'=')
- Source: AllObjects.txt:3150286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::Previous) -> IF (ColumnDimOption = ColumnDimOption::Period) = True
    - Unresolved incoming values: ColumnDimOption, RecRef
  - Incoming path 2: CASE Step IN (Step::Previous) -> IF (ColumnDimOption = ColumnDimOption::Period) = False
    - Unresolved incoming values: ColumnDimOption, RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnDimOption = ColumnDimOption::Period
- Source: AllObjects.txt:3150293
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::Same)
    - Unresolved incoming values: ColumnDimOption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindRec(ColumnDimOption,RecRef,'=')
- Source: AllObjects.txt:3150295
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::Same) -> IF (ColumnDimOption = ColumnDimOption::Period) = True
    - Unresolved incoming values: ColumnDimOption, RecRef
  - Incoming path 2: CASE Step IN (Step::Same) -> IF (ColumnDimOption = ColumnDimOption::Period) = False
    - Unresolved incoming values: ColumnDimOption, RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ColumnDimOption = ColumnDimOption::Period
- Source: AllObjects.txt:3150301
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::Next)
    - Unresolved incoming values: ColumnDimOption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FindRec(ColumnDimOption,RecRef,'=')
- Source: AllObjects.txt:3150303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::Next) -> IF (ColumnDimOption = ColumnDimOption::Period) = True
    - Unresolved incoming values: ColumnDimOption, RecRef
  - Incoming path 2: CASE Step IN (Step::Next) -> IF (ColumnDimOption = ColumnDimOption::Period) = False
    - Unresolved incoming values: ColumnDimOption, RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (NextRec(ColumnDimOption,RecRef,MaximumNoOfCaptions) = MaximumNoOfCaptions)
- Source: AllObjects.txt:3150305
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::Next) -> IF (ColumnDimOption = ColumnDimOption::Period) = True -> IF (NOT FindRec(ColumnDimOption,RecRef,'=')) = True
    - Unresolved incoming values: ColumnDimOption, RecRef, MaximumNoOfCaptions
  - Incoming path 2: CASE Step IN (Step::Next) -> IF (ColumnDimOption = ColumnDimOption::Period) = False -> IF (NOT FindRec(ColumnDimOption,RecRef,'=')) = True
    - Unresolved incoming values: ColumnDimOption, RecRef, MaximumNoOfCaptions
  - Incoming path 3: CASE Step IN (Step::Next) -> IF (ColumnDimOption = ColumnDimOption::Period) = True -> IF (NOT FindRec(ColumnDimOption,RecRef,'=')) = False
    - Unresolved incoming values: ColumnDimOption, RecRef, MaximumNoOfCaptions
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowColumnName
- Source: AllObjects.txt:3150316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::First) -> IF ((ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')) = True
    - Unresolved incoming values: ShowColumnName
  - Incoming path 2: CASE Step IN (Step::First) -> IF ((ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')) = False -> IF (NOT FindRec(ColumnDimOption,RecRef,'-')) = True
    - Unresolved incoming values: ShowColumnName
  - Incoming path 3: CASE Step IN (Step::First) -> IF ((ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')) = False -> IF (NOT FindRec(ColumnDimOption,RecRef,'-')) = False
    - Unresolved incoming values: ShowColumnName
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentCaptionOrdinal = 1
- Source: AllObjects.txt:3150322
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Step IN (Step::First) -> IF ((ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')) = True -> IF (ShowColumnName) = True
    - Unresolved incoming values: CurrentCaptionOrdinal
  - Incoming path 2: CASE Step IN (Step::First) -> IF ((ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')) = False -> IF (NOT FindRec(ColumnDimOption,RecRef,'-')) = True -> IF (ShowColumnName) = True
    - Unresolved incoming values: CurrentCaptionOrdinal
  - Incoming path 3: CASE Step IN (Step::First) -> IF ((ColumnDimOption = ColumnDimOption::Period) AND (DateFilter = '')) = False -> IF (NOT FindRec(ColumnDimOption,RecRef,'-')) = False -> IF (ShowColumnName) = True
    - Unresolved incoming values: CurrentCaptionOrdinal
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.DimCodeToOption

CASE condition: DimCode
- Source: AllObjects.txt:3149719
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAccountSource
- Source: AllObjects.txt:3149722
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimCode IN (AccountCaption)
    - Unresolved incoming values: GLAccountSource
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAccountSource
- Source: AllObjects.txt:3149730
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimCode IN (UnitCaption)
    - Unresolved incoming values: GLAccountSource
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.FindPeriod

IF condition: NOT PeriodInitialized
- Source: AllObjects.txt:3150045
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PeriodInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DateFilter <> '') AND EVALUATE(TempDate,DateFilter)
- Source: AllObjects.txt:3150047
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PeriodInitialized) = True
    - DateFilter := '' (source line 3150046)
    - Unresolved incoming values: TempDate
  - Incoming path 2: IF (NOT PeriodInitialized) = False
    - Unresolved incoming values: DateFilter, TempDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)
- Source: AllObjects.txt:3150049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True
    - Unresolved incoming values: Calendar, PeriodType
  - Incoming path 2: IF (NOT PeriodInitialized) = False -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True
    - Unresolved incoming values: Calendar, PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)
- Source: AllObjects.txt:3150053
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True
    - Unresolved incoming values: SearchText, Calendar, PeriodType
  - Incoming path 2: IF (NOT PeriodInitialized) = False -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True
    - Unresolved incoming values: SearchText, Calendar, PeriodType
  - Incoming path 3: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = False
    - Unresolved incoming values: SearchText, Calendar, PeriodType
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ClosingEntryFilter = ClosingEntryFilter::Include
- Source: AllObjects.txt:3150054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True
    - Unresolved incoming values: ClosingEntryFilter
  - Incoming path 2: IF (NOT PeriodInitialized) = False -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True
    - Unresolved incoming values: ClosingEntryFilter
  - Incoming path 3: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = False -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True
    - Unresolved incoming values: ClosingEntryFilter
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AmountType = AmountType::"Net Change"
- Source: AllObjects.txt:3150056
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True
    - Unresolved incoming values: AmountType
  - Incoming path 2: IF (NOT PeriodInitialized) = False -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True
    - Unresolved incoming values: AmountType
  - Incoming path 3: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = False -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True
    - Unresolved incoming values: AmountType
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewEntry.GETRANGEMIN("Posting Date") = AnalysisViewEntry.GETRANGEMAX("Posting Date")
- Source: AllObjects.txt:3150058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True -> IF (AmountType = AmountType::"Net Change") = True
  - Incoming path 2: IF (NOT PeriodInitialized) = False -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True -> IF (AmountType = AmountType::"Net Change") = True
  - Incoming path 3: IF (NOT PeriodInitialized) = True -> IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = False -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True -> IF (AmountType = AmountType::"Net Change") = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LineDimOption <> LineDimOption::Period) AND (ColumnDimOption <> ColumnDimOption::Period)
- Source: AllObjects.txt:3150064
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True -> IF (AmountType = AmountType::"Net Change") = True -> IF (AnalysisViewEntry.GETRANGEMIN("Posting Date") = AnalysisViewEntry.GETRANGEMAX("Posting Date")) = True
    - Unresolved incoming values: LineDimOption, ColumnDimOption
  - Incoming path 2: IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = True -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True -> IF (AmountType = AmountType::"Net Change") = True -> IF (AnalysisViewEntry.GETRANGEMIN("Posting Date") = AnalysisViewEntry.GETRANGEMAX("Posting Date")) = True
    - Unresolved incoming values: LineDimOption, ColumnDimOption
  - Incoming path 3: IF ((DateFilter <> '') AND EVALUATE(TempDate,DateFilter)) = True -> IF (NOT PeriodFormMgt.FindDate('+',Calendar,PeriodType)) = False -> IF (PeriodFormMgt.FindDate(SearchText,Calendar,PeriodType)) = True -> IF (ClosingEntryFilter = ClosingEntryFilter::Include) = True -> IF (AmountType = AmountType::"Net Change") = True -> IF (AnalysisViewEntry.GETRANGEMIN("Posting Date") = AnalysisViewEntry.GETRANGEMAX("Posting Date")) = True
    - Unresolved incoming values: LineDimOption, ColumnDimOption
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.FindRec

CASE condition: DimOption
- Source: AllObjects.txt:3149758
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccFilter <> ''
- Source: AllObjects.txt:3149762
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"G/L Account")
    - Unresolved incoming values: AccFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149765
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"G/L Account") -> IF (AccFilter <> '') = True
    - Found := GLAcc.FIND(Which) (source line 3149764)
      - Upstream Which has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"G/L Account") -> IF (AccFilter <> '') = False
    - Found := GLAcc.FIND(Which) (source line 3149764)
      - Upstream Which has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccFilter <> ''
- Source: AllObjects.txt:3149771
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Cash Flow Account")
    - Unresolved incoming values: AccFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Cash Flow Account") -> IF (AccFilter <> '') = True
    - Found := CFAccount.FIND(Which) (source line 3149773)
      - Upstream Which has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Cash Flow Account") -> IF (AccFilter <> '') = False
    - Found := CFAccount.FIND(Which) (source line 3149773)
      - Upstream Which has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PeriodInitialized
- Source: AllObjects.txt:3149779
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::Period)
    - Unresolved incoming values: PeriodInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateFilter <> ''
- Source: AllObjects.txt:3149783
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::Period) -> IF (NOT PeriodInitialized) = True
    - DateFilter := '' (source line 3149780)
  - Incoming path 2: CASE DimOption IN (DimOption::Period) -> IF (NOT PeriodInitialized) = False
    - Unresolved incoming values: DateFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InternalDateFilter <> ''
- Source: AllObjects.txt:3149786
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::Period) -> IF (NOT PeriodInitialized) = True -> IF (DateFilter <> '') = False
    - Unresolved incoming values: InternalDateFilter
  - Incoming path 2: CASE DimOption IN (DimOption::Period) -> IF (NOT PeriodInitialized) = False -> IF (DateFilter <> '') = False
    - Unresolved incoming values: InternalDateFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::Period) -> IF (NOT PeriodInitialized) = True -> IF (DateFilter <> '') = True
    - Unresolved incoming values: Found
  - Incoming path 2: CASE DimOption IN (DimOption::Period) -> IF (NOT PeriodInitialized) = False -> IF (DateFilter <> '') = True
    - Unresolved incoming values: Found
  - Incoming path 3: CASE DimOption IN (DimOption::Period) -> IF (NOT PeriodInitialized) = True -> IF (DateFilter <> '') = False -> IF (InternalDateFilter <> '') = True
    - Unresolved incoming values: Found
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BusUnitFilter <> ''
- Source: AllObjects.txt:3149795
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Business Unit")
    - Unresolved incoming values: BusUnitFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149798
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Business Unit") -> IF (BusUnitFilter <> '') = True
    - Found := BusUnit.FIND(Which) (source line 3149797)
      - Upstream Which has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Business Unit") -> IF (BusUnitFilter <> '') = False
    - Found := BusUnit.FIND(Which) (source line 3149797)
      - Upstream Which has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowFilter <> ''
- Source: AllObjects.txt:3149804
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Cash Flow Forecast")
    - Unresolved incoming values: CashFlowFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149807
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Cash Flow Forecast") -> IF (CashFlowFilter <> '') = True
    - Found := CashFlowForecast.FIND(Which) (source line 3149806)
      - Upstream Which has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Cash Flow Forecast") -> IF (CashFlowFilter <> '') = False
    - Found := CashFlowForecast.FIND(Which) (source line 3149806)
      - Upstream Which has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim1Filter <> ''
- Source: AllObjects.txt:3149812
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 1")
    - Unresolved incoming values: Dim1Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149818
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 1") -> IF (Dim1Filter <> '') = True
    - Found := DimVal.FIND(Which) (source line 3149817)
      - Upstream Which has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Dimension 1") -> IF (Dim1Filter <> '') = False
    - Found := DimVal.FIND(Which) (source line 3149817)
      - Upstream Which has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim2Filter <> ''
- Source: AllObjects.txt:3149823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 2")
    - Unresolved incoming values: Dim2Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149829
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 2") -> IF (Dim2Filter <> '') = True
    - Found := DimVal.FIND(Which) (source line 3149828)
      - Upstream Which has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Dimension 2") -> IF (Dim2Filter <> '') = False
    - Found := DimVal.FIND(Which) (source line 3149828)
      - Upstream Which has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim3Filter <> ''
- Source: AllObjects.txt:3149834
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 3")
    - Unresolved incoming values: Dim3Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149840
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 3") -> IF (Dim3Filter <> '') = True
    - Found := DimVal.FIND(Which) (source line 3149839)
      - Upstream Which has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Dimension 3") -> IF (Dim3Filter <> '') = False
    - Found := DimVal.FIND(Which) (source line 3149839)
      - Upstream Which has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim4Filter <> ''
- Source: AllObjects.txt:3149845
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 4")
    - Unresolved incoming values: Dim4Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:3149851
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 4") -> IF (Dim4Filter <> '') = True
    - Found := DimVal.FIND(Which) (source line 3149850)
      - Upstream Which has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Dimension 4") -> IF (Dim4Filter <> '') = False
    - Found := DimVal.FIND(Which) (source line 3149850)
      - Upstream Which has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.GetAccountCaption

IF condition: GLAccountSource
- Source: AllObjects.txt:3150340
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAccountSource
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.GetCaptionClass

IF condition: AnalysisView.Code <> AnalysisViewCode
- Source: AllObjects.txt:3150229
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView.Code, AnalysisViewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AnalysisViewDimType
- Source: AllObjects.txt:3150231
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 1 Code" <> ''
- Source: AllObjects.txt:3150234
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.Code <> AnalysisViewCode) = False -> CASE AnalysisViewDimType IN (1)
    - Unresolved incoming values: AnalysisView."Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 2 Code" <> ''
- Source: AllObjects.txt:3150241
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.Code <> AnalysisViewCode) = False -> CASE AnalysisViewDimType IN (2)
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 3 Code" <> ''
- Source: AllObjects.txt:3150248
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 3 Code [Field 15, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.Code <> AnalysisViewCode) = False -> CASE AnalysisViewDimType IN (3)
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 4 Code" <> ''
- Source: AllObjects.txt:3150255
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 4 Code [Field 16, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView.Code <> AnalysisViewCode) = False -> CASE AnalysisViewDimType IN (4)
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.GetDimSelection

IF condition: AnalysisView."Dimension 1 Code" <> ''
- Source: AllObjects.txt:3150079
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AnalysisView."Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 2 Code" <> ''
- Source: AllObjects.txt:3150081
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Dimension 1 Code" <> '') = True
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
  - Incoming path 2: IF (AnalysisView."Dimension 1 Code" <> '') = False
    - Unresolved incoming values: AnalysisView."Dimension 2 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 3 Code" <> ''
- Source: AllObjects.txt:3150083
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 3 Code [Field 15, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Dimension 1 Code" <> '') = True -> IF (AnalysisView."Dimension 2 Code" <> '') = True
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
  - Incoming path 2: IF (AnalysisView."Dimension 1 Code" <> '') = False -> IF (AnalysisView."Dimension 2 Code" <> '') = True
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
  - Incoming path 3: IF (AnalysisView."Dimension 1 Code" <> '') = True -> IF (AnalysisView."Dimension 2 Code" <> '') = False
    - Unresolved incoming values: AnalysisView."Dimension 3 Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisView."Dimension 4 Code" <> ''
- Source: AllObjects.txt:3150085
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 4 Code [Field 16, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Dimension 1 Code" <> '') = True -> IF (AnalysisView."Dimension 2 Code" <> '') = True -> IF (AnalysisView."Dimension 3 Code" <> '') = True
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
  - Incoming path 2: IF (AnalysisView."Dimension 1 Code" <> '') = False -> IF (AnalysisView."Dimension 2 Code" <> '') = True -> IF (AnalysisView."Dimension 3 Code" <> '') = True
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
  - Incoming path 3: IF (AnalysisView."Dimension 1 Code" <> '') = True -> IF (AnalysisView."Dimension 2 Code" <> '') = False -> IF (AnalysisView."Dimension 3 Code" <> '') = True
    - Unresolved incoming values: AnalysisView."Dimension 4 Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSelection.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:3150089
- Table field references:
  - DimSelection.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisView."Dimension 1 Code" <> '') = True -> IF (AnalysisView."Dimension 2 Code" <> '') = True -> IF (AnalysisView."Dimension 3 Code" <> '') = True -> IF (AnalysisView."Dimension 4 Code" <> '') = True
    - Unresolved incoming values: DimSelection.RUNMODAL, ACTION
  - Incoming path 2: IF (AnalysisView."Dimension 1 Code" <> '') = False -> IF (AnalysisView."Dimension 2 Code" <> '') = True -> IF (AnalysisView."Dimension 3 Code" <> '') = True -> IF (AnalysisView."Dimension 4 Code" <> '') = True
    - Unresolved incoming values: DimSelection.RUNMODAL, ACTION
  - Incoming path 3: IF (AnalysisView."Dimension 1 Code" <> '') = True -> IF (AnalysisView."Dimension 2 Code" <> '') = False -> IF (AnalysisView."Dimension 3 Code" <> '') = True -> IF (AnalysisView."Dimension 4 Code" <> '') = True
    - Unresolved incoming values: DimSelection.RUNMODAL, ACTION
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.LookUpDimFilter

IF condition: Dim = ''
- Source: AllObjects.txt:3150100
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimValList.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:3150105
- Table field references:
  - DimValList.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Dim = '') = True
    - Unresolved incoming values: DimValList.RUNMODAL, ACTION
  - Incoming path 2: IF (Dim = '') = False
    - Unresolved incoming values: DimValList.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.NextRec

CASE condition: DimOption
- Source: AllObjects.txt:3149869
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccFilter <> ''
- Source: AllObjects.txt:3149873
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"G/L Account")
    - Unresolved incoming values: AccFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149876
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"G/L Account") -> IF (AccFilter <> '') = True
    - ResultSteps := GLAcc.NEXT(Steps) (source line 3149875)
      - Upstream Steps has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"G/L Account") -> IF (AccFilter <> '') = False
    - ResultSteps := GLAcc.NEXT(Steps) (source line 3149875)
      - Upstream Steps has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccFilter <> ''
- Source: AllObjects.txt:3149882
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Cash Flow Account")
    - Unresolved incoming values: AccFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149885
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Cash Flow Account") -> IF (AccFilter <> '') = True
    - ResultSteps := CFAccount.NEXT(Steps) (source line 3149884)
      - Upstream Steps has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Cash Flow Account") -> IF (AccFilter <> '') = False
    - ResultSteps := CFAccount.NEXT(Steps) (source line 3149884)
      - Upstream Steps has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateFilter <> ''
- Source: AllObjects.txt:3149890
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::Period)
    - Unresolved incoming values: DateFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149894
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::Period) -> IF (DateFilter <> '') = True
    - Unresolved incoming values: ResultSteps
  - Incoming path 2: CASE DimOption IN (DimOption::Period) -> IF (DateFilter <> '') = False
    - Unresolved incoming values: ResultSteps
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BusUnitFilter <> ''
- Source: AllObjects.txt:3149900
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Business Unit")
    - Unresolved incoming values: BusUnitFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149903
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Business Unit") -> IF (BusUnitFilter <> '') = True
    - ResultSteps := BusUnit.NEXT(Steps) (source line 3149902)
      - Upstream Steps has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Business Unit") -> IF (BusUnitFilter <> '') = False
    - ResultSteps := BusUnit.NEXT(Steps) (source line 3149902)
      - Upstream Steps has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CashFlowFilter <> ''
- Source: AllObjects.txt:3149909
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Cash Flow Forecast")
    - Unresolved incoming values: CashFlowFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149912
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Cash Flow Forecast") -> IF (CashFlowFilter <> '') = True
    - ResultSteps := CashFlowForecast.NEXT(Steps) (source line 3149911)
      - Upstream Steps has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Cash Flow Forecast") -> IF (CashFlowFilter <> '') = False
    - ResultSteps := CashFlowForecast.NEXT(Steps) (source line 3149911)
      - Upstream Steps has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim1Filter <> ''
- Source: AllObjects.txt:3149917
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 1")
    - Unresolved incoming values: Dim1Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 1") -> IF (Dim1Filter <> '') = True
    - ResultSteps := DimVal.NEXT(Steps) (source line 3149922)
      - Upstream Steps has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Dimension 1") -> IF (Dim1Filter <> '') = False
    - ResultSteps := DimVal.NEXT(Steps) (source line 3149922)
      - Upstream Steps has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim2Filter <> ''
- Source: AllObjects.txt:3149928
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 2")
    - Unresolved incoming values: Dim2Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149934
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 2") -> IF (Dim2Filter <> '') = True
    - ResultSteps := DimVal.NEXT(Steps) (source line 3149933)
      - Upstream Steps has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Dimension 2") -> IF (Dim2Filter <> '') = False
    - ResultSteps := DimVal.NEXT(Steps) (source line 3149933)
      - Upstream Steps has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim3Filter <> ''
- Source: AllObjects.txt:3149939
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 3")
    - Unresolved incoming values: Dim3Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 3") -> IF (Dim3Filter <> '') = True
    - ResultSteps := DimVal.NEXT(Steps) (source line 3149944)
      - Upstream Steps has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Dimension 3") -> IF (Dim3Filter <> '') = False
    - ResultSteps := DimVal.NEXT(Steps) (source line 3149944)
      - Upstream Steps has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim4Filter <> ''
- Source: AllObjects.txt:3149950
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 4")
    - Unresolved incoming values: Dim4Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ResultSteps <> 0
- Source: AllObjects.txt:3149956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DimOption IN (DimOption::"Dimension 4") -> IF (Dim4Filter <> '') = True
    - ResultSteps := DimVal.NEXT(Steps) (source line 3149955)
      - Upstream Steps has no tracked assignment on this path
  - Incoming path 2: CASE DimOption IN (DimOption::"Dimension 4") -> IF (Dim4Filter <> '') = False
    - ResultSteps := DimVal.NEXT(Steps) (source line 3149955)
      - Upstream Steps has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.ValidateAnalysisViewCode

IF condition: NOT AnalysisView.FIND('=<>')
- Source: AllObjects.txt:3150118
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim1FilterEnable
- Source: AllObjects.txt:3150144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisView.FIND('=<>')) = True
    - Unresolved incoming values: Dim1FilterEnable
  - Incoming path 2: IF (NOT AnalysisView.FIND('=<>')) = False
    - Unresolved incoming values: Dim1FilterEnable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")
- Source: AllObjects.txt:3150145
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Code [Field 1, Code10]
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 1 Code"
  - Incoming path 2: IF (NOT AnalysisView.FIND('=<>')) = False -> IF (Dim1FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim2FilterEnable
- Source: AllObjects.txt:3150148
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True
    - Unresolved incoming values: Dim2FilterEnable
  - Incoming path 2: IF (NOT AnalysisView.FIND('=<>')) = False -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True
    - Unresolved incoming values: Dim2FilterEnable
  - Incoming path 3: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = False
    - Unresolved incoming values: Dim2FilterEnable
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")
- Source: AllObjects.txt:3150149
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Code [Field 1, Code10]
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 2 Code"
  - Incoming path 2: IF (NOT AnalysisView.FIND('=<>')) = False -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 2 Code"
  - Incoming path 3: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = False -> IF (Dim2FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 2 Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim3FilterEnable
- Source: AllObjects.txt:3150152
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True
    - Unresolved incoming values: Dim3FilterEnable
  - Incoming path 2: IF (NOT AnalysisView.FIND('=<>')) = False -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True
    - Unresolved incoming values: Dim3FilterEnable
  - Incoming path 3: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = False -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True
    - Unresolved incoming values: Dim3FilterEnable
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 3 Code")
- Source: AllObjects.txt:3150153
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Code [Field 1, Code10]
  - AnalysisView -> Table 363 (Analysis View).Dimension 3 Code [Field 15, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 3 Code"
  - Incoming path 2: IF (NOT AnalysisView.FIND('=<>')) = False -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 3 Code"
  - Incoming path 3: IF (NOT AnalysisView.FIND('=<>')) = True -> IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = False -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 3 Code"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim4FilterEnable
- Source: AllObjects.txt:3150156
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 3 Code")) = True
    - Dim4FilterEnable := (AnalysisView."Dimension 4 Code" <> '') AND         (GETFILTER("Dimension 4 Value Filter") = '') (source line 3150140)
      - Upstream AnalysisView."Dimension 4 Code" has no tracked assignment on this path
  - Incoming path 2: IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 3 Code")) = True
    - Dim4FilterEnable := (AnalysisView."Dimension 4 Code" <> '') AND         (GETFILTER("Dimension 4 Value Filter") = '') (source line 3150140)
      - Upstream AnalysisView."Dimension 4 Code" has no tracked assignment on this path
  - Incoming path 3: IF (Dim1FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = False -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 3 Code")) = True
    - Dim4FilterEnable := (AnalysisView."Dimension 4 Code" <> '') AND         (GETFILTER("Dimension 4 Value Filter") = '') (source line 3150140)
      - Upstream AnalysisView."Dimension 4 Code" has no tracked assignment on this path
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 4 Code")
- Source: AllObjects.txt:3150157
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Code [Field 1, Code10]
  - AnalysisView -> Table 363 (Analysis View).Dimension 4 Code [Field 16, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 3 Code")) = True -> IF (Dim4FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 4 Code"
  - Incoming path 2: IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = True -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 3 Code")) = True -> IF (Dim4FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 4 Code"
  - Incoming path 3: IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 1 Code")) = False -> IF (Dim2FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 2 Code")) = True -> IF (Dim3FilterEnable) = True -> IF (AnalysisViewFilter.GET(AnalysisView.Code,AnalysisView."Dimension 3 Code")) = True -> IF (Dim4FilterEnable) = True
    - Unresolved incoming values: AnalysisView.Code, AnalysisView."Dimension 4 Code"
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AnalysisView."Account Source"
- Source: AllObjects.txt:3150160
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Account Source [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.ValidateColumnDimCode

IF condition: (UPPERCASE(ColumnDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(ColumnDimCode) <> UPPERCASE(UnitCaption)) AND          (UPPERCASE(ColumnDimCode) <> UPPERCASE(Text000)) AND          (UPPERCASE(ColumnDimCode) <> AnalysisView.…
- Source: AllObjects.txt:3150205
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
  - AnalysisView -> Table 363 (Analysis View).Dimension 3 Code [Field 15, Code20]
  - AnalysisView -> Table 363 (Analysis View).Dimension 4 Code [Field 16, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColumnDimCode, AccountCaption, UnitCaption, Text000, AnalysisView."Dimension 1 Code", AnalysisView."Dimension 2 Code", AnalysisView."Dimension 3 Code", AnalysisView."Dimension 4 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LineDimOption <> LineDimOption::Period) AND (ColumnDimOption <> ColumnDimOption::Period)
- Source: AllObjects.txt:3150219
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((UPPERCASE(ColumnDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(ColumnDimCode) <> U…) = True
    - Unresolved incoming values: LineDimOption, ColumnDimOption
  - Incoming path 2: IF ((UPPERCASE(ColumnDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(ColumnDimCode) <> U…) = False
    - Unresolved incoming values: LineDimOption, ColumnDimOption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(DateFilter,'&') > 1
- Source: AllObjects.txt:3150221
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((UPPERCASE(ColumnDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(ColumnDimCode) <> U…) = True -> IF ((LineDimOption <> LineDimOption::Period) AND (ColumnDimOption <> ColumnDimOption::Period)) = True
    - DateFilter := InternalDateFilter (source line 3150220)
      - Depends on InternalDateFilter assigned AnalysisViewEntry.GETFILTER("Posting Date") at line 3150218
  - Incoming path 2: IF ((UPPERCASE(ColumnDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(ColumnDimCode) <> U…) = False -> IF ((LineDimOption <> LineDimOption::Period) AND (ColumnDimOption <> ColumnDimOption::Period)) = True
    - DateFilter := InternalDateFilter (source line 3150220)
      - Depends on InternalDateFilter assigned AnalysisViewEntry.GETFILTER("Posting Date") at line 3150218
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 554.ValidateLineDimCode

IF condition: (UPPERCASE(LineDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(LineDimCode) <> UPPERCASE(UnitCaption)) AND          (UPPERCASE(LineDimCode) <> UPPERCASE(Text000)) AND          (UPPERCASE(LineDimCode) <> AnalysisView."Dimensi…
- Source: AllObjects.txt:3150177
- Table field references:
  - AnalysisView -> Table 363 (Analysis View).Dimension 1 Code [Field 13, Code20]
  - AnalysisView -> Table 363 (Analysis View).Dimension 2 Code [Field 14, Code20]
  - AnalysisView -> Table 363 (Analysis View).Dimension 3 Code [Field 15, Code20]
  - AnalysisView -> Table 363 (Analysis View).Dimension 4 Code [Field 16, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineDimCode, AccountCaption, UnitCaption, Text000, AnalysisView."Dimension 1 Code", AnalysisView."Dimension 2 Code", AnalysisView."Dimension 3 Code", AnalysisView."Dimension 4 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LineDimOption <> LineDimOption::Period) AND (ColumnDimOption <> ColumnDimOption::Period)
- Source: AllObjects.txt:3150191
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((UPPERCASE(LineDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(LineDimCode) <> UPPER…) = True
    - Unresolved incoming values: LineDimOption, ColumnDimOption
  - Incoming path 2: IF ((UPPERCASE(LineDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(LineDimCode) <> UPPER…) = False
    - Unresolved incoming values: LineDimOption, ColumnDimOption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(DateFilter,'&') > 1
- Source: AllObjects.txt:3150193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((UPPERCASE(LineDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(LineDimCode) <> UPPER…) = True -> IF ((LineDimOption <> LineDimOption::Period) AND (ColumnDimOption <> ColumnDimOption::Period)) = True
    - DateFilter := InternalDateFilter (source line 3150192)
      - Depends on InternalDateFilter assigned AnalysisViewEntry.GETFILTER("Posting Date") at line 3150190
  - Incoming path 2: IF ((UPPERCASE(LineDimCode) <> UPPERCASE(AccountCaption)) AND          (UPPERCASE(LineDimCode) <> UPPER…) = False -> IF ((LineDimOption <> LineDimOption::Period) AND (ColumnDimOption <> ColumnDimOption::Period)) = True
    - DateFilter := InternalDateFilter (source line 3150192)
      - Depends on InternalDateFilter assigned AnalysisViewEntry.GETFILTER("Posting Date") at line 3150190
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 359.FindDate

IF condition: Calendar."Period Start" = 0D
- Source: AllObjects.txt:2791303
- Table field references:
  - Calendar.Period Start: unresolved (table_metadata_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Calendar."Period Start"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchString IN ['','=><']
- Source: AllObjects.txt:2791305
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True
    - Unresolved incoming values: SearchString
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False
    - Unresolved incoming values: SearchString
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PeriodType = PeriodType::"Accounting Period"
- Source: AllObjects.txt:2791307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = True
    - Unresolved incoming values: PeriodType
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False -> IF (SearchString IN ['','=><']) = True
    - Unresolved incoming values: PeriodType
  - Incoming path 3: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = False
    - Unresolved incoming values: PeriodType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:2791310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 2791309)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 2791309)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 3: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = False -> IF (PeriodType = PeriodType::"Accounting Period") = True
    - Found := AccountingPeriod.FIND(SearchString) (source line 2791309)
      - Upstream SearchString has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: AllObjects.txt:2791314
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 2791313)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 2: IF (Calendar."Period Start" = 0D) = False -> IF (SearchString IN ['','=><']) = True -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 2791313)
      - Upstream SearchString has no tracked assignment on this path
  - Incoming path 3: IF (Calendar."Period Start" = 0D) = True -> IF (SearchString IN ['','=><']) = False -> IF (PeriodType = PeriodType::"Accounting Period") = False
    - Found := Calendar.FIND(SearchString) (source line 2791313)
      - Upstream SearchString has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 359.NextDate

IF condition: PeriodType = PeriodType::"Accounting Period"
- Source: AllObjects.txt:2791324
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextStep <> 0
- Source: AllObjects.txt:2791327
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PeriodType = PeriodType::"Accounting Period") = True
    - NextStep := AccountingPeriod.NEXT(NextStep) (source line 2791326)
      - Depends on NextStep assigned AccountingPeriod.NEXT(NextStep) at line 2791326
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextStep <> 0
- Source: AllObjects.txt:2791331
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PeriodType = PeriodType::"Accounting Period") = False
    - NextStep := Calendar.NEXT(NextStep) (source line 2791330)
      - Depends on NextStep assigned Calendar.NEXT(NextStep) at line 2791330
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 568.InsertDimSelBuf

IF condition: NewDescription = ''
- Source: AllObjects.txt:3151543
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewDescription
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.GET(NewCode)
- Source: AllObjects.txt:3151544
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewDescription = '') = True
    - Unresolved incoming values: NewCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Code
- Source: AllObjects.txt:3151552
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 359.CopyAccountingPeriod

IF condition: AccountingPeriod.NEXT = 0
- Source: AllObjects.txt:2791371
- Table field references:
  - AccountingPeriod.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AccountingPeriod.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter

IF condition: DateFilterText = ''
- Source: AllObjects.txt:2761350
- Assignment provenance: path_specific; symbolic only, not evaluated
    - DateFilterText := DELCHR(DateFilterText,'<>') (source line 2761349)
      - Depends on DateFilterText assigned DELCHR(DateFilterText,'<>') at line 2761349
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StringPosition = 0
- Source: AllObjects.txt:2761353
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True
    - StringPosition := STRPOS(DateFilterText,'..') (source line 2761352)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False
    - StringPosition := STRPOS(DateFilterText,'..') (source line 2761352)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:2761355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 2761354)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 2761354)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False
    - Unresolved incoming values: OK
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date1 = Date2
- Source: AllObjects.txt:2761358
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:2761367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761369
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:2761376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.GetFormatString

CASE condition: RoundingFactor
- Source: AllObjects.txt:2972815
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 15 — G/L Account | READ | 10 | 0 |
| Table 220 — Business Unit | READ | 9 | 0 |
| Table 348 — Dimension | READ | 1 | 0 |
| Table 349 — Dimension Value | READ | 78 | 0 |
| Table 350 — Dimension Combination | READ | 2 | 0 |
| Table 352 — Default Dimension | READ | 1 | 0 |
| Table 363 — Analysis View | READ | 7 | 0 |
| Table 364 — Analysis View Filter | READ | 4 | 0 |
| Table 365 — Analysis View Entry | READ | 29 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 14 | 0 |
| Table 369 — Selected Dimension | READ | 1 | 0 |
| Table 388 — Dimension Translation | READ | 4 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 50 — Accounting Period | READ | 24 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7132 — Item Budget Name | READ | 4 | 0 |
| Table 7152 — Item Analysis View | READ | 4 | 0 |
| Table 7159 — Analysis Selected Dimension | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 840 — Cash Flow Forecast | READ | 9 | 0 |
| Table 841 — Cash Flow Account | READ | 10 | 0 |
| Table 95 — G/L Budget Name | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 5 | 0 |
| Table 15 — G/L Account | REF | 2 | 0 |
| Table 220 — Business Unit | REF | 1 | 0 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 363 — Analysis View | RELATION | 1 | 0 |
| Table 411 — IC Dimension | RELATION | 1 | 0 |
| Table 840 — Cash Flow Forecast | RELATION | 1 | 0 |
| Table 95 — G/L Budget Name | RELATION | 1 | 0 |
| Table 15 — G/L Account | SOURCE | 1 | 0 |
| Table 220 — Business Unit | SOURCE | 1 | 0 |
| Table 349 — Dimension Value | SOURCE | 1 | 0 |
| Table 367 — Dimension Code Buffer | SOURCE | 2 | 0 |
| Table 368 — Dimension Selection Buffer | SOURCE | 1 | 0 |
| Table 841 — Cash Flow Account | SOURCE | 1 | 0 |
| Table 1103 — Cost Type | VAR | 1 | 0 |
| Table 1110 — Cost Budget Name | VAR | 1 | 0 |
| Table 1112 — Cost Center | VAR | 1 | 0 |
| Table 1113 — Cost Object | VAR | 1 | 0 |
| Table 14 — Location | VAR | 2 | 0 |
| Table 15 — G/L Account | VAR | 17 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 220 — Business Unit | VAR | 13 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 27 — Item | VAR | 2 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 340 — Customer Discount Group | VAR | 1 | 0 |
| Table 341 — Item Discount Group | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 17 | 0 |
| Table 350 — Dimension Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 363 — Analysis View | VAR | 3 | 0 |
| Table 364 — Analysis View Filter | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 5 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 3 | 0 |
| Table 367 — Dimension Code Buffer | VAR | 20 | 0 |
| Table 369 — Selected Dimension | VAR | 1 | 0 |
| Table 388 — Dimension Translation | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 4 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 4 | 0 |
| Table 5071 — Campaign | VAR | 1 | 0 |
| Table 6 — Customer Price Group | VAR | 1 | 0 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7132 — Item Budget Name | VAR | 1 | 0 |
| Table 7152 — Item Analysis View | VAR | 1 | 0 |
| Table 7159 — Analysis Selected Dimension | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 11 | 0 |
| Table 841 — Cash Flow Account | VAR | 13 | 0 |
| Table 94 — Inventory Posting Group | VAR | 1 | 0 |
| Table 95 — G/L Budget Name | VAR | 2 | 0 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 6 | 0 |
| Table 349 — Dimension Value | WRITE | 3 | 0 |
| Table 350 — Dimension Combination | WRITE | 2 | 0 |
| Table 352 — Default Dimension | WRITE | 1 | 0 |
| Table 369 — Selected Dimension | WRITE | 1 | 0 |
| Table 388 — Dimension Translation | WRITE | 5 | 0 |
| Table 7159 — Analysis Selected Dimension | WRITE | 1 | 0 |
| Table 98 — General Ledger Setup | WRITE | 6 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 18.GetSelectionFilter | MODIFIED_STANDARD | Codeunit 46.GetSelectionFilterForGLAccount | STANDARD_UNCHANGED |
| Page 554.FindPeriod | MODIFIED_STANDARD | Codeunit 359.FindDate | STANDARD_UNCHANGED |
| Page 554.FindRec | MODIFIED_STANDARD | Codeunit 359.FindDate | STANDARD_UNCHANGED |
| Page 554.GetDimSelection | MODIFIED_STANDARD | Page 568.GetDimSelCode | STANDARD_UNCHANGED |
| Page 554.GetDimSelection | MODIFIED_STANDARD | Page 568.InsertDimSelBuf | STANDARD_UNCHANGED |
| Page 554.LookUpDimFilter | MODIFIED_STANDARD | Page 560.GetSelectionFilter | STANDARD_UNCHANGED |
| Page 554.NextRec | MODIFIED_STANDARD | Codeunit 359.NextDate | STANDARD_UNCHANGED |
| Page 9249.Load2 | MODIFIED_STANDARD | Codeunit 9200.GetFormatString | STANDARD_UNCHANGED |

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
