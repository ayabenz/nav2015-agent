# EXECUTION_PLAN — Complete Datascrip Business Process Reconstruction

**Active workstream:** Business Process Reconstruction (BPR)
**Branch:** `datascrip`
**Canonical deliverables:** `reports/datascrip/business_process/`
**MCP workstream tracking (separate):** `docs/workstreams/unified-knowledge-retrieval/EXECUTION_{PLAN.md,STATE.json,LOG.md}`
**Status:** IN PROGRESS. Source-only reconstruction is not NAV runtime proof.

## Objective
Reconstruct business processes in NAV 2015 Datascrip from actual C/AL object exports, dependency graph, existing candidate traces, business process reports, and validated artifacts. Produce source-cited, branch-aware, end-to-end explanations of how documents move, are approved, posted, reversed and reflected in journals/ledgers. Cover custom workflows (including P2B), not merely standard NAV names. Existing MCP implementation is **out of scope**; report integration gaps to its separate workstream without editing its execution tracking.

## Non-negotiable constraints
- Preserve existing source/analysis/candidate fingerprints. Change a fingerprint only if its own result-affecting input changes; never retrace 785 candidates merely to improve documentation.
- Reuse existing candidate reports, source indexes, caches and artifacts; targeted incremental tracing only for demonstrable coverage gaps.
- Every assertion must cite exact object type/ID, procedure and source line or immutable artifact provenance. Label source/graph/branch inference versus runtime proof. Never infer a successful posting from static CALL edges.
- For `P2B`, derive meaning from source; do not assume abbreviation expansion. Include ownership, loan, WMS, approval and cancellation variants.
- Record partial coverage and unknown dispatch paths. Fail closed on missing source or stale artifacts.
- Root PLAN/STATE/LOG track **only this workstream**. Do not overwrite MCP workstream records.
- Test narrowly first, then integration; verify actual results. Maintain reproducible checkpoints, commits and run IDs.

## Acceptance contract per process
- [ ] Object entrypoints (Page/Codeunit/Report/Table triggers), actions and business terminology aliases documented.
- [ ] Document types, state transitions, approval/release/cancel/reopen conditions mapped.
- [ ] Direct and alternative CALL chains, branch predicates and cross-object dispatch verified from C/AL.
- [ ] Read/write table usage, journal creation, posting ledger effects, numbering and dimension validation documented.
- [ ] Error paths, authorization, transaction/COMMIT boundaries, rollback uncertainty and idempotency risks mapped.
- [ ] Custom Datascrip behavior distinguished from standard NAV behavior.
- [ ] Every meaningful claim has source/procedure/line evidence and provenance; coverage and unknowns declared.
- [ ] Focused tests or evidence-consistency checks pass, with results and workflow IDs recorded.
A process is **verified static reconstruction** only when all applicable criteria are met; runtime validation is a separate optional evidence tier.

## Stage 0 — Inventory and provenance baseline (P0)
- [x] ~~0.1 Confirm branch HEAD, artifact registry, source archive/cache, report and candidate paths, source/analysis fingerprints and coverage metrics.~~
- [x] ~~0.2 Inventory existing Sales Order, Warehouse, process-family and P2B reports; classify complete/partial/heuristic/stale.~~
- [x] ~~0.3 Identify original C/AL source access for each object and evidence line; verify candidate artifact provenance.~~
- [x] ~~0.4 Establish process registry with priorities, source anchors, dependencies, aliases, artifact links and gap statuses.~~
- [x] ~~0.5 Validate baseline with focused tests/checks without launching full candidate retrace.~~

