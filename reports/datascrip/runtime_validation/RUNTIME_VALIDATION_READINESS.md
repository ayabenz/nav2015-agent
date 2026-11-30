# Datascrip Runtime Validation Readiness Matrix

**Source scan:** GitHub Actions run [46523815035](https://github.com/ayabenz/nav2015-agent/actions/runs/46523815035)  
**Source validation artifact:** 15428742124  
**Artifact SHA-256:** `92b274bbba8235748296b0bb44d7301fa652741e7e61b0e78dd8888fb19ce5d4`  
**Regression tests:** 241 passed, 1 skipped (run 46528341166)  
**Scope:** complete Datascrip TXT export and the matching checked-in dependency graph.

## 1. Full-export static evidence

| Feature | Entire export | CUSTOM objects only | Interpretation |
|---|---:|---:|---|
| Typed object-variable calls | 11,022 | 702 | 9,564 procedure targets resolve; 1,419 built-in platform methods are classified separately; 39 custom procedure names remain unresolved |
| Dynamic RUN expressions | 1,504 | 58 | 1,283 expressions resolve to an object label; 810 targets exist in the graph; 473 resolve to Page 0 and are not concrete indexed targets; 221 expressions remain unresolved |
| EventSubscriber declarations | 0 | 0 | Raw source scan also found zero EventSubscriber attributes and zero publisher attributes; no company-specific event subscription scenario exists in this export |
| Job Queue source evidence | 21 | 1 | Table 472 exists; 20 source objects are potential Job Queue consumers; one candidate is custom Table 50046 |
| Individual Table field triggers | 1,512 | 55 | 1,249 OnValidate and 263 OnLookup triggers; 600 triggers across the export have non-empty branch-specific call mappings; 12 custom triggers have such mappings |

Source/graph integrity: 4,696 unique source objects, 4,696 graph objects, zero source/graph mismatches.

These figures are source-analysis results. They are not counts of runtime executions.

## 2. Representative custom test candidates

The following examples are extracted from the Datascrip source export and are candidates for controlled runtime tests. They are not proof that the associated code has been invoked.

| Test family | Source candidate | Static target / field | Runtime evidence still required |
|---|---|---|---|
| Typed Codeunit variable | Table 50003 — Proforma Inv. Header | Codeunit 5700.GetRespCenter, Codeunit 5700.GetLocation, Codeunit 396 series methods | Run the relevant Proforma Inv. Header operation in a matching test company; capture call outcome, record changes and any number-series side effects |
| Typed object dispatch | Table 50003 — Proforma Inv. Header | Page 344.SetDoc and Page.RUN | Capture the user action, selected record, page filter/current record and resulting state |
| Dynamic RUN | Table 50013 — P2B Header | PAGE.RUN target 50051, Page 50051 — P2B Location & Ownerships | Capture the record/field values selecting the target and verify the actual page opened |
| Dynamic RUN | Table 50014 — P2B Line | PAGE.RUN target 50017, Page 50017 — P2B Item List | Capture the record/field values selecting the target and verify the actual page opened |
| Job Queue | Table 50046 — Purchase Header copy | Job Queue Entry / Codeunit 448 source reference | Inspect actual Table 472 Job Queue Entry configuration, Object Type/ID, status, recurrence, user and Job Queue Log Entry; do not infer that a queue is configured from the source reference |
| Field trigger | Table 50003 — Proforma Inv. Header | Field 2 — Sell-to Customer No. — OnValidate | Validate the field through the matching NAV UI/API path and compare before/after values and side effects |
| Field trigger | Table 50004 — Proforma Inv. Line | Field 4 — Line No. — OnValidate; Field 5 — Type — OnValidate | Validate each field individually; capture nested VALIDATE calls, errors and record changes |
| Field trigger | Table 50013 — P2B Header | Field 1 — No. — OnValidate; Field 2 — Document Type — OnValidate | Validate each field individually and capture number-series/document-type effects |

## 3. Feature-by-feature status

### Typed Codeunit variable

- [x] Scanner and fixture tests pass.
- [x] Full export scanned; 702 calls originate in CUSTOM objects.
- [x] Distinguishes resolved procedure calls, built-in platform methods, object dispatch and unresolved custom procedures.
- [ ] Execute representative custom call paths in a matching NAV 2015 test company.
- [ ] Capture actual invocation, errors, writes and commits.

### Dynamic RUN

- [x] Scanner and fixture tests pass.
- [x] Full export scanned; 58 expressions originate in CUSTOM objects.
- [x] Concrete indexed targets are separated from unresolved expressions and Page 0 placeholders.
- [ ] Verify representative Page 50051 and Page 50017 dispatches in NAV.
- [ ] Resolve the 10 custom expressions that remain unresolved and separately validate the 24 Page 0 placeholders using runtime record/configuration evidence.

### Event Subscriber / Publisher

- [x] Parser and exact publisher/subscriber matching are covered by fixture tests.
- [x] Full source export checked both parsed output and raw attribute markers: zero EventSubscriber and zero publisher declarations.
- [ ] No company-specific NAV runtime scenario is applicable unless a later source export introduces these declarations.
- [ ] Do not mark event dispatch as runtime-tested.

### Job Queue

- [x] Source candidate detection and explicit configuration-snapshot mapper are covered by fixture tests.
- [x] Full export found Table 472 and 20 source consumers, including custom Table 50046.
- [ ] Obtain a read-only snapshot of actual Table 472 Job Queue Entry rows and relevant log rows.
- [ ] Verify configured object type/ID, status, scheduling, company, user and actual execution outcome in NAV.
- [ ] No Job Queue execution is currently verified.

### Individual Table field triggers

- [x] Per-field trigger extraction, source spans, metadata, control-flow and branch-call mapping are covered by fixture tests.
- [x] Full export found 55 triggers on CUSTOM Tables (45 OnValidate, 10 OnLookup).
- [x] Twelve custom field triggers have non-empty branch-specific call mappings.
- [ ] Execute each selected custom trigger through the actual NAV validation/lookup path, one field at a time.
- [ ] Capture source record values, field value before/after, nested validations, errors, writes and commit boundaries.

## 4. Runtime environment gate

**Status: BLOCKED — no NAV 2015 service tier/client session, test-company connection, or runtime snapshot was available to GitHub Actions.**

Required before executing any case:
1. A dedicated non-production NAV 2015 environment with the matching Datascrip objects and compiled build.
2. Exact NAV Server/service tier build and SQL database/company identity.
3. A verified non-production company and safe test user.
4. Required source records and configuration snapshots for each candidate.
5. External integrations, EDI, email and production-facing Job Queues disabled or redirected.
6. Before/after evidence and a restore procedure.

No production posting, live Job Queue execution, or destructive operation is authorized by this source-validation workflow.

## 5. Evidence rules

- A typed method reference is not proof the method ran.
- A resolved dynamic RUN target is not proof the target object was opened or executed.
- An EventSubscriber declaration, if one appears in a later export, is not proof that its publisher event fired.
- A Job Queue source reference is not proof a Table 472 record exists, is scheduled, or ran.
- A field trigger body is not proof that the field was validated or looked up.
- Static INSERT/MODIFY/DELETE or COMMIT statements are not proof of runtime writes or transaction completion.
- Missing runtime evidence remains UNKNOWN, never FALSE or PASS.


## Unresolved static target audits

- [Custom Dynamic RUN unresolved audit](DYNAMIC_RUN_UNRESOLVED_CUSTOM_AUDIT.md): ten unresolved CUSTOM expressions, primarily Report Selection lookups and the Codeunit 50053 GetReportID helper.
- [Typed object-variable unresolved audit](TYPED_OBJECT_CALL_UNRESOLVED_AUDIT.md): 23 Query-member candidates and 16 Codeunit 9180 method references remain to be reconciled against source metadata and the dependency graph.

- [Job Queue static evidence audit](JOB_QUEUE_STATIC_EVIDENCE_AUDIT.md): 21 source evidence records, including Table 472; no configured entry or runtime execution is established.


## Table field trigger extraction correction pending

The previous 1,512-trigger artifact contained 361 bodies that were only `VAR` (26 CUSTOM). The parser has since been corrected to recognize exact NAV section indentation and scan VAR declarations through the executable BEGIN/CASE body. The corrected full-source scan is pending; do not treat the previous 1,512 count or branch-call mapping totals as final.
