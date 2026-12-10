# Sales Order to Cash — Stage 1 evidence and gap matrix

Status: **PARTIAL; Stage 1 not accepted**. This is a cross-artifact static evidence map, not a complete source-verified execution trace.

Primary evidence:
- [Sales Order Posting reconstruction](sales_order_posting_reconstruction.md) — source SHA `2290720a82bf99915239b507d9b221941d4e7673`; analysis fingerprint `f226e2ea6197a2610aa65703d8d7655e305a8be66393b32a19c16bf99a5395ea` **as recorded by the existing report, not freshly verified**.
- [Warehouse/WMS reconstruction](warehouse_wms_process_reconstruction.md) — source-linked pick registration and warehouse shipment dispatcher.
- Candidate source traces for Page 42, Codeunit 82, 80, 5763, 12, 22.

| Stage item | Verified from existing report (static only) | Critical unresolved evidence |
|---|---|---|
| 1.1 Order/validation | Page 42 `ActionPostShipClick` line 2137 and `ActionPostInvoiceClick` line 2034 call specialized posting wrappers; approval/payment/prepayment and `CheckTipeFranco` prechecks documented | Full approval/release state machine, responsibility center/dimension predicates, source export verification |
| 1.2 Direct Sales-Post | Codeunit 82 `Code` line 78 conditional `CODEUNIT.RUN(Sales-Post)`; line 81 `COMMIT`; Codeunit 80 OnRun document-type flags lines 132–149; shipment header insert 656; invoice header insert 832; credit memo header insert 871 | Complete OnRun after line 950, exact ship/invoice combination dispatch, job queue semantics, full posted-line creation |
| 1.3 Warehouse | Codeunit 5763 `PostSourceDocument` lines 345–495 dispatches Sales Order with Ship=TRUE into Codeunit 80; `CreatePostedShptHeader` lines 593–595/655; `PostUpdateWhseDocuments` lines 533–562; Codeunit 7307 registration distinct from posting | Exact warehouse pick source-to-shipment linking, all location configuration branches, no-WMS equivalence |
| 1.4 Ledger | Codeunit 80 `PostCustomerEntry` → Codeunit 12 `RunWithCheck`; `PostItemJnlLine` → Codeunit 22 `RunWithCheck`; downstream table candidates 17, 21, 32, 83, 254, 337, 5802, 7312 | Record-level document/entry correlation, actual quantities, posting numbers, reservation consumption and value-entry reconciliation |
| 1.5 Errors/transactions | Codeunit 80 OnRun `COMMIT` lines 440/459; Codeunit 82 `COMMIT` line 81; Codeunit 5763 `COMMIT` lines 104–114 and 129; warehouse department check `CheckDeptMAS` lines 1204–1227 | Full rollback boundaries and partial failure paths, source-level verification of every custom predicate |
| 1.6 Tests | Existing reports provide static source citations and identified gaps | No focused regression/evidence consistency test executed in this checkpoint |

## Distinct paths

```text
Page 42 Sales Order
  ├─ Post Ship / Post Invoice actions → posting wrapper(s) → [conditional] Codeunit 80
  │    ├─ Ship → Sales Shipment Header/Lines → inventory/warehouse effects
  │    └─ Invoice → Sales Invoice Header/Lines → Codeunit 12/22 ledger effects
  └─ Warehouse-required Location → Pick registration (Codeunit 7307)
       → Warehouse Shipment posting (Codeunit 5763)
       → Sales-Post (Codeunit 80) with Ship flag
       → Posted Whse. Shipment and source document updates
```

These paths are alternatives/conditional orchestration, **not a single guaranteed sequence**. The Codeunit 80 credit-memo branch is a shared posting engine branch, not evidence that Sales Order posting itself creates a credit memo.

## Acceptance blocker

The original C/AL export is archived rather than present as independently tracked `Codeunit80.txt` etc. in repository tree. Existing static reports document line citations, but full line-by-line source verification and focused tests remain pending. Do not mark Stage 1 complete until those are resolved.
