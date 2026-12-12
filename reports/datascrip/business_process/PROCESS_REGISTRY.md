# Canonical Datascrip process registry

Source-static reconstructed scope, not NAV runtime verification. Use linked stage evidence as authoritative narrative; generated reconstructed/ drafts and candidate reports are supporting evidence, not replacements. Ledger effects are conditional, not guaranteed for every branch.

| Key | Process | Canonical evidence | Entry objects | Conditional ledger/table effects | Aliases |
|---|---|---|---|---|---|
| sales_order | Sales Order to Cash | [Stage evidence](sales_order_stage1_evidence.md) | Page42; CU80/5763 | 17,21,32,5802 | posting order; Sales Post; Sales-Post |
| purchase_order | Purchase to Pay | [Stage evidence](purchase_order_stage2_evidence.md) | Page50; CU90/5760 | 17,25,32,5802,380,271 | purchase posting; Purch.-Post |
| warehouse | Inventory and Warehouse | [Stage evidence](warehouse_stage3_evidence.md) | CU7307/5704/5705/22 | 32,5802,337,50035 | WMS; transfer; stock adjustment |
| sales_return | Sales Return | [Stage evidence](sales_return_stage4_evidence.md) | Page6630; CU50081/50082/80 | 17,21,32,5802 | sales return; credit memo |
| p2b | P2B / Ownership | [Stage evidence](p2b_stage5_evidence.md) | CU50100/50051 | conditional ownership | P2B; owner transfer; loan |
| purchase_return | Purchase Return | [Stage evidence](purchase_return_stage6_evidence.md) | Page6640; CU90/5814 | 17,25,32,5802 | purchase return; return shipment |
| general_journal | General Journal / Settlement / Costing | [Stage evidence](finance_costing_stage7_evidence.md) | Table81; CU11/12/13/226/227/5895/5802 | 17,21,25,32,379,380,5802 | General Journal; Gen. Journal Line; Adjust Cost; payment application |
| cross_cutting | Approval / Pricing / Closing | [Stage evidence](cross_cutting_stage8_evidence.md) | CU439/414/415/7000/7010/5820/17; CU50000/50002; Page130/142/50168 | 454,5814,5815; conditional Tables37/110/111 | approval; release; inventory period closing; reversal; feedback sales delivery; feedback batch; undo feedback; cancel feedback |

All eight families have completed static stage reconstruction; gaps remain in linked reports. P2B acronym expansion unknown. Custom inventory triage is not full reconstruction. See [baseline](stage0_candidate_baseline.md) and [custom triage](custom_inventory_stage8_triage.md).
