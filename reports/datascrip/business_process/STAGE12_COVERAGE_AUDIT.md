# Stage 12.1 — Canonical RBP coverage audit (source-static)

Date: 2026-12-12. Branch: `datascrip`. **Scope: registry/manifest/reports audit, not NAV runtime.**

## Inventory and integrity

- `INDEX.md` points to `PROCESS_REGISTRY.md` and `FINAL_COVERAGE_AND_MCP_HANDOFF.md`.
- The registry contains **8 canonical process families**; the manifest contains the same **8 artifact keys**: `sales_order`, `purchase_order`, `warehouse`, `sales_return`, `p2b`, `purchase_return`, `general_journal`, `cross_cutting`.
- All eight manifest evidence Git blob SHAs matched the actual fetched evidence report blob SHAs on branch `datascrip` during this audit. The Sales Order narrative is additionally registered in the manifest. This is Git artifact identity verification, **not** C/AL source-line revalidation or NAV runtime verification.
- Source ZIP SHA256: `d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86`; candidate fingerprint: `dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f`. These values are reused from the canonical manifest, not recomputed.
- Existing custom-object triage: **527 objects**, P1=20, P2=308, P3=199, as reported by `custom_inventory_stage8_triage.md`. Lexical priorities are **not** evidence of executable business process coverage.

## Coverage matrix (based on exact canonical evidence reports)

| Family | Canonical report | Existing static scope | Highest-value remaining source-static gap |
|---|---|---|---|
| Sales Order | `sales_order_stage1_evidence.md` | Page42, CU50081, CU80, WMS, typed ledger witnesses | Branch reachability, complete approval/release state transitions, bounded graph correlation; Stage 11 audit distinguishes structural gaps from executable source evidence |
| Purchase to Pay | `purchase_order_stage2_evidence.md` | Page50, CU415/90, warehouse receipt, vendor settlement | Conditional posting/reconciliation path and cross-object graph correlation; no runtime financial outcome assertion |
| Warehouse / Inventory | `warehouse_stage3_evidence.md` | Location/bin, pick/shipment, transfer, journals, ownership | Indirect dispatch, reservation/item-tracking branch completeness, custom WMS path evidence |
| Sales Return | `sales_return_stage4_evidence.md` | Return receipt, credit memo, ledger, exceptions | Direct undo-receipt path and conditional custom approval coverage |
| P2B / Ownership | `p2b_stage5_evidence.md` | Schema, permissions, state machine, dispatch, ownership | Dispatch-to-persistent-ledger correlation and remaining branch gates; **do not expand P2B acronym** |
| Purchase Return | `purchase_return_stage6_evidence.md` | Return shipment, credit memo, typed ledger handoff | Static undo/cost-reversal branch completeness; runtime reconciliation deferred |
| General Journal / Settlement / Costing | `finance_costing_stage7_evidence.md` | CU11/12/13, application/unapplication, costing | Conditional tracking and costing path completeness; no numeric runtime balances |
| Cross-cutting | `cross_cutting_stage8_evidence.md` | Approval, pricing, closing, custom triage | U8-01…U8-06 unresolved items; custom Feedback Sales Delivery CU50000/CU50002 and other inventory-only paths |

## Stage 12 prioritization proposal (not yet reconstructed)

1. **Custom Feedback Sales Delivery / Undo**: CU50000/CU50002, Page130/142/50168 references in Stage 8; explicitly listed as unresolved. Build bounded source callsite/receiver/side-effect inventory and determine whether it merits a new canonical process family or a Sales Order extension. **Do not assume the path is complete.**
2. **Warehouse custom handheld/WMS**: CU50051/50052/50053, already triaged and partially reconstructed; focus on unresolved indirect dispatch and ownership branches.
3. **Sales Return undo** and **P2B persistent ledger handoff**: existing report gaps; prefer augmenting canonical reports rather than creating duplicate families.
4. **Cross-cutting U8-01…U8-06**: resolve source-static gaps by existing graph/source citations; leave production configuration and runtime unknown.

Priorities are recommendations based on the inspected reports, not newly verified reachability. Stage 12.2 should formalize acceptance thresholds and choose the next process. Stage 12.3 must follow **catalog → existing report → compatible dependency graph → original C/AL source → bounded recursive tracing only when evidence remains insufficient**.

## Stage 12.1 acceptance

- [x] Read registry, manifest, eight canonical evidence reports, final coverage handoff, and custom triage.
- [x] Match all eight evidence artifact Git blob identities against manifest.
- [x] Distinguish eight reconstructed families from 527 lexical custom-object candidates.
- [x] Record per-family static gaps and proposed next work without claiming runtime validation.
- [ ] Stage 12.2: verify priority candidate's exact source callsites and formalize focused test acceptance.
