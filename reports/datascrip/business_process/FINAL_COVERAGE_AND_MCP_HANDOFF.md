# Final static coverage, gaps and MCP handoff

## Provenance
Final focused and incremental integration workflow 48606100047, test commit a597e6040496094d7b78d0ed19b8e38d05983b6e: 87/87 tests in 17.935s; no changes to publish. Original archive Git blob 7264aa4b9c93a48d8a076349be4081e6f3ba4a60; SHA256 d448bdcbd167f8fbd906f1e4823d2ed7cf6ee42757f75b18be7f186f82005e86. Manifest source commit 5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d; global fingerprint 9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607; candidate fingerprint dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f. All 785 report hashes and identity fields verified. Batch state complete=false remains a separate unresolved lifecycle issue; no batch completion claim.

## Coverage matrix
| Family | Source-static evidence | Remaining gaps |
|---|---|---|
| Sales order | [Stage1](sales_order_stage1_evidence.md) | Runtime transaction outcomes, branch reachability and permissions |
| Purchase to pay | [Stage2](purchase_order_stage2_evidence.md) | Runtime posting and settlement reconciliation |
| Warehouse/inventory | [Stage3](warehouse_stage3_evidence.md) | Actual WMS setup, indirect dispatch and concurrency |
| Sales return | [Stage4](sales_return_stage4_evidence.md) | Direct undo receipt path, custom approval coverage |
| P2B | [Stage5](p2b_stage5_evidence.md) | Acronym expansion, dispatch versus actual ledger posting |
| Purchase return | [Stage6](purchase_return_stage6_evidence.md) | Runtime undo and cost reconciliation |
| Finance/costing | [Stage7](finance_costing_stage7_evidence.md) | Runtime balances and tracking path coverage |
| Cross-cutting | [Stage8](cross_cutting_stage8_evidence.md) | U8-01 through U8-06; production setup and usage |
| Custom inventory | [527 objects](custom_inventory_stage8_triage.md) | Lexical triage only; full business paths not established |

## MCP handoff
Start at INDEX.md and PROCESS_REGISTRY.md. Resolve business question to one or more canonical evidence reports; use candidate reports and original C/AL for additional source verification. Do not substitute generated partial drafts for stage narratives. Sales Post maps to Sales-Post (CU80), General Journal to Gen. Journal Line (Table81) plus posting codeunits; posting order is ambiguous and should distinguish sales/purchase/transfer from context. P2B remains unexpanded. For each answer cite object type/id, procedure and source line, preserve conditional branches, COMMIT boundaries and unknowns. Never assert runtime success. Registry alias checks are static evidence tests, not end-to-end MCP retrieval tests. MCP routing and deployment changes belong to a separate workstream.

## Final scope
No full pipeline, fingerprint change, candidate retracing, or NAV runtime execution. Static reconstruction scope is distinct from exhaustive runtime coverage. Review priorities are proposed heuristics. Remaining gaps must remain visible to downstream agents.
