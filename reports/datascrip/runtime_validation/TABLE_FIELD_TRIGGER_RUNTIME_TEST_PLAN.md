# Table Field Trigger — Runtime Test Plan

**Static source baseline:** [validation run 46528341108](https://github.com/ayabenz/nav2015-agent/actions/runs/46528341108)  
**Artifact:** `15430049064`  
**Source/graph coverage:** 4,696 / 4,696 objects

## Extracted trigger inventory

| Trigger type | Count |
|---|---:|
| OnValidate | 3,609 |
| OnLookup | 548 |
| **Total individual field triggers** | **4,157** |
| CUSTOM Table subset | 280 across 24 Tables |
| CUSTOM triggers with branch-call mappings | 157 |

The scanner extracted each trigger separately with its Table ID, field ID/name, source line span, body, control-flow tree, condition references and available branch-call mappings. The full machine-readable records are in `extended-entrypoint-validation.zip`.

## Runtime boundary

The GitHub validation above is static source validation. It does **not** prove that a field trigger fired, a branch executed, a page opened, or a database change committed. No NAV 2015 runtime trigger has yet been executed by CI. Use a disposable, matching NAV 2015 test company; never run this plan against production.

## Execution order

1. Confirm the NAV 2015 build matches the exported C/AL objects. Confirm the test company and exact SQL physical table names from the database catalog; do not infer company prefixes.
2. Start with the 280 CUSTOM field triggers across 24 CUSTOM Tables. Then cover modified-standard Table triggers. Do not spend runtime effort on untouched standard triggers unless a process path requires them.
3. For each OnValidate trigger, seed a controlled record in the disposable company, capture the initial row, and invoke the field through C/AL `Record.VALIDATE(Field, Value)` or the corresponding page control. Use one test case per relevant IF/ELSE/CASE branch.
4. For each OnLookup trigger, open the relevant page/control and exercise the lookup UI. Record the selected value, filter, cancel path, permissions and any resulting field changes. A direct assignment is not equivalent to firing OnLookup.
5. Capture downstream Codeunit/Page/Report calls, errors/messages, changed fields and transaction outcome. Distinguish source-level MODIFY/INSERT/DELETE from an actually committed database change.
6. Repeat with boundary, invalid and missing-reference values only where the source conditions indicate those cases. Keep external EDI, email, posting, Job Queue and other integrations disabled unless the individual test explicitly requires a safe mock.
7. Re-run the read-only SQL snapshot after each test to verify persisted state. Keep pre-test and post-test snapshots and redact credentials or personal data.

## Per-trigger evidence record

Record these fields for every executed case:

- NAV build, server, database and test company
- Table ID/name, field ID/name, trigger type, source file and line span
- Initial record key and relevant initial field values
- Input value and setup records
- Expected condition/branch and the actual observed branch evidence
- Trigger completion, message/error, and downstream object invocation evidence
- Before/after field values and whether a database commit was observed
- External side effects, cleanup result, test timestamp and CI/run reference

## Branch coverage and uncertainty

- Use the extracted control-flow tree to enumerate possible branches. A static branch is only a candidate until a runtime observation confirms it.
- Use Table field metadata and condition references to prepare values. Missing SQL snapshot fields are UNKNOWN, not FALSE.
- Where a trigger calls another object, confirm the call from runtime telemetry/logging; the static dependency edge alone does not prove invocation or order.
- Where a test cannot safely execute, record BLOCKED with the missing prerequisite rather than marking it passed.

## Current blocker

A matching, accessible NAV 2015 non-production runtime and credentials are still required (tracked in GitHub issue #4). The source archive and dependency graph are ready; real trigger execution is not yet evidenced.
