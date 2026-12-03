# NAV Business Process: Codeunit 50101

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50101`
- Maximum call depth: `2`
- Procedures discovered: `10`
- CALL edges: `16`
- Procedures with condition analysis: `10`
- Table metadata loaded: `35`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 10 |
| Call edges | 16 |
| Tables referenced | 34 |
| Unresolved call targets | 0 |
| Table usage READ | 416 |
| Table usage REF | 1 |
| Table usage VAR | 139 |
| Table usage WRITE | 27 |
| Source effect exit | 11 |
| Source effect record_filter | 10 |
| Source effect record_lookup | 1 |
| Source effect record_write | 4 |

## 3. Procedure call paths

### Codeunit 50101.ExistCurrentApproval

- Depth: 0
- Call path: Codeunit 50101.ExistCurrentApproval
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988693-2988695` — `FOR LVi_Counter := 1 TO LVi_Count DO
         IF SELECTSTR(LVi_Counter,PCurrentApprovals) = PUserID THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988696` — `EXIT(FALSE);`

---

### Codeunit 50101.FromDirectFrom

- Depth: 0
- Call path: Codeunit 50101.FromDirectFrom
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50013 | READ | 7 |
| Table 91 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988706` — `UserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988707` — `UserSetup.SETFILTER("User ID",USERID);`
- **record_filter** — IF (UserCanPostingP2B) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988717` — `P2BHeader.SETFILTER(Status,'%1|%2',P2BHeader.Status::Release,P2BHeader.Status::Approve)`
- **record_filter** — IF (UserCanPostingP2B) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988719` — `P2BHeader.SETRANGE(Status,P2BHeader.Status::Release);`
- **record_filter** — IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988722` — `P2BHeader.SETFILTER("Current Step",'%1|%2|%3','SALES ADMIN PLG','SALES ADMIN CIKARANG','SALES ADMIN 18BD');`
- **record_write** — IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988726` — `tmpP2BHeader.DELETEALL;`
- **record_filter** — IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988728` — `L_UserSetup.RESET;`
- **record_filter** — IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988729` — `L_UserSetup.SETFILTER("P2B Resp. Ctr. Filter",UserSetup."P2B Resp. Ctr. Filter");`
- **record_lookup** — IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) THEN → IF (L_UserSetup.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988731-2988739` — `REPEAT
               IF P2BHeader.FINDSET THEN BEGIN
                  REPEAT
                     //IF ExistCurrentApproval(L_UserSetup."User ID",P2BHeader."Current Approval") THEN  //T24.01
                     IF ExistCurrentApproval(L_UserSetup."User ID",P2BHeader."Current Approval"+P2BHeader."Current Approval2"+P2BHeader."Current Approval3"+P2BHeader."Current Approval4") THEN   //T24.01
                     BEGIN
                        IF NOT tmpP2BHeader.GET(P2BHeader."No.") THEN
                        BEGIN
                           tmpP2BHeader.INIT;`
