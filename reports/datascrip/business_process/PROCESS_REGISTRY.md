# Datascrip process registry — fresh reconstruction queue

All rows are **discovery candidates**, not completed business-process reconstructions. Candidate reports are static source/graph evidence; business logic and line citations must be independently verified against the preserved source archive.

| Priority | Process | Entry objects / aliases to investigate | Candidate evidence | Status |
|---|---|---|---|---|
| P0 | Sales Order to Cash | Page 42 Sales Order; Codeunit 80 Sales-Post; Codeunit 82 Sales-Post (Y/N); Codeunit 5763 Whse.-Post Shipment; Codeunit 12 Gen. Jnl.-Post Line; Codeunit 22 Item Jnl.-Post Line | `candidates/Page_42.md`, `candidates/Codeunit_80.md`, `candidates/Codeunit_5763.md` | Not reconstructed |
| P0 | Purchase to Pay | Codeunit 90 Purch.-Post; Codeunit 5760 Whse.-Post Receipt | `candidates/Codeunit_90.md`, `candidates/Codeunit_5760.md` | Not reconstructed |
| P0 | Inventory and Warehouse | Codeunit 7307 Whse.-Activity-Register; Codeunit 5763; Codeunit 5760 | `candidates/Codeunit_7307.md`, `candidates/Codeunit_5763.md` | Not reconstructed |
| P0 | Sales Return | Codeunit 80 Sales-Post (return/credit memo branch); Codeunit 5760 | `candidates/Codeunit_80.md` | Not reconstructed |
| P0 | P2B / Ownership | Codeunit 50100; Codeunit 50051; Page 50062 | `candidates/Codeunit_50100.md`, `candidates/Codeunit_50051.md`, `candidates/Page_50062.md` | Not reconstructed; abbreviation meaning unverified |
| P1 | Purchase Return | Codeunit 90 Purch.-Post | `candidates/Codeunit_90.md` | Not reconstructed |
| P1 | General Journal and Settlement | Codeunit 12 Gen. Jnl.-Post Line; Table 81 Gen. Journal Line | `candidates/Codeunit_12.md` | Not reconstructed |
| P1 | Item Tracking / Costing | Codeunit 22 Item Jnl.-Post Line; reservation/value entry dependencies | `candidates/Codeunit_22.md` | Not reconstructed |
| P2 | Approval / Release | Sales and Purchase pages; release and approval codeunits to discover | Candidate manifest discovery pending | Not reconstructed |
| P2 | Pricing / Period Closing | Price, discount, posting date and closing objects to discover | Candidate manifest discovery pending | Not reconstructed |

## Registry contract
Each future process report must link to matching candidate manifest entries, document entry actions and C/AL line-level source evidence, distinguish conditional paths, record data writes and ledger effects, and declare unknowns. Never infer runtime success from static traces.

## Baseline
See [Stage 0 candidate baseline](stage0_candidate_baseline.md) for source identity, fingerprint, manifest integrity checks and unresolved batch-state discrepancy.