## Stage 1 — P0 Sales Order to Cash
- [x] ~~1.1 Sales Order creation/validation, dimensions, responsibility center, approval/release.~~ Verified source-static Page42 → Codeunit 414 release/reopen callsites, approval gates and persisted statuses; CI #48549971253 (32/32). Approval-management internals remain Stage 8.1 follow-up.
- [x] ~~1.2 Direct Sales-Post Codeunit 80 branches: ship, invoice, ship-and-invoice, credit-related paths where applicable.~~ Source-static Page42 → Codeunit50081/50082/50084 → SalesPost.RUN, Codeunit80 posted-document INSERT and transaction guards; CI #48551144296 (35/35).
- [x] ~~1.3 Warehouse Shipment/Pick/WMS path, shipment posting and handoff to Sales-Post.~~ Registered Pick 7307:377-383,549-568 → shipment 5763:74-79,537-543,677-685 → SalesPost.RUN at 5763:385; CI #48552036476 (37/37).
- [x] ~~1.4 Item tracking, reservations, availability, item/warehouse/financial ledger and document-number effects.~~ Source-static CU80→CU22/12 ledger writes, serial/lot→TrackingSpecification, warehouse tracking/quantity gates, Table337 reservation writers (conditional, not universal), numbering; CI #48553930433 (41/41).
- [x] ~~1.5 Failure/rollback, partial posting, custom Datascrip checks and complete source-cited reconstruction.~~ Integrated [Sales Order narrative](reports/datascrip/business_process/reconstructed/sales_order_process_narrative.md) linked from canonical report; commit/error matrix and original ZIP source citations, CI #48556139516 (43/43).
- [x] ~~1.6 Focused regression and consistency validation.~~ Original ZIP source anchor assertions, integrated narrative and canonical link, 43/43 tests CI #48556139516. NAV runtime verification remains outside source-static acceptance.

## Stage 2 — P0 Purchase to Pay
- [x] ~~2.1 Purchase Order entry, release, approval, vendor/dimension validations.~~ Page50→CU50104 persisted Approval Now and CU415 release/reopen, Table38/39 vendor/owner/dimension guards; CI #48557492177 (47/47).
- [x] ~~2.2 Direct and warehouse receipt, put-away and inbound WMS variants.~~ CU5760 WITH-scoped Table7319 INSERT :547, CU90 receipt+invoice flags, CU7313/CU7307 put-away registration, WMS error policies; CI #48558463713 (51/51).
- [x] ~~2.3 Purchase invoice posting, receipt/invoice separation, item/value/vendor/G/L ledger effects.~~ CU91/92→CU90 direct branches, CU5760 WMS Receive+Invoice, CU12/22 ledgers and COMMIT/error boundaries; CI #48559410669 (54/54).
- [x] ~~2.4 Vendor payment and application/settlement, exceptions, reversals and source citations.~~ Page256→CU225/13/12, persistent Table25/271/380, conditional application, CU227 unapply and CU17 reversal; CI #48560224242 (58/58).
- [x] ~~2.5 Focused regression and evidence validation.~~ Original ZIP regression, plan/evidence consistency and source anchor assertions; CI #48560571392 (59/59), after correcting test-only regex.

## Stage 3 — P0 Inventory and Warehouse
- [x] ~~3.1 Warehouse setup/location/bins, pick, shipment, receipt and put-away.~~ Table14/7354/5766 setup and access, CU7307 pick/put-away registration, CU5760/5763→CU90/80 source posting and CU7313 put-away; CI #48561408094 (62/62), source-static.
- [x] ~~3.2 Transfer Orders: create, ship, in-transit, receive, direct vs WMS.~~ Page5740/Table5740, CU5704/5705 posted 5744–5747 and CU22 journal transfer From→In-Transit→To, WMS CU5763/5760; CI #48562257378 (65/65), source-static.
- [x] ~~3.3 Item Journals: positive/negative adjustment, reclassification, counting and posting.~~ Page40/Table83, CU21/23→CU22 Item Ledger Table32/Value Entry Table5802, Report790 physical count, CU22 custom Ownership Table50035; CI #48563218453 (69/69), source-static; reclassification/transfer entry types via Table83 and Stage3.2 transfer.
- [x] ~~3.4 Reservations, item tracking, ownership and ledger consistency.~~
- [x] ~~3.5 Custom WMS Codeunit 50051 and related object branches, errors, commits and tests.~~

## Stage 4 — P0 Sales Return / Credit Memo
- [x] ~~4.1 Return Order entry, validation and authorization.~~
- [x] ~~4.2 Warehouse return receipt and direct return path.~~
- [x] ~~4.3 Credit Memo posting, item/value/customer/G/L effects.~~
- [x] ~~4.4 Item tracking, reversal, correction, edge cases and focused tests.~~

