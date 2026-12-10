# NAV Source Entry-point Evidence: Codeunit 50002

> Static source evidence only. This report does not prove runtime invocation or execution.

## Candidate

- Object: `Codeunit 50002`
- Name: Undo Feedback Sales Delivery
- Origin: CUSTOM
- Indexed procedures: 0

## Evidence summary

| Evidence type | Count |
|---|---:|
| Individual action/trigger bodies | 1 |
| Body-to-CALL mappings | 1 |
| Table field triggers | 0 |
| Typed object-variable calls | 0 |
| Dynamic RUN targets | 0 |
| Event subscribers / publishers | 0 / 0 |
| Job Queue source evidence | 0 |

## Individual entry-point bodies

### Codeunit 50002.OnRun

- Kind: object_trigger_body
- Source: `Codeunit50002.txt::Codeunit 50002:15-49`
- Direct static targets: 0

## Interpretation

- This report fills a source-entry-point evidence gap; it is not a validated end-to-end business process.
- Conditions remain symbolic unless explicit supported values or a runtime snapshot are supplied.
- Static CALL edges do not establish invocation order, UI visibility, permission, or transaction commit.

