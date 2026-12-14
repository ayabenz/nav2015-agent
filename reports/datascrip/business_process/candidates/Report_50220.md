# NAV Business Process: Report 50220

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50220`
- Maximum call depth: `5`
- Procedures discovered: `11`
- CALL edges: `17`
- Procedures with condition analysis: `11`
- Table metadata loaded: `23`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 11 |
| Call edges | 17 |
| Tables referenced | 23 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 1 |
| Table usage INSERT | 2 |
| Table usage MODIFY | 1 |
| Table usage READ | 78 |
| Table usage SOURCE | 3 |
| Table usage VALIDATE | 1 |
| Table usage VAR | 69 |
| Table usage WRITE | 5 |
| Source effect exit | 13 |
| Source effect message | 3 |
| Source effect record_filter | 14 |
| Source effect record_lookup | 3 |

## 3. Procedure call paths

### Report 50220.CalcNeed

- Depth: 0
- Call path: Report 50220.CalcNeed
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **message** — IF (USERID='ad') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:411` — `MESSAGE('%1 %2',strLocAll ,strOwnAll);`
- **message** — IF (USERID='ad') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:440` — `MESSAGE('%1 %2 %3',FORMAT("Qty. On Ownshp. Ledg. Entry"),FORMAT(KolomDec[3]),FORMAT(KolomDec[2]));`
- **message** — IF ((OwnerFilter <> '')) THEN → IF ((USERID='AD')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:473-482` — `MESSAGE('=SERVO%1=SO=%2=SN=%3==PI==%4=TOS=%5=QPR=%6=IJ=%7=P2B=%8 ',
                "Qty. on Service Order"
                , "Qty. on Sales Order"
                , "Scheduled Need (Qty.)"
                , "Planning Issues (Qty.)"
                , "Trans. Ord. Shipment (Qty.)"
                , "Qty. On Purchase Return"
                , GetQtyItemJournal("No.",LocationFilter,'#$#$#$',FALSE)
                , ("Qty P2B Line (Other)" + "Qty P2B Line (Item Journal)")
               );`

---

### Report 50220.GetQtyItemJournal