- **record_write** — IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) THEN → IF (L_UserSetup.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988742` — `tmpP2BHeader.INSERT;`
- **record_write** — IF (P2BHeader.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988751` — `tmpP2BHeader.DELETEALL;`
- **record_write** — IF (P2BHeader.FINDSET) THEN → IF (AppendData) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988787` — `tmpP2BHeader.INSERT;`

---

### Codeunit 50100.GetCountSeparator

- Depth: 1
- Call path: Codeunit 50101.ExistCurrentApproval → Codeunit 50100.GetCountSeparator
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2983731` — `EXIT(Result);`

---

### Codeunit 50100.GetTextValueColor

- Depth: 1
- Call path: Codeunit 50101 → Codeunit 50100.GetTextValueColor
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2988454` — `EXIT(TextValueColor);`

---

### Codeunit 50100.InitializeApproveLevel

- Depth: 1
- Call path: Codeunit 50101.FromDirectFrom → Codeunit 50100.InitializeApproveLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializePostingLevel

- Depth: 1
- Call path: Codeunit 50101.FromDirectFrom → Codeunit 50100.InitializePostingLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.InitializeSkipApproveLevel

- Depth: 1
- Call path: Codeunit 50101.FromDirectFrom → Codeunit 50100.InitializeSkipApproveLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50100.IsApproveLevel

- Depth: 1
- Call path: Codeunit 50101.FromDirectFrom → Codeunit 50100.IsApproveLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986994-2986996` — `FOR LVi_Counter := 1 TO ARRAYLEN(ApproveLevel) DO
         IF PLevel = ApproveLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2986997` — `EXIT(FALSE);`

---

### Codeunit 50100.IsPostingLevel

- Depth: 1
- Call path: Codeunit 50101.FromDirectFrom → Codeunit 50100.IsPostingLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987004-2987006` — `FOR LVi_Counter := 1 TO ARRAYLEN(PostingLevel) DO
         IF PLevel = PostingLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987007` — `EXIT(FALSE);`

---

### Codeunit 50100.IsSkipApproveLevel

- Depth: 1
- Call path: Codeunit 50101.FromDirectFrom → Codeunit 50100.IsSkipApproveLevel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987015` — `LUserSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987016` — `LUserSetup.SETFILTER("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987017` — `LUserSetup.SETRANGE("P2B Force Approve Level",TRUE);`
- **exit** — IF (LUserSetup.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987019` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987021-2987023` — `FOR LVi_Counter := 1 TO ARRAYLEN(SkipApproveLevel) DO
         IF PLevel = SkipApproveLevel[LVi_Counter] THEN
            EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2987024` — `EXIT(FALSE);`

---

## 4. Condition-to-data lineage

### Codeunit 50101.FromDirectFrom

IF condition: UserSetup.FINDFIRST
- Source: AllObjects.txt:2988708
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserCanPostingP2B
- Source: AllObjects.txt:2988716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup.FINDFIRST) = True
    - Unresolved incoming values: UserCanPostingP2B
  - Incoming path 2: IF (UserSetup.FINDFIRST) = False
    - Unresolved incoming values: UserCanPostingP2B
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')
- Source: AllObjects.txt:2988721
- Table field references:
  - UserSetup -> Table 91 (User Setup).P2B User Level [Field 50009, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = True
    - Unresolved incoming values: UserCanApproveP2B, UserSetup."P2B User Level"
  - Incoming path 2: IF (UserSetup.FINDFIRST) = False -> IF (UserCanPostingP2B) = True
    - Unresolved incoming values: UserCanApproveP2B, UserSetup."P2B User Level"
  - Incoming path 3: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = False
    - Unresolved incoming values: UserCanApproveP2B, UserSetup."P2B User Level"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')
- Source: AllObjects.txt:2988724
- Table field references:
  - UserSetup -> Table 91 (User Setup).P2B User Level [Field 50009, Code50]
  - UserSetup -> Table 91 (User Setup).P2B Resp. Ctr. Filter [Field 50008, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True
    - Unresolved incoming values: UserSetup."P2B User Level", UserSetup."P2B Resp. Ctr. Filter"
  - Incoming path 2: IF (UserSetup.FINDFIRST) = False -> IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True
    - Unresolved incoming values: UserSetup."P2B User Level", UserSetup."P2B Resp. Ctr. Filter"
  - Incoming path 3: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = False -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True
    - Unresolved incoming values: UserSetup."P2B User Level", UserSetup."P2B Resp. Ctr. Filter"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: L_UserSetup.FINDSET
- Source: AllObjects.txt:2988730
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True
    - Unresolved incoming values: L_UserSetup.FINDSET
  - Incoming path 2: IF (UserSetup.FINDFIRST) = False -> IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True
    - Unresolved incoming values: L_UserSetup.FINDSET
  - Incoming path 3: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = False -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True
    - Unresolved incoming values: L_UserSetup.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: P2BHeader.FINDSET
- Source: AllObjects.txt:2988749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True
    - Unresolved incoming values: P2BHeader.FINDSET
  - Incoming path 2: IF (UserSetup.FINDFIRST) = False -> IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True
    - Unresolved incoming values: P2BHeader.FINDSET
  - Incoming path 3: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = False -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True
    - Unresolved incoming values: P2BHeader.FINDSET
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UserCanApproveP2B)
- Source: AllObjects.txt:2988755
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True
    - Unresolved incoming values: UserCanApproveP2B
  - Incoming path 2: IF (UserSetup.FINDFIRST) = False -> IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True
    - Unresolved incoming values: UserCanApproveP2B
  - Incoming path 3: IF (UserSetup.FINDFIRST) = True -> IF (UserCanPostingP2B) = False -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True
    - Unresolved incoming values: UserCanApproveP2B
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UserCanSkipApproveP2B)
- Source: AllObjects.txt:2988758
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False
    - Unresolved incoming values: UserCanSkipApproveP2B
  - Incoming path 2: IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False
    - Unresolved incoming values: UserCanSkipApproveP2B
  - Incoming path 3: IF (UserCanPostingP2B) = False -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False
    - Unresolved incoming values: UserCanSkipApproveP2B
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (P2BHeader."Next Approval" = USERID)
- Source: AllObjects.txt:2988760
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).Next Approval [Field 19, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True
    - Unresolved incoming values: P2BHeader."Next Approval", USERID
  - Incoming path 2: IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True
    - Unresolved incoming values: P2BHeader."Next Approval", USERID
  - Incoming path 3: IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True
    - Unresolved incoming values: P2BHeader."Next Approval", USERID
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: P2BHeader."No." = 'P2B-KPC-22-01232'
- Source: AllObjects.txt:2988763
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True -> IF ((P2BHeader."Next Approval" = USERID)) = False
    - Unresolved incoming values: P2BHeader."No."
  - Incoming path 2: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True -> IF ((P2BHeader."Next Approval" = USERID)) = False
    - Unresolved incoming values: P2BHeader."No."
  - Incoming path 3: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True -> IF ((P2BHeader."Next Approval" = USERID)) = False
    - Unresolved incoming values: P2BHeader."No."
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExistCurrentApproval(USERID,P2BHeader."Next Approval"+P2BHeader."Next Approval2"+P2BHeader."Next Approval3"+P2BHeader."Next Approval4")
- Source: AllObjects.txt:2988766
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).Next Approval [Field 19, Code250]
  - P2BHeader -> Table 50013 (P2B Header).Next Approval2 [Field 50065, Code250]
  - P2BHeader -> Table 50013 (P2B Header).Next Approval3 [Field 50066, Code250]
  - P2BHeader -> Table 50013 (P2B Header).Next Approval4 [Field 50067, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True -> IF ((P2BHeader."Next Approval" = USERID)) = True
    - Unresolved incoming values: USERID, P2BHeader."Next Approval", P2BHeader."Next Approval2", P2BHeader."Next Approval3", P2BHeader."Next Approval4"
  - Incoming path 2: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True -> IF ((P2BHeader."Next Approval" = USERID)) = True
    - Unresolved incoming values: USERID, P2BHeader."Next Approval", P2BHeader."Next Approval2", P2BHeader."Next Approval3", P2BHeader."Next Approval4"
  - Incoming path 3: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = False -> IF ((UserCanSkipApproveP2B)) = True -> IF ((P2BHeader."Next Approval" = USERID)) = True
    - Unresolved incoming values: USERID, P2BHeader."Next Approval", P2BHeader."Next Approval2", P2BHeader."Next Approval3", P2BHeader."Next Approval4"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AppendData = FALSE)
