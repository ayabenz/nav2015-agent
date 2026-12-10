# Stage 0 baseline — evidence and compatibility audit (2026-12-10)

## Repository inventory
- Branch: `datascrip`.
- Tracked source archive: `data/input/datascrip/datascrip.zip`. Repository tree confirms presence, **not** its extracted content or archive digest.
- Candidate inventory: `reports/datascrip/business_process/candidate_inventory_summary.json`; manifest: `candidate_manifest.json`; 785 total / 785 completed / 0 remaining; 579 call-graph, 174 object-structure, 7 source-entrypoint, 25 UI-navigation candidates.
- Current manifest identity: source SHA `5845d2897ba41e8cda5c230eb9d2ee1014e4aa0d`; Global Analysis fingerprint `9fe850b617324e1c45a9a997f1acaff553c0acfee077e0494468344452582607`; analysis fingerprint `dac7f527305ac3b9542ccd71e3508a8c250af5bce15000c19d147b87d6fb697f`.
- Manifest Codeunit 80: candidate report `candidates/Codeunit_80.md`, completed depth 5, requested depth 6, 1327 procedures, non-truncated, completed run `48280016765`. Candidate report confirms 2207 CALL edges and zero unresolved call targets **within that candidate**.
- `batch_state.json` reports `complete=false` with restart reason fingerprint changed, whereas the candidate manifest and summary report 785/785 completed. Treat this as a **cross-artifact state discrepancy** requiring reconciliation; do not use batch_state alone as final success proof.

## Artifact provenance mismatch (important)
Historical reports `sales_order_posting_reconstruction.md` and `process_family_reconstruction.md` record source SHA `2290720a82bf99915239b507d9b221941d4e7673`, Global Analysis `3d940f0853d402390dba00080f81239f5c859c1503a61e92a98fcbdc81159019`, analysis `f226e2ea6197a2610aa65703d8d7655e305a8be66393b32a19c16bf99a5395ea`. **These differ from the current manifest.** Existing narrative reports and their line references are historical until cross-checked against current candidate/source identities. Do not silently combine old report statements with new candidate provenance.

## Classification
| Artifact | Status |
|---|---|
| `candidate_inventory_summary.json` | Current manifest-compatible metadata (direct field comparison checked) |
| `candidate_manifest.json` | Candidate completion authority, subject to archive/hash verification |
| `batch_state.json` | Inconsistent with candidate completion; investigate workflow state lifecycle |
| `candidates/Codeunit_80.md`, `candidates/Page_42.md` | Current tracked reports, individual report SHA/source not independently rehashed |
| `sales_order_posting_reconstruction.md` | Historical identity; requires revalidation |
| `process_family_reconstruction.md` | Historical identity; heuristic, requires revalidation |
| `warehouse_wms_process_reconstruction.md` | Static evidence; provenance needs validation |
| `p2b_reconstruction.md` | Partial static candidate synthesis; current source identity not yet verified |
| `INDEX.md` | Discovery-only index; not proof of compatibility |

## Open verification
1. Fetch/decompress archive and compute SHA; verify manifest `zip_sha256` and source SHA according to analyzer's identity algorithm.
2. Compare report SHA256 against manifest for each candidate and ensure source line numbers still refer to matching exports.
3. Reconcile stale `batch_state.json` with completed candidate manifest and zero-work receipt.
4. Establish source-backed process registry and run focused checks. No full retrace required for this audit.

All findings are **static metadata inspection**, not NAV runtime validation.