- Depth: 0
- Call path: Report 50220.GetQtyItemJournal
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 14 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50220.txt:495` — `tmpIJL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50220.txt:496` — `tmpIJL.SETCURRENTKEY("Journal Template Name","Entry Type","Quantity (Base)","Item No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50220.txt:497` — `tmpIJL.SETFILTER("Journal Template Name",'<>%1', 'PHYS. INVE');`
- **record_filter** — IF (PMinusValue) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:499` — `tmpIJL.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (PMinusValue) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:501` — `tmpIJL.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50220.txt:502` — `tmpIJL.SETFILTER("Entry Type", '=%1', tmpIJL."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50220.txt:503` — `tmpIJL.SETFILTER("Item No.", PItemNo);`
- **record_filter** — IF (PLocationCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:505` — `tmpIJL.SETFILTER("Location Code", PLocationCode)`
- **record_filter** — IF (PLocationCode <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:507` — `tmpIJL.SETRANGE("Location Code");`
- **record_filter** — IF (POwnerFilter  = '#$#$#$strloc') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:511` — `tmpIJL.SETFILTER(Owner, '=%1', '');`
- **record_filter** — IF (POwnerFilter  = '#$#$#$strloc') ELSE → IF (POwnerFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:520` — `tmpIJL.SETFILTER(Owner, POwnerFilter)`
- **record_filter** — IF (POwnerFilter  = '#$#$#$strloc') ELSE → IF (POwnerFilter <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50220.txt:522` — `tmpIJL.SETRANGE(Owner);`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 1
- Call path: Report 50220 → Codeunit 5700.GetSalesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotSalesUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:55` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:63` — `EXIT(SalesUserRespCenter);`

---

### Codeunit 5700.GetUserKpcAreaCode

- Depth: 1
- Call path: Report 50220.CalcNeed → Codeunit 5700.GetUserKpcAreaCode
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 349 | READ | 2 |
| Table 50022 | READ | 2 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:225` — `tUser.GET(USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:226` — `tKpcZone.SETRANGE(Code, tUser."Area KPC Filter");`
- **exit** — IF (tKpcZone.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:228` — `EXIT(tKpcZone."Area Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:230` — `EXIT('');`

---

### Codeunit 5700.GetUserKpcDeptCode

- Depth: 1
- Call path: Report 50220.CalcNeed → Codeunit 5700.GetUserKpcDeptCode
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:255` — `EXIT('311..313');`

---

### Codeunit 5700.GetUserKpcStatus

- Depth: 1
- Call path: Report 50220.CalcNeed → Codeunit 5700.GetUserKpcStatus
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((GetSalesFilter = SetRespCtrFilterUserKpc)) THEN → IF ((GetUserKpcZone <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:177` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:179` — `EXIT(FALSE);`

---

### Codeunit 5700.SetLocationFilterUserKpc

- Depth: 1
- Call path: Report 50220.CalcNeed → Codeunit 5700.SetLocationFilterUserKpc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (GetUserKpcZone='S202') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:203` — `EXIT('DUNEX|BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|CCB|CISMKS|JB|JD|RC|MO')`
- **exit** — IF (GetUserKpcZone='S202') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:205` — `EXIT('DUNEX|BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|CISMKS|JB|JD|RC|MO');`

---

### Codeunit 5790.CalcScheduledReceipt

- Depth: 1
- Call path: Report 50220.CalcNeed → Codeunit 5790.CalcScheduledReceipt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:111-120` — `EXIT(
          "Scheduled Receipt (Qty.)" +
          "Planned Order Receipt (Qty.)" +
          "Purch. Req. Receipt (Qty.)" +
          "Qty. on Purch. Order" +
          "Trans. Ord. Receipt (Qty.)" +
          "Qty. in Transit" +
          "Qty. on Assembly Order" +
          "Planning Worksheet (Qty.)" +
          "Qty. on Sales Return");`

---

### Codeunit 5700.GetSalesFilter

- Depth: 2
- Call path: Report 50220.CalcNeed → Codeunit 5700.GetUserKpcStatus → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 5700.GetUserKpcZone

- Depth: 2
- Call path: Report 50220.CalcNeed → Codeunit 5700.GetUserKpcStatus → Codeunit 5700.GetUserKpcZone
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 349 | READ | 2 |
| Table 50022 | READ | 2 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:192` — `tUser.GET(USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:193` — `tKpcZone.SETRANGE(Code, tUser."Area KPC Filter");`
- **exit** — IF (tKpcZone.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:195` — `EXIT(tUser."Area KPC Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:197` — `EXIT('');`

---

### Codeunit 5700.SetRespCtrFilterUserKpc

- Depth: 2
- Call path: Report 50220.CalcNeed → Codeunit 5700.GetUserKpcStatus → Codeunit 5700.SetRespCtrFilterUserKpc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:184` — `EXIT('KPC DAERAH');`

---

## 4. Condition-to-data lineage

### Report 50220.CalcNeed

IF condition: (strLoc <> '')
- Source: Report50220.txt:374
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: strLoc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryFilter <> '')
- Source: Report50220.txt:386
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((strLoc <> '')) = True
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 2: IF ((strLoc <> '')) = False
    - Unresolved incoming values: ItemCategoryFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OwnerFilter <> '')
- Source: Report50220.txt:387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = True
    - Unresolved incoming values: OwnerFilter
  - Incoming path 2: IF ((strLoc <> '')) = False -> IF ((ItemCategoryFilter <> '')) = True
    - Unresolved incoming values: OwnerFilter
  - Incoming path 3: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = False
    - Unresolved incoming values: OwnerFilter
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID='ad'
- Source: Report50220.txt:410
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = True -> IF ((OwnerFilter <> '')) = True
    - Unresolved incoming values: USERID
  - Incoming path 2: IF ((strLoc <> '')) = False -> IF ((ItemCategoryFilter <> '')) = True -> IF ((OwnerFilter <> '')) = True
    - Unresolved incoming values: USERID
  - Incoming path 3: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = False -> IF ((OwnerFilter <> '')) = True
    - Unresolved incoming values: USERID
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID='ad'
- Source: Report50220.txt:439
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = True -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True
    - Unresolved incoming values: USERID
  - Incoming path 2: IF ((strLoc <> '')) = False -> IF ((ItemCategoryFilter <> '')) = True -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True
    - Unresolved incoming values: USERID
  - Incoming path 3: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = False -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True
    - Unresolved incoming values: USERID
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OwnerFilter <> '')
- Source: Report50220.txt:447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = True -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True -> IF (USERID='ad') = True
    - Unresolved incoming values: OwnerFilter
  - Incoming path 2: IF ((strLoc <> '')) = False -> IF ((ItemCategoryFilter <> '')) = True -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True -> IF (USERID='ad') = True
    - Unresolved incoming values: OwnerFilter
  - Incoming path 3: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = False -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True -> IF (USERID='ad') = True
    - Unresolved incoming values: OwnerFilter
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (USERID='AD')
- Source: Report50220.txt:470
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = True -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True -> IF (USERID='ad') = True -> IF ((OwnerFilter <> '')) = True
    - Unresolved incoming values: USERID
  - Incoming path 2: IF ((strLoc <> '')) = False -> IF ((ItemCategoryFilter <> '')) = True -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True -> IF (USERID='ad') = True -> IF ((OwnerFilter <> '')) = True
    - Unresolved incoming values: USERID
  - Incoming path 3: IF ((strLoc <> '')) = True -> IF ((ItemCategoryFilter <> '')) = False -> IF ((OwnerFilter <> '')) = True -> IF (USERID='ad') = True -> IF (USERID='ad') = True -> IF ((OwnerFilter <> '')) = True
    - Unresolved incoming values: USERID
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50220.GetQtyItemJournal

IF condition: PMinusValue
- Source: Report50220.txt:498
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PMinusValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PLocationCode <> ''
- Source: Report50220.txt:504
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True
    - Unresolved incoming values: PLocationCode
  - Incoming path 2: IF (PMinusValue) = False
    - Unresolved incoming values: PLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: POwnerFilter  = '#$#$#$strloc'
- Source: Report50220.txt:509
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True -> IF (PLocationCode <> '') = True
    - Unresolved incoming values: POwnerFilter
  - Incoming path 2: IF (PMinusValue) = False -> IF (PLocationCode <> '') = True
    - Unresolved incoming values: POwnerFilter
  - Incoming path 3: IF (PMinusValue) = True -> IF (PLocationCode <> '') = False
    - Unresolved incoming values: POwnerFilter
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tmpIJL.FINDFIRST
- Source: Report50220.txt:512
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True -> IF (PLocationCode <> '') = True -> IF (POwnerFilter  = '#$#$#$strloc') = True
    - Unresolved incoming values: tmpIJL.FINDFIRST
  - Incoming path 2: IF (PMinusValue) = False -> IF (PLocationCode <> '') = True -> IF (POwnerFilter  = '#$#$#$strloc') = True
    - Unresolved incoming values: tmpIJL.FINDFIRST
  - Incoming path 3: IF (PMinusValue) = True -> IF (PLocationCode <> '') = False -> IF (POwnerFilter  = '#$#$#$strloc') = True
    - Unresolved incoming values: tmpIJL.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: POwnerFilter <> ''
- Source: Report50220.txt:519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True -> IF (PLocationCode <> '') = True -> IF (POwnerFilter  = '#$#$#$strloc') = False
    - Unresolved incoming values: POwnerFilter
  - Incoming path 2: IF (PMinusValue) = False -> IF (PLocationCode <> '') = True -> IF (POwnerFilter  = '#$#$#$strloc') = False
    - Unresolved incoming values: POwnerFilter
  - Incoming path 3: IF (PMinusValue) = True -> IF (PLocationCode <> '') = False -> IF (POwnerFilter  = '#$#$#$strloc') = False
    - Unresolved incoming values: POwnerFilter
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tmpIJL.CALCSUMS("Quantity (Base)")
- Source: Report50220.txt:524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True -> IF (PLocationCode <> '') = True -> IF (POwnerFilter  = '#$#$#$strloc') = False -> IF (POwnerFilter <> '') = True
  - Incoming path 2: IF (PMinusValue) = False -> IF (PLocationCode <> '') = True -> IF (POwnerFilter  = '#$#$#$strloc') = False -> IF (POwnerFilter <> '') = True
  - Incoming path 3: IF (PMinusValue) = True -> IF (PLocationCode <> '') = False -> IF (POwnerFilter  = '#$#$#$strloc') = False -> IF (POwnerFilter <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PMinusValue
- Source: Report50220.txt:528
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True -> IF (PLocationCode <> '') = True -> IF (POwnerFilter  = '#$#$#$strloc') = True -> IF (tmpIJL.FINDFIRST) = True
    - Unresolved incoming values: PMinusValue
  - Incoming path 2: IF (PMinusValue) = False -> IF (PLocationCode <> '') = True -> IF (POwnerFilter  = '#$#$#$strloc') = True -> IF (tmpIJL.FINDFIRST) = True
    - Unresolved incoming values: PMinusValue
  - Incoming path 3: IF (PMinusValue) = True -> IF (PLocationCode <> '') = False -> IF (POwnerFilter  = '#$#$#$strloc') = True -> IF (tmpIJL.FINDFIRST) = True
    - Unresolved incoming values: PMinusValue
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: Codeunit5700.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:59
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Resp. Ctr. Filter [Field 5700, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Sales Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcAreaCode

IF condition: tKpcZone.FIND('-')
- Source: Codeunit5700.txt:227
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcStatus

IF condition: (GetSalesFilter = SetRespCtrFilterUserKpc)
- Source: Codeunit5700.txt:175
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetSalesFilter, SetRespCtrFilterUserKpc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GetUserKpcZone <> '')
- Source: Codeunit5700.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((GetSalesFilter = SetRespCtrFilterUserKpc)) = True
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.SetLocationFilterUserKpc

IF condition: GetUserKpcZone='S202'
- Source: Codeunit5700.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetUserKpcZone

IF condition: tKpcZone.FINDFIRST
- Source: Codeunit5700.txt:194
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tKpcZone.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 390 — Availability at Date | DELETE | 1 | 0 |
| Table 390 — Availability at Date | DELETEALL | 1 | 0 |
| Table 390 — Availability at Date | INSERT | 2 | 0 |
| Table 390 — Availability at Date | MODIFY | 1 | 0 |
| Table 27 — Item | READ | 8 | 0 |
| Table 349 — Dimension Value | READ | 10 | 1 |
| Table 390 — Availability at Date | READ | 23 | 0 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5714 — Responsibility Center | READ | 2 | 1 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 7302 — Bin Content | READ | 3 | 1 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 83 — Item Journal Line | READ | 14 | 1 |
| Table 91 — User Setup | READ | 7 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 5700 — Stockkeeping Unit | SOURCE | 1 | 1 |
| Table 7302 — Bin Content | SOURCE | 1 | 1 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 27 — Item | VAR | 25 | 1 |
| Table 349 — Dimension Value | VAR | 2 | 1 |
| Table 37 — Sales Line | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 390 — Availability at Date | VAR | 18 | 0 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 2 | 1 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 7302 — Bin Content | VAR | 1 | 1 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 1 | 1 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 901 — Assembly Line | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 3 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 390 — Availability at Date | WRITE | 5 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5700.GetUserKpcStatus | ADDED | Codeunit 5700.GetSalesFilter | MODIFIED_STANDARD |
| Report 50220.CalcNeed | CUSTOM | Codeunit 5700.GetUserKpcAreaCode | ADDED |
| Report 50220.CalcNeed | CUSTOM | Codeunit 5700.GetUserKpcDeptCode | ADDED |
| Report 50220.CalcNeed | CUSTOM | Codeunit 5700.GetUserKpcStatus | ADDED |
| Report 50220.CalcNeed | CUSTOM | Codeunit 5700.SetLocationFilterUserKpc | ADDED |
| Report 50220.CalcNeed | CUSTOM | Codeunit 5790.CalcScheduledReceipt | STANDARD_UNCHANGED |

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
