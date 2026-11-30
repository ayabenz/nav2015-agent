# Extended Entry-point Static Validation — Datascrip

**Validation run:** [46528341108](https://github.com/ayabenz/nav2015-agent/actions/runs/46528341108)  
**Validated commit:** `d7bb2168411ab2e8f91d4c0b107206c329db722f`  
**Artifact ID:** `15430049064`  
**GitHub artifact SHA-256:** `5bccdb79f6677307b939f6459f6de875388a1b9fbbfe7586bd153b6d795ff44b`  
**Inner validation ZIP SHA-256:** `7d49b5ff24829bb5b061a547f9259de16f23b685d8b0b8b17e36b03a8d2a937d`

**Repository artifact:** `reports/datascrip/runtime_validation/extended-entrypoint-validation.zip` (persisted automatically from the successful Actions artifact).

## Source and graph integrity

- Source objects: **4,696**, all unique.
- Dependency graph objects: **4,696**.
- Source objects missing from graph: **0**.
- Graph objects missing from source: **0**.

## Extracted evidence

| Feature | Count | Interpretation |
|---|---:|---|
| Typed object-variable calls | 11,022 | 9,564 procedure resolutions; 1,419 built-in methods; 39 custom procedure resolutions remain unresolved |
| Dynamic RUN expressions | 1,504 | 810 non-zero indexed targets; 221 unresolved expressions; 473 resolve to object ID 0 and are not indexed |
| Event Subscriber attributes | 0 | Raw source scan also found 0 EventSubscriber attributes and 0 publisher attributes |
| Job Queue source evidence | 21 | 20 source-consumer candidates; standard Table 472 is present |
| Individual Table field triggers | **4,157** | **3,609 OnValidate and 548 OnLookup**; 2,353 have branch/control-flow call mappings |

## Corrected Table field trigger extraction

The previous scan reported only 1,512 triggers and was incomplete. Its parser treated indented `BEGIN` statements as section headers and truncated VAR-prefixed bodies. A full artifact audit found 361 old trigger bodies containing only `VAR`.

The parser was corrected to:
- Recognize NAV object section headers at the exact two-space export indentation.
- Continue through trigger-local `VAR` declarations until the executable `BEGIN/CASE` body and matching `END`.
- Keep individual field trigger boundaries separate.

The corrected full-source scan now extracts **4,157** individual field triggers. No extracted trigger body is only `VAR`.

### CUSTOM Table trigger coverage

Origin mapping identifies **280 triggers across 24 CUSTOM Tables**: 238 OnValidate and 42 OnLookup. **157/280** custom triggers have branch-call mappings.

| Table | OnValidate | OnLookup | Branch mappings |
|---|---:|---:|---:|
| 50001 | 2 | 0 | 2 |
| 50003 | 28 | 4 | 12 |
| 50004 | 14 | 2 | 10 |
| 50005 | 1 | 0 | 1 |
| 50008 | 10 | 3 | 11 |
| 50009 | 0 | 1 | 0 |
| 50010 | 2 | 0 | 2 |
| 50013 | 16 | 2 | 15 |
| 50014 | 6 | 3 | 9 |
| 50022 | 2 | 0 | 0 |
| 50025 | 7 | 2 | 9 |
| 50026 | 16 | 2 | 10 |
| 50031 | 11 | 2 | 11 |
| 50032 | 20 | 0 | 11 |
| 50037 | 10 | 4 | 10 |
| 50043 | 20 | 4 | 5 |
| 50044 | 6 | 2 | 3 |
| 50045 | 7 | 0 | 5 |
| 50046 | 8 | 3 | 0 |
| 50050 | 7 | 2 | 9 |
| 50059 | 1 | 0 | 0 |
| 50060 | 28 | 4 | 12 |
| 50061 | 14 | 2 | 10 |
| 50064 | 2 | 0 | 0 |
| **Total** | **238** | **42** | **157** |

The full field-level records, bodies, line spans, metadata, and branch mappings are in `extended_entrypoints.json` inside the Actions artifact.

## Important interpretation

- The 473 dynamic RUN expressions resolving to ID 0 are not indexed object targets. They must not be treated as confirmed executable object destinations.
- The 221 unresolved dynamic RUN expressions include variable/expression targets that cannot be uniquely resolved statically.
- The zero Event Subscriber count is corroborated by a raw scan of the complete source archive: zero subscriber and zero publisher attributes were found. This is a source-export finding, not proof about runtime registrations outside the export.
- Job Queue source references do not establish configured Job Queue Entry records, schedules, or successful execution.
- Table field trigger extraction proves source declarations and static branch structure only. It does not prove that NAV fired a trigger.
- This workflow does not execute NAV 2015 or prove runtime invocation, event dispatch, Job Queue execution, transaction commit, or execution order.

## Required external runtime evidence

A matching non-production NAV 2015 server/company is still required to verify:
1. Actual configured Job Queue Entry records and their execution logs.
2. Whether the identified dynamic RUN expressions select the expected object at runtime.
3. Actual field OnValidate/OnLookup firing through the relevant UI, API, import, and posting routes.
4. Any runtime event behavior, if event-enabled extensions or platform components exist outside the exported source.

The ZIP artifact is retained in GitHub Actions for 30 days. This report preserves the verified counts and evidence boundaries in the repository.
