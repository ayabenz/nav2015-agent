# NAV Business Process: Codeunit 40

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 40`
- Maximum call depth: `5`
- Procedures discovered: `11`
- CALL edges: `9`
- Procedures with condition analysis: `11`
- Table metadata loaded: `14`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 11 |
| Call edges | 9 |
| Tables referenced | 13 |
| Unresolved call targets | 0 |
| Table usage INSERT | 1 |
| Table usage MODIFY | 1 |
| Table usage READ | 28 |
| Table usage VAR | 18 |
| Table usage WRITE | 2 |
| Source effect commit | 2 |
| Source effect error | 1 |
| Source effect exit | 6 |
| Source effect message | 2 |
| Source effect object_run | 2 |
| Source effect record_filter | 12 |
| Source effect record_lookup | 5 |
| Source effect record_write | 2 |

## 3. Procedure call paths

### Codeunit 40.CompanyClose

- Depth: 0
- Call path: Codeunit 40.CompanyClose
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 40.CompanyOpen

- Depth: 0
- Call path: Codeunit 40.CompanyOpen
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 40.GetDefaultWorkDate

- Depth: 0
- Call path: Codeunit 40.GetDefaultWorkDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — IF (STRPOS(COMPANYNAME,Text000) = 1) THEN → IF (GLEntry.READPERMISSION) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:195` — `GLEntry.SETCURRENTKEY("G/L Account No.","Posting Date");`
- **record_filter** — IF (STRPOS(COMPANYNAME,Text000) = 1) THEN → IF (GLEntry.READPERMISSION) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:197-198` — `REPEAT
            GLEntry.SETFILTER("G/L Account No.",'>%1',GLEntry."G/L Account No.");`
- **record_filter** — IF (STRPOS(COMPANYNAME,Text000) = 1) THEN → IF (GLEntry.READPERMISSION) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:199` — `GLEntry.SETFILTER("Posting Date",'>%1',GLEntry."Posting Date");`
- **record_filter** — IF (STRPOS(COMPANYNAME,Text000) = 1) THEN → IF (GLEntry.READPERMISSION) THEN → IF (GLEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:201` — `GLEntry.SETRANGE("G/L Account No.",GLEntry."G/L Account No.");`
- **record_filter** — IF (STRPOS(COMPANYNAME,Text000) = 1) THEN → IF (GLEntry.READPERMISSION) THEN → IF (GLEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:202` — `GLEntry.SETRANGE("Posting Date");`
- **record_lookup** — IF (STRPOS(COMPANYNAME,Text000) = 1) THEN → IF (GLEntry.READPERMISSION) THEN → IF (GLEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:203` — `GLEntry.FINDLAST;`
- **exit** — IF (STRPOS(COMPANYNAME,Text000) = 1) THEN → IF (GLEntry.READPERMISSION) THEN → IF (NOT (GLEntry."Posting Date" IN [0D,WORKDATE])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:209` — `EXIT(NORMALDATE(GLEntry."Posting Date"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:212` — `EXIT(WORKDATE);`

---

### Codeunit 40.GetGLSetup

- Depth: 0
- Call path: Codeunit 40.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:184` — `GLSetupRead := GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:185` — `EXIT(GLSetupRead);`

---

### Codeunit 40.LogInEnd

- Depth: 0
- Call path: Codeunit 40.LogInEnd
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 51 | INSERT | 1 |
| Table 51 | MODIFY | 1 |
| Table 51 | READ | 1 |
| Table 91 | READ | 1 |
| Table 51 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (USERID <> '') THEN → IF (RegisterTime) THEN → IF (UserTimeRegister.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:172` — `UserTimeRegister.MODIFY;`
- **record_write** — IF (USERID <> '') THEN → IF (RegisterTime) THEN → IF (UserTimeRegister.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:175` — `UserTimeRegister.INSERT;`

---

### Codeunit 40.LogInStart

- Depth: 0
- Call path: Codeunit 40.LogInStart
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 140 | READ | 2 |
| Table 2000000072 | READ | 1 |
| Table 2000000120 | READ | 5 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **object_run** — IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) THEN → IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:67` — `PAGE.RUNMODAL(PAGE::"License Agreement Accept");`
- **record_lookup** — IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) THEN → IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:68` — `LicenseAgreement.GET;`
- **message** — IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) THEN → IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) THEN → IF (NOT LicenseAgreement.Accepted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:70` — `MESSAGE(Text019);`
- **message** — IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) THEN → IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) ELSE → IF (TODAY < LicenseAgreement."Effective Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:73` — `MESSAGE(Text020,LicenseAgreement."Effective Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:75` — `Language.SETRANGE("Localization Exist",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:76` — `Language.SETRANGE("Globally Enabled",TRUE);`
- **record_filter** — IF (0 <> User.COUNT) THEN → IF (IdentityManagement.IsUserNamePasswordAuthentication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:91` — `User.SETRANGE("User Security ID",USERSECURITYID);`
- **record_lookup** — IF (0 <> User.COUNT) THEN → IF (IdentityManagement.IsUserNamePasswordAuthentication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:92` — `User.FINDFIRST;`
- **object_run** — IF (0 <> User.COUNT) THEN → IF (IdentityManagement.IsUserNamePasswordAuthentication) THEN → IF (User."Change Password") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:94` — `PAGE.RUNMODAL(PAGE::"Change Password");`
- **record_lookup** — IF (0 <> User.COUNT) THEN → IF (IdentityManagement.IsUserNamePasswordAuthentication) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:97` — `User.FINDFIRST;`
- **error** — IF (0 <> User.COUNT) THEN → IF (IdentityManagement.IsUserNamePasswordAuthentication) THEN → IF (User."Change Password") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:99` — `ERROR(Text022);`
- **record_filter** — IF (0 <> User.COUNT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:101` — `User.SETRANGE("User Security ID");`
- **commit** — IF (NOT GLSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:106` — `COMMIT;`
- **commit** — IF (Profile.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit40.txt:112` — `COMMIT;`

---

### Codeunit 1.ApplicationLanguage

- Depth: 1
- Call path: Codeunit 40.LogInStart → Codeunit 1.ApplicationLanguage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1.txt:71` — `EXIT(1033);`

---

### Codeunit 455.CheckAndRestartUserSessions

- Depth: 1
- Call path: Codeunit 40.LogInStart → Codeunit 455.CheckAndRestartUserSessions
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT HasAnyJobQueueEntries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit455.txt:55` — `EXIT;`

---

### Codeunit 9801.IsUserNamePasswordAuthentication

- Depth: 1
- Call path: Codeunit 40.LogInStart → Codeunit 9801.IsUserNamePasswordAuthentication
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 455.HasAnyJobQueueEntries

- Depth: 2
- Call path: Codeunit 40.LogInStart → Codeunit 455.CheckAndRestartUserSessions → Codeunit 455.HasAnyJobQueueEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 472 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit455.txt:40` — `EXIT(NOT JobQueueEntry.ISEMPTY);`

---

### Codeunit 455.SetUserSessionFilter

- Depth: 3
- Call path: Codeunit 40.LogInStart → Codeunit 455.CheckAndRestartUserSessions → Codeunit 455.HasAnyJobQueueEntries → Codeunit 455.SetUserSessionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 472 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit455.txt:45` — `JobQueueEntry.SETRANGE("User ID",USERID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit455.txt:46` — `JobQueueEntry.SETRANGE("Run in User Session",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit455.txt:47` — `JobQueueEntry.SETFILTER("Expiration Date/Time",'%1|>%2',0DT,CURRENTDATETIME);`

---

## 4. Condition-to-data lineage

### Codeunit 40.CompanyClose

IF condition: GUIALLOWED
- Source: Codeunit40.txt:47
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 40.CompanyOpen

IF condition: GUIALLOWED
- Source: Codeunit40.txt:41
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 40.GetDefaultWorkDate

IF condition: STRPOS(COMPANYNAME,Text000) = 1
- Source: Codeunit40.txt:193
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: COMPANYNAME, Text000
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.READPERMISSION
- Source: Codeunit40.txt:194
- Table field references:
  - GLEntry.READPERMISSION: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STRPOS(COMPANYNAME,Text000) = 1) = True
    - Unresolved incoming values: GLEntry.READPERMISSION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.FINDFIRST
- Source: Codeunit40.txt:200
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STRPOS(COMPANYNAME,Text000) = 1) = True -> IF (GLEntry.READPERMISSION) = True
    - Unresolved incoming values: GLEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (GLEntry."Posting Date" IN [0D,WORKDATE])
- Source: Codeunit40.txt:207
- Table field references:
  - GLEntry -> Table 17 (G/L Entry).Posting Date [Field 4, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRPOS(COMPANYNAME,Text000) = 1) = True -> IF (GLEntry.READPERMISSION) = True -> IF (GLEntry.FINDFIRST) = True
    - Unresolved incoming values: GLEntry."Posting Date", WORKDATE
  - Incoming path 2: IF (STRPOS(COMPANYNAME,Text000) = 1) = True -> IF (GLEntry.READPERMISSION) = True -> IF (GLEntry.FINDFIRST) = False
    - Unresolved incoming values: GLEntry."Posting Date", WORKDATE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 40.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit40.txt:183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 40.LogInEnd

IF condition: LogInWorkDate <> 0D
- Source: Codeunit40.txt:146
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LogInWorkDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LogInWorkDate = LogInDate
- Source: Codeunit40.txt:147
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LogInWorkDate <> 0D) = True
    - Unresolved incoming values: LogInWorkDate, LogInDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID <> ''
- Source: Codeunit40.txt:152
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = True
    - Unresolved incoming values: USERID
  - Incoming path 2: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = False
    - Unresolved incoming values: USERID
  - Incoming path 3: IF (LogInWorkDate <> 0D) = False
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: Codeunit40.txt:153
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = True -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
  - Incoming path 2: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = False -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
  - Incoming path 3: IF (LogInWorkDate <> 0D) = False -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UserSetupFound
- Source: Codeunit40.txt:157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - UserSetupFound := TRUE (source line 154)
  - Incoming path 2: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = False -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - UserSetupFound := TRUE (source line 154)
  - Incoming path 3: IF (LogInWorkDate <> 0D) = False -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - UserSetupFound := TRUE (source line 154)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetGLSetup
- Source: Codeunit40.txt:158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True
    - Unresolved incoming values: GetGLSetup
  - Incoming path 2: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = False -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True
    - Unresolved incoming values: GetGLSetup
  - Incoming path 3: IF (LogInWorkDate <> 0D) = False -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True
    - Unresolved incoming values: GetGLSetup
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisterTime
- Source: Codeunit40.txt:160
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True
    - RegisterTime := GLSetup."Register Time" (source line 159)
      - Upstream GLSetup."Register Time" has no tracked assignment on this path
  - Incoming path 2: IF (LogInWorkDate <> 0D) = True -> IF (LogInWorkDate = LogInDate) = False -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True
    - RegisterTime := GLSetup."Register Time" (source line 159)
      - Upstream GLSetup."Register Time" has no tracked assignment on this path
  - Incoming path 3: IF (LogInWorkDate <> 0D) = False -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True
    - RegisterTime := GLSetup."Register Time" (source line 159)
      - Upstream GLSetup."Register Time" has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LogOutDate > LogInDate) OR (LogOutDate = LogInDate) AND (LogOutTime > LogInTime)
- Source: Codeunit40.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LogInWorkDate = LogInDate) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True
    - LogOutDate := TODAY (source line 161)
      - Upstream TODAY has no tracked assignment on this path
    - LogOutTime := TIME (source line 162)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: LogInDate, LogInTime
  - Incoming path 2: IF (LogInWorkDate = LogInDate) = False -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True
    - LogOutDate := TODAY (source line 161)
      - Upstream TODAY has no tracked assignment on this path
    - LogOutTime := TIME (source line 162)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: LogInDate, LogInTime
  - Incoming path 3: IF (LogInWorkDate <> 0D) = False -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True
    - LogOutDate := TODAY (source line 161)
      - Upstream TODAY has no tracked assignment on this path
    - LogOutTime := TIME (source line 162)
      - Upstream TIME has no tracked assignment on this path
    - Unresolved incoming values: LogInDate, LogInTime
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Minutes = 0
- Source: Codeunit40.txt:165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True -> IF ((LogOutDate > LogInDate) OR (LogOutDate = LogInDate) AND (LogOutTime > LogInTime)) = True
    - Minutes := ROUND((1440 * (LogOutDate - LogInDate)) + ((LogOutTime - LogInTime) / 60000),1) (source line 164)
      - Upstream LogOutDate has no tracked assignment on this path
      - Upstream LogInDate has no tracked assignment on this path
  - Incoming path 2: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True -> IF ((LogOutDate > LogInDate) OR (LogOutDate = LogInDate) AND (LogOutTime > LogInTime)) = True
    - Minutes := ROUND((1440 * (LogOutDate - LogInDate)) + ((LogOutTime - LogInTime) / 60000),1) (source line 164)
      - Upstream LogOutDate has no tracked assignment on this path
      - Upstream LogInDate has no tracked assignment on this path
  - Incoming path 3: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True -> IF ((LogOutDate > LogInDate) OR (LogOutDate = LogInDate) AND (LogOutTime > LogInTime)) = True
    - Minutes := ROUND((1440 * (LogOutDate - LogInDate)) + ((LogOutTime - LogInTime) / 60000),1) (source line 164)
      - Upstream LogOutDate has no tracked assignment on this path
      - Upstream LogInDate has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserTimeRegister.FIND
- Source: Codeunit40.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True -> IF ((LogOutDate > LogInDate) OR (LogOutDate = LogInDate) AND (LogOutTime > LogInTime)) = True -> IF (Minutes = 0) = True
    - Unresolved incoming values: UserTimeRegister.FIND
  - Incoming path 2: IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True -> IF ((LogOutDate > LogInDate) OR (LogOutDate = LogInDate) AND (LogOutTime > LogInTime)) = True -> IF (Minutes = 0) = True
    - Unresolved incoming values: UserTimeRegister.FIND
  - Incoming path 3: IF (UserSetup.GET(USERID)) = True -> IF (NOT UserSetupFound) = True -> IF (GetGLSetup) = True -> IF (RegisterTime) = True -> IF ((LogOutDate > LogInDate) OR (LogOutDate = LogInDate) AND (LogOutTime > LogInTime)) = True -> IF (Minutes = 0) = True
    - Unresolved incoming values: UserTimeRegister.FIND
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 40.LogInStart

IF condition: (STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET
- Source: Codeunit40.txt:65
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: COMPANYNAME, Text000, LicenseAgreement.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted
- Source: Codeunit40.txt:66
- Table field references:
  - LicenseAgreement -> Table 140 (License Agreement).Effective Date [Field 3, Date]
  - LicenseAgreement -> Table 140 (License Agreement).Accepted [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True
    - Unresolved incoming values: TODAY, LicenseAgreement."Effective Date", LicenseAgreement.Accepted
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LicenseAgreement.Accepted
- Source: Codeunit40.txt:69
- Table field references:
  - LicenseAgreement -> Table 140 (License Agreement).Accepted [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True
    - Unresolved incoming values: LicenseAgreement.Accepted
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TODAY < LicenseAgreement."Effective Date"
- Source: Codeunit40.txt:72
- Table field references:
  - LicenseAgreement -> Table 140 (License Agreement).Effective Date [Field 3, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = False
    - Unresolved incoming values: TODAY, LicenseAgreement."Effective Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Language.FIND
- Source: Codeunit40.txt:78
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = True
    - Unresolved incoming values: Language.FIND
  - Incoming path 2: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = False
    - Unresolved incoming values: Language.FIND
  - Incoming path 3: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = False -> IF (TODAY < LicenseAgreement."Effective Date") = True
    - Unresolved incoming values: Language.FIND
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Language.FIND
- Source: Codeunit40.txt:80
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = True -> IF (NOT Language.FIND) = True
    - Unresolved incoming values: Language.FIND
  - Incoming path 2: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = False -> IF (NOT Language.FIND) = True
    - Unresolved incoming values: Language.FIND
  - Incoming path 3: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = False -> IF (TODAY < LicenseAgreement."Effective Date") = True -> IF (NOT Language.FIND) = True
    - Unresolved incoming values: Language.FIND
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: 0 <> User.COUNT
- Source: Codeunit40.txt:89
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = True -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True
    - Unresolved incoming values: User.COUNT
  - Incoming path 2: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = False -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True
    - Unresolved incoming values: User.COUNT
  - Incoming path 3: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = False -> IF (TODAY < LicenseAgreement."Effective Date") = True -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True
    - Unresolved incoming values: User.COUNT
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IdentityManagement.IsUserNamePasswordAuthentication
- Source: Codeunit40.txt:90
- Table field references:
  - IdentityManagement.IsUserNamePasswordAuthentication: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = True -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True
    - Unresolved incoming values: IdentityManagement.IsUserNamePasswordAuthentication
  - Incoming path 2: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = False -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True
    - Unresolved incoming values: IdentityManagement.IsUserNamePasswordAuthentication
  - Incoming path 3: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = False -> IF (TODAY < LicenseAgreement."Effective Date") = True -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True
    - Unresolved incoming values: IdentityManagement.IsUserNamePasswordAuthentication
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: User."Change Password"
- Source: Codeunit40.txt:93
- Table field references:
  - User -> Table 2000000120 (User).Change Password [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = True -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True
    - Unresolved incoming values: User."Change Password"
  - Incoming path 2: IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> IF (NOT LicenseAgreement.Accepted) = False -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True
    - Unresolved incoming values: User."Change Password"
  - Incoming path 3: IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = False -> IF (TODAY < LicenseAgreement."Effective Date") = True -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True
    - Unresolved incoming values: User."Change Password"
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: User."Change Password"
- Source: Codeunit40.txt:98
- Table field references:
  - User -> Table 2000000120 (User).Change Password [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LicenseAgreement.Accepted) = True -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True -> IF (User."Change Password") = True
    - Unresolved incoming values: User."Change Password"
  - Incoming path 2: IF (NOT LicenseAgreement.Accepted) = False -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True -> IF (User."Change Password") = True
    - Unresolved incoming values: User."Change Password"
  - Incoming path 3: IF (TODAY < LicenseAgreement."Effective Date") = True -> IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True -> IF (User."Change Password") = True
    - Unresolved incoming values: User."Change Password"
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GLSetup.GET
- Source: Codeunit40.txt:104
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True -> IF (User."Change Password") = True -> IF (User."Change Password") = True
    - Unresolved incoming values: GLSetup.GET
  - Incoming path 2: IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True -> IF (User."Change Password") = True -> IF (User."Change Password") = True
    - Unresolved incoming values: GLSetup.GET
  - Incoming path 3: IF (NOT Language.FIND) = True -> IF (NOT Language.FIND) = True -> IF (0 <> User.COUNT) = True -> IF (IdentityManagement.IsUserNamePasswordAuthentication) = True -> IF (User."Change Password") = True -> IF (User."Change Password") = True
    - Unresolved incoming values: GLSetup.GET
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Profile.ISEMPTY
- Source: Codeunit40.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = True -> CASE 
    - Unresolved incoming values: Profile.ISEMPTY
  - Incoming path 2: IF ((STRPOS(COMPANYNAME,Text000) < 1) AND LicenseAgreement.GET) = True -> IF ((TODAY >= LicenseAgreement."Effective Date") AND NOT LicenseAgreement.Accepted) = False -> CASE 
    - Unresolved incoming values: Profile.ISEMPTY
  - Incoming path 3: CASE 
    - Unresolved incoming values: Profile.ISEMPTY
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 455.CheckAndRestartUserSessions

IF condition: NOT HasAnyJobQueueEntries
- Source: Codeunit455.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasAnyJobQueueEntries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STARTSESSION(NewSessionID,CODEUNIT::"Job Queue Restart User Session")
- Source: Codeunit455.txt:58
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasAnyJobQueueEntries) = True
    - NewSessionID := 0 (source line 57)
    - Unresolved incoming values: CODEUNIT
  - Incoming path 2: IF (NOT HasAnyJobQueueEntries) = False
    - NewSessionID := 0 (source line 57)
    - Unresolved incoming values: CODEUNIT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 51 — User Time Register | INSERT | 1 | 0 |
| Table 51 — User Time Register | MODIFY | 1 | 0 |
| Table 140 — License Agreement | READ | 2 | 0 |
| Table 17 — G/L Entry | READ | 7 | 0 |
| Table 2000000072 — Profile | READ | 1 | 0 |
| Table 2000000120 — User | READ | 5 | 0 |
| Table 472 — Job Queue Entry | READ | 4 | 0 |
| Table 51 — User Time Register | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 91 — User Setup | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 140 — License Agreement | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 2000000072 — Profile | VAR | 1 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 470 — Job Queue | VAR | 1 | 1 |
| Table 472 — Job Queue Entry | VAR | 3 | 0 |
| Table 51 — User Time Register | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 0 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 51 — User Time Register | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 40.CompanyOpen | MODIFIED_STANDARD | Codeunit 40.LogInStart | CHANGED |
| Codeunit 40.LogInStart | CHANGED | Codeunit 1.ApplicationLanguage | STANDARD_UNCHANGED |
| Codeunit 40.LogInStart | CHANGED | Codeunit 40.GetDefaultWorkDate | MODIFIED_STANDARD |
| Codeunit 40.LogInStart | CHANGED | Codeunit 455.CheckAndRestartUserSessions | STANDARD_UNCHANGED |
| Codeunit 40.LogInStart | CHANGED | Codeunit 9801.IsUserNamePasswordAuthentication | STANDARD_UNCHANGED |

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
