# NAV Business Process: Codeunit 5700

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5700`
- Maximum call depth: `2`
- Procedures discovered: `22`
- CALL edges: `19`
- Procedures with condition analysis: `22`
- Table metadata loaded: `6`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 22 |
| Call edges | 19 |
| Tables referenced | 6 |
| Unresolved call targets | 0 |
| Table usage READ | 23 |
| Table usage VAR | 8 |
| Source effect exit | 32 |
| Source effect message | 1 |
| Source effect record_filter | 5 |
| Source effect record_lookup | 6 |

## 3. Procedure call paths

### Codeunit 5700.CheckRespCenter

- Depth: 0
- Call path: Codeunit 5700.CheckRespCenter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:131` — `EXIT(CheckRespCenter2(DocType,AccRespCenter,USERID));`

---

### Codeunit 5700.CheckRespCenter2

- Depth: 0
- Call path: Codeunit 5700.CheckRespCenter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((UserRespCenter <> '') AND
         (AccRespCenter <> UserRespCenter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:147` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:149` — `EXIT(TRUE);`

---

### Codeunit 5700.GetLocation

- Depth: 0
- Call path: Codeunit 5700.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5714 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (AccLocation <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:168` — `EXIT(AccLocation);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:170` — `EXIT(UserLocation);`

---

### Codeunit 5700.GetP2BFilter

- Depth: 0
- Call path: Codeunit 5700.GetP2BFilter
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:260` — `EXIT(GetP2BFilter2(USERID));`

---

### Codeunit 5700.GetP2BFilter2

- Depth: 0
- Call path: Codeunit 5700.GetP2BFilter2
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotP2BUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:270` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:278` — `EXIT(P2BUserRespCenter);`

---

### Codeunit 5700.GetP2BSubDeptFilter

- Depth: 0
- Call path: Codeunit 5700.GetP2BSubDeptFilter
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (UserSetup.GET(UserCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:286` — `EXIT(UserSetup."P2B Sub Dept. Filter")`
- **exit** — IF (UserSetup.GET(UserCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:288` — `EXIT('');`

---

### Codeunit 5700.GetPurchasesFilter

- Depth: 0
- Call path: Codeunit 5700.GetPurchasesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:44` — `EXIT(GetPurchasesFilter2(USERID));`

---

### Codeunit 5700.GetPurchasesFilter2

- Depth: 0
- Call path: Codeunit 5700.GetPurchasesFilter2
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

- **record_lookup** — IF (NOT HasGotPurchUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:69` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:77` — `EXIT(PurchUserRespCenter);`

---

### Codeunit 5700.GetRespCenter

- Depth: 0
- Call path: Codeunit 5700.GetRespCenter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **message** — IF ((AccRespCenter <> '') AND
         (UserRespCenter <> '') AND
         (AccRespCenter <> UserRespCenter)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:119-122` — `MESSAGE(
          Text002 +
          Text003,
          AccType,RespCenter.TABLECAPTION,AccRespCenter,UserRespCenter);`
- **exit** — IF (UserRespCenter = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:124` — `EXIT(AccRespCenter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:126` — `EXIT(UserRespCenter);`

---

### Codeunit 5700.GetSalesFilter

- Depth: 0
- Call path: Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 0
- Call path: Codeunit 5700.GetSalesFilter2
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

### Codeunit 5700.GetServiceFilter

- Depth: 0
- Call path: Codeunit 5700.GetServiceFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:49` — `EXIT(GetServiceFilter2(USERID));`

---

### Codeunit 5700.GetServiceFilter2

- Depth: 0
- Call path: Codeunit 5700.GetServiceFilter2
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

- **record_lookup** — IF (NOT HasGotServUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:83` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:91` — `EXIT(ServUserRespCenter);`

---

### Codeunit 5700.GetUserKpcAreaCode

- Depth: 0
- Call path: Codeunit 5700.GetUserKpcAreaCode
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

- Depth: 0
- Call path: Codeunit 5700.GetUserKpcDeptCode
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:255` — `EXIT('311..313');`

---

### Codeunit 5700.GetUserKpcStatus

- Depth: 0
- Call path: Codeunit 5700.GetUserKpcStatus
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

### Codeunit 5700.GetUserKpcZone

- Depth: 0
- Call path: Codeunit 5700.GetUserKpcZone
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

### Codeunit 5700.GetWhsUser

- Depth: 0
- Call path: Codeunit 5700.GetWhsUser
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7301 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:238` — `WhsEmployee.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:239` — `WhsEmployee.SETFILTER("User ID",userID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:240` — `WhsEmployee.SETRANGE(Default, TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:244` — `EXIT(LocCode);`

---

### Codeunit 5700.SetLocationFilterUserKpc

- Depth: 0
- Call path: Codeunit 5700.SetLocationFilterUserKpc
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

### Codeunit 5700.SetLocationFilterUserKpcForRpt

- Depth: 0
- Call path: Codeunit 5700.SetLocationFilterUserKpcForRpt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (GetUserKpcZone='S202') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:211` — `EXIT('BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|CCB|CISMKS|SR*|LKPP|JD|RC|PLG-RC|STR-RC|MO')`
- **exit** — IF (GetUserKpcZone='S202') ELSE → IF (GetUserKpcZone='S207') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:214` — `EXIT('BLI|BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|JB|CISMKS|SR*|LKPP|JD|RC|PLG-RC|STR-RC|MO')`
- **exit** — IF (GetUserKpcZone='S202') ELSE → IF (GetUserKpcZone='S207') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:217` — `EXIT('BLI|BN|BP|KC|MDO|MK|MN|PB|PG|PL|SBY|UP|CISMKS|SR*|LKPP|JD|RC|PLG-RC|STR-RC|MO');`

---

### Codeunit 5700.SetOwnerFilterUserKpc

- Depth: 0
- Call path: Codeunit 5700.SetOwnerFilterUserKpc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:250` — `EXIT('KC');`

---

### Codeunit 5700.SetRespCtrFilterUserKpc

- Depth: 0
- Call path: Codeunit 5700.SetRespCtrFilterUserKpc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:184` — `EXIT('KPC DAERAH');`

---

## 4. Condition-to-data lineage

### Codeunit 5700.CheckRespCenter2

CASE condition: DocType
- Source: Codeunit5700.txt:136
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UserRespCenter <> '') AND          (AccRespCenter <> UserRespCenter)
- Source: Codeunit5700.txt:144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales)
    - UserRespCenter := GetSalesFilter2(UserCode) (source line 138)
      - Upstream UserCode has no tracked assignment on this path
    - Unresolved incoming values: AccRespCenter
  - Incoming path 2: CASE DocType IN (DocType::Purchase)
    - UserRespCenter := GetPurchasesFilter2(UserCode) (source line 140)
      - Upstream UserCode has no tracked assignment on this path
    - Unresolved incoming values: AccRespCenter
  - Incoming path 3: CASE DocType IN (DocType::Service)
    - UserRespCenter := GetServiceFilter2(UserCode) (source line 142)
      - Upstream UserCode has no tracked assignment on this path
    - Unresolved incoming values: AccRespCenter
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetLocation

CASE condition: DocType
- Source: Codeunit5700.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserRespCenter <> ''
- Source: Codeunit5700.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales)
    - UserRespCenter := GetSalesFilter (source line 156)
      - Upstream GetSalesFilter has no tracked assignment on this path
  - Incoming path 2: CASE DocType IN (DocType::Purchase)
    - UserRespCenter := GetPurchasesFilter (source line 158)
      - Upstream GetPurchasesFilter has no tracked assignment on this path
  - Incoming path 3: CASE DocType IN (DocType::Service)
    - UserRespCenter := GetServiceFilter (source line 160)
      - Upstream GetServiceFilter has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter.GET(RespCenterCode)
- Source: Codeunit5700.txt:164
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetSalesFilter at line 156
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetPurchasesFilter at line 158
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True
    - RespCenterCode := UserRespCenter (source line 163)
      - Depends on UserRespCenter assigned GetServiceFilter at line 160
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RespCenter."Location Code" <> ''
- Source: Codeunit5700.txt:165
- Table field references:
  - RespCenter -> Table 5714 (Responsibility Center).Location Code [Field 14, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True
    - Unresolved incoming values: RespCenter."Location Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccLocation <> ''
- Source: Codeunit5700.txt:167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF (UserRespCenter <> '') = True -> IF (RespCenter.GET(RespCenterCode)) = True -> IF (RespCenter."Location Code" <> '') = True
    - Unresolved incoming values: AccLocation
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetP2BFilter2

IF condition: NOT HasGotP2BUserSetup
- Source: Codeunit5700.txt:269
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotP2BUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UserSetup.GET(UserCode)) AND (UserCode <> '')
- Source: Codeunit5700.txt:273
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotP2BUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."P2B Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:274
- Table field references:
  - UserSetup -> Table 91 (User Setup).P2B Resp. Ctr. Filter [Field 50008, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotP2BUserSetup) = True -> IF ((UserSetup.GET(UserCode)) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."P2B Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetP2BSubDeptFilter

IF condition: UserSetup.GET(UserCode)
- Source: Codeunit5700.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetPurchasesFilter2

IF condition: NOT HasGotPurchUserSetup
- Source: Codeunit5700.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotPurchUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:72
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Purchase Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:73
- Table field references:
  - UserSetup -> Table 91 (User Setup).Purchase Resp. Ctr. Filter [Field 5701, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotPurchUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Purchase Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetRespCenter

CASE condition: DocType
- Source: Codeunit5700.txt:98
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AccRespCenter <> '') AND          (UserRespCenter <> '') AND          (AccRespCenter <> UserRespCenter)
- Source: Codeunit5700.txt:115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales)
    - UserRespCenter := GetSalesFilter (source line 102)
      - Upstream GetSalesFilter has no tracked assignment on this path
    - Unresolved incoming values: AccRespCenter
  - Incoming path 2: CASE DocType IN (DocType::Purchase)
    - UserRespCenter := GetPurchasesFilter (source line 107)
      - Upstream GetPurchasesFilter has no tracked assignment on this path
    - Unresolved incoming values: AccRespCenter
  - Incoming path 3: CASE DocType IN (DocType::Service)
    - UserRespCenter := GetServiceFilter (source line 112)
      - Upstream GetServiceFilter has no tracked assignment on this path
    - Unresolved incoming values: AccRespCenter
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserRespCenter = ''
- Source: Codeunit5700.txt:123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Sales) -> IF ((AccRespCenter <> '') AND          (UserRespCenter <> '') AND          (AccRespCenter <> UserRespCe…) = True
    - Unresolved incoming values: UserRespCenter
  - Incoming path 2: CASE DocType IN (DocType::Purchase) -> IF ((AccRespCenter <> '') AND          (UserRespCenter <> '') AND          (AccRespCenter <> UserRespCe…) = True
    - Unresolved incoming values: UserRespCenter
  - Incoming path 3: CASE DocType IN (DocType::Service) -> IF ((AccRespCenter <> '') AND          (UserRespCenter <> '') AND          (AccRespCenter <> UserRespCe…) = True
    - Unresolved incoming values: UserRespCenter
  - 5 additional incoming paths omitted.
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

### Codeunit 5700.GetServiceFilter2

IF condition: NOT HasGotServUserSetup
- Source: Codeunit5700.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotServUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:86
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotServUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Service Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:87
- Table field references:
  - UserSetup -> Table 91 (User Setup).Service Resp. Ctr. Filter [Field 5900, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotServUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Service Resp. Ctr. Filter"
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

### Codeunit 5700.GetUserKpcZone

IF condition: tKpcZone.FINDFIRST
- Source: Codeunit5700.txt:194
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: tKpcZone.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetWhsUser

IF condition: WhsEmployee.FINDFIRST
- Source: Codeunit5700.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhsEmployee.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.SetLocationFilterUserKpc

IF condition: GetUserKpcZone='S202'
- Source: Codeunit5700.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.SetLocationFilterUserKpcForRpt

IF condition: GetUserKpcZone='S202'
- Source: Codeunit5700.txt:210
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetUserKpcZone='S207'
- Source: Codeunit5700.txt:213
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GetUserKpcZone='S202') = False
    - Unresolved incoming values: GetUserKpcZone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 91 — User Setup | READ | 7 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 3 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5700.GetUserKpcStatus | ADDED | Codeunit 5700.GetSalesFilter | MODIFIED_STANDARD |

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
