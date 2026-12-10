# Datascrip business-process reconstruction index

Canonical directory: `reports/datascrip/business_process/`. Entries below are static analysis artifacts, **not** NAV runtime confirmation. Use this index for discovery, then verify the artifact's source identity and evidence before answering. Never silently claim completeness.

| Query / aliases | Artifact | Status | Evidence scope |
|---|---|---|---|
| sales order posting; posting order; sales shipment; sales invoice | [sales_order_posting_reconstruction.md](sales_order_posting_reconstruction.md) | partial — revalidation pending | Direct and warehouse posting reconstruction |
| warehouse; WMS; pick; shipment | [warehouse_wms_process_reconstruction.md](warehouse_wms_process_reconstruction.md) | partial — revalidation pending | Warehouse process source analysis |
| P2B; P2B approval; posting P2B; ownership transfer; loan | [p2b_reconstruction.md](p2b_reconstruction.md) | partial — source-backed candidate evidence | Page 50062; Codeunit 50100 and 50051 |
| process families; candidate discovery | [process_family_reconstruction.md](process_family_reconstruction.md) | heuristic | Source candidate-family anchors |

Planned but not reconstructed: Purchase to Pay, Inventory/Transfer end-to-end, Sales Return, Purchase Return, General Journal, Settlement, Item Tracking, Costing, Approval/Release cross-process, Pricing, Period Closing.

Artifact retrieval policy: exact matching report first; show source evidence, unresolved branches and freshness; if absent/stale use existing resolver and bounded targeted source tracing, never silently generate a confident answer.