- Source: AllObjects.txt:2988774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True
    - AppendData := TRUE (source line 2988756)
  - Incoming path 2: IF (UserCanPostingP2B) = True -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True
    - AppendData := TRUE (source line 2988756)
  - Incoming path 3: IF (UserCanPostingP2B) = False -> IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True
    - AppendData := TRUE (source line 2988756)
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (P2BHeader."Current Approval" = USERID)
- Source: AllObjects.txt:2988775
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).Current Approval [Field 20, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True -> IF ((AppendData = FALSE)) = True
    - Unresolved incoming values: P2BHeader."Current Approval", USERID
  - Incoming path 2: IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True -> IF ((AppendData = FALSE)) = True
    - Unresolved incoming values: P2BHeader."Current Approval", USERID
  - Incoming path 3: IF (UserCanApproveP2B AND (UserSetup."P2B User Level" = 'SA ADMINISTRATOR')) = True -> IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True -> IF ((AppendData = FALSE)) = True
    - Unresolved incoming values: P2BHeader."Current Approval", USERID
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExistCurrentApproval(USERID,P2BHeader."Current Approval"+P2BHeader."Current Approval2"+P2BHeader."Current Approval3"+P2BHeader."Current Approval4")
- Source: AllObjects.txt:2988779
- Table field references:
  - P2BHeader -> Table 50013 (P2B Header).Current Approval [Field 20, Code250]
  - P2BHeader -> Table 50013 (P2B Header).Current Approval2 [Field 50062, Code250]
  - P2BHeader -> Table 50013 (P2B Header).Current Approval3 [Field 50063, Code250]
  - P2BHeader -> Table 50013 (P2B Header).Current Approval4 [Field 50064, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True -> IF ((AppendData = FALSE)) = True -> IF ((P2BHeader."Current Approval" = USERID)) = False
    - Unresolved incoming values: USERID, P2BHeader."Current Approval", P2BHeader."Current Approval2", P2BHeader."Current Approval3", P2BHeader."Current Approval4"
  - Incoming path 2: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True -> IF ((AppendData = FALSE)) = True -> IF ((P2BHeader."Current Approval" = USERID)) = False
    - Unresolved incoming values: USERID, P2BHeader."Current Approval", P2BHeader."Current Approval2", P2BHeader."Current Approval3", P2BHeader."Current Approval4"
  - Incoming path 3: IF ((UserSetup."P2B User Level" = 'ADMINISTRATOR') AND (UserSetup."P2B Resp. Ctr. Filter"<>'')) = True -> IF (L_UserSetup.FINDSET) = True -> IF (P2BHeader.FINDSET) = True -> IF ((UserCanApproveP2B)) = True -> IF ((AppendData = FALSE)) = True -> IF ((P2BHeader."Current Approval" = USERID)) = False
    - Unresolved incoming values: USERID, P2BHeader."Current Approval", P2BHeader."Current Approval2", P2BHeader."Current Approval3", P2BHeader."Current Approval4"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AppendData
- Source: AllObjects.txt:2988782
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - AppendData := TRUE (source line 2988776)
  - Incoming path 2: CASE  -> CASE 
    - AppendData := TRUE (source line 2988776)
  - Incoming path 3: CASE  -> CASE 
    - AppendData := TRUE (source line 2988776)
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50100.IsSkipApproveLevel

IF condition: LUserSetup.FINDFIRST
- Source: AllObjects.txt:2987018
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LUserSetup.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 13 — Salesperson/Purchaser | READ | 3 | 1 |
| Table 14 — Location | READ | 9 | 1 |
| Table 18 — Customer | READ | 1 | 1 |
| Table 2000000110 — Active Session | READ | 2 | 1 |
| Table 2000000120 — User | READ | 2 | 1 |
| Table 233 — Item Journal Batch | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 5 | 1 |
| Table 32 — Item Ledger Entry | READ | 5 | 1 |
| Table 349 — Dimension Value | READ | 2 | 1 |
| Table 352 — Default Dimension | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 6 | 1 |
| Table 39 — Purchase Line | READ | 6 | 1 |
| Table 409 — SMTP Mail Setup | READ | 3 | 1 |
| Table 50013 — P2B Header | READ | 37 | 1 |
| Table 50014 — P2B Line | READ | 73 | 1 |
| Table 50017 — P2B Item | READ | 1 | 1 |
| Table 50036 — Ownership Journal Batch | READ | 2 | 1 |
| Table 50037 — Ownership Transfer | READ | 10 | 1 |
| Table 50052 — P2B Setup | READ | 3 | 1 |
| Table 50054 — P2B Approval Log | READ | 36 | 1 |
| Table 50055 — P2B Workflow Setup Header | READ | 12 | 1 |
| Table 50056 — P2B Workflow Setup Line | READ | 24 | 1 |
| Table 50057 — P2B MEX Approval Setup | READ | 4 | 1 |
| Table 5714 — Responsibility Center | READ | 15 | 1 |
| Table 5740 — Transfer Header | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 24 | 1 |
| Table 5902 — Service Line | READ | 5 | 1 |
| Table 5913 — Loaner | READ | 5 | 1 |
| Table 83 — Item Journal Line | READ | 17 | 1 |
| Table 91 — User Setup | READ | 77 | 1 |
| Table 97 — Comment Line | READ | 21 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 1 |
| Table 5741 — Transfer Line | REF | 1 | 1 |
| Table 13 — Salesperson/Purchaser | VAR | 2 | 1 |
| Table 14 — Location | VAR | 4 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 2000000110 — Active Session | VAR | 1 | 1 |
| Table 2000000120 — User | VAR | 1 | 1 |
| Table 233 — Item Journal Batch | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 352 — Default Dimension | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 39 — Purchase Line | VAR | 1 | 1 |
| Table 409 — SMTP Mail Setup | VAR | 3 | 1 |
| Table 50013 — P2B Header | VAR | 25 | 1 |
| Table 50014 — P2B Line | VAR | 14 | 1 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50036 — Ownership Journal Batch | VAR | 2 | 1 |
| Table 50037 — Ownership Transfer | VAR | 3 | 1 |
| Table 50052 — P2B Setup | VAR | 1 | 1 |
| Table 50054 — P2B Approval Log | VAR | 10 | 1 |
| Table 50055 — P2B Workflow Setup Header | VAR | 4 | 1 |
| Table 50056 — P2B Workflow Setup Line | VAR | 6 | 1 |
| Table 50057 — P2B MEX Approval Setup | VAR | 2 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 1 |
| Table 5714 — Responsibility Center | VAR | 12 | 1 |
| Table 5740 — Transfer Header | VAR | 4 | 1 |
| Table 5741 — Transfer Line | VAR | 7 | 1 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5902 — Service Line | VAR | 1 | 1 |
| Table 5913 — Loaner | VAR | 1 | 1 |
| Table 83 — Item Journal Line | VAR | 3 | 1 |
| Table 91 — User Setup | VAR | 15 | 1 |
| Table 97 — Comment Line | VAR | 6 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 1 |
| Table 50014 — P2B Line | WRITE | 1 | 1 |
| Table 50037 — Ownership Transfer | WRITE | 3 | 1 |
| Table 50054 — P2B Approval Log | WRITE | 3 | 1 |
| Table 5740 — Transfer Header | WRITE | 6 | 1 |
| Table 5741 — Transfer Line | WRITE | 6 | 1 |
| Table 5748 — Inventory Comment Line | WRITE | 1 | 1 |
| Table 83 — Item Journal Line | WRITE | 3 | 1 |
| Table 97 — Comment Line | WRITE | 4 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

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