## Stage 5 — P0 P2B and Ownership custom workflow
- [x] ~~5.1 Resolve actual P2B meaning, header/line schemas and document types from source.~~
- [x] ~~5.2 Page 50062 UI actions, permissions, requester/owner/warehouse workflow (Codeunit 50100, Tables 50055/50056).~~
- [x] ~~5.3 Approval, skip, rejection, release, cancellation, comment requirements and complete status state machine.~~
- [x] ~~5.4 Posting dispatch for Item Journal, Ownership Transfer, Transfer Order, WMS Transfer and Loan.~~
- [x] ~~5.5 Ledger/journal effects, duplicate-posting prevention, COMMIT/rollback and posted-document provenance.~~
- [x] ~~5.6 Cross-check Codeunit 50051 and downstream posting codeunits; validate all source line references.~~
- [x] ~~5.7 Replace partial P2B report with verified branch-aware reconstruction and focused tests.~~

## Stage 6 — P1 Purchase Return
- [x] ~~6.1 Purchase Return Order, approval, receipt/shipment variants.~~
- [x] ~~6.2 Purchase Credit Memo, vendor/item/value/G/L entries.~~
- [x] ~~6.3 Corrections, exceptions, provenance and tests.~~

## Stage 7 — P1 General Journal, Settlement and Costing
- [x] ~~7.1 General Journal posting, Gen. Journal Line terminology, balancing and dimensions.~~
- [x] ~~7.2 Customer/Vendor payment, application, unapplication and ledger settlement.~~
- [x] ~~7.3 Item Tracking and Reservation across sales/purchase/warehouse.~~
- [x] ~~7.4 Inventory Costing, Adjust Cost, Value Entry and G/L reconciliation.~~
- [x] ~~7.5 Exception paths, customizations and focused tests.~~

## Stage 8 — P2 Cross-cutting processes
- [x] ~~8.1 Approval/Release and authorization across process families.~~
- [x] ~~8.2 Pricing, discounts, taxes and posting validations.~~
- [x] ~~8.3 Period Closing, inventory/financial close, reversal/correction.~~
- [x] ~~8.4 Custom business processes discovered from source inventory; classify priority by evidence and usage signals, not guesses.~~
- [x] ~~8.5 Focused tests and unresolved-case register.~~

## Stage 9 — Cross-process verification and publication
- [x] ~~9.1 Cross-link process registry, source objects, procedure paths and ledger side effects; remove duplicate or contradictory explanations.~~
- [x] ~~9.2 Verify artifact/source fingerprint, commit SHA, freshness and completeness; reject stale/missing evidence.~~
- [x] ~~9.3 Test business-question-to-artifact mapping and terminology aliases as evidence checks; MCP code changes belong to separate workstream.~~
- [x] ~~9.4 Run focused tests first and relevant integration checks; no full pipeline unless changes warrant it.~~
- [x] ~~9.5 Publish canonical process catalog, source-backed gap report, coverage matrix and handoff to MCP workstream.~~
- [x] ~~9.6 Confirm all applicable acceptance criteria, record final commit and workflow IDs.~~

## Priority and dependency rules
- Execute Stage 0 first, then P0 stages 1–5, P1 stages 6–7, P2 stage 8, final validation Stage 9.
- Independent process families may be analyzed in parallel, but publication requires provenance verification.
- Current `sales_order_posting_reconstruction.md`, `warehouse_wms_process_reconstruction.md`, `process_family_reconstruction.md`, `p2b_reconstruction.md`, and `INDEX.md` are **inputs**, not automatically completed stages.
- If source cannot be accessed, log exact blocker and continue with other independently verifiable subtasks; never mark a blocked acceptance item complete.

## Completion definition
All stage checklists completed or explicitly dispositioned with evidence-backed non-applicability, canonical process artifacts reviewed, focused/integration validation passed, coverage gaps recorded, and root STATE/LOG synchronized. No runtime-success claims without actual NAV execution.
