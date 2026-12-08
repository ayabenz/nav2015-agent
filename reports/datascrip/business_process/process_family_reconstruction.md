# Datascrip — Static Process-Family Reconstruction

> Evidence-led investigation map. Domain families and candidate anchors are heuristic; this report does not confirm runtime execution or end-to-end business processes.

## Provenance

- Source commit: `2290720a82bf99915239b507d9b221941d4e7673`
- Global Analysis fingerprint: `3d940f0853d402390dba00080f81239f5c859c1503a61e92a98fcbdc81159019`
- Analysis fingerprint: `f226e2ea6197a2610aa65703d8d7655e305a8be66393b32a19c16bf99a5395ea`
- Candidate traces completed: 785/785
- Candidate traces remaining: 0

## Coverage boundaries

- Indexed objects with static entry-point evidence: 4,073/4,696 (86.7%)
- Invocation roots: 29,271; traversed: 2,000; not traversed: 27,271
- Static invocation edges: 52,123
- Unresolved references: 689
- Non-invocation references excluded: 674
- Traversal truncations: 0

The invocation graph has 52,123 static edges, but only 2,000 of 29,271 roots were traversed. The remaining roots are unknown, not proven irrelevant.

## Candidate evidence profile

| Analysis kind | Candidates |
|---|---:|
| CALL graph | 579 |
| Object structure | 174 |
| Source entry-point evidence | 7 |
| UI navigation | 25 |

| Evidence class | Candidates |
|---|---:|
| Source dependency evidence | 579 |
| Structural source evidence | 131 |
| UI navigation source evidence | 25 |
| Source entry-point evidence | 7 |
| Metadata only | 43 |

## Domain families

| Domain | Candidates | Posting/transaction | Data exchange | Read/inquiry | Moderate confidence |
|---|---:|---:|---:|---:|---:|
| Sales | 205 | 30 | 1 | 117 | 141 |
| Item master | 98 | 15 | 0 | 63 | 62 |
| Unclassified | 96 | 0 | 0 | 26 | 0 |
| Warehouse | 96 | 25 | 0 | 45 | 64 |
| Finance | 74 | 12 | 5 | 34 | 35 |
| Ambiguous | 64 | 2 | 0 | 44 | 0 |
| Purchase | 64 | 17 | 3 | 35 | 39 |
| Integration | 26 | 0 | 24 | 0 | 25 |
| Transfer | 23 | 12 | 0 | 7 | 16 |
| Inventory | 19 | 1 | 0 | 15 | 3 |
| Ownership | 9 | 2 | 0 | 6 | 3 |
| Job/project | 5 | 1 | 0 | 1 | 3 |
| Service | 5 | 4 | 0 | 0 | 4 |
| Production | 1 | 0 | 0 | 0 | 0 |

## Candidate anchors for the next reconstruction pass

These are high-priority source anchors, not proven workflow starts.

| Family | Candidate anchors | Evidence focus |
|---|---|---|
| Sales | Codeunit 80 Sales-Post; Page 46 Sales Order Subform; Page 47 Sales Invoice Subform; Page 6630 Sales Return Order | Sales Header/Line, shipment, invoice, ledger posting |
| Purchase | Codeunit 90 Purch.-Post; Page 50 Purchase Order; Page 51 Purchase Invoice; Page 52 Purchase Credit Memo | Purchase Header/Line, receipt, invoice, vendor ledger |
| Warehouse | Codeunit 7307 Whse.-Activity-Register; Codeunit 7312 Create Pick; Codeunit 5760 Whse.-Post Receipt; Codeunit 5763 Whse.-Post Shipment | Warehouse Activity, Bin Content, receipt, pick, shipment |
| Transfer/loan | Codeunit 5704 TransferOrder-Post Shipment; Codeunit 5705 TransferOrder-Post Receipt; Page 50000 Loan; Page 50004 Return Loan | Transfer Header/Line and custom loan/ownership tables |
| Finance | Codeunit 12 Gen. Jnl.-Post Line; Codeunit 408 DimensionManagement; Page 50289 Proforma Sls Invoice Subform | G/L Entry, customer/vendor ledger, dimensions |
| Integration | XMLport 50098 DMS Universal XMLport; XMLport 50020 Import Sales Line ESAM-2; XMLport 50057 Import SO DTSM | Imported document boundaries and external source mapping |
| Ownership/P2B | Codeunit 50100 P2B Management; Codeunit 50051 Custom WMS Management; Page 50062 P2B Approval | Ownership, P2B Header/Line, location and warehouse effects |
| Service | Page 6050 Service Contract; Codeunit 5944 SignServContractDoc; Codeunit 5982 Service-Post+Print | Service Header/Line and service ledger posting |

## Priority findings

1. Sales, purchase and warehouse are the largest candidate families and have clear posting/transaction anchors.
2. Transfer/loan and ownership/P2B are smaller but contain custom objects and should be reconstructed separately from standard transfer processing.
3. Integration has 26 candidates, including 24 classified as data-exchange candidates; the next pass should map import/export boundaries to the document objects they create or update.
4. The inventory family has only 19 candidates and one posting/transaction hint. It needs deeper source evidence before treating it as a standalone process family.
5. 96 candidates are unclassified and 64 are ambiguous. Keep them visible in the inventory; do not force them into a domain.

## Interpretation and limitations

- Candidate anchors are starting points. Reconstruct exact source-level CALL/RUN/trigger evidence, document lifecycle tables and branch conditions before asserting a workflow.
- Do not merge candidates solely because they share a master Table.
- Static CALL/RUN/trigger/UI declarations do not prove runtime invocation or execution order.
- Validate proposed paths against runtime logs, configured Job Queue entries, user actions and transaction snapshots.
- Domain labels and operational roles are lexical/structural heuristics, not confirmed business classifications.

## Detailed process reconstruction

- [Sales Order posting and fulfilment reconstruction](sales_order_posting_reconstruction.md) — source-backed path from Page 42 through Codeunit 82 and Codeunit 80, including shipment, invoice, inventory and ledger branches.
