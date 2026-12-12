# Stage13 ordered audit remediation

Scope: the five ordered audit follow-ups, not exhaustive Nav2015 project completion. All evidence is source-static or test/transport evidence; NAV runtime remains unverified.

| Step | Result | Verification |
|---|---|---|
| 13.1 Canonical consolidation | Superseded Sales, Warehouse, Cross-cutting and Purchase assertions replaced with accepted scoped evidence; true limits retained | Canonical digest and reader regressions |
| 13.2 Manifest/MCP | Report/narrative hashes synchronized, then focused and real stdio/authenticated HTTP MCP tested | dba21c4, CI 49001189816 success |
| 13.3 Section classification | Structural/history/disclaimer sections retain citations but do not inflate phase gaps/claims; unknown prose remains visible | 279b83e, CI 49001723579 success |
| 13.4 Four bounded paths | Undo receipt, WITH-scoped purchase receipt INSERT, manual P2B ledger handoff and custom WMS ownership writer | 09ce066, CI 49002148482 success; five original-ZIP/graph contracts |
| 13.5 Differential equivalence | Five controlled source mutations exercise real parser, generated graph, impact planner and selective tracing against fresh full results; sixth case uses original Datascrip export copies | 58 incremental regressions passed in final CI 49002532263 |

## Differential comparison boundaries

The five mutations are leaf body edit, unrelated object edit, retargeted CALL, added object/call and removed object/call. Every case requires actual unaffected reuse, observable changed output, correct affected roots, and equality of procedures, CALL edges, business flow, process summary, table dependencies and unresolved/truncation diagnostics. Scheduling/cache counters are outside comparison. Parsing outputs compare full object payloads.

The original-source case copies Codeunit50000, Codeunit50002 and Page130 to a disposable directory, changes a Feedback assignment only in the copy, and proves exactly one file reparses while two reuse. The original source ZIP and promoted graph are unchanged.

These tests do not establish equivalence for all 785 candidates, graph/compiler versions, dynamic dispatch, triggers, data-dependent SQL/NAV execution, or arbitrary budgets. Existing incomplete-coverage and cross-revision validation gates remain unchanged. No broader reuse has been enabled.

## Source findings and remaining limits

- Sales Return undo is guarded against invoiced/non-Item receipts; correction record insertion and typed Codeunit22 posting are source-backed. Exact Page6661.UndoReturnReceipt CALL is absent from the pinned graph; downstream correction/account completeness remains bounded.
- Purchase warehouse receipt INSERT was already accepted. Revalidation confirms non-temporary Record7319 and WITH receiver; Codeunit90 callsite anchors corrected from continuation lines 1210/1285 to invocation lines 1209/1284.
- P2B document generation does not automatically post ledgers. Commented automatic journal/ownership calls remain distinct from Page40 and Page50152 manual posting.
- Custom WMS writes signed ownership quantities to persistent Table50035 with validation/confirmation gates. Runtime concurrency and transaction outcomes remain unverified.
- Zero fusion conflicts do not prove semantic consistency. Persisted inventory completeness is not full process coverage. NAV runtime requires a matching authorized nonproduction environment.

## Final acceptance

Implementation `8549cc99645fd3463d910873621e685deec6063f` verified in CI [49002532263](https://github.com/ayabenz/nav2015-agent/actions/runs/49002532263): 249 tests passed (73 orchestrator, 98 reader, 5 source/graph, 58 incremental, 15 MCP). All benchmark, fingerprint, inventory and registration steps passed. Ordered acceptance is 5/5; broader project completeness is not asserted. Final checkpoint commit changes documentation/state only and does not require rerunning the verified suite.
