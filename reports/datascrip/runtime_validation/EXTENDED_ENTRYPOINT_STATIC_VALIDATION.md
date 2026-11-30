# Extended Entry-point Static Validation — Datascrip

**Validation run:** [46523815035](https://github.com/ayabenz/nav2015-agent/actions/runs/46461012841)  
**Validated commit:** `b40215fdb9d67a419b44001bbaabe9cd361472d9`  
**Artifact ID:** `15428742124`  
**Artifact SHA-256:** `92b274bbba8235748296b0bb44d7301fa652741e7e61b0e78dd8888fb19ce5d4`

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
| Individual Table field triggers | 1,512 | 1,249 OnValidate and 263 OnLookup bodies |

All 1,512 field triggers have extracted control-flow structures, field identity, and source spans. Branch-call mapping is available for 600 triggers.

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

The ZIP artifact is retained in GitHub Actions for 30 days. The artifact contains the machine-readable extraction and summary; this Markdown file preserves the verified counts and evidence boundaries in the repository.
