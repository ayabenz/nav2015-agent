# Stage 17.1 source re-review — 2026-12-15

Generation: 176d41396a620be9094f4857b8b3aa8899bfc0728225eb355cd0cff5dc8e52dd. Reviewed preserved four-answer corpus at 50af4f5085 using live native MCP. This is assistant source re-review, not an independent reviewer attestation.

- Sales Order: cited validation ranges verified. Material omission: Page42:2134-2137 comments out standard Sales-Post (Yes/No) and calls Sales-Post (Y/N) Ship. Resolved to Codeunit50081 (SHA256 b184fa7a6877f714bc880b53df9c3babcb990e87857ad89bdfc1d762ecab4105). Lines 13-20 call stocktake check; 43 requires Released; 47-52 AddLotNo, Ship=true, Invoice=false; 29 and 100 delegate to Codeunit80; 105-124 conditional item tracking. Corrected path: Page42 approval/prepayment/payment checks -> Codeunit50081 -> Codeunit80, conditional shipment only for Order. Standard Codeunit81 is a separate path, not established as this Page42 dispatch. Warehouse checks Codeunit5763:73-114 verified. Baseline completeness deficient; do not accept.
- Codeunit80: 100-105, 108-112, 132-154 verified; inactive comment correctly identified. Source SHA matches pinned probe.
- Impact: live analyze_impact returns 118 static transitive caller nodes, including Codeunit50081.Code; no actual diff or runtime impact inferred. Baseline could provide example callsites.
- Comparison: Codeunit81:38-57,68-71 and Codeunit80:100-159 verified. Distinction correct within stated scope.

No independent score assigned. Preserve historical corpus and hashes. Next: improve retrieval of active entrypoint dispatch and custom wrapper evidence for process questions; compare corrected answer with preserved baseline. No new test, Hardened, or deployment requested. Existing focused CI 49495309801 passed.
